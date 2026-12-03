import datetime as dt
import os
from unittest import mock

from tests.helpers import Base, make_channel
from ytauto import channels, history, pipeline, publisher

UTC = dt.timezone.utc
NOW = dt.datetime(2026, 12, 2, 12, 5, tzinfo=UTC)   # Wed 17:35 IST
SCHED = {'timezone': 'Asia/Kolkata', 'slots': [{'days': 'daily', 'time': '17:30'}], 'catch_up_hours': 6, 'max_attempts': 2}


def fake_render(ch, script, workdir):
    v = os.path.join(workdir, 'video.mp4')
    with open(v, 'wb') as f:
        f.write(b'video')
    return {'video': v, 'thumbnail': None, 'seconds': 30}


class RunDue(Base):
    def setUp(self):
        super().setUp()
        self.ch = make_channel('facts1', 'facts', schedule=SCHED, script={'provider': 'template'})
        p = [mock.patch('ytauto.renderers.slides.render', side_effect=fake_render),
             mock.patch('ytauto.publisher.upload', return_value={'id': 'V', 'link': 'https://youtube.com/shorts/V',
                                                                  'privacy': 'public', 'publishAt': ''})]
        self.render, self.upload = [x.start() for x in p]
        for x in p:
            self.addCleanup(x.stop)

    def test_posts_once(self):
        r = pipeline.run_due([self.ch], now=NOW)
        self.assertEqual(len(r), 1)
        self.assertTrue(r[0][2].startswith('done'))
        self.assertEqual(history.slot('facts1', '2026-12-02T17:30')['status'], 'done')
        self.assertEqual(len(history.used_keys('facts1')), 1)
        self.assertEqual(pipeline.run_due([self.ch], now=NOW + dt.timedelta(minutes=15)), [])   # not twice
        self.assertEqual(self.upload.call_count, 1)
        self.assertFalse(os.path.exists(pipeline.Job(self.ch, '202612021730').dir + '/job.json'))  # cleaned

    def test_failure_retries_then_gives_up_and_reuses_script(self):
        self.upload.side_effect = publisher.UploadError('boom')
        with mock.patch('ytauto.scriptgen.generate', wraps=__import__('ytauto.scriptgen').scriptgen.generate) as gen:
            r1 = pipeline.run_due([self.ch], now=NOW)
            r2 = pipeline.run_due([self.ch], now=NOW + dt.timedelta(minutes=15))
            r3 = pipeline.run_due([self.ch], now=NOW + dt.timedelta(minutes=30))
        self.assertTrue(r1[0][2].startswith('failed'))
        self.assertTrue(r2[0][2].startswith('failed'))
        self.assertEqual(r3, [])                                  # max_attempts 2 reached
        self.assertEqual(gen.call_count, 1)                       # script made once, reused on retry
        self.assertEqual(self.render.call_count, 1)               # video rendered once
        self.assertEqual(history.slot('facts1', '2026-12-02T17:30')['attempts'], 2)

    def test_quota_does_not_use_attempts(self):
        self.upload.side_effect = publisher.QuotaExceeded('no quota', retryable=True, reason='quota')
        for i in range(3):
            r = pipeline.run_due([self.ch], now=NOW + dt.timedelta(minutes=15 * i))
            self.assertEqual(r[0][2], 'waiting for quota')
        self.assertEqual(history.slot('facts1', '2026-12-02T17:30')['attempts'], 0)

    def test_disabled_channel_skipped(self):
        self.ch.raw['enabled'] = False
        channels.save(self.ch)
        self.assertEqual(pipeline.run_due([channels.load('facts1')], now=NOW), [])

    def test_missed_slot_recorded(self):
        pipeline.run_due([self.ch], now=NOW - dt.timedelta(hours=2))      # scheduler sees the channel first
        r = pipeline.run_due([self.ch], now=NOW + dt.timedelta(hours=7))  # then nothing ran for 7 h (window 6 h)
        self.assertIn(('facts1', '2026-12-02T17:30', 'missed'), r)
        self.assertEqual(history.slot('facts1', '2026-12-02T17:30')['status'], 'skipped')

    def test_new_channel_has_no_old_missed_slots(self):
        r = pipeline.run_due([self.ch], now=NOW)
        self.assertEqual([x for x in r if x[2] == 'missed'], [])

    def test_lead_uses_publish_at(self):
        ch = make_channel('lead', 'facts', schedule=dict(SCHED, lead_minutes=180), script={'provider': 'template'})
        pipeline.run_due([ch], now=dt.datetime(2026, 12, 2, 10, 0, tzinfo=UTC))
        kw = self.upload.call_args[1]
        self.assertEqual(kw['publish_at'], dt.datetime(2026, 12, 2, 12, 0, tzinfo=UTC))

    def test_two_channels_independent(self):
        other = make_channel('tech1', 'tech', schedule=SCHED, script={'provider': 'template'})
        r = pipeline.run_due([self.ch, other], now=NOW)
        self.assertEqual(sorted(x[0] for x in r), ['facts1', 'tech1'])
