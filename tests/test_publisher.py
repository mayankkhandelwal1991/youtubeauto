import datetime as dt
import os
import tempfile
import urllib.parse
from unittest import mock

from tests.helpers import Base, FakeResp, make_channel
from ytauto import oauth, publisher, quota
from ytauto.store import read_json

SESSION = 'https://upload.example/session/1'


def token_ok(*a, **k):
    return FakeResp(200, {'access_token': 'at', 'expires_in': 3600})


def router(api_resp):
    """requests.post is one object shared by oauth and publisher: route by URL."""
    def post(url, *a, **k):
        return token_ok() if 'oauth2.googleapis.com' in url else api_resp
    return post


class Upload(Base):
    def setUp(self):
        super().setUp()
        oauth._cache.clear()
        self.ch = make_channel('up', 'facts', upload={'playlist_id': ''})
        fd, self.video = tempfile.mkstemp(suffix='.mp4')
        os.write(fd, b'v' * 1000)
        os.close(fd)

    def tearDown(self):
        os.unlink(self.video)

    def test_body(self):
        meta = {'title': 'T' * 150, 'description': 'd', 'tags': ['a']}
        b = publisher.build_body(self.ch, meta)
        self.assertEqual(len(b['snippet']['title']), 100)
        self.assertEqual(b['snippet']['categoryId'], '27')
        self.assertEqual(b['status']['privacyStatus'], 'public')
        self.assertFalse(b['status']['selfDeclaredMadeForKids'])
        later = dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=3)
        b = publisher.build_body(self.ch, meta, publish_at=later)
        self.assertEqual(b['status']['privacyStatus'], 'private')
        self.assertTrue(b['status']['publishAt'].endswith('Z'))
        past = dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=1)
        b = publisher.build_body(self.ch, meta, publish_at=past)
        self.assertEqual(b['status']['privacyStatus'], 'public')
        self.assertNotIn('publishAt', b['status'])

    def test_kids_niche_is_made_for_kids(self):
        k = make_channel('kids', 'kids_education')
        b = publisher.build_body(k, {'title': 't', 'description': '', 'tags': []})
        self.assertTrue(b['status']['selfDeclaredMadeForKids'])

    def test_chunked_upload_with_retry_and_resume(self):
        puts = []

        def put(url, data=None, headers=None, timeout=None):
            puts.append(headers.get('Content-Range'))
            n = len(puts)
            if n == 1:
                return FakeResp(308, headers={'Range': 'bytes=0-399'})       # first 400 bytes stored
            if n == 2:
                return FakeResp(503, {'error': {'message': 'busy'}})          # server error -> ask status
            if n == 3:
                return FakeResp(308, headers={'Range': 'bytes=0-599'})       # status says 600 stored
            return FakeResp(200, {'id': 'VID', 'status': {'privacyStatus': 'public'}})

        with mock.patch('requests.post', side_effect=router(FakeResp(200, {}, {'Location': SESSION}))), \
                mock.patch('requests.put', side_effect=put):
            saved = {}
            store = {'get': lambda: saved.get('u'), 'set': lambda u: saved.__setitem__('u', u)}
            res = publisher.upload(self.ch, self.video, {'title': 't', 'description': '', 'tags': []},
                                   chunk=400, sleep=lambda s: None, session_store=store)
        self.assertEqual(res['id'], 'VID')
        self.assertEqual(res['link'], 'https://youtube.com/shorts/VID')
        self.assertEqual(puts, ['bytes 0-399/1000', 'bytes 400-799/1000', 'bytes */1000', 'bytes 600-999/1000'])
        self.assertIsNone(saved['u'])                                    # cleared when finished
        self.assertEqual(quota.used(self.ch.quota_key), quota.costs()['videos.insert'])

    def test_resume_saved_session(self):
        with mock.patch('requests.post', side_effect=router(None)) as post, mock.patch('requests.put') as put:
            put.side_effect = [FakeResp(308, headers={'Range': 'bytes=0-899'}),
                               FakeResp(200, {'id': 'V2', 'status': {}})]
            store = {'get': lambda: SESSION, 'set': lambda u: None}
            res = publisher.upload(self.ch, self.video, {'title': 't', 'description': '', 'tags': []},
                                   session_store=store, sleep=lambda s: None)
            self.assertEqual([c[0][0] for c in post.call_args_list if 'oauth2' not in c[0][0]], [])  # no new session
            self.assertEqual(put.call_args_list[1][1]['headers']['Content-Range'], 'bytes 900-999/1000')
        self.assertEqual(res['id'], 'V2')

    def test_quota_checked_before_upload(self):
        quota.record(self.ch.quota_key, 'videos.insert', n=6)            # 9600 of 10000 used
        with mock.patch('requests.post') as post:
            with self.assertRaises(publisher.QuotaExceeded):
                publisher.upload(self.ch, self.video, {'title': 't', 'description': '', 'tags': []})
            post.assert_not_called()

    def test_quota_error_from_youtube(self):
        err = {'error': {'message': 'quota', 'errors': [{'reason': 'quotaExceeded'}]}}
        with mock.patch('requests.post', side_effect=router(FakeResp(403, err))):
            with self.assertRaises(publisher.QuotaExceeded):
                publisher.upload(self.ch, self.video, {'title': 't', 'description': '', 'tags': []})

    def test_blocked_channel_never_uploads(self):
        ch = make_channel('blk', 'kids_education', upload={'blocked': True})
        with mock.patch('requests.post') as post, mock.patch('requests.put') as put:
            with self.assertRaises(publisher.UploadError) as e:
                publisher.upload(ch, self.video, {'title': 't', 'description': '', 'tags': []})
            post.assert_not_called()
            put.assert_not_called()
        self.assertIn('blocked', str(e.exception))

    def test_not_signed_in(self):
        ch = make_channel('nosign', 'tech', signed_in=False)
        with self.assertRaises(oauth.AuthError):
            publisher.upload(ch, self.video, {'title': 't', 'description': '', 'tags': []})


class Auth(Base):
    def test_parse_redirect(self):
        self.assertEqual(oauth.parse_redirect('http://127.0.0.1:8090/?state=s1&code=abc&scope=x', 's1'), 'abc')
        with self.assertRaises(oauth.AuthError):
            oauth.parse_redirect('http://127.0.0.1:8090/?state=other&code=abc', 's1')
        with self.assertRaises(oauth.AuthError):
            oauth.parse_redirect('http://127.0.0.1:8090/?error=access_denied&state=s1', 's1')

    def test_invalid_grant_hint(self):
        oauth._cache.clear()
        ch = make_channel('ggx', 'tech')
        with mock.patch('requests.post', return_value=FakeResp(400, {'error': 'invalid_grant'})):
            with self.assertRaises(oauth.AuthError) as e:
                oauth.access_token(ch)
        self.assertIn('channel auth ggx', str(e.exception))

    def test_token_file_private(self):
        ch = make_channel('ppx', 'tech')
        oauth.save_token(ch, {'refresh_token': 'x'})
        self.assertEqual(os.stat(ch.token_path).st_mode & 0o777, 0o600)


class Guard(Base):
    """ytauto must never post to a blocked channel (the kidsQuiz channel), even if signed in to it."""

    def setUp(self):
        super().setUp()
        from ytauto import paths
        from ytauto.store import write_json
        write_json(os.path.join(paths.ROOT, 'config', 'settings.json'), {'blocked_youtube_channels': ['@kidsgamequiz']})
        fd, self.video = tempfile.mkstemp(suffix='.mp4')
        os.write(fd, b'v')
        os.close(fd)

    def _auth(self, ch, info, force=False):
        tok = FakeResp(200, {'access_token': 'at', 'refresh_token': 'new-rt'})
        with mock.patch('ytauto.oauth.exchange_code', return_value={'access_token': 'at', 'refresh_token': 'new-rt'}), \
                mock.patch('ytauto.oauth.channel_info', return_value=info), mock.patch('requests.post', return_value=tok) as post:
            try:
                return oauth.interactive_auth(ch, manual=True, out=lambda *a: None, force=force,
                                              ask=lambda p: 'http://127.0.0.1:8090/?code=c&state=' + self.state)
            finally:
                self.posts = post.call_args_list

    def setup_state(self):
        self.state = 'st'
        p = mock.patch('ytauto.oauth.pysecrets.token_urlsafe', return_value='st')
        p.start()
        self.addCleanup(p.stop)

    def test_auth_refuses_blocked_channel_and_revokes(self):
        self.setup_state()
        ch = make_channel('newch', 'kids_education', signed_in=False)
        with self.assertRaises(oauth.AuthError):
            self._auth(ch, {'id': 'UCkq', 'title': 'Kids Game Quiz', 'handle': '@KidsGameQuiz'})
        self.assertFalse(os.path.exists(ch.token_path))
        self.assertTrue(any('revoke' in c[0][0] for c in self.posts))

    def test_two_step_auth(self):
        from ytauto import channels
        ch = make_channel('twostep', 'facts', signed_in=False)
        with mock.patch('ytauto.oauth.load_client', return_value={'client_id': 'cid', 'client_secret': 's'}):
            url = oauth.start_auth(ch)
            state = urllib.parse.parse_qs(urllib.parse.urlparse(url).query)['state'][0]
            with self.assertRaises(oauth.AuthError):                         # wrong state is refused
                oauth.finish_auth(ch, 'http://127.0.0.1:8090/?code=c&state=nope')
            self.assertTrue(os.path.exists(oauth._pending_path(ch)))         # a wrong paste can be retried
            self.assertEqual(read_json(oauth._pending_path(ch))['state'], state)
            self.assertEqual(os.stat(oauth._pending_path(ch)).st_mode & 0o777, 0o600)
            with mock.patch('ytauto.oauth.exchange_code', return_value={'access_token': 'at', 'refresh_token': 'rt'}) as ex, \
                    mock.patch('ytauto.oauth.channel_info', return_value={'id': 'UC2', 'title': 'Two', 'handle': '@two'}):
                info = oauth.finish_auth(ch, '  http://127.0.0.1:8090/?code=thecode&state=%s ' % state)
        self.assertEqual(info['id'], 'UC2')
        self.assertEqual(ex.call_args[0][1], 'thecode')
        self.assertEqual(oauth.load_token(ch)['channel_id'], 'UC2')
        self.assertEqual(channels.load('twostep').cfg['youtube_channel_id'], 'UC2')
        self.assertFalse(os.path.exists(oauth._pending_path(ch)))

    def test_auth_pins_channel(self):
        from ytauto import channels
        self.setup_state()
        ch = make_channel('newch', 'kids_education', signed_in=False)
        self._auth(ch, {'id': 'UCnew', 'title': 'New', 'handle': '@new'})
        ch = channels.load('newch')
        self.assertEqual(ch.cfg['youtube_channel_id'], 'UCnew')
        with self.assertRaises(oauth.AuthError):             # later sign-in to another channel is refused
            self._auth(ch, {'id': 'UCother', 'title': 'Other', 'handle': '@other'})
        self.assertEqual(oauth.load_token(ch)['channel_id'], 'UCnew')

    def test_upload_refuses_blocked_token(self):
        from ytauto.store import write_json
        ch = make_channel('sneaky', 'facts')
        write_json(ch.token_path, {'refresh_token': 'x', 'channel_id': 'UCkq', 'channel_handle': '@kidsgamequiz'})
        with mock.patch('requests.post') as post, mock.patch('requests.put') as put:
            with self.assertRaises(oauth.AuthError):
                publisher.upload(ch, self.video, {'title': 't', 'description': '', 'tags': []})
            post.assert_not_called()
            put.assert_not_called()

    def test_upload_refuses_pin_mismatch_and_unknown_channel(self):
        from ytauto.store import write_json
        ch = make_channel('pinned', 'facts', youtube_channel_id='UCright')
        with self.assertRaises(oauth.AuthError):          # token is for UCpinned
            publisher.upload(ch, self.video, {'title': 't', 'description': '', 'tags': []})
        write_json(ch.token_path, {'refresh_token': 'x'})
        with self.assertRaises(oauth.AuthError):          # token without a channel id
            publisher.upload(ch, self.video, {'title': 't', 'description': '', 'tags': []})
