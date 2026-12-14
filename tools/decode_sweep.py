"""Deterministic synthetic falsification of an affine decode model, not device measurement."""
import argparse
import json
import math
from pathlib import Path
from statistics import median, mean
from measurement_acceptance import load, require

def positive(x):
    return type(x) in (int,float) and math.isfinite(x) and x>0

def relative(a,b):
    return abs(a-b)/abs(b)

def fit(xs,ys):
    mx,my=mean(xs),mean(ys)
    slope=sum((x-mx)*(y-my) for x,y in zip(xs,ys))/sum((x-mx)**2 for x in xs)
    intercept=my-slope*mx
    ss=sum((y-my)**2 for y in ys)
    r2=None if ss==0 else 1-sum((y-(intercept+slope*x))**2 for x,y in zip(xs,ys))/ss
    return slope,intercept,r2

def evaluate(data):
    require(isinstance(data,dict) and set(data)=={"kind","weight_bytes","kv_bytes_per_token","independent_probe_gb_s","overhead_ms","sweeps"},"invalid input")
    require(data["kind"]=="synthetic-input","real measurement not supported")
    w,k=data["weight_bytes"],data["kv_bytes_per_token"]
    require(type(w) is int and w>0 and type(k) is int and k>0,"invalid bytes")
    probe,overhead=data["independent_probe_gb_s"],data["overhead_ms"]
    require(probe is None or positive(probe),"invalid probe")
    require(overhead is None or (type(overhead) in (int,float) and math.isfinite(overhead) and overhead>=0),"invalid overhead")
    require(isinstance(data["sweeps"],list) and len(data["sweeps"])>=2,"need multiple batches")
    out=[]
    seen=set()
    grid=None
    for sweep in data["sweeps"]:
        require(isinstance(sweep,dict) and set(sweep)=={"batch","points"},"sweep fields")
        batch=sweep["batch"]
        require(type(batch) is int and batch>0 and batch not in seen,"batch identity")
        seen.add(batch)
        require(isinstance(sweep["points"],list) and len(sweep["points"])>=4,"need at least four contexts")
        samples={}
        train,holdout=[],[]
        for p in sweep["points"]:
            require(isinstance(p,dict) and set(p)=={"context","split","tpot_ms"},"point fields")
            x=p["context"]
            require(type(x) is int and x>0 and x not in samples,"context identity")
            require(p["split"] in ("train","holdout"),"split")
            require(isinstance(p["tpot_ms"],list) and len(p["tpot_ms"])>=3 and all(positive(v) for v in p["tpot_ms"]),"invalid repetitions")
            y=median(p["tpot_ms"])
            samples[x]=p["split"]
            (train if p["split"]=="train" else holdout).append((x,y))
        require(len(train)>=3 and len(holdout)>=1,"need train and holdout")
        require(all(min(x for x,_ in train)<x<max(x for x,_ in train) for x,_ in holdout),"holdout must interpolate within train range")
        if grid is None: grid=samples
        require(grid==samples,"inconsistent context/split across batches")
        train.sort();holdout.sort()
        a,c,r2=fit([x for x,_ in train],[y for _,y in train])
        residuals=[{"context":x,"observed_ms":y,"predicted_ms":c+a*x,"relative_error":relative(c+a*x,y)}
                   for x,y in holdout]
        err=max(x["relative_error"] for x in residuals)
        valid_fit=a>0 and c>0 and r2 is not None
        # ms per context token = batch*k/(GB/s*1e6); units are decimal GB.
        slope_bw=batch*k/(a*1e6) if a>0 else None
        intercept_bw=w/((c-overhead)*1e6) if overhead is not None and c>overhead else None
        out.append({"batch":batch,"slope_ms_per_token":a,"intercept_ms":c,"train_r2":r2,
                    "holdout":residuals,"max_holdout_relative_error":err,
                    "affine_candidate":valid_fit and r2>=.95 and err<=.15,
                    "slope_implied_gb_s":slope_bw,"intercept_implied_gb_s":intercept_bw,
                    "independent_probe_slope_match":None if probe is None or slope_bw is None else relative(slope_bw,probe)<=.15,
                    "independent_probe_intercept_match":None if probe is None or intercept_bw is None else relative(intercept_bw,probe)<=.15})
    out.sort(key=lambda r:r["batch"])
    base=out[0]
    normalized=base["slope_ms_per_token"]/base["batch"]
    proportional=normalized>0 and all(relative(r["slope_ms_per_token"]/r["batch"],normalized)<=.15 for r in out)
    intercept_equal=base["intercept_ms"]>0 and all(relative(r["intercept_ms"],base["intercept_ms"])<=.15 for r in out)
    passed=all(r["affine_candidate"] for r in out) and proportional and intercept_equal
    probe_checks=[r[key] for r in out for key in ("independent_probe_slope_match","independent_probe_intercept_match")]
    probe_status="not-evaluated" if any(v is None for v in probe_checks) else "match" if all(probe_checks) else "mismatch"
    result={"evidence_type":"synthetic-affine-falsification","hardware_executed":False,"sweeps":out,
            "slope_proportional_to_batch":proportional,"intercepts_consistent":intercept_equal,
            "synthetic_affine_hypothesis":"not-falsified-on-fixture" if passed else "falsified-on-fixture",
            "independent_probe_check":probe_status,"scientific_verdict":"real-device-hypothesis-unverified",
            "note":"Separate training and held-out contexts. Thresholds are candidate research choices, not universal standards. Probe and overhead are synthetic inputs; no true bandwidth or optimization benefit established."}
    json.dumps(result,allow_nan=False)
    return result

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("fixture",type=Path);a=p.parse_args()
    try:
        print(json.dumps(evaluate(load(a.fixture)),ensure_ascii=False,indent=2,allow_nan=False))
    except (ValueError,TypeError,KeyError,OSError,OverflowError,ZeroDivisionError) as e:
        p.exit(2,"REJECT: "+str(e)+"\n")
if __name__=="__main__":
    main()
