#!/usr/bin/env python3
"""Inventario de TODAS as operacoes, na ordem original. Saida: dados_processados/inventario_operacoes.csv
Uso: 02_inventario_operacoes.py [B0005 B0006 ...]   (padrao: todas)
Definicoes:
  op_idx      : posicao (0-based) no vetor 'cycle' do .mat  (NAO e numero de ciclo)
  ciclo_desc  : contador de descargas (1,2,...) -- criterio documentado: n-esima operacao 'discharge'
  Operacao 'incompleta': (hipotese operacional) descarga cuja tensao final > 2.8 V nao e testada aqui; ver auditoria 07.
"""
import sys, numpy as np, pandas as pd
from datetime import datetime
from common import *
cells = sys.argv[1:] or CELLS
rows = []
for c in cells:
    _, _, cyc = load_cell(c)
    n_ch = n_dis = n_imp = 0
    for i, op in enumerate(cyc):
        t = str(op["type"][0]); d = op["data"][0, 0]
        tm = op["time"][0]
        ts = datetime(int(tm[0]), int(tm[1]), int(tm[2]), int(tm[3]), int(tm[4]), int(tm[5]), int(round((tm[5] % 1) * 1e6))) \
             if True else None
        r = dict(celula=c, op_idx=i, tipo=t, T_amb=float(op["ambient_temperature"].ravel()[0]),
                 timestamp=ts.isoformat(sep=" "))
        if t == "charge": n_ch += 1; r["ciclo_carga"] = n_ch
        if t == "discharge": n_dis += 1; r["ciclo_desc"] = n_dis
        if t == "impedance": n_imp += 1; r["n_imp"] = n_imp
        if t in ("charge", "discharge"):
            T = d["Time"].ravel(); V = d["Voltage_measured"].ravel(); I = d["Current_measured"].ravel(); Tm = d["Temperature_measured"].ravel()
            r.update(n_amostras=T.size, duracao_s=T[-1]-T[0], t_ini=T[0], t_fim=T[-1],
                     V_ini=V[0], V_fim=V[-1], V_min=V.min(), V_max=V.max(),
                     I_med_min=I.min(), I_med_max=I.max(), T_med_min=Tm.min(), T_med_max=Tm.max(),
                     n_nan=int(np.isnan(V).sum()+np.isnan(I).sum()+np.isnan(Tm).sum()+np.isnan(T).sum()))
            if t == "discharge":
                cap = d["Capacity"].ravel()
                r["capacity_nasa"] = float(cap[0]); r["capacity_n_elem"] = cap.size
        else:
            r.update(n_freq=d["Battery_impedance"].size, n_freq_rect=d["Rectified_Impedance"].size,
                     Re=float(d["Re"].ravel()[0]), Rct=float(d["Rct"].ravel()[0]))
        rows.append(r)
df = pd.DataFrame(rows)
df.to_csv(os.path.join(DADOS, "inventario_operacoes.csv"), index=False)
print(df.groupby(["celula", "tipo"]).size().unstack(fill_value=0))
for c in cells:
    s = df[df.celula == c]
    print(c, "T_amb:", sorted(s.T_amb.unique()), "| 1a:", s.timestamp.iloc[0], "| ultima:", s.timestamp.iloc[-1])
    print("  ordem cronologica monotona:", pd.to_datetime(s.timestamp, format="ISO8601").is_monotonic_increasing)
    print("  sequencia de tipos (RLE):", end=" ")
    seq = s.tipo.map({"charge": "C", "discharge": "D", "impedance": "I"}).tolist()
    out=[]; 
    for ch in seq:
        if out and out[-1][0]==ch: out[-1][1]+=1
        else: out.append([ch,1])
    print(" ".join(f"{a}{b if b>1 else ''}" for a,b in out[:40]), "...")
