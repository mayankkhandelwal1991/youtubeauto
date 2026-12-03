"""Per-channel upload history: data/history/<channel>.json

{"since": <unix time the scheduler first saw the channel>,
 "slots": {"2026-12-02T17:30": {"status": "done"|"failed"|"working"|"skipped", "attempts": 1,
                                "job": "<job id>", "at": <unix>, "video": {...}, "error": "..."}},
 "used":  {"<content key>": "2026-12-02"},       # topics/questions already posted (not repeated)
 "recent": [{"title": "...", "key": "...", "at": <unix>}]}
"""
from __future__ import annotations

import os
import time

from . import paths
from .store import read_json, update_json

KEEP_RECENT = 200
KEEP_USED = 3000


def _path(channel):
    return os.path.join(paths.data_dir('history'), channel + '.json')


def load(channel):
    return read_json(_path(channel), {}) or {}


def slot(channel, key):
    return (load(channel).get('slots') or {}).get(key)


def set_slot(channel, key, **fields):
    with update_json(_path(channel), {}) as h:
        s = h.setdefault('slots', {}).setdefault(key, {})
        s.update(fields)
        s['at'] = int(time.time())
        return dict(s)


def mark_used(channel, content_key, title, day):
    with update_json(_path(channel), {}) as h:
        used = h.setdefault('used', {})
        if content_key:
            used[content_key] = day
            if len(used) > KEEP_USED:
                for k in sorted(used, key=used.get)[:len(used) - KEEP_USED]:
                    del used[k]
        rec = h.setdefault('recent', [])
        rec.append({'title': title, 'key': content_key, 'at': int(time.time())})
        del rec[:-KEEP_RECENT]


def used_keys(channel):
    return set((load(channel).get('used') or {}).keys())


def recent_titles(channel, n=40):
    return [r.get('title', '') for r in (load(channel).get('recent') or [])[-n:]]


def since(channel, now):
    """When the scheduler first saw this channel (set on first call). Older slots are never 'missed'."""
    with update_json(_path(channel), {}) as h:
        if not h.get('since'):
            h['since'] = int(now.timestamp())
        return h['since']


def is_slot_done(channel, max_attempts):
    """For the scheduler: a slot is 'done' if it succeeded, was skipped, or failed too often."""
    slots = load(channel).get('slots') or {}

    def check(key):
        s = slots.get(key)
        if not s:
            return False
        if s.get('status') in ('done', 'skipped'):
            return True
        return s.get('status') == 'failed' and int(s.get('attempts', 0)) >= max_attempts
    return check
