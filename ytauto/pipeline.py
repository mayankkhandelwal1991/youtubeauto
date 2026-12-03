"""One video, start to finish: script -> render -> metadata -> upload -> history.

Every step's result is saved in data/work/<channel>/<job>/job.json, so a failed run that is
retried continues where it stopped: it does not pay for a new script, re-render a finished
video, or start an upload again from zero.
"""
from __future__ import annotations

import datetime as dt
import logging
import os
import re
import shutil
import time

from . import history, inbox, metadata, paths, publisher, scriptgen
from .store import read_json, update_json

log = logging.getLogger(__name__)


class Job:
    def __init__(self, ch, job_id):
        self.ch = ch
        self.id = job_id
        self.dir = paths.work_dir(ch.name, job_id)
        self.path = os.path.join(self.dir, 'job.json')

    @property
    def data(self):
        return read_json(self.path, {}) or {}

    def save(self, **kv):
        with update_json(self.path, {}) as d:
            for k, v in kv.items():
                if v is None:
                    d.pop(k, None)
                else:
                    d[k] = v

    def session_store(self):
        return {'get': lambda: self.data.get('upload_session'), 'set': lambda u: self.save(upload_session=u)}


def job_id_for(slot_key=None):
    if slot_key:
        return re.sub(r'[^0-9A-Za-z]+', '', slot_key)
    return 'manual-' + dt.datetime.now().strftime('%Y%m%d-%H%M%S')


def make_script(ch, job, topic=None, consume=True):
    d = job.data
    if d.get('script'):
        return d['script']
    if ch['renderer'] == 'kidsquiz':
        return None   # kidsQuiz picks its question while rendering
    s = scriptgen.generate(ch, topic=topic, avoid_titles=history.recent_titles(ch.name), avoid_keys=history.used_keys(ch.name),
                           consume=consume)
    job.save(script=s)
    log.info('[%s] script: %s (%d segments)', ch.name, s['title'], len(s['segments']))
    return s


def make_video(ch, job, script, day, extra=0):
    d = job.data
    r = d.get('render')
    if r and os.path.exists(r.get('video', '')):
        return r
    if ch['renderer'] == 'kidsquiz':
        from .renderers import kidsquiz
        used = sorted(history.used_keys(ch.name))
        r = kidsquiz.render(ch, kidsquiz.pick(ch, day, extra, used), job.dir)
        info = r['info']
        r['meta'] = metadata.kidsquiz(ch, info)
        r['content_key'] = info.get('key') or info.get('code')
        r['summary'] = {k: info.get(k) for k in ('cat', 'level', 'question', 'answer', 'code')}
        r.pop('info')
    else:
        from .renderers import slides
        r = slides.render(ch, script, job.dir)
        r['meta'] = metadata.generic(ch, script)
        r['content_key'] = script['content_key']
    job.save(render=r)
    log.info('[%s] video ready: %s', ch.name, r['video'])
    return r


def run(ch, slot_key=None, slot_time=None, topic=None, upload=True, keep_files=False, now=None):
    """Make (and normally upload) one video. Returns the history record. Raises on failure."""
    now = now or dt.datetime.now(dt.timezone.utc)
    job = Job(ch, job_id_for(slot_key))
    if slot_key and upload:
        prev = history.slot(ch.name, slot_key) or {}
        history.set_slot(ch.name, slot_key, status='working', job=job.id, attempts=int(prev.get('attempts', 0)) + 1, error=None)
    try:
        local_day = (slot_time or now).astimezone(_tz(ch)).date()
        script = make_script(ch, job, topic, consume=upload)   # a preview (make) leaves the inbox file in place
        r = make_video(ch, job, script, local_day)
        if not upload:
            return {'status': 'made', 'video': r['video'], 'thumbnail': r.get('thumbnail'), 'meta': r['meta'], 'job': job.id}
        lead = int(ch['schedule'].get('lead_minutes') or 0)
        publish_at = slot_time if (slot_time and lead > 0) else None
        res = publisher.upload(ch, r['video'], r['meta'], publish_at=publish_at, thumbnail=r.get('thumbnail'),
                               session_store=job.session_store())
        log.info('[%s] uploaded %s (%s%s)', ch.name, res['link'], res['privacy'],
                 ', publishes ' + res['publishAt'] if res.get('publishAt') else '')
        for k in ('thumbErr', 'playlistErr'):
            if res.get(k):
                log.warning('[%s] %s: %s', ch.name, k, res[k])
        rec = {'status': 'done', 'job': job.id, 'video': dict(res, title=r['meta']['title'], key=r.get('content_key'),
                                                            seconds=r.get('seconds'), **({'quiz': r['summary']} if r.get('summary') else {}))}
        if slot_key:
            history.set_slot(ch.name, slot_key, **rec)
        history.mark_used(ch.name, r.get('content_key'), r['meta']['title'], local_day.isoformat())
        if not keep_files:
            shutil.rmtree(job.dir, ignore_errors=True)
        return rec
    except (publisher.QuotaExceeded, inbox.InboxEmpty) as e:
        # not the video's fault: try again on a later run without using up an attempt
        if slot_key and upload:
            prev = history.slot(ch.name, slot_key) or {}
            history.set_slot(ch.name, slot_key, status='failed', error=str(e)[:400], attempts=max(0, int(prev.get('attempts', 1)) - 1))
        raise
    except Exception as e:
        if slot_key and upload:
            history.set_slot(ch.name, slot_key, status='failed', error=('%s: %s' % (type(e).__name__, e))[:400])
        raise


def _tz(ch):
    from .scheduler import zone
    return zone(ch['schedule'].get('timezone'))


def run_due(channels, now=None, dry_run=False):
    """Do every slot that is due, channel by channel. Returns a list of (channel, slot, outcome)."""
    from . import scheduler
    now = now or dt.datetime.now(dt.timezone.utc)
    report = []
    for ch in channels:
        if not ch['enabled'] or not ch['schedule'].get('slots'):
            continue
        sched = ch['schedule']
        done = history.is_slot_done(ch.name, int(sched.get('max_attempts') or 3))
        since = dt.datetime.fromtimestamp(history.since(ch.name, now), dt.timezone.utc)
        for t, key in scheduler.missed(sched, now, done, since=since):
            if not history.slot(ch.name, key):
                history.set_slot(ch.name, key, status='skipped', error='missed: no run within the catch-up window')
                report.append((ch.name, key, 'missed'))
        for t, key in scheduler.due(sched, now, done):
            if dry_run:
                report.append((ch.name, key, 'due'))
                continue
            t0 = time.time()
            try:
                rec = run(ch, slot_key=key, slot_time=t, now=now)
                report.append((ch.name, key, 'done %s (%.0f s)' % (rec['video']['link'], time.time() - t0)))
            except publisher.QuotaExceeded as e:
                log.error('[%s] %s: %s', ch.name, key, e)
                report.append((ch.name, key, 'waiting for quota'))
                break   # this channel's project has no quota left: its other slots wait too
            except inbox.InboxEmpty as e:
                log.error('[%s] %s: %s', ch.name, key, e)
                report.append((ch.name, key, 'waiting for scripts'))
                break
            except Exception as e:
                log.exception('[%s] %s failed', ch.name, key)
                report.append((ch.name, key, 'failed: %s' % e))
    return report
