
import json, sys
from .core import analyze, demo
from .grafico import GRAFICO
from .server import serve
TITLES={"en":"ARA 1186 — Loneliness Guide","pt":"ARA 1186 — Guia de Solidão","es":"ARA 1186 — Guía contra la Soledad"}
def main(argv=None):
    args=list(sys.argv[1:] if argv is None else argv)
    lang=args[args.index("--lang")+1] if "--lang" in args and args.index("--lang")+1<len(args) else "en"
    cmd=next((a for a in args if a in ("demo","analyze","grafico","serve")), "version" if "--version" in args else "demo")
    if cmd=="version": print("ara1186 1.0.0")
    elif cmd=="demo": print(TITLES.get(lang,TITLES["en"])); print(json.dumps(demo(),indent=2,ensure_ascii=False))
    elif cmd=="analyze":
        f=next((a for a in args if a.endswith(".json")),None)
        if not f: print("usage: analyze exemplo/dados.json",file=sys.stderr); return 1
        print(json.dumps(analyze(json.load(open(f,encoding="utf-8"))),indent=2,ensure_ascii=False))
    elif cmd=="grafico":
        out=next((a for a in args if a.endswith(".svg")),"assets/grafico.svg")
        open(out,"w",encoding="utf-8").write(GRAFICO); print("wrote",out)
    elif cmd=="serve": serve()
    return 0
