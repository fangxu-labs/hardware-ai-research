import math
import unittest
from specialist_labs import *

class SpecialistLabs(unittest.TestCase):
    def test_softmax_stable(self):
        a=softmax([1000,1001,1002])
        b=softmax([0,1,2])
        self.assertEqual(a,b)
        self.assertAlmostEqual(sum(a),1)
        self.assertAlmostEqual(a[-1],.6652409557748218)
    def test_loss(self):
        self.assertAlmostEqual(cross_entropy([1000,1001,1002],2),.4076059644443804)
        self.assertEqual(cross_entropy([0],0),0)
    def test_math_bad(self):
        for x in ([],[float("nan")],[True]):
            with self.assertRaises(ValueError):softmax(x)
        with self.assertRaises(ValueError):cross_entropy([0],-1)
    def test_lru(self):
        r=demo("system")
        self.assertEqual((r["hits"],r["misses"]),(1,4))
        self.assertEqual(r["events"][3]["evicted"],1)
        self.assertEqual(r["events"][4]["evicted"],0)
    def test_lru_invalid(self):
        for p,s in ((3,1),(4096,0),(True,2)):
            with self.assertRaises(ValueError):lru_trace([0],p,s)
        with self.assertRaises(ValueError):lru_trace([-1],4096,1)
    def test_fifo(self):
        r=demo("rtl")
        self.assertEqual(r["accepted"],[10,20])
        self.assertEqual(r["emitted"],[10,20])
        self.assertIsNone(r["pending"])
        self.assertFalse(r["events"][1]["in_ready"])
        self.assertEqual(r["events"][1]["out_data"],10)
        self.assertEqual(r["events"][2]["out_data"],10)
        self.assertTrue(r["events"][2]["push"] and r["events"][2]["pop"])
    def test_fifo_stall_violation(self):
        with self.assertRaises(ValueError):fifo_trace([(True,1,False),(True,2,False),(True,3,True)])
    def test_fifo_pending(self):
        self.assertEqual(fifo_trace([(True,1,False)])["pending"],1)
    def test_matmul_nonmultiple_block(self):
        r=demo("operator")
        self.assertEqual(r["reference"],[[58,64],[139,154]])
        self.assertEqual(r["tiled"],r["reference"])
        self.assertEqual(r["budget"],{"flops_convention":24,"minimum_bytes":64,"optimistic_flop_per_byte":.375})
    def test_matmul_more_shapes(self):
        a=[[1,-2,3],[4,5,-6],[7,8,9]]
        b=[[0,2],[1,-3],[4,5]]
        for block in (1,2,3,5):
            self.assertEqual(matmul_tiled(a,b,block),matmul_reference(a,b))
    def test_matmul_invalid(self):
        for a,b,block in (([[1]],[[1,2],[3,4]],2),([[1],[2,3]],[[1]],1),([[1]],[[1]],0)):
            with self.assertRaises(ValueError):matmul_tiled(a,b,block)
        with self.assertRaises(ValueError):matmul_budget(1,2,3,True)
    def test_edit(self):
        self.assertEqual(edit_distance(["a","b","c"],["a","x","c","d"]),2)
        self.assertAlmostEqual(demo("modality")["wer"],2/3)
        self.assertEqual(word_error_rate(["a"],["a","b","c"]),2)
        self.assertEqual(word_error_rate(["a"],[]),1)
    def test_empty_reference(self):
        with self.assertRaises(ValueError):word_error_rate([],["a"])
    def test_recall(self):
        self.assertEqual(demo("modality")["recall_at_2"],.5)
        self.assertEqual(recall_at_k(["a"],[],1),0)
        with self.assertRaises(ValueError):recall_at_k(["a"],["a","a"],2)

if __name__=="__main__":
    unittest.main()
