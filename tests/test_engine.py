import unittest
from datetime import datetime,timedelta,timezone
from engine import Tick,simulate
class EventTests(unittest.TestCase):
    def setUp(self):self.now=datetime(2025,1,1,tzinfo=timezone.utc)
    def run_case(self,prices,times=None):
        ticks=[Tick(self.now+timedelta(seconds=(times or list(range(1,len(prices)+1)))[i]),p) for i,p in enumerate(prices)]
        return simulate(ticks,self.now,100,1,10,10)
    def test_target_first(self):self.assertEqual(self.run_case([111,80])["net_points"],9.5)
    def test_stop_first_gap(self):self.assertEqual(self.run_case([85,111])["net_points"],-15.5)
    def test_same_timestamp_feed_order(self):
        self.assertEqual(self.run_case([111,85],[1,1])["reason"],"target")
        self.assertEqual(self.run_case([85,111],[1,1])["reason"],"stop")
    def test_eod_sorted_not_last_physical(self):
        m=self.run_case([104,102],[2,1])
        self.assertEqual(m["net_points"],3.5);self.assertEqual(m["reordered_rows"],2)
    def test_decision_tick_excluded(self):
        self.assertEqual(self.run_case([111,101],[0,1])["reason"],"eod")
