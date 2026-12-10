import unittest
from attention_blocking import reference, online

class BlockingTests(unittest.TestCase):
    def test_partition_invariance(self):
        scores=[1000,999,1001,-1000,1002]
        values=[1,2,3,4,5]
        for size in (1,2,3,5,8):
            self.assertAlmostEqual(online(scores,values,size),reference(scores,values),places=12)
    def test_known_weighted_mean(self):
        self.assertAlmostEqual(online([0,0,0],[2,4,6],2),4)
