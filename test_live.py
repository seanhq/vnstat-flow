import unittest
from live import rates

class LiveTest(unittest.TestCase):
    def test_delta(self):
        def row(t,n):
            return dict(time=t,sources={'demo':dict(rx=n,tx=n*2)},networks={})
        self.assertEqual(rates(row(1,10),row(3,110))['sources']['demo'],dict(rx=50,tx=100))
        self.assertEqual(rates(row(1,50),row(3,1))['sources'],{})
        self.assertFalse(rates(row(1,0),row(20,10)))
