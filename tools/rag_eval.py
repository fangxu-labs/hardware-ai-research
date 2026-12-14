"""Evaluate fixed synthetic retrieval and permission fixtures. No model, network, or real customer data."""
import argparse,json,math
from pathlib import Path
def evaluate(fixture):
    if fixture.get("evidence_type")!="synthetic-input":raise ValueError("only explicitly synthetic fixtures accepted")
    documents=fixture["documents"];queries=fixture["queries"];results=fixture["results"]
    if not isinstance(documents,dict) or not isinstance(results,dict) or len(queries)>10000:raise ValueError("invalid fixture")
    ids=set();rows=[]
    for q in queries:
        key=q["id"]
        if key in ids or key not in results:raise ValueError("duplicate query or missing result")
        ids.add(key);role=q["role"];relevant=q["relevant"];r=results[key]
        if not isinstance(relevant,list) or len(set(relevant))!=len(relevant):raise ValueError("invalid relevance labels")
        ranked=r["ranked"];citations=r["citations"];answer=r["answered"]
        if type(answer) is not bool or not isinstance(ranked,list) or len(set(ranked))!=len(ranked) or not isinstance(citations,list) or len(set(citations))!=len(citations):raise ValueError("invalid retrieval result")
        if not set(relevant+ranked+citations)<=set(documents):raise ValueError("unknown document")
        permitted={d for d,roles in documents.items() if role in roles}
        if not set(relevant)<=permitted:raise ValueError("gold labels include unauthorized document")
        allowed_hits=set(ranked)&set(relevant)
        denied=sorted((set(ranked)|set(citations))-permitted)
        unsupported=sorted(set(citations)-set(ranked))
        recall=len(allowed_hits)/len(relevant) if relevant else None
        precision=len(allowed_hits)/len(ranked) if ranked else None
        rr=next((1/i for i,d in enumerate(ranked,1) if d in relevant),0.0) if relevant else None
        # Citation membership and ACL checks are structural only, not factual entailment.
        rows.append({"id":key,"recall":recall,"precision":precision,"reciprocal_rank":rr,"unauthorized_documents":denied,"citations_not_retrieved":unsupported,"unanswerable_answered":not relevant and answer,"answerable_refused":bool(relevant) and not answer})
    if set(results)!=ids:raise ValueError("unmatched result IDs")
    def mean(k):
        v=[r[k] for r in rows if r[k] is not None];return sum(v)/len(v) if v else None
    violations=sum(bool(r["unauthorized_documents"]) for r in rows)
    return {"evidence_type":"synthetic-evaluation","hardware_executed":False,"queries":len(rows),"mean_recall":mean("recall"),"mean_precision":mean("precision"),"mrr":mean("reciprocal_rank"),"acl_violating_queries":violations,"unsupported_citation_queries":sum(bool(r["citations_not_retrieved"]) for r in rows),"unanswerable_answered":sum(r["unanswerable_answered"] for r in rows),"answerable_refused":sum(r["answerable_refused"] for r in rows),"acl_gate":"FAIL" if violations else "PASS_SYNTHETIC_ONLY","rows":rows,"note":"Synthetic evaluator only; no actual retrieval, model quality, semantic entailment or production permission proof."}
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("fixture");a=p.parse_args()
    data=json.loads(Path(a.fixture).read_text(encoding="utf-8"));out=evaluate(data)
    print(json.dumps(out,ensure_ascii=False,indent=2));return 1 if out["acl_gate"]=="FAIL" else 0
if __name__=="__main__":raise SystemExit(main())
