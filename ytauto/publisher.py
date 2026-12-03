"""Upload to YouTube (Data API v3, plain HTTP).

Generalised from kidsQuiz tools/social/daily_post.py post_youtube()/yt_err():
  - any channel (its own OAuth token), any privacy, category, language, made-for-kids
  - scheduled publishing (publishAt)
  - chunked resumable upload: retries 5xx/network errors with backoff, asks YouTube how much
    arrived and continues from there; the session URL is saved so a crashed run can resume
  - thumbnail and playlist, quota bookkeeping
"""
from __future__ import annotations

import datetime as dt
import json
import logging
import os
import random
import time

import requests

from . import oauth, quota

log = logging.getLogger(__name__)

UPLOAD_URL = 'https://www.googleapis.com/upload/youtube/v3/videos'
API = 'https://www.googleapis.com/youtube/v3'
CHUNK = 8 * 1024 * 1024          # must be a multiple of 256 KiB
RETRY_STATUS = (500, 502, 503, 504)
MAX_RETRIES = 8


class UploadError(RuntimeError):
    def __init__(self, msg, retryable=False, reason=''):
        super().__init__(msg)
        self.retryable = retryable
        self.reason = reason


class QuotaExceeded(UploadError):
    pass


def yt_err(r):
    try:
        e = r.json().get('error', {})
        return '%s (%s)' % (e.get('message', ''), ','.join(x.get('reason', '') for x in e.get('errors', [])))
    except Exception:
        return 'HTTP %d' % r.status_code


def _reasons(r):
    try:
        return [x.get('reason', '') for x in r.json().get('error', {}).get('errors', [])]
    except Exception:
        return []


def _raise_for(r, what):
    reasons = _reasons(r)
    if 'quotaExceeded' in reasons or 'dailyLimitExceeded' in reasons:
        raise QuotaExceeded('%s: YouTube quota used up for today (%s)' % (what, yt_err(r)), retryable=True, reason='quota')
    if 'uploadLimitExceeded' in reasons:
        raise UploadError('%s: this channel reached its daily upload limit' % what, retryable=True, reason='uploadLimit')
    raise UploadError('%s: %s' % (what, yt_err(r)), retryable=r.status_code in RETRY_STATUS or r.status_code == 429)


def rfc3339(t):
    """datetime (aware) -> '2026-12-02T12:00:00Z'."""
    return t.astimezone(dt.timezone.utc).replace(microsecond=0).strftime('%Y-%m-%dT%H:%M:%SZ')


def build_body(ch, meta, privacy=None, publish_at=None):
    up = ch['upload']
    privacy = privacy or up['privacy']
    status = {'privacyStatus': privacy, 'selfDeclaredMadeForKids': ch.made_for_kids,
              'embeddable': bool(up.get('embeddable', True)), 'license': up.get('license') or 'youtube'}
    # a publish time still in the future: upload private, YouTube makes it public then.
    # one already passed (a late run): just publish with the normal privacy.
    if publish_at is not None and publish_at > dt.datetime.now(dt.timezone.utc) + dt.timedelta(minutes=1):
        status['privacyStatus'] = 'private'
        status['publishAt'] = rfc3339(publish_at)
    lang = ch['language']
    snippet = {'title': meta['title'][:100], 'description': meta['description'][:5000], 'tags': meta.get('tags') or [],
               'categoryId': ch.category_id, 'defaultLanguage': lang, 'defaultAudioLanguage': lang}
    return {'snippet': snippet, 'status': status}


def _start_session(token, body, size, notify):
    r = requests.post(UPLOAD_URL, params={'uploadType': 'resumable', 'part': 'snippet,status',
                                          'notifySubscribers': 'true' if notify else 'false'},
                      headers={'Authorization': 'Bearer ' + token, 'Content-Type': 'application/json; charset=UTF-8',
                               'X-Upload-Content-Type': 'video/mp4', 'X-Upload-Content-Length': str(size)},
                      data=json.dumps(body), timeout=60)
    if r.status_code >= 300 or 'Location' not in r.headers:
        _raise_for(r, 'YouTube (start upload)')
    return r.headers['Location']


def _query_offset(session, token, size):
    """Ask YouTube how many bytes it has. Returns (offset, finished_response_or_None)."""
    r = requests.put(session, headers={'Authorization': 'Bearer ' + token, 'Content-Range': 'bytes */%d' % size,
                                       'Content-Length': '0'}, timeout=60)
    if r.status_code in (200, 201):
        return size, r
    if r.status_code == 308:
        rng = r.headers.get('Range')       # "bytes=0-12345"
        return (int(rng.split('-')[1]) + 1 if rng else 0), None
    if r.status_code in (404, 410):
        raise UploadError('upload session expired', retryable=True, reason='session')
    _raise_for(r, 'YouTube (upload status)')


def _send(path, session, token_fn, size, offset, chunk, sleep):
    retries = 0
    with open(path, 'rb') as f:
        while True:
            f.seek(offset)
            data = f.read(chunk)
            end = offset + len(data) - 1
            try:
                r = requests.put(session, data=data, timeout=300,
                                 headers={'Authorization': 'Bearer ' + token_fn(), 'Content-Type': 'video/mp4',
                                          'Content-Range': 'bytes %d-%d/%d' % (offset, end, size)})
            except (requests.ConnectionError, requests.Timeout) as e:
                r, err = None, str(e)
            else:
                err = ''
                if r.status_code in (200, 201):
                    return r.json()
                if r.status_code == 308:
                    rng = r.headers.get('Range')
                    offset = int(rng.split('-')[1]) + 1 if rng else 0
                    retries = 0
                    log.debug('uploaded %d / %d bytes', offset, size)
                    continue
                if r.status_code == 401:
                    token_fn(force=True)
                    err = 'access token expired'
                elif r.status_code in RETRY_STATUS:
                    err = 'HTTP %d' % r.status_code
                elif r.status_code in (404, 410):
                    raise UploadError('upload session expired', retryable=True, reason='session')
                else:
                    _raise_for(r, 'YouTube upload')
            retries += 1
            if retries > MAX_RETRIES:
                raise UploadError('YouTube upload kept failing (%s)' % err, retryable=True)
            wait = min(64, 2 ** retries) + random.random()
            log.warning('upload problem (%s), retry %d/%d in %.0f s', err, retries, MAX_RETRIES, wait)
            sleep(wait)
            offset, done = _query_offset(session, token_fn(), size)
            if done is not None:
                return done.json()


def upload(ch, video, meta, privacy=None, publish_at=None, thumbnail=None, playlist_id=None,
           session_store=None, chunk=CHUNK, sleep=time.sleep):
    """Upload one video. session_store: optional {'get': fn() -> url|None, 'set': fn(url|None)} to resume.

    Returns {'id', 'link', 'privacy', 'publishAt', 'thumbErr'?, 'playlistErr'?}.
    """
    if ch['upload'].get('blocked'):
        raise UploadError('uploads are blocked for channel %r (upload.blocked is true in its config)' % ch.name)
    oauth.check_target(ch, oauth.load_token(ch))
    size = os.path.getsize(video)
    if not size:
        raise UploadError('video file is empty: %s' % video)
    playlist_id = ch['upload'].get('playlist_id') if playlist_id is None else playlist_id
    need = quota.upload_cost(thumbnail=bool(thumbnail), playlist=bool(playlist_id))
    left = quota.remaining(ch.quota_key)
    if left < need:
        raise QuotaExceeded('not enough YouTube quota left today for %r (%d needed, %d left on %s); it resets at midnight Pacific'
                            % (ch.name, need, left, ch.quota_key), retryable=True, reason='quota')

    def token_fn(force=False):
        return oauth.access_token(ch, force=force)

    body = build_body(ch, meta, privacy, publish_at)
    session = session_store['get']() if session_store else None
    offset = 0
    if session:
        try:
            offset, done = _query_offset(session, token_fn(), size)
            log.info('resuming earlier upload at %d / %d bytes', offset, size)
            if done is not None:
                v = done.json()
                session = 'done'
        except UploadError as e:
            if e.reason != 'session':
                raise
            session = None
    if not session:
        session = _start_session(token_fn(), body, size, ch['upload'].get('notify_subscribers', True))
        quota.record(ch.quota_key, 'videos.insert')
        if session_store:
            session_store['set'](session)
    if session != 'done':
        v = _send(video, session, token_fn, size, offset, chunk, sleep)
    if session_store:
        session_store['set'](None)

    vid = v['id']
    st = v.get('status') or {}
    is_short = ch['format'] == 'shorts'
    out = {'id': vid, 'link': ('https://youtube.com/shorts/' if is_short else 'https://youtu.be/') + vid,
           'privacy': st.get('privacyStatus', ''), 'publishAt': st.get('publishAt', '')}
    if thumbnail and os.path.exists(thumbnail):
        out.update(set_thumbnail(ch, vid, thumbnail))
    if playlist_id:
        out.update(add_to_playlist(ch, vid, playlist_id))
    return out


def set_thumbnail(ch, vid, path):
    """Custom thumbnails need a phone-verified channel; failure is reported, not fatal."""
    ctype = 'image/png' if path.lower().endswith('.png') else 'image/jpeg'
    with open(path, 'rb') as f:
        r = requests.post(UPLOAD_URL.replace('/videos', '/thumbnails/set'), params={'videoId': vid}, data=f,
                          headers={'Authorization': 'Bearer ' + oauth.access_token(ch), 'Content-Type': ctype}, timeout=60)
    quota.record(ch.quota_key, 'thumbnails.set')
    return {} if r.status_code < 300 else {'thumbErr': yt_err(r)}


def add_to_playlist(ch, vid, playlist_id):
    r = requests.post(API + '/playlistItems', params={'part': 'snippet'},
                      headers={'Authorization': 'Bearer ' + oauth.access_token(ch)},
                      json={'snippet': {'playlistId': playlist_id, 'resourceId': {'kind': 'youtube#video', 'videoId': vid}}},
                      timeout=30)
    quota.record(ch.quota_key, 'playlistItems.insert')
    return {} if r.status_code < 300 else {'playlistErr': yt_err(r)}
