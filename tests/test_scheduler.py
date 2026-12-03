import datetime as dt

from tests.helpers import Base
from ytauto import scheduler as s

UTC = dt.timezone.utc


class Days(Base):
    def test_ranges(self):
        self.assertEqual(s.parse_days('mon-fri'), {0, 1, 2, 3, 4})
        self.assertEqual(s.parse_days('sat,sun'), {5, 6})
        self.assertEqual(s.parse_days('fri-mon'), {4, 5, 6, 0})
        self.assertEqual(s.parse_days('daily'), set(range(7)))
        self.assertEqual(s.parse_days('Monday,wed-thu'), {0, 2, 3})
        with self.assertRaises(ValueError):
            s.parse_days('funday')

    def test_bad_time(self):
        with self.assertRaises(ValueError):
            s.parse_slots([{'time': '25:00'}])
        with self.assertRaises(ValueError):
            s.zone('Mars/Base')


class Due(Base):
    sched = {'timezone': 'Asia/Kolkata', 'catch_up_hours': 6,
             'slots': [{'days': 'mon-fri', 'time': '17:30'}, {'days': 'sat,sun', 'time': '10:30'}]}

    def test_due_after_slot_time(self):
        # Wed 2026-12-02 17:30 IST = 12:00 UTC
        now = dt.datetime(2026, 12, 2, 12, 5, tzinfo=UTC)
        d = s.due(self.sched, now, lambda k: False)
        self.assertEqual([k for _, k in d], ['2026-12-02T17:30'])

    def test_not_due_before(self):
        now = dt.datetime(2026, 12, 2, 11, 55, tzinfo=UTC)
        self.assertEqual(s.due(self.sched, now, lambda k: False), [])

    def test_done_is_not_due(self):
        now = dt.datetime(2026, 12, 2, 12, 5, tzinfo=UTC)
        self.assertEqual(s.due(self.sched, now, lambda k: k == '2026-12-02T17:30'), [])

    def test_lead_minutes(self):
        sched = dict(self.sched, lead_minutes=120)
        now = dt.datetime(2026, 12, 2, 10, 30, tzinfo=UTC)   # 16:00 IST, slot at 17:30 within 2 h
        self.assertEqual([k for _, k in s.due(sched, now, lambda k: False)], ['2026-12-02T17:30'])

    def test_catch_up_window_and_missed(self):
        now = dt.datetime(2026, 12, 2, 19, 0, tzinfo=UTC)    # 7 h after the slot, window is 6 h
        self.assertEqual(s.due(self.sched, now, lambda k: False), [])
        self.assertIn('2026-12-02T17:30', [k for _, k in s.missed(self.sched, now, lambda k: False)])

    def test_weekend_slot(self):
        now = dt.datetime(2026, 12, 5, 5, 10, tzinfo=UTC)     # Sat 10:40 IST
        self.assertEqual([k for _, k in s.due(self.sched, now, lambda k: False)], ['2026-12-05T10:30'])

    def test_dst_zone(self):
        sched = {'timezone': 'America/New_York', 'slots': [{'days': 'daily', 'time': '09:00'}]}
        jan = s.upcoming(sched, dt.datetime(2026, 1, 10, tzinfo=UTC), 1)[0]
        jul = s.upcoming(sched, dt.datetime(2026, 7, 10, tzinfo=UTC), 1)[0]
        self.assertEqual(jan.astimezone(UTC).hour, 14)
        self.assertEqual(jul.astimezone(UTC).hour, 13)
