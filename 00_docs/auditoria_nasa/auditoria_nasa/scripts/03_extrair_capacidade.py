#!/usr/bin/env python3
"""Extrai o campo data.Capacity (escalar, 1x1) de cada operacao 'discharge'.
Saida: dados_processados/capacidade_nasa.csv  (celula, op_idx, ciclo_desc, capacity_nasa, ...)
Unidade presumida: Ah (a verificar contra a documentacao e contra a integral -> ver notas/02)."""
import sys, numpy as np, pandas as pd
from common import *
cells = sys.argv[1:] or CELLS
rows = []
for c in cells:
    _, _, cyc = load_cell(c); k = 0
    for i, op in enumerate(cyc):
        if str(op["type"][0]) != "discharge": continue
        k += 1; d = op["data"][0, 0]
        cap = d["Capacity"]
        rows.append(dict(celula=c, op_idx=i, ciclo_desc=k, capacity_nasa=float(cap.ravel()[0]),
                         capacity_shape=str(cap.shape), T_amb=float(op["ambient_temperature"].ravel()[0])))
df = pd.DataFrame(rows); df.to_csv(os.path.join(DADOS, "capacidade_nasa.csv"), index=False)
print(df.groupby("celula").capacity_nasa.describe().round(4))
print("campo Capacity presente SOMENTE em 'discharge' (confirmado em 01); ausente em charge e impedance.")
