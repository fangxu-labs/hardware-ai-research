"""Seven deterministic advanced teaching labs; synthetic CPU calculations only."""
import argparse
import json
import math
from statistics import mean, stdev

def math_lab():
    x=[1e16,1,-1e16]
    naive=0.0
    for v in x: naive+=v
    return {"naive_sum":naive,"reference_sum":math.fsum(x),"condition_number":1/.001,
            "kv_b_per_token":2*32*8*128*2,"perplexity":math.exp(-mean([math.log(.5),math.log(.25)]))}

def chip_lab():
    y=math.exp(-.2*4)
    small=math.exp(-.2*2)
    return {"large_die_yield":y,"small_die_yield":small,"unsorted_pair_yield":small**2,
            "setup_slack_ns":2-(.15+1.5+.1+.15),"negative_slack_ns":2-(.15+1.7+.1+.15),
            "register_limited_blocks":65536//(256*64),"ideal_occupancy":4*256/2048}

def infrastructure_lab():
    a=.99
    return {"ddr_gb_s":8*5600*8/1000,"host_dwpd":1.92/3.84,"physical_writes_tb":1.92*2,
            "facility_kw":12*1.25,"water_kg_s":12/(4.18*5),
            "independent_replicas_availability":1-(1-a)**2,"shared_dependency_availability":(1-(1-a)**2)*a}

def distributed_lab():
    n=8
    sent=2*(n-1)/n*8
    return {"transpose_offset":2+3,"unfused_bytes":5*1000000*2,"fused_bytes":3*1000000*2,
            "ring_sent_gb_per_rank":sent,"ring_seconds_without_latency":sent/40,
            "incast_fill_ms":4e6/(300e9/8)*1000}

def model_lab():
    n=1048576; group=128
    payload=(n*4+7)//8; metadata=((n+group-1)//group)*2
    loads=[16,8,4,4]
    return {"embedding_parameters":32000*4096,"payload_bytes":payload,"metadata_bytes":metadata,
            "layout_bytes":payload+metadata,"max_over_mean_load":max(loads)/mean(loads),
            "batch8_system_tokens_s":8/.04,"batch16_system_tokens_s":16/.07,
            "batch8_sequence_tokens_s":1/.04,"batch16_sequence_tokens_s":1/.07}

def evaluation_lab():
    latencies=sorted([100]*19+[2000])
    relevant={"A","C","D"}; ranked=["B","C","E","A","D"]
    diff=[-1,0,1]
    return {"mean_ms":mean(latencies),"p95_ms":latencies[math.ceil(.95*len(latencies))-1],
            "p99_ms":latencies[math.ceil(.99*len(latencies))-1],"recall_at_3":len(relevant&set(ranked[:3]))/len(relevant),
            "reciprocal_rank":1/next(i for i,x in enumerate(ranked,1) if x in relevant),
            "paired_mean_ms":mean(diff),"paired_sample_sd_ms":stdev(diff)}

def business_lab():
    return {"equivalent_gpu_hour_usd":12/4,"full_utilization_usd_per_million_output_tokens":12e6/(3600*1000),
            "half_utilization_usd_per_million_output_tokens":12e6/(3600*500),
            "scenario_a_tco_10k":30+5+9,"scenario_b_tco_10k":25+8+12,
            "nominal_annual_downtime_hours":8760*.001}

LABS={"math":math_lab,"chip":chip_lab,"infrastructure":infrastructure_lab,"distributed":distributed_lab,
      "model":model_lab,"evaluation":evaluation_lab,"business":business_lab}

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("lab",choices=LABS)
    a=p.parse_args()
    print(json.dumps({"mode":"synthetic","hardware_executed":False,"result":LABS[a.lab]()},ensure_ascii=False,indent=2))
