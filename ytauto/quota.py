"""YouTube Data API quota bookkeeping, per OAuth client (= per Google Cloud project).

Quota is per project, not per channel, and resets at midnight Pacific time. Costs and the
daily limit can be changed in config/settings.json:
  {"quota": {"daily_limit": 10000, "costs": {"videos.insert": 1600}},
   "quota_limits": {"<oauth_client name>": 20000}}
Check the current costs at https://developers.google.com/youtube/v3/determine_quota_cost
"""
from __future__ import annotations

import datetime as dt
import os

from . import paths
from .scheduler import zone
from .store import read_json, update_json

DEFAULT_LIMIT = 10000
DEFAULT_COSTS = {'videos.insert': 1600, 'thumbnails.set': 50, 'playlistItems.insert': 50, 'channels.list': 1}
PACIFIC = 'America/Los_Angeles'


def settings():
    return read_json(os.path.join(paths.ROOT, 'config', 'settings.json'), {}) or {}


def costs():
    return dict(DEFAULT_COSTS, **((settings().get('quota') or {}).get('costs') or {}))


def limit(key):
    s = settings()
    return int((s.get('quota_limits') or {}).get(key) or (s.get('quota') or {}).get('daily_limit') or DEFAULT_LIMIT)


def quota_day(now=None):
    now = now or dt.datetime.now(dt.timezone.utc)
    return now.astimezone(zone(PACIFIC)).strftime('%Y-%m-%d')


def _path():
    return os.path.join(paths.data_dir(), 'quota.json')


def used(key, now=None):
    return int(((read_json(_path(), {}) or {}).get(key) or {}).get(quota_day(now), 0))


def remaining(key, now=None):
    return limit(key) - used(key, now)


def upload_cost(thumbnail=True, playlist=False):
    c = costs()
    return c['videos.insert'] + (c['thumbnails.set'] if thumbnail else 0) + (c['playlistItems.insert'] if playlist else 0)


def record(key, op, n=1, now=None):
    units = costs().get(op, 1) * n
    day = quota_day(now)
    with update_json(_path(), {}) as q:
        per = q.setdefault(key, {})
        per[day] = int(per.get(day, 0)) + units
        for d in sorted(per)[:-14]:   # keep two weeks
            del per[d]
    return units
