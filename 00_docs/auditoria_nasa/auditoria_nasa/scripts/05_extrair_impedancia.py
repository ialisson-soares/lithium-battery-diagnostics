#!/usr/bin/env python3
"""Extrai Re, Rct (escalares, Ohm) e resumos dos vetores EIS de cada operacao 'impedance'.
CRITERIO DE ASSOCIACAO (documentado): a medicao de impedancia e associada ao numero de descargas
JA CONCLUIDAS antes dela na ordem do arquivo (ciclo_ref = contagem de 'discharge' com op_idx menor).
Varias medicoes seguidas recebem o mesmo ciclo_ref. Tambem guarda ciclo_apos (proxima descarga).
Saida: dados_processados/impedancia_por_ciclo.csv"""
import sys, numpy as np, pandas as pd
from common import *
cells = sys.argv[1:] or CELLS
rows = []
for c in cells:
    _, _, cyc = load_cell(c); n_dis = 0; k = 0
    for i, op in enumerate(cyc):
        t = str(op["type"][0])
        if t == "discharge": n_dis += 1
        if t != "impedance": continue
        k += 1; d = op["data"][0, 0]
        Z = d["Battery_impedance"].ravel(); Zr = d["Rectified_Impedance"].ravel()
        Is = d["Sense_current"].ravel(); Ib = d["Battery_current"].ravel(); Cr = d["Current_ratio"].ravel()
        rows.append(dict(celula=c, op_idx=i, n_imp=k, ciclo_ref=n_dis, ciclo_apos=n_dis + 1, T_amb=float(op["ambient_temperature"].ravel()[0]),
            Re=float(d["Re"].ravel()[0]), Rct=float(d["Rct"].ravel()[0]),
            n_freq=Z.size, n_freq_rect=Zr.size,
            absZ_med=float(np.nanmean(np.abs(Z))), absZ_rect_med=float(np.nanmean(np.abs(Zr))),
            reZ_rect_med=float(np.nanmean(Zr.real)), imZ_rect_med=float(np.nanmean(Zr.imag)),
            n_nan_Z=int(np.isnan(Z).sum()), n_nan_Zr=int(np.isnan(Zr).sum()),
            Re_nan=bool(np.isnan(d["Re"]).any()), Rct_nan=bool(np.isnan(d["Rct"]).any()),
            ratio_abs_med=float(np.nanmean(np.abs(Cr))), Isense_abs_med=float(np.nanmean(np.abs(Is))), Ibat_abs_med=float(np.nanmean(np.abs(Ib)))))
df = pd.DataFrame(rows); df.to_csv(os.path.join(DADOS, "impedancia_por_ciclo.csv"), index=False)
for c in cells:
    s = df[df.celula == c]
    print("==", c, "N_imp =", len(s), "| ciclos_ref distintos:", s.ciclo_ref.nunique(), "| faixa ciclo_ref:", s.ciclo_ref.min(), "-", s.ciclo_ref.max())
    print("   Re  : min %.4f med %.4f max %.4f | NaN %d" % (s.Re.min(), s.Re.median(), s.Re.max(), s.Re_nan.sum()))
    print("   Rct : min %.4f med %.4f max %.4f | NaN %d | Rct<=0: %d" % (s.Rct.min(), s.Rct.median(), s.Rct.max(), s.Rct_nan.sum(), (s.Rct <= 0).sum()))
    print("   medicoes por ciclo_ref (min/med/max):", s.groupby("ciclo_ref").size().agg(["min", "median", "max"]).tolist(), "| T_amb:", s.T_amb.unique())
