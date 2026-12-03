"""Per-channel posting slots and "what is due now".

A channel's schedule:
  "schedule": {"timezone": "Asia/Kolkata",
               "slots": [{"days": "mon-fri", "time": "17:30"}, {"days": "sat,sun", "time": "10:30"}],
               "lead_minutes": 0, "catch_up_hours": 6, "max_attempts": 3}

`ytauto run-due` is meant to run from cron every 10–15 minutes. For each channel it finds slots
whose time has come (or, with lead_minutes, will come within that lead) and that are not done yet.
A slot is identified by its local start time, e.g. "2026-12-02T17:30", so a run never posts twice.
"""
from __future__ import annotations

import datetime as dt
import re

try:
    from zoneinfo import ZoneInfo, ZoneInfoNotFoundError
except ImportError:  # Python 3.8
    from backports.zoneinfo import ZoneInfo, ZoneInfoNotFoundError

DAYS = ['mon', 'tue', 'wed', 'thu', 'fri', 'sat', 'sun']
TIME_RE = re.compile(r'^([01]?\d|2[0-3]):([0-5]\d)$')


def zone(name):
    try:
        return ZoneInfo(name or 'UTC')
    except (ZoneInfoNotFoundError, ValueError):
        raise ValueError('unknown timezone %r (use a name like "Asia/Kolkata" or "America/New_York")' % name)


def parse_days(spec):
    """'mon-fri' | 'sat,sun' | 'daily' | 'mon,wed-fri' -> set of weekday numbers (Mon = 0)."""
    spec = (spec or 'daily').strip().lower()
    if spec in ('daily', 'all', '*', 'every day'):
        return set(range(7))
    out = set()
    for part in spec.split(','):
        part = part.strip()[:7]
        if '-' in part:
            a, b = (p.strip()[:3] for p in part.split('-', 1))
            if a not in DAYS or b not in DAYS:
                raise ValueError('bad day range %r' % part)
            i, j = DAYS.index(a), DAYS.index(b)
            out.update(DAYS.index(DAYS[k % 7]) for k in range(i, (j if j >= i else j + 7) + 1))
        else:
            if part[:3] not in DAYS:
                raise ValueError('bad day %r (use mon, tue, … sun, a range like mon-fri, or daily)' % part)
            out.add(DAYS.index(part[:3]))
    return out


def parse_slots(slots):
    out = []
    for s in slots or []:
        if not isinstance(s, dict) or 'time' not in s:
            raise ValueError('each slot needs a "time", e.g. {"days": "daily", "time": "18:00"}')
        m = TIME_RE.match(str(s['time']).strip())
        if not m:
            raise ValueError('bad time %r (use 24-hour HH:MM)' % s['time'])
        out.append((parse_days(s.get('days')), int(m.group(1)), int(m.group(2))))
    return out


def slot_key(local_dt):
    return local_dt.strftime('%Y-%m-%dT%H:%M')


def occurrences(sched, start, end):
    """All slot datetimes (aware, in the channel's zone) with start <= t <= end."""
    tz = zone(sched.get('timezone'))
    slots = parse_slots(sched.get('slots'))
    a, b = start.astimezone(tz), end.astimezone(tz)
    out = []
    day = a.date() - dt.timedelta(days=1)
    while day <= b.date() + dt.timedelta(days=1):
        for days, h, m in slots:
            if day.weekday() in days:
                t = dt.datetime(day.year, day.month, day.day, h, m, tzinfo=tz)
                # a time that does not exist (DST gap) or exists twice: normalise via UTC round trip
                t = t.astimezone(dt.timezone.utc).astimezone(tz)
                if a <= t <= b:
                    out.append(t)
        day += dt.timedelta(days=1)
    return sorted(set(out))


def due(sched, now, is_done):
    """Slots to work on now: [(slot_time, key)], oldest first.

    is_done(key) -> True if that slot is finished, given up, or must not be retried.
    """
    lead = dt.timedelta(minutes=int(sched.get('lead_minutes') or 0))
    back = dt.timedelta(hours=float(sched.get('catch_up_hours') or 0))
    return [(t, slot_key(t)) for t in occurrences(sched, now - back, now + lead) if not is_done(slot_key(t))]


def missed(sched, now, is_done, since=None, days=7):
    """Slots older than the catch-up window that never ran (reported, not posted).
    since: ignore slots before this time (e.g. before the channel was scheduled at all)."""
    back = dt.timedelta(hours=float(sched.get('catch_up_hours') or 0))
    start = now - dt.timedelta(days=days)
    if since is not None and since > start:
        start = since
    end = now - back - dt.timedelta(seconds=1)
    if start > end:
        return []
    return [(t, slot_key(t)) for t in occurrences(sched, start, end) if not is_done(slot_key(t))]


def upcoming(sched, now, n=5):
    return occurrences(sched, now, now + dt.timedelta(days=15))[:n]
