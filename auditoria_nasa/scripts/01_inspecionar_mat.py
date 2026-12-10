#!/usr/bin/env python3
"""Inspeciona a estrutura interna dos .mat (campos, tipos, dimensoes). Nao calcula nada."""
import sys, numpy as np, scipy.io as sio
from common import *
cells = sys.argv[1:] or CELLS
def desc(v):
    return f"{type(v).__name__} dtype={getattr(v,'dtype',None)} shape={getattr(v,'shape',None)}"
for c in cells:
    print("="*80); print(c)
    m = sio.loadmat(os.path.join(UPLOADS, f"{c}.mat"))
    print("chaves top-level:", list(m.keys()))
    name, root, cyc = load_cell(c)
    print("variavel raiz:", name, desc(root), "campos:", root.dtype.names)
    print("cycle:", desc(root["cycle"][0,0]), "-> N operacoes =", cyc.shape[0])
    print("campos de cada operacao:", cyc[0].dtype.names)
    seen = {}
    for i, op in enumerate(cyc):
        t = str(op["type"][0]); seen.setdefault(t, i)
    for t, i in seen.items():
        op = cyc[i]; print(f"\n-- primeiro '{t}' (idx {i}) --")
        for f in op.dtype.names:
            v = op[f]
            if f == "data":
                d = v[0,0]
                print(f"  data: campos={d.dtype.names}")
                for g in d.dtype.names:
                    x = d[g]; print(f"     {g:22s} {desc(x)}")
            else:
                print(f"  {f:12s} {desc(v)} valor={v.ravel()[:6] if v.size<=12 else '...'}")
