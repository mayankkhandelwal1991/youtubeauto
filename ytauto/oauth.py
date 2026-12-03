"""Google OAuth for installed apps (loopback redirect + PKCE), one refresh token per channel.

Each YouTube channel (including Brand Account channels) signs in once with `ytauto channel auth <name>`.
Google's consent screen asks which channel to use; we then read back the channel id and title
so you can see exactly which channel the token belongs to.

The OAuth client must be of type "Desktop app" (Google Cloud console -> APIs & Services -> Credentials),
saved as secrets/<oauth_client>.json. Desktop clients allow any http://127.0.0.1:<port> redirect.
"""
from __future__ import annotations

import base64
import hashlib
import http.server
import logging
import os
import secrets as pysecrets
import threading
import time
import urllib.parse
import webbrowser

import requests

from .store import read_json, update_json, write_json

log = logging.getLogger(__name__)

AUTH_URL = 'https://accounts.google.com/o/oauth2/v2/auth'
TOKEN_URL = 'https://oauth2.googleapis.com/token'
SCOPES = ['https://www.googleapis.com/auth/youtube.upload',   # videos.insert, thumbnails.set
          'https://www.googleapis.com/auth/youtube']          # playlistItems.insert, channels.list


class AuthError(RuntimeError):
    pass


def load_client(path):
    data = read_json(path)
    if data is None:
        raise AuthError('OAuth client file not found: %s\n'
                        'Create a "Desktop app" OAuth client in Google Cloud (YouTube Data API v3 enabled), '
                        'download its JSON and save it there.' % path)
    c = data.get('installed') or data.get('web') or data
    if not c.get('client_id') or not c.get('client_secret'):
        raise AuthError('%s does not look like a Google OAuth client file (no client_id/client_secret)' % path)
    if 'web' in data:
        log.warning('%s is a "Web application" client; a "Desktop app" client is recommended for the loopback flow', path)
    return {'client_id': c['client_id'], 'client_secret': c['client_secret']}


def _pkce():
    verifier = base64.urlsafe_b64encode(os.urandom(48)).rstrip(b'=').decode()
    challenge = base64.urlsafe_b64encode(hashlib.sha256(verifier.encode()).digest()).rstrip(b'=').decode()
    return verifier, challenge


def auth_url(client, redirect_uri, state, challenge, login_hint=''):
    q = {'client_id': client['client_id'], 'redirect_uri': redirect_uri, 'response_type': 'code',
         'scope': ' '.join(SCOPES), 'access_type': 'offline', 'prompt': 'consent select_account',
         'include_granted_scopes': 'true', 'state': state,
         'code_challenge': challenge, 'code_challenge_method': 'S256'}
    if login_hint:
        q['login_hint'] = login_hint
    return AUTH_URL + '?' + urllib.parse.urlencode(q)


def parse_redirect(url, state):
    q = urllib.parse.parse_qs(urllib.parse.urlparse(url.strip()).query)
    if q.get('error'):
        raise AuthError('Google refused: %s' % q['error'][0])
    if (q.get('state') or [''])[0] != state:
        raise AuthError('The pasted address is not from this sign-in (state does not match). Start again.')
    code = (q.get('code') or [''])[0]
    if not code:
        raise AuthError('No "code" in that address.')
    return code


def _loopback_code(port, state, timeout):
    got = {}

    class H(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            try:
                got['code'] = parse_redirect(self.path, state)
                msg = 'Signed in. You can close this tab and go back to the terminal.'
            except AuthError as e:
                got['err'] = str(e)
                msg = 'Sign-in failed: %s' % e
            self.send_response(200)
            self.send_header('Content-Type', 'text/plain; charset=utf-8')
            self.end_headers()
            self.wfile.write(msg.encode())

        def log_message(self, *a):
            pass

    srv = http.server.HTTPServer(('127.0.0.1', port), H)
    srv.timeout = 1
    t0 = time.time()
    try:
        while 'code' not in got and 'err' not in got and time.time() - t0 < timeout:
            srv.handle_request()
    finally:
        srv.server_close()
    if 'err' in got:
        raise AuthError(got['err'])
    if 'code' not in got:
        raise AuthError('No sign-in within %d s.' % timeout)
    return got['code']


def exchange_code(client, code, redirect_uri, verifier):
    r = requests.post(TOKEN_URL, data={'client_id': client['client_id'], 'client_secret': client['client_secret'],
                                       'code': code, 'code_verifier': verifier, 'grant_type': 'authorization_code',
                                       'redirect_uri': redirect_uri}, timeout=30)
    j = r.json() if r.content else {}
    if r.status_code >= 300 or not j.get('refresh_token'):
        raise AuthError('Token exchange failed: %s %s' % (j.get('error', r.status_code), j.get('error_description', '')))
    return j


def interactive_auth(ch, port=8090, manual=False, timeout=300, login_hint='', out=print, ask=input, force=False):
    """Run the sign-in for one channel and save secrets/<name>.token.json. Returns the channel info."""
    client = load_client(ch.client_path)
    verifier, challenge = _pkce()
    state = pysecrets.token_urlsafe(16)
    redirect_uri = 'http://127.0.0.1:%d/' % port
    url = auth_url(client, redirect_uri, state, challenge, login_hint)
    out('\nSign in for channel "%s". On the Google page choose the account AND the YouTube channel to post to.\n' % ch.name)
    out(url + '\n')
    if manual:
        out('After you allow access the browser goes to an address starting with %s\n'
            '(the page may not load — that is fine). Copy that whole address from the address bar and paste it here.' % redirect_uri)
        code = parse_redirect(ask('Address: '), state)
    else:
        out('Waiting for the browser on %s … (on a remote server, forward port %d to your computer, '
            'or run again with --manual)' % (redirect_uri, port))
        threading.Thread(target=lambda: webbrowser.open(url), daemon=True).start()
        code = _loopback_code(port, state, timeout)
    return _complete(ch, client, code, redirect_uri, verifier, force)


PENDING_MAX_AGE = 30 * 60


def _pending_path(ch):
    return ch.token_path.replace('.token.json', '.pending.json')


def start_auth(ch, port=8090, login_hint=''):
    """Step 1 of a two-step sign-in (no terminal prompt): returns the Google link and remembers the
    PKCE verifier and state in secrets/<name>.pending.json until finish_auth is called."""
    client = load_client(ch.client_path)
    verifier, challenge = _pkce()
    state = pysecrets.token_urlsafe(16)
    redirect_uri = 'http://127.0.0.1:%d/' % port
    write_json(_pending_path(ch), {'state': state, 'verifier': verifier, 'redirect_uri': redirect_uri,
                                   'created_at': int(time.time())}, mode=0o600)
    return auth_url(client, redirect_uri, state, challenge, login_hint)


def finish_auth(ch, redirect_address, force=False):
    """Step 2: the address the browser ended up on after "Allow". Returns the channel info."""
    p = read_json(_pending_path(ch))
    if not p:
        raise AuthError('No sign-in in progress for %r. Start one with: ytauto channel auth %s --start' % (ch.name, ch.name))
    if time.time() - p.get('created_at', 0) > PENDING_MAX_AGE:
        os.unlink(_pending_path(ch))
        raise AuthError('That sign-in link is older than 30 minutes. Start again with --start.')
    code = parse_redirect(redirect_address.strip(), p['state'])
    try:
        return _complete(ch, load_client(ch.client_path), code, p['redirect_uri'], p['verifier'], force)
    finally:
        if os.path.exists(_pending_path(ch)):
            os.unlink(_pending_path(ch))


def _complete(ch, client, code, redirect_uri, verifier, force):
    tok = exchange_code(client, code, redirect_uri, verifier)
    info = channel_info(tok['access_token'])
    if not info:
        raise AuthError('This Google account/identity has no YouTube channel. Create it on youtube.com first, then sign in again.')
    if is_blocked(info):
        requests.post('https://oauth2.googleapis.com/revoke', params={'token': tok['refresh_token']}, timeout=30)
        raise AuthError('You picked "%s" (%s), which is on the blocked list. Not saved, access revoked. '
                        'Run auth again and choose the other channel.' % (info['title'], info.get('handle') or info['id']))
    pin = ch.cfg.get('youtube_channel_id')
    if pin and pin != info['id'] and not force:
        raise AuthError('Channel %r is pinned to YouTube channel %s, but you picked %s ("%s"). Not saved. '
                        '(Use --force to re-pin.)' % (ch.name, pin, info['id'], info['title']))
    save_token(ch, {'refresh_token': tok['refresh_token'], 'scope': tok.get('scope', ''),
                    'client': ch.quota_key, 'channel_id': info['id'], 'channel_title': info['title'],
                    'channel_handle': info.get('handle', ''), 'created_at': int(time.time())})
    if ch.raw.get('youtube_channel_id') != info['id']:
        from . import channels
        ch.raw['youtube_channel_id'] = info['id']
        ch.raw['youtube_channel_title'] = info['title']
        channels.save(ch)
    return info


def channel_info(access_token):
    r = requests.get('https://www.googleapis.com/youtube/v3/channels', params={'part': 'snippet', 'mine': 'true'},
                     headers={'Authorization': 'Bearer ' + access_token}, timeout=30)
    items = (r.json() if r.content else {}).get('items') or []
    if r.status_code >= 300 or not items:
        return {}
    sn = items[0]['snippet']
    handle = (sn.get('customUrl') or '').lower()
    if handle and not handle.startswith('@'):
        handle = '@' + handle
    return {'id': items[0]['id'], 'title': sn.get('title', ''), 'handle': handle}


def blocked_list():
    """config/settings.json "blocked_youtube_channels": channel ids (UC…), @handles or exact titles never posted to."""
    from .quota import settings
    return [str(x).strip().lower() for x in (settings().get('blocked_youtube_channels') or []) if str(x).strip()]


def is_blocked(info):
    keys = {str(info.get(k) or '').strip().lower() for k in ('id', 'channel_id', 'handle', 'channel_handle', 'title', 'channel_title')}
    keys.discard('')
    return bool(keys & set(blocked_list()))


def check_target(ch, tok):
    """Raise unless this token may be used to post for this ytauto channel."""
    if not tok.get('channel_id'):
        raise AuthError('The sign-in for %r does not record which YouTube channel it is. Run: ytauto channel auth %s' % (ch.name, ch.name))
    if is_blocked(tok):
        raise AuthError('Channel %r is signed in to "%s" (%s), which is on the blocked list. Nothing is posted there.'
                        % (ch.name, tok.get('channel_title'), tok.get('channel_handle') or tok['channel_id']))
    pin = ch.cfg.get('youtube_channel_id')
    if pin and pin != tok['channel_id']:
        raise AuthError('Channel %r is pinned to YouTube channel %s but signed in to %s ("%s"). Sign in again and pick the right channel.'
                        % (ch.name, pin, tok['channel_id'], tok.get('channel_title')))


def save_token(ch, data):
    write_json(ch.token_path, data, mode=0o600)


def load_token(ch):
    t = read_json(ch.token_path)
    if not t or not t.get('refresh_token'):
        raise AuthError('Channel %r is not signed in. Run: ytauto channel auth %s' % (ch.name, ch.name))
    return t


_cache = {}   # token path -> (access_token, expires_at); one process uploads to many channels


def access_token(ch, force=False):
    hit = _cache.get(ch.token_path)
    if hit and not force and hit[1] - 60 > time.time():
        return hit[0]
    tok = load_token(ch)
    client = load_client(ch.client_path)
    r = requests.post(TOKEN_URL, data={'client_id': client['client_id'], 'client_secret': client['client_secret'],
                                       'refresh_token': tok['refresh_token'], 'grant_type': 'refresh_token'}, timeout=30)
    j = r.json() if r.content else {}
    if not j.get('access_token'):
        err = j.get('error', 'HTTP %d' % r.status_code)
        hint = (' The refresh token was revoked or expired (an OAuth app in "Testing" status gets 7-day tokens: '
                'publish the consent screen to "In production"). Run: ytauto channel auth %s' % ch.name) if err == 'invalid_grant' else ''
        raise AuthError('Sign-in for %r failed: %s %s.%s' % (ch.name, err, j.get('error_description', ''), hint))
    _cache[ch.token_path] = (j['access_token'], time.time() + int(j.get('expires_in', 3600)))
    if j.get('refresh_token') and j['refresh_token'] != tok['refresh_token']:   # Google may rotate it
        with update_json(ch.token_path, mode=0o600) as t:
            t['refresh_token'] = j['refresh_token']
    return j['access_token']
