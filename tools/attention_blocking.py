"""Teaching reference for tiled online softmax, not a GPU kernel."""
from math import exp

def reference(scores, values):
    m=max(scores)
    weights=[exp(s-m) for s in scores]
    return sum(w*v for w,v in zip(weights,values))/sum(weights)

def online(scores, values, block_size):
    m=float("-inf")
    normalizer=0.0
    numerator=0.0
    for start in range(0,len(scores),block_size):
        block=scores[start:start+block_size]
        new_m=max(m,max(block))
        scale=exp(m-new_m)
        weights=[exp(s-new_m) for s in block]
        normalizer=normalizer*scale+sum(weights)
        numerator=numerator*scale+sum(w*v for w,v in zip(weights,values[start:start+block_size]))
        m=new_m
    return numerator/normalizer

if __name__=="__main__":
    scores=[1000,999,1001,-1000,1002]
    values=[1,2,3,4,5]
    print("Reference:",reference(scores,values))
    print("Blocked:",online(scores,values,2))
