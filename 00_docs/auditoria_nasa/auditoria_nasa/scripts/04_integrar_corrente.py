#!/usr/bin/env python3
"""Integracao numerica (trapezios) da corrente de descarga.  Q[Ah] = (1/3600) * sum( (|I_k|+|I_k+1|)/2 * dt )
Variantes (todas registradas, nenhuma escolhida por menor erro):
  Q_abs_full   : |Current_measured|, todas as amostras (inclui cauda pos-desconexao, I~0)
  Q_sgn_full   : -Current_measured (sinal fisico: corrente de descarga e negativa nesse campo)
  Q_load       : |Current_measured| ate a ultima amostra com |I| > I_LIM (so periodo sob carga)
  Q_V27_incl   : |Current_measured| ate a PRIMEIRA amostra com V<=2.7 V (inclusive) -- hipotese 'replica NASA'
  Q_V27_interp : idem, mas com cruzamento interpolado exatamente em 2.7 V (capacidade padronizada)
  Q_V25_interp : idem em 2.5 V (NaN se a descarga nao chegou a 2.5 V)
  Q_abs_Iload  : |Current_load| (campo do lado da carga; sinal inconsistente entre ciclos -> so abs, diagnostico)
Checagens por operacao: tempo monotono, duplicatas, dt max, sinal da corrente, NaN.
Saida: dados_processados/capacidade_integrada.csv"""
import sys, numpy as np, pandas as pd
from common import *
I_LIM = 0.5   # A -- limiar para 'sob carga' (corrente nominal ~2 A); parametro registrado
cells = sys.argv[1:] or CELLS
trap = lambda y, t: float(np.sum((y[:-1] + y[1:]) / 2 * np.diff(t)) / 3600.0)
def q_to_v(I, t, V, Vc, interp):
    w = np.where(V <= Vc)[0]
    if w.size == 0: return np.nan
    j = w[0]
    if j == 0: return np.nan
    if not interp: return trap(np.abs(I[:j+1]), t[:j+1])
    f = (V[j-1] - Vc) / (V[j-1] - V[j])            # fracao do ultimo intervalo ate Vc (V decrescente)
    tc = t[j-1] + f * (t[j] - t[j-1]); Ic = np.abs(I[j-1]) + f * (np.abs(I[j]) - np.abs(I[j-1]))
    return trap(np.abs(I[:j]), t[:j]) + (np.abs(I[j-1]) + Ic) / 2 * (tc - t[j-1]) / 3600.0

rows = []
for c in cells:
    _, _, cyc = load_cell(c); k = 0
    for i, op in enumerate(cyc):
        if str(op["type"][0]) != "discharge": continue
        k += 1; d = op["data"][0, 0]
        t = d["Time"].ravel(); I = d["Current_measured"].ravel(); IL = d["Current_load"].ravel(); V = d["Voltage_measured"].ravel()
        dt = np.diff(t)
        loaded = np.where(np.abs(I) > I_LIM)[0]; j = loaded[-1] if loaded.size else len(t) - 1
        rows.append(dict(
            celula=c, op_idx=i, ciclo_desc=k, n=t.size,
            t_monotono=bool(np.all(dt > 0)), n_dup_t=int((dt == 0).sum()), dt_med=np.median(dt), dt_max=dt.max(), dt_min=dt.min(),
            n_nan=int(np.isnan(t).sum()+np.isnan(I).sum()),
            I_mediana=float(np.median(I)), frac_I_positiva=float((I > 0.05).mean()),
            sinal_Iload_med=float(np.sign(np.median(IL))),
            Q_abs_full=trap(np.abs(I), t), Q_sgn_full=trap(-I, t), Q_load=trap(np.abs(I[:j+1]), t[:j+1]),
            Q_V27_incl=q_to_v(I, t, V, 2.7, False), Q_V27_interp=q_to_v(I, t, V, 2.7, True), Q_V25_interp=q_to_v(I, t, V, 2.5, True),
            Q_abs_Iload=trap(np.abs(IL), t),
            t_load_end=float(t[j]), n_cauda=int(len(t) - 1 - j), V_fim_carga=float(V[j]), V_min=float(V.min()), V_ultima=float(V[-1])))
q = pd.DataFrame(rows)
n = pd.read_csv(os.path.join(DADOS, "capacidade_nasa.csv"))
df = q.merge(n[["celula", "op_idx", "capacity_nasa"]], on=["celula", "op_idx"])
for v in ["Q_abs_full", "Q_sgn_full", "Q_load", "Q_V27_incl", "Q_V27_interp", "Q_V25_interp", "Q_abs_Iload"]:
    df["dQ_" + v] = df[v] - df.capacity_nasa
    df["err_rel_" + v] = 100 * df["dQ_" + v].abs() / df.capacity_nasa.abs()
df.to_csv(os.path.join(DADOS, "capacidade_integrada.csv"), index=False)
print("I_LIM =", I_LIM, "A")
for c in cells:
    s = df[df.celula == c]; print("\n==", c, "N =", len(s), "| tempo monotono em todas:", s.t_monotono.all(), "| dup:", s.n_dup_t.sum(), "| NaN:", s.n_nan.sum())
    for v in ["Q_abs_full", "Q_sgn_full", "Q_load", "Q_V27_incl", "Q_V27_interp", "Q_V25_interp", "Q_abs_Iload"]:
        e = s["dQ_" + v].dropna(); print(f"  [n={len(e)}]", end=" "); print(f"  {v:12s} dQ medio={e.mean():+.5f} Ah  MAE={e.abs().mean():.5f}  RMSE={np.sqrt((e**2).mean()):.5f}  std={e.std():.5f}  err_rel medio={s['err_rel_'+v].mean():.3f}%  max={s['err_rel_'+v].max():.3f}%")
