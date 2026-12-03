"""kidsQuiz Reel renderer: ported from kidsQuiz tools/social/daily_post.py (make_video, Chrome, serve).

Same behaviour: the kidsQuiz repo is served on localhost, headless Chrome opens Instagram Studio
(admin/index.html) and calls window.KQAuto(opts), the browser records the Reel, and ffmpeg turns it
into H.264 + AAC. The kidsQuiz folder is read only; nothing in it is changed.
"""
from __future__ import annotations

import base64
import datetime as dt
import functools
import http.server
import json
import logging
import os
import shutil
import socketserver
import subprocess
import tempfile
import threading
import time
import urllib.request

from .. import media

log = logging.getLogger(__name__)

THEMES = ['sky', 'sunset', 'jungle', 'grape', 'sun']
EPOCH = dt.date(2026, 1, 1)


class RenderError(RuntimeError):
    pass


class _Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def _serve(root, port):
    socketserver.ThreadingTCPServer.allow_reuse_address = True
    httpd = socketserver.ThreadingTCPServer(('127.0.0.1', port), functools.partial(_Quiet, directory=root))
    httpd.daemon_threads = True
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd


def _chrome_bin():
    for b in ('google-chrome', 'google-chrome-stable', 'chromium', 'chromium-browser'):
        if shutil.which(b):
            return b
    raise RenderError('Google Chrome is not installed.')


class Chrome:
    """Headless Chrome over the DevTools protocol (own profile, closed with Browser.close)."""
    BLOCK = ('MAP *.firebasedatabase.app 127.0.0.1, MAP *.firebaseio.com 127.0.0.1, '
             'MAP pagead2.googlesyndication.com 127.0.0.1, MAP *.doubleclick.net 127.0.0.1')

    def __init__(self, port=9351):
        import websocket
        self.prof = tempfile.mkdtemp(prefix='ytauto-chrome-')
        self.p = subprocess.Popen([_chrome_bin(), '--headless=new', '--no-sandbox', '--hide-scrollbars', '--user-data-dir=' + self.prof,
                                   '--remote-debugging-port=%d' % port, '--autoplay-policy=no-user-gesture-required',
                                   '--disable-background-timer-throttling', '--disable-renderer-backgrounding',
                                   '--disable-backgrounding-occluded-windows', '--window-size=1280,900',
                                   '--host-resolver-rules=' + self.BLOCK, 'about:blank'],
                                  stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        tabs = None
        for _ in range(80):
            try:
                tabs = json.load(urllib.request.urlopen('http://127.0.0.1:%d/json' % port))
                break
            except Exception:
                time.sleep(0.25)
        if not tabs:
            self.close()
            raise RenderError('Chrome did not start')
        self.ws = websocket.create_connection([t for t in tabs if t['type'] == 'page'][0]['webSocketDebuggerUrl'],
                                              suppress_origin=True, timeout=600)
        self.i = 0

    def cmd(self, method, **params):
        self.i += 1
        mid = self.i
        self.ws.send(json.dumps({'id': mid, 'method': method, 'params': params}))
        while True:
            m = json.loads(self.ws.recv())
            if m.get('id') == mid:
                if 'error' in m:
                    raise RenderError('%s: %s' % (method, m['error']))
                return m.get('result', {})

    def js(self, expr, wait=False):
        r = self.cmd('Runtime.evaluate', expression=expr, awaitPromise=wait, returnByValue=True)
        if r.get('exceptionDetails'):
            d = r['exceptionDetails']
            raise RenderError((d.get('exception') or {}).get('description') or d.get('text') or 'page error')
        return r.get('result', {}).get('value')

    def close(self):
        try:
            self.cmd('Browser.close')
        except Exception:
            pass
        try:
            self.p.wait(15)
        except Exception:
            self.p.kill()
        shutil.rmtree(self.prof, ignore_errors=True)


def pick(ch, day, extra=0, used=()):
    """Same rotation as daily_post.py: walk through the chosen subjects and classes day by day."""
    kq = ch['kidsquiz']
    cats = list(kq.get('cats') or [])
    levels = [int(l) for l in (kq.get('levels') or [1])]
    n = (day - EPOCH).days + extra * 3
    return {'cat': cats[n % len(cats)], 'level': levels[(n // len(cats) + n) % len(levels)], 'theme': THEMES[n % len(THEMES)],
            'music': kq.get('music') or 'pop', 'cast': 'squad', 'games': True, 'voice': False, 'used': list(used)[-400:]}


def render(ch, opts, workdir, http_port=8765, chrome_port=9351):
    root = ch['kidsquiz']['root']
    if not os.path.exists(os.path.join(root, 'admin', 'index.html')):
        raise RenderError('kidsQuiz not found at %s (set kidsquiz.root in the channel config)' % root)
    raw, out, cover = (os.path.join(workdir, n) for n in ('raw.mp4', 'video.mp4', 'cover.jpg'))
    httpd = _serve(root, http_port)
    c = None
    try:
        c = Chrome(chrome_port)
        c.cmd('Page.enable')
        c.cmd('Runtime.enable')
        c.cmd('Page.bringToFront')
        c.cmd('Emulation.setFocusEmulationEnabled', enabled=True)
        c.cmd('Page.navigate', url='http://127.0.0.1:%d/admin/index.html' % http_port)
        for _ in range(120):
            time.sleep(0.5)
            if c.js('typeof window.KQAuto === "function"'):
                break
        else:
            raise RenderError('Instagram Studio did not load')
        log.info('making the Reel: %s level %s (about 40 s)', opts['cat'], opts['level'])
        info = c.js('KQAuto(%s)' % json.dumps(opts), wait=True)
        size = int(info['size'])
        with open(raw, 'wb') as f:   # copy out in 2 MB pieces (one big message stalls)
            for a in range(0, size, 2 * 1024 * 1024):
                js = ('window.__reelBlob.slice(%d,%d).arrayBuffer().then(b=>{let s="";const u=new Uint8Array(b);'
                      'for(let i=0;i<u.length;i+=8192)s+=String.fromCharCode.apply(null,u.subarray(i,i+8192));return btoa(s)})') % (a, a + 2 * 1024 * 1024)
                f.write(base64.b64decode(c.js(js, wait=True)))
        n = c.js('(window.__coverJpeg || "").length') or 0
        if n:
            data = ''.join(c.js('window.__coverJpeg.slice(%d,%d)' % (a, a + 500000)) for a in range(0, n, 500000))
            with open(cover, 'wb') as f:
                f.write(base64.b64decode(data.split(',', 1)[1]))
            info['cover'] = cover
    finally:
        if c:
            c.close()
        httpd.shutdown()
        httpd.server_close()
    # H.264 + AAC, 30 fps, faststart (what YouTube Shorts and Instagram Reels both want)
    media.run(['-i', raw, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-r', '30',
               '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', '-movflags', '+faststart', out], 'convert')
    os.unlink(raw)
    return {'video': out, 'thumbnail': info.get('cover'), 'info': info}
