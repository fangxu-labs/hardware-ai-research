"""Offline physical-link BOM and procurement preflight; no purchasing or deployment."""
import argparse
from collections import Counter, defaultdict
from datetime import date
import json
from pathlib import Path
import re

from measurement_acceptance import load, require, nonempty
from extended_catalog import catalogs

SCOPES = ("host_pcie", "protocol_firmware", "optics_cabling", "power_cooling",
          "rack_space", "storage", "management", "licenses_support", "acceptance_rollback")
CURRENCY = re.compile(r"[A-Z]{3}\Z")

def fields(obj, keys, label):
    require(isinstance(obj, dict) and set(obj) == set(keys.split()), "invalid fields: " + label)

def integer(n, minimum=1):
    return type(n) is int and n >= minimum

def nullable_text(s):
    return s is None or nonempty(s)

def day(s):
    require(isinstance(s, str) and re.fullmatch(r"\d{4}-\d{2}-\d{2}", s), "invalid ISO date")
    return date.fromisoformat(s)

def review(plan, hardware):
    fields(plan, "version scenario as_of currency tax_basis budget_minor min_link_gbps min_surviving_links nodes switches links extras scope_reviews prices", "plan")
    require(type(plan["version"]) is int and plan["version"] == 1, "unsupported version")
    require(plan["scenario"] in ("synthetic", "candidate"), "scenario class")
    as_of = day(plan["as_of"])
    currency = plan["currency"]
    require(isinstance(currency,str) and CURRENCY.fullmatch(currency), "invalid currency")
    require(plan["tax_basis"] in ("tax-inclusive","tax-exclusive"), "tax basis")
    require(plan["budget_minor"] is None or integer(plan["budget_minor"],0), "invalid budget")
    require(integer(plan["min_link_gbps"]) and integer(plan["min_surviving_links"],0), "invalid requirements")
    for k in ("nodes","switches","links","extras"):
        require(isinstance(plan[k],list), "invalid collection: " + k)
    require(plan["nodes"] and plan["switches"], "empty topology")
    catalog = {x["id"]:x for x in hardware}
    errors, pending = [], []
    items, node_ports, sw_ports, domains = {}, {}, {}, {}
    nodes, switches = set(), set()
    def part(kind, identity, sku, qty):
        require(nullable_text(sku), "invalid SKU")
        key = kind + ":" + identity + ":" + (sku if sku is not None else "<unknown>")
        require(sku is None or (":" not in sku and sku != "<unknown>"), "ambiguous SKU")
        if key not in items:
            items[key] = {"key":key,"kind":kind,"catalog_id":identity,"sku":sku,"quantity":0}
        items[key]["quantity"] += qty
        if sku is None: pending.append("unknown SKU: " + key)
    def record(identity, kind):
        require(isinstance(identity,str) and identity in catalog and catalog[identity]["kind"] == kind,
                "unknown or wrong catalog identity: " + str(identity))
        return catalog[identity]["specs"]
    for n in plan["nodes"]:
        fields(n, "id server_id server_sku adapter_id adapter_sku adapter_count", "node")
        require(nonempty(n["id"]) and n["id"] not in nodes, "duplicate/invalid node")
        nodes.add(n["id"])
        record(n["server_id"],"server")
        spec = record(n["adapter_id"],"adapter")
        require(integer(n["adapter_count"]), "adapter quantity")
        node_ports[n["id"]] = (n["adapter_count"]*spec["port_count"],spec["port_rate_gbps"])
        part("server",n["server_id"],n["server_sku"],1)
        part("adapter",n["adapter_id"],n["adapter_sku"],n["adapter_count"])
    for s in plan["switches"]:
        fields(s, "id catalog_id sku failure_domain", "switch")
        require(nonempty(s["id"]) and s["id"] not in switches and s["id"] not in nodes, "duplicate/invalid switch")
        require(nonempty(s["failure_domain"]), "missing switch failure domain")
        switches.add(s["id"])
        domains[s["id"]] = s["failure_domain"]
        spec = record(s["catalog_id"],"switch")
        capacity = Counter()
        for p in spec["ports"]:
            capacity[(p["connector"],p["rate_gbps"])] += p["count"]
        sw_ports[s["id"]] = capacity
        part("switch",s["catalog_id"],s["sku"],1)
    node_use, switch_use, link_domains = Counter(), Counter(), defaultdict(Counter)
    link_ids = set()
    for l in plan["links"]:
        fields(l,"id node switch switch_connector switch_native_gbps rate_gbps media_sku media_kind compatibility_ref","link")
        require(nonempty(l["id"]) and l["id"] not in link_ids, "duplicate/invalid link")
        link_ids.add(l["id"])
        require(l["node"] in nodes and l["switch"] in switches,"unknown endpoint")
        require(nonempty(l["switch_connector"]) and integer(l["switch_native_gbps"]) and integer(l["rate_gbps"]),"invalid link rate")
        require(l["media_kind"] in ("dac","aoc","optical-pair-and-fiber"),"media kind")
        require(nullable_text(l["compatibility_ref"]),"invalid compatibility reference")
        if not l["compatibility_ref"]: pending.append("unverified end-to-end media/host compatibility: " + l["id"])
        n,s = l["node"],l["switch"]
        node_use[n]+=1
        port=(l["switch_connector"],l["switch_native_gbps"])
        switch_use[(s,port)]+=1
        if switch_use[(s,port)] > sw_ports[s][port]:
            errors.append("physical switch ports exhausted: "+s+" "+str(port))
        if l["rate_gbps"] > min(l["switch_native_gbps"], node_ports[n][1]):
            errors.append("link exceeds endpoint nominal rate: "+l["id"])
        if l["rate_gbps"] < plan["min_link_gbps"]:
            errors.append("link below target: "+l["id"])
        link_domains[n][domains[s]]+=1
        # An optical link kit means two matched transceivers plus one fiber.
        part("media",l["media_kind"],l["media_sku"],1)
    for n in sorted(nodes):
        if node_use[n] > node_ports[n][0]: errors.append("adapter ports exhausted: "+n)
        if node_use[n] == 0: errors.append("unconnected node: "+n)
        remaining = node_use[n]-max(link_domains[n].values(),default=0)
        if remaining < plan["min_surviving_links"]:
            errors.append("single switch-domain failure leaves insufficient links: "+n)
    for e in plan["extras"]:
        fields(e,"category sku quantity","extra")
        require(nonempty(e["category"]) and ":" not in e["category"] and integer(e["quantity"]),"invalid accessory")
        part("extra",e["category"],e["sku"],e["quantity"])
    fields(plan["scope_reviews"]," ".join(SCOPES),"scope reviews")
    for k, v in plan["scope_reviews"].items():
        fields(v,"status evidence","scope "+k)
        require(v["status"] in ("pending","addressed","not-applicable") and nullable_text(v["evidence"]),"scope status")
        if v["status"] == "pending" or not v["evidence"]: pending.append("scope unresolved: "+k)
    require(isinstance(plan["prices"],dict) and set(plan["prices"]) <= set(items),"unknown priced item")
    subtotal = 0
    priced = 0
    for key,item in sorted(items.items()):
        p = plan["prices"].get(key)
        if p is None:
            pending.append("price missing: "+key)
            item["line_minor"]=None
            continue
        fields(p,"currency tax_basis unit_minor valid_through evidence","price")
        require(integer(p["unit_minor"],0) and nonempty(p["evidence"]),"invalid quote")
        require(p["currency"] == currency and p["tax_basis"] == plan["tax_basis"],"mixed currency/tax basis")
        if day(p["valid_through"]) < as_of:
            pending.append("price expired: "+key)
            item["line_minor"]=None
            continue
        if item["sku"] is None:
            pending.append("price lacks identified SKU: "+key)
            item["line_minor"]=None
            continue
        item["line_minor"] = p["unit_minor"]*item["quantity"]
        subtotal += item["line_minor"]
        priced += 1
    total = subtotal if priced == len(items) else None
    if plan["budget_minor"] is not None:
        if subtotal > plan["budget_minor"]: errors.append("known subtotal exceeds budget")
        elif total is None: pending.append("budget not decidable with unpriced items")
    else: pending.append("budget ceiling unspecified")
    return {"scenario":plan["scenario"],"status":"rejected" if errors else "pending" if pending else "candidate-review",
            "errors":sorted(set(errors)),"pending":sorted(set(pending)),
            "bom":sorted(items.values(),key=lambda x:x["key"]),
            "node_links":{n:{"used":node_use[n],"available":node_ports[n][0],
                              "surviving_single_switch_domain_loss":node_use[n]-max(link_domains[n].values(),default=0)}
                          for n in sorted(nodes)},
            "currency":currency,"tax_basis":plan["tax_basis"],"known_subtotal_minor":subtotal,
            "total_minor":total,"priced_lines":priced,"total_lines":len(items),
            "approved":False,"note":"Physical port and quote arithmetic only. Evidence references are unverified declarations; no protocol, negotiated speed, compatibility, performance or purchase approval inferred. Minor units use supplied currency convention."}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("plan",type=Path)
    a=p.parse_args()
    try:
        h,_=catalogs()
        result=review(load(a.plan),h)
        print(json.dumps(result,ensure_ascii=False,indent=2,allow_nan=False))
        return 0 if result["status"] == "candidate-review" else 2
    except (ValueError,TypeError,KeyError,OSError,OverflowError) as e:
        p.exit(2,"REJECT: "+str(e)+"\n")
if __name__=="__main__":
    raise SystemExit(main())
