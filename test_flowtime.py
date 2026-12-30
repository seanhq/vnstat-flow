import datetime as dt
import os
import unittest
from unittest.mock import patch
from zoneinfo import ZoneInfoNotFoundError
from flowtime import buckets, zone_name

def times(instant, zone):
    return {key:dt.datetime.fromtimestamp(ts,dt.timezone.utc).isoformat()[:16]
            for key,ts,_ in buckets(int(dt.datetime.fromisoformat(instant).timestamp()),zone)}

class CalendarTest(unittest.TestCase):
    def test_host(self):
        with patch.dict(os.environ,{},clear=True):
            self.assertTrue(zone_name())

    def test_override(self):
        with patch.dict(os.environ,TZ='Asia/Kathmandu'):
            rows=times('2026-01-31T18:30+00:00',zone_name())
            self.assertEqual(rows['month'],'2026-01-31T18:15')
            self.assertEqual(rows['hour'],rows['month'])
        with patch.dict(os.environ,TZ='Invalid/Timezone'):
            with self.assertRaises(ZoneInfoNotFoundError):
                zone_name()

    def test_dst(self):
        rows=times('2026-03-08T19:30+00:00','America/New_York')
        self.assertEqual(rows['day'],'2026-03-08T05:00')
        self.assertEqual(rows['hour'],'2026-03-08T19:00')
