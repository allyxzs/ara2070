import json,sys
from .core import AGENT,assess,demo_text,grafico
from .server import serve
def main(argv=None):
    args=list(sys.argv[1:] if argv is None else argv)
    out=[]; skip=False
    for x in args:
        if skip: skip=False; continue
        if x=="--lang": skip=True; continue
        out.append(x)
    cmd=out[0] if out else "demo"
    if cmd in ("--version","version"): print(AGENT+" 1.0.0")
    elif cmd=="demo": print(demo_text())
    elif cmd=="grafico":
        svg=grafico()
        if len(out)>1: open(out[1],"w",encoding="utf-8").write(svg)
        else: sys.stdout.write(svg)
    elif cmd=="serve": serve()
    elif cmd=="assess":
        j=json.load(open(out[1],encoding="utf-8")); print(json.dumps(assess(j.get("values",j)),indent=2,ensure_ascii=False))
    else: print("Usage: demo | assess <file.json> | grafico [path] | serve | --version",file=sys.stderr); return 2
    return 0
