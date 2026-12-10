"""Build-time staging of pinned KaTeX assets, no remote browser runtime."""
import base64, hashlib, json, subprocess, tarfile, tempfile
from pathlib import Path, PurePosixPath
ROOT=Path(__file__).resolve().parents[1]
VERSION="0.19.1"
SRI={"katex.min.js":"a1WQdjRj162i159OYq041X6I4K8NenkrI09LlPmiHg0YOb7CR+wJOraXwK9abpnE","katex.min.css":"WwGtaC6ywCHxA5cstpj/3+xIZvTez8dq2IcBQaXRkenHZ7FVVq1ZROtURwfbtTlG"}
def main():
    target=ROOT/"docs/assets/vendor/katex"
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(["npm","pack","katex@"+VERSION,"--ignore-scripts","--registry=https://registry.npmjs.org","--pack-destination",tmp],check=True)
        tar=Path(tmp)/("katex-"+VERSION+".tgz")
        with tarfile.open(tar,"r:gz") as z:
            def read(name):
                m=z.getmember(name)
                if not m.isfile() or m.size>4*1024*1024:raise ValueError("invalid package member "+name)
                return z.extractfile(m).read()
            pkg=json.loads(read("package/package.json"))
            if pkg["name"]!="katex" or pkg["version"]!=VERSION:raise ValueError("wrong package identity")
            files={}
            for name,wanted in SRI.items():
                data=read("package/dist/"+name)
                actual=base64.b64encode(hashlib.sha384(data).digest()).decode("ascii")
                if actual!=wanted:raise ValueError("upstream SRI mismatch "+name)
                files[name]=data
            files["LICENSE"]=read("package/LICENSE")
            for m in z.getmembers():
                if m.name.startswith("package/dist/fonts/") and m.isfile():
                    path=PurePosixPath(m.name)
                    if len(path.parts)!=4 or path.suffix not in (".woff2",".woff",".ttf"):continue
                    files["fonts/"+path.name]=read(m.name)
            if not any(k.endswith(".woff2") for k in files):raise ValueError("missing fonts")
            if sum(map(len,files.values()))>16*1024*1024:raise ValueError("asset size limit")
        target.mkdir(parents=True,exist_ok=True)
        for path,data in files.items():
            dest=target/path;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(data)
        (target/"ASSET-MANIFEST.json").write_text(json.dumps({"name":"KaTeX","version":VERSION,"source":"https://github.com/KaTeX/KaTeX/releases/tag/v"+VERSION,"license_file":"LICENSE","sha256":{k:hashlib.sha256(v).hexdigest() for k,v in sorted(files.items())}},indent=2)+"\n",encoding="utf-8")
    print("PASS: pinned KaTeX assets staged; official JS/CSS SRI matched; upstream license retained")
if __name__=="__main__":main()
