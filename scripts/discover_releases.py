"""Bounded public release discovery; never edits registry or assigns maturity."""
import argparse,json
from pathlib import Path
from urllib.request import Request,urlopen
from urllib.error import URLError,HTTPError
ROOT=Path(__file__).resolve().parents[1]
REPOS=("ggml-org/llama.cpp","vllm-project/vllm","sgl-project/sglang","pytorch/pytorch")
def candidates(repo,rows,known):
    if repo not in REPOS:raise ValueError("repository not allowlisted")
    prefix="https://github.com/"+repo+"/releases/tag/"
    out=[]
    for r in rows:
        url=r.get("html_url","")
        tag=r.get("tag_name")
        if r.get("draft") or not isinstance(url,str) or not url.startswith(prefix) or not isinstance(tag,str) or not tag or url in known:
            continue
        known.add(url)
        out.append({"url":url,"repository":repo,"tag":tag,"published_at":r.get("published_at"),"prerelease":bool(r.get("prerelease")),"suggested_domain":"K07","review_status":"unreviewed","reuse":"link-only"})
    return out
def fetch(repo):
    req=Request("https://api.github.com/repos/"+repo+"/releases?per_page=3",headers={"User-Agent":"Fangxu-HAR-discovery/1.0","Accept":"application/vnd.github+json"})
    with urlopen(req,timeout=15) as response:
        body=response.read(4*1024*1024+1)
        if len(body)>4*1024*1024:raise ValueError("response exceeds 4 MiB limit")
        rows=json.loads(body)
        if not isinstance(rows,list):raise ValueError("unexpected release response")
        return rows[:3]
def main():
    ap=argparse.ArgumentParser();ap.add_argument("--live",action="store_true");args=ap.parse_args()
    if not args.live:ap.error("explicit --live required for public network requests")
    known={x["url"] for x in json.loads((ROOT/"sources/registry.json").read_text(encoding="utf-8"))}
    result={"status":"candidate-only","candidates":[],"errors":[]}
    for repo in REPOS:
        try:result["candidates"].extend(candidates(repo,fetch(repo),known))
        except HTTPError as e:
            result["errors"].append({"repository":repo,"http_status":e.code})
            if e.code in (403,429):break
        except (URLError,TimeoutError,ValueError,OSError) as e:
            result["errors"].append({"repository":repo,"error":type(e).__name__})
    print(json.dumps(result,ensure_ascii=False,indent=2))
    return 1 if result["errors"] else 0
if __name__=="__main__":raise SystemExit(main())
