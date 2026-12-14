"""Original CPU-only reference: blockwise online softmax attention."""
import math
import unittest


def attention(query, keys, values, block):
    if not query or not keys or len(keys) != len(values) or not values[0] or type(block) is not int or block < 1:
        raise ValueError('invalid attention dimensions or block')
    if any(len(k) != len(query) for k in keys) or any(len(v) != len(values[0]) for v in values):
        raise ValueError('shape mismatch')
    if any(not math.isfinite(x) for x in [*query, *(x for row in keys+values for x in row)]):
        raise ValueError('nonfinite input')
    m, z = -math.inf, 0.0
    out = [0.0] * len(values[0])
    for start in range(0, len(keys), block):
        scores = [math.fsum(a*b for a,b in zip(query,k))/math.sqrt(len(query)) for k in keys[start:start+block]]
        new_m = max(m, max(scores))
        scale = math.exp(m-new_m)
        weights = [math.exp(s-new_m) for s in scores]
        z = z*scale + math.fsum(weights)
        out = [old*scale + math.fsum(w*v[j] for w,v in zip(weights,values[start:start+block])) for j,old in enumerate(out)]
        m = new_m
    return [x/z for x in out]


class AttentionTests(unittest.TestCase):
    def test_equal_scores(self):
        self.assertEqual(attention([0], [[1],[2],[3]], [[2],[4],[6]], 2), [4])
    def test_dense_oracle(self):
        q=[2,-1]; k=[[1,0],[0,1],[3,2]]; v=[[1,2],[3,4],[5,6]]
        scores=[sum(a*b for a,b in zip(q,row))/math.sqrt(2) for row in k]
        weights=[math.exp(s) for s in scores]
        expected=[sum(w*row[j] for w,row in zip(weights,v))/sum(weights) for j in range(2)]
        for block in (1,2,3,8):
            for a,b in zip(attention(q,k,v,block),expected): self.assertAlmostEqual(a,b,places=12)
    def test_large_logits(self):
        self.assertEqual(attention([1000], [[1],[2]], [[1],[9]], 1), [9])
    def test_invalid(self):
        with self.assertRaises(ValueError): attention([1], [[1,2]], [[1]], 1)


if __name__ == '__main__':
    unittest.main()
