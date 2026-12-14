"""Deterministic CPU-only teaching labs. No model inference, device probe or benchmark."""
import argparse
import json
import math
from collections import OrderedDict

def vector(values):
    if not values or any(type(v) not in (int,float) or not math.isfinite(v) for v in values):
        raise ValueError("expected nonempty finite numeric vector")
    return values

def softmax(logits):
    x=vector(logits)
    m=max(x)
    e=[math.exp(v-m) for v in x]
    z=math.fsum(e)
    return [v/z for v in e]

def cross_entropy(logits, target):
    x=vector(logits)
    if type(target) is not int or not 0<=target<len(x):
        raise ValueError("invalid target index")
    m=max(x)
    result=(m-x[target])+math.log(math.fsum(math.exp(v-m) for v in x))
    if not math.isfinite(result):
        raise ValueError("loss not representable")
    return result

def lru_trace(addresses, page_bytes, slots):
    if type(page_bytes) is not int or page_bytes<=0 or page_bytes&(page_bytes-1) or type(slots) is not int or slots<=0:
        raise ValueError("page size must be positive power of two; slots positive")
    cache=OrderedDict()
    events=[]
    for address in addresses:
        if type(address) is not int or address<0:
            raise ValueError("invalid address")
        page=address//page_bytes
        hit=page in cache
        evicted=None
        if hit:
            cache.move_to_end(page)
        else:
            if len(cache)==slots:
                evicted,_=cache.popitem(last=False)
            cache[page]=None
        events.append({"page":page,"hit":hit,"evicted":evicted,"resident":list(cache)})
    return {"hits":sum(e["hit"] for e in events),"misses":sum(not e["hit"] for e in events),"events":events}

def fifo_trace(cycles):
    # One-entry elastic buffer, sampled at clock edge, non-fall-through.
    full=False
    stored=None
    stalled=False
    previous=None
    events=[]
    accepted=[]
    emitted=[]
    for valid,data,ready in cycles:
        if type(valid) is not bool or type(ready) is not bool or (valid and data is None):
            raise ValueError("invalid handshake")
        if stalled and (not valid or data!=previous):
            raise ValueError("producer changed stalled input")
        out_valid=full
        out_data=stored if full else None
        in_ready=not full or ready
        pop=out_valid and ready
        push=valid and in_ready
        if pop:
            emitted.append(out_data)
            full=False
            stored=None
        if push:
            accepted.append(data)
            full=True
            stored=data
        events.append({"in_ready":in_ready,"out_valid":out_valid,"out_data":out_data,
                       "push":push,"pop":pop,"occupied_after":full})
        stalled=valid and not in_ready
        previous=data
    return {"accepted":accepted,"emitted":emitted,"pending":stored if full else None,"events":events}

def matrix_shape(a):
    if not a or not a[0] or any(len(row)!=len(a[0]) for row in a):
        raise ValueError("matrix must be nonempty and rectangular")
    for row in a:
        vector(row)
    return len(a),len(a[0])

def matmul_reference(a,b):
    m,k=matrix_shape(a)
    q,n=matrix_shape(b)
    if k!=q:
        raise ValueError("shape mismatch")
    return [[math.fsum(a[i][t]*b[t][j] for t in range(k)) for j in range(n)] for i in range(m)]

def matmul_tiled(a,b,block):
    m,k=matrix_shape(a)
    q,n=matrix_shape(b)
    if k!=q or type(block) is not int or block<=0:
        raise ValueError("shape or block mismatch")
    c=[[0 for j in range(n)] for i in range(m)]
    for i0 in range(0,m,block):
        for j0 in range(0,n,block):
            for t0 in range(0,k,block):
                for i in range(i0,min(i0+block,m)):
                    for j in range(j0,min(j0+block,n)):
                        for t in range(t0,min(t0+block,k)):
                            c[i][j]+=a[i][t]*b[t][j]
    return c

def matmul_budget(m,n,k,element_bytes):
    if any(type(x) is not int or x<=0 for x in (m,n,k,element_bytes)):
        raise ValueError("invalid matrix size")
    flops=2*m*n*k
    # Optimistic compulsory transfers: read A/B once and write C once, beta=0.
    minimum_bytes=(m*k+k*n+m*n)*element_bytes
    return {"flops_convention":flops,"minimum_bytes":minimum_bytes,"optimistic_flop_per_byte":flops/minimum_bytes}

def edit_distance(ref,hyp):
    row=list(range(len(hyp)+1))
    for i,a in enumerate(ref,1):
        nxt=[i]
        for j,b in enumerate(hyp,1):
            nxt.append(min(row[j]+1,nxt[j-1]+1,row[j-1]+(a!=b)))
        row=nxt
    return row[-1]

def word_error_rate(ref,hyp):
    if not ref:
        raise ValueError("WER undefined for empty reference")
    return edit_distance(ref,hyp)/len(ref)

def recall_at_k(relevant,ranked,k):
    if type(k) is not int or k<=0 or not relevant or len(set(relevant))!=len(relevant) or len(set(ranked))!=len(ranked):
        raise ValueError("invalid relevance/ranking/k")
    return len(set(relevant)&set(ranked[:k]))/len(relevant)

def demo(name):
    if name=="math":
        return {"probabilities":softmax([1000,1001,1002]),"cross_entropy":cross_entropy([1000,1001,1002],2)}
    if name=="system":
        return lru_trace([0,4096,0,8192,4096],4096,2)
    if name=="rtl":
        return fifo_trace([(True,10,False),(True,20,False),(True,20,True),(False,None,True)])
    if name=="operator":
        a=[[1,2,3],[4,5,6]]
        b=[[7,8],[9,10],[11,12]]
        return {"reference":matmul_reference(a,b),"tiled":matmul_tiled(a,b,2),"budget":matmul_budget(2,2,3,4)}
    if name=="modality":
        return {"wer":word_error_rate(["a","b","c"],["a","x","c","d"]),"recall_at_2":recall_at_k(["p","q"],["p","r","q"],2)}
    raise ValueError("unknown lab")

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("lab",choices=("math","system","rtl","operator","modality"))
    a=p.parse_args()
    print(json.dumps({"evidence_type":"deterministic-teaching-example","hardware_benchmark":False,"result":demo(a.lab)},ensure_ascii=False,indent=2,allow_nan=False))

if __name__=="__main__":
    main()
