
import json
import sys

from . import __version__
from .core import demo_text, grafico_svg, panel
from .server import serve


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    cmd = args[0] if args else "demo"
    if cmd in ("--version", "version"):
        print(f"ara1262 {__version__}")
    elif cmd == "demo":
        print(demo_text(), end="")
    elif cmd == "panel":
        path = args[1] if len(args) > 1 else "exemplo/carteira.json"
        with open(path, encoding="utf-8") as fh:
            r = panel(json.load(fh))
        s = r["summary"]
        print(f"monthly {s['monthly']:.2f} annualised {s['annualised']:.2f} attainment {s['attainment_pct']:.1f}% "
              f"top {r['top_client']} {s['top_share_pct']:.1f}% pipeline {s['pipeline_next_quarter']:.2f} active {s['active_contracts']}")
    elif cmd == "grafico":
        path = args[1] if len(args) > 1 else "assets/grafico.svg"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(grafico_svg())
        print("wrote", path)
    elif cmd == "serve":
        serve()
    else:
        print("usage: ara1262 [demo|panel <file>|grafico [path]|serve|--version]", file=sys.stderr)
        return 2
    return 0
