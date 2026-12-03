"""ytauto command line. Run `python -m ytauto --help` (or ./ytauto --help)."""
from __future__ import annotations

import argparse
import datetime as dt
import json
import logging
import logging.handlers
import os
import shutil
import sys

from . import channels, history, inbox, media, niches, oauth, paths, pipeline, publisher, quota, scheduler, scriptgen, tts
from .store import locked


def setup_logging(verbose=False):
    root = logging.getLogger()
    root.setLevel(logging.DEBUG if verbose else logging.INFO)
    fmt = logging.Formatter('%(asctime)s %(levelname)s %(name)s: %(message)s')
    fh = logging.handlers.RotatingFileHandler(os.path.join(paths.data_dir('logs'), 'ytauto.log'),
                                              maxBytes=5 * 1024 * 1024, backupCount=5, encoding='utf-8')
    fh.setFormatter(fmt)
    sh = logging.StreamHandler(sys.stderr)
    sh.setFormatter(logging.Formatter('%(levelname)s %(message)s'))
    root.handlers[:] = [fh, sh]
    for noisy in ('urllib3', 'httpx', 'anthropic', 'PIL'):
        logging.getLogger(noisy).setLevel(logging.WARNING)


def out(*a):
    print(*a, flush=True)


# ------------------------------------------------------------------ channel commands
def cmd_channel_add(a):
    over = {'title': a.title, 'format': a.format, 'renderer': a.renderer, 'oauth_client': a.oauth_client, 'language': a.language}
    if a.timezone or a.slot:
        over['schedule'] = {'timezone': a.timezone or 'UTC', 'slots': [_slot_arg(s) for s in (a.slot or [])]}
    if a.privacy:
        over['upload'] = {'privacy': a.privacy}
    if a.script:
        over['script'] = {'provider': a.script}
    ch = channels.create(a.name, a.niche, **over)
    out('Created %s' % channels.path_for(ch.name))
    out('Next: put the OAuth client JSON at %s, then run: ytauto channel auth %s' % (ch.client_path, ch.name))


def _slot_arg(s):
    """'mon-fri@17:30' -> {"days": "mon-fri", "time": "17:30"}; '18:00' -> daily."""
    days, _, t = s.rpartition('@')
    return {'days': days or 'daily', 'time': t}


def cmd_channel_list(a):
    names = channels.names()
    if not names:
        out('No channels yet. Add one: ytauto channel add <name> --niche facts')
        return
    now = dt.datetime.now(dt.timezone.utc)
    out('%-18s %-15s %-8s %-9s %-26s %s' % ('NAME', 'NICHE', 'FORMAT', 'SIGNED IN', 'YOUTUBE CHANNEL', 'NEXT SLOT'))
    for n in names:
        try:
            ch = channels.load(n)
        except channels.ChannelError as e:
            out('%-18s ERROR %s' % (n, e))
            continue
        tok = None
        try:
            tok = oauth.load_token(ch)
        except oauth.AuthError:
            pass
        nxt = scheduler.upcoming(ch['schedule'], now, 1) if ch['schedule'].get('slots') else []
        out('%-18s %-15s %-8s %-9s %-26s %s%s' % (n, ch['niche'], ch['format'], 'yes' if tok else 'NO',
                                                  ((tok or {}).get('channel_title') or '-')[:26],
                                                  nxt[0].strftime('%a %d %b %H:%M %Z') if nxt else '-',
                                                  '' if ch['enabled'] else '  (disabled)'))


def cmd_channel_show(a):
    ch = channels.load(a.name)
    out(json.dumps(ch.cfg, indent=2, ensure_ascii=False))
    out('\ncategory %s · made for kids %s · quota project %s' % (ch.category_id, ch.made_for_kids, ch.quota_key))


def cmd_channel_auth(a):
    ch = channels.load(a.name)
    if a.start:
        url = oauth.start_auth(ch, port=a.port, login_hint=a.login_hint or '')
        out('Open this link, choose the account AND the YouTube channel for %s, and allow access:\n\n%s\n' % (ch.name, url))
        out('The browser then goes to an address starting with http://127.0.0.1:%d/ (the page will not load; that is fine).\n'
            'Finish within 30 minutes with:\n  ytauto channel auth %s --finish "<that whole address>"' % (a.port, ch.name))
        return
    if a.finish:
        info = oauth.finish_auth(ch, a.finish, force=a.force)
    else:
        info = oauth.interactive_auth(ch, port=a.port, manual=a.manual, login_hint=a.login_hint or '', force=a.force)
    out('\nSigned in. %s will post to YouTube channel "%s" %s (%s).' % (ch.name, info.get('title'), info.get('handle', ''), info.get('id')))


def cmd_channel_enable(a, on):
    ch = channels.load(a.name)
    ch.raw['enabled'] = on
    channels.save(ch)
    out('%s %s' % (ch.name, 'enabled' if on else 'disabled'))


# ------------------------------------------------------------------ content commands
def cmd_script(a):
    ch = channels.load(a.name)
    s = scriptgen.generate(ch, topic=a.topic, avoid_titles=history.recent_titles(ch.name), avoid_keys=history.used_keys(ch.name),
                           consume=False)
    out(json.dumps(s, indent=2, ensure_ascii=False))


def cmd_make(a):
    ch = channels.load(a.name)
    rec = pipeline.run(ch, topic=a.topic, upload=False, keep_files=True)
    out(json.dumps(rec, indent=2, ensure_ascii=False))
    out('\nNothing uploaded. Files are in %s' % os.path.dirname(rec['video']))


def cmd_post(a):
    ch = channels.load(a.name)
    rec = pipeline.run(ch, topic=a.topic, keep_files=a.keep)
    out('Posted: %s (%s)' % (rec['video']['link'], rec['video']['privacy']))


def cmd_upload(a):
    ch = channels.load(a.name)
    publish_at = None
    if a.publish_at:
        t = dt.datetime.fromisoformat(a.publish_at)
        publish_at = t if t.tzinfo else t.replace(tzinfo=scheduler.zone(ch['schedule'].get('timezone')))
    meta = {'title': a.title, 'description': a.description or '', 'tags': [t.strip() for t in (a.tags or '').split(',') if t.strip()]}
    res = publisher.upload(ch, a.video, meta, privacy=a.privacy, publish_at=publish_at, thumbnail=a.thumbnail,
                           playlist_id=a.playlist)
    out(json.dumps(res, indent=2))


def cmd_inbox(a):
    ch = channels.load(a.name)
    files = inbox.pending(ch)
    out('Inbox: %s' % inbox.folder(ch))
    bad = 0
    for f in files:
        try:
            sc = inbox.load_file(f)
            out('  ok   %-28s %s (%d slides)' % (os.path.basename(f), sc['title'], len(sc['segments'])))
        except inbox.ScriptFileError as e:
            bad += 1
            out('  BAD  %s' % e)
    n_slots = len(ch['schedule'].get('slots') or [])
    out('%d waiting%s.' % (len(files) - bad, (', enough for about %d days' % ((len(files) - bad) // n_slots)) if n_slots else ''))
    if bad:
        sys.exit(1)


def cmd_run_due(a):
    with locked(os.path.join(paths.data_dir(), 'run-due'), blocking=False) as got:
        if not got:
            out('Another run-due is still working. Skipping this one.')
            return
        chs = [channels.load(n) for n in (a.channel or channels.names())]
        report = pipeline.run_due(chs, dry_run=a.dry_run)
        for name, key, what in report:
            out('%-18s %s  %s' % (name, key, what))
        if not report:
            out('Nothing due.')
        if any(w.startswith('failed') for _, _, w in report):
            sys.exit(1)


def cmd_schedule(a):
    now = dt.datetime.now(dt.timezone.utc)
    for n in (a.channel or channels.names()):
        ch = channels.load(n)
        sch = ch['schedule']
        out('%s  (%s, lead %s min)' % (n, sch.get('timezone'), sch.get('lead_minutes') or 0))
        if not sch.get('slots'):
            out('   no slots')
        for t in scheduler.upcoming(sch, now, a.count):
            st = (history.slot(n, scheduler.slot_key(t)) or {}).get('status', '')
            out('   %s %s' % (t.strftime('%a %d %b %Y %H:%M %Z'), st))


def cmd_history(a):
    h = history.load(a.name)
    slots = sorted((h.get('slots') or {}).items())[-a.count:]
    for key, s in slots:
        v = s.get('video') or {}
        out('%s  %-8s %s  %s' % (key, s.get('status'), v.get('link', ''), v.get('title') or s.get('error') or ''))
    if not slots:
        out('No history yet.')


def cmd_quota(a):
    keys = sorted({channels.load(n).quota_key for n in channels.names()})
    out('Quota day (Pacific): %s' % quota.quota_day())
    for k in keys:
        out('%-24s used %6d of %6d  (about %d more uploads)' % (k, quota.used(k), quota.limit(k),
                                                                 max(0, quota.remaining(k)) // quota.upload_cost()))


def _safe_provider(name):
    try:
        return channels.load(name)['script']['provider']
    except channels.ChannelError:
        return None


def cmd_doctor(a):
    ok = True

    def row(good, what, hint=''):
        nonlocal ok
        ok = ok and good
        out('%s %s%s' % ('ok  ' if good else 'FIX ', what, ('  -> ' + hint) if hint and not good else ''))

    row(sys.version_info >= (3, 8), 'Python %s' % sys.version.split()[0], 'needs 3.8+')
    for mod, hint in (('requests', 'pip install -r requirements.txt'), ('PIL', 'pip install Pillow'),
                      ('anthropic', 'pip install anthropic (needed for Claude scripts)')):
        try:
            __import__(mod)
            row(True, 'python module %s' % mod)
        except ImportError:
            row(False, 'python module %s' % mod, hint)
    try:
        from . import media
        row(True, 'ffmpeg %s' % media.ffmpeg_bin())
        media.ffprobe_bin()
    except Exception as e:
        row(False, 'ffmpeg/ffprobe', str(e))
    uses_claude = [n for n in channels.names() if _safe_provider(n) == 'claude']
    if uses_claude:
        row(bool(os.environ.get('ANTHROPIC_API_KEY') or os.environ.get('ANTHROPIC_AUTH_TOKEN')),
            'ANTHROPIC_API_KEY set (used by %s)' % ', '.join(uses_claude), 'put it in .env, or switch those channels to script.provider "folder"')
    for n in channels.names():
        try:
            ch = channels.load(n)
        except channels.ChannelError as e:
            row(False, 'channel %s' % n, str(e))
            continue
        row(os.path.exists(ch.client_path), '%s: OAuth client %s' % (n, ch.client_path), 'download a Desktop-app OAuth client JSON to this path')
        row(os.path.exists(ch.token_path), '%s: signed in' % n, 'ytauto channel auth %s' % n)
        if ch['script']['provider'] == 'folder':
            k = len(inbox.pending(ch))
            row(k > 0, '%s: %d script(s) in the inbox' % (n, k), 'add script files to %s' % inbox.folder(ch))
        if ch['voice']['engine'] == 'espeak':
            row(bool(shutil.which('espeak-ng') or shutil.which('espeak')), '%s: espeak' % n, 'sudo apt install espeak-ng')
        if ch['renderer'] == 'kidsquiz':
            row(os.path.exists(os.path.join(ch['kidsquiz']['root'], 'admin', 'index.html')), '%s: kidsQuiz folder' % n)
            row(bool(shutil.which('google-chrome') or shutil.which('chromium')), '%s: Chrome' % n)
    if not ok:
        sys.exit(1)


# ------------------------------------------------------------------ parser
def parser():
    p = argparse.ArgumentParser(prog='ytauto', description='Multi-channel YouTube automation.')
    p.add_argument('-v', '--verbose', action='store_true')
    sub = p.add_subparsers(dest='cmd', metavar='command')
    sub.required = True

    ch = sub.add_parser('channel', help='add, list, sign in, enable/disable channels')
    cs = ch.add_subparsers(dest='sub', metavar='action')
    cs.required = True
    x = cs.add_parser('add', help='add a channel')
    x.add_argument('name')
    x.add_argument('--niche', required=True, choices=sorted(niches.NICHES))
    x.add_argument('--title')
    x.add_argument('--format', choices=['shorts', 'long'])
    x.add_argument('--renderer', choices=['slides', 'kidsquiz'])
    x.add_argument('--script', choices=['claude', 'folder', 'template'],
                   help='where scripts come from: claude (AI), folder (your own files, see `ytauto inbox`), template')
    x.add_argument('--oauth-client', help='name of secrets/<name>.json (default client_secret)')
    x.add_argument('--language')
    x.add_argument('--privacy', choices=channels.PRIVACY)
    x.add_argument('--timezone', help='e.g. Asia/Kolkata')
    x.add_argument('--slot', action='append', help='posting time, repeatable: "18:00" (daily) or "mon-fri@17:30"')
    x.set_defaults(fn=cmd_channel_add)
    cs.add_parser('list', help='list channels').set_defaults(fn=cmd_channel_list)
    x = cs.add_parser('show', help='show a channel with defaults filled in')
    x.add_argument('name')
    x.set_defaults(fn=cmd_channel_show)
    x = cs.add_parser('auth', help='sign a channel in to YouTube')
    x.add_argument('name')
    x.add_argument('--manual', action='store_true', help='paste the redirect address instead of the local listener (remote servers)')
    x.add_argument('--port', type=int, default=8090)
    x.add_argument('--login-hint', help='Google account email to preselect')
    x.add_argument('--force', action='store_true', help='allow pinning this channel to a different YouTube channel')
    x.add_argument('--start', action='store_true', help='two-step sign-in, step 1: print the link and exit')
    x.add_argument('--finish', metavar='ADDRESS', help='two-step sign-in, step 2: the address the browser ended up on')
    x.set_defaults(fn=cmd_channel_auth)
    for verb, on in (('enable', True), ('disable', False)):
        x = cs.add_parser(verb, help='%s scheduled posting' % verb)
        x.add_argument('name')
        x.set_defaults(fn=lambda a, on=on: cmd_channel_enable(a, on))

    x = sub.add_parser('script', help='write a script only (prints JSON, nothing saved)')
    x.add_argument('name')
    x.add_argument('--topic')
    x.set_defaults(fn=cmd_script)
    x = sub.add_parser('make', help='script + video, no upload (to check the result)')
    x.add_argument('name')
    x.add_argument('--topic')
    x.set_defaults(fn=cmd_make)
    x = sub.add_parser('post', help='make and upload one video now (an extra post, outside the schedule)')
    x.add_argument('name')
    x.add_argument('--topic')
    x.add_argument('--keep', action='store_true', help='keep the work files')
    x.set_defaults(fn=cmd_post)
    x = sub.add_parser('upload', help='upload an existing video file')
    x.add_argument('name')
    x.add_argument('video')
    x.add_argument('--title', required=True)
    x.add_argument('--description')
    x.add_argument('--tags', help='comma separated')
    x.add_argument('--privacy', choices=channels.PRIVACY)
    x.add_argument('--publish-at', help='ISO time, e.g. 2026-12-05T18:00 (channel timezone if no offset)')
    x.add_argument('--thumbnail')
    x.add_argument('--playlist')
    x.set_defaults(fn=cmd_upload)

    x = sub.add_parser('inbox', help="list and check a channel's own script files")
    x.add_argument('name')
    x.set_defaults(fn=cmd_inbox)

    x = sub.add_parser('run-due', help='post every slot that is due (run this from cron)')
    x.add_argument('channel', nargs='*')
    x.add_argument('--dry-run', action='store_true', help='only list what is due')
    x.set_defaults(fn=cmd_run_due)
    x = sub.add_parser('schedule', help='show upcoming slots')
    x.add_argument('channel', nargs='*')
    x.add_argument('-n', '--count', type=int, default=5)
    x.set_defaults(fn=cmd_schedule)
    x = sub.add_parser('history', help="a channel's posts")
    x.add_argument('name')
    x.add_argument('-n', '--count', type=int, default=20)
    x.set_defaults(fn=cmd_history)
    sub.add_parser('quota', help='YouTube API quota used today').set_defaults(fn=cmd_quota)
    sub.add_parser('doctor', help='check the setup').set_defaults(fn=cmd_doctor)
    return p


def load_dotenv():
    """KEY=value lines from .env (not overriding the real environment)."""
    path = os.path.join(paths.ROOT, '.env')
    if not os.path.exists(path):
        return
    with open(path) as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith('#') and '=' in line:
                k, v = line.split('=', 1)
                os.environ.setdefault(k.strip(), v.strip().strip('"\''))


def _render_error():
    from .renderers.kidsquiz import RenderError
    return RenderError


def main(argv=None):
    a = parser().parse_args(argv)
    load_dotenv()
    setup_logging(a.verbose)
    try:
        a.fn(a)
    except _render_error() as e:
        logging.getLogger('ytauto').error('%s', e)
        sys.exit(2)
    except (channels.ChannelError, oauth.AuthError, scriptgen.ScriptError, publisher.UploadError,
            media.MediaError, tts.TTSError, inbox.InboxEmpty, inbox.ScriptFileError, KeyError) as e:
        logging.getLogger('ytauto').error('%s', e)
        sys.exit(2)
    except KeyboardInterrupt:
        sys.exit(130)
