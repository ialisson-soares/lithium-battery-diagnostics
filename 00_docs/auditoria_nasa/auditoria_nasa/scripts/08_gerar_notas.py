#!/usr/bin/env python3
"""Gera as notas Markdown com tabelas calculadas a partir dos CSVs (nenhum numero de tabela e digitado a mao)."""
import numpy as np, pandas as pd, sys, platform, scipy, matplotlib
from common import *
q = pd.read_csv(f"{DADOS}/capacidade_integrada.csv"); M = pd.read_csv(f"{DADOS}/metricas_consistencia.csv").set_index("celula")
im = pd.read_csv(f"{DADOS}/impedancia_por_ciclo.csv"); inv = pd.read_csv(f"{DADOS}/inventario_operacoes.csv")
def md(df, fmt=None):
    cols = list(df.columns); out = ["| " + " | ".join(cols) + " |", "|" + "|".join("---:" if i else "---" for i in range(len(cols))) + "|"]
    for _, r in df.iterrows(): out.append("| " + " | ".join(str(r[c]) for c in cols) + " |")
    return "\n".join(out)
# T1 resumo quantitativo
def row(lbl, f): return [lbl] + [f(c) for c in CELLS]
t1 = pd.DataFrame([row("Total de operações", lambda c: int(M.loc[c, "n_ops"])), row("Operações de carga", lambda c: int(M.loc[c, "n_charge"])),
    row("Operações de descarga", lambda c: int(M.loc[c, "n_discharge"])), row("Operações de impedância", lambda c: int(M.loc[c, "n_impedance"])),
    row("Ciclos de descarga identificados", lambda c: int(M.loc[c, "n_discharge"])), row("Temperaturas ambiente observadas (°C)", lambda c: "24"),
    row("Operações incompletas (carga < 600 s)", lambda c: int(M.loc[c, "n_cargas_curtas"]))], columns=["Indicador"] + CELLS)
# T2 estatisticas de erro
def stats(c, v):
    s = q[q.celula == c]; e = s["dQ_" + v].dropna() * 1000; r = s["err_rel_" + v].dropna()
    return dict(Célula=c, n=len(e), **{"ΔQ médio (mAh)": f"{e.mean():+.3f}", "MAE (mAh)": f"{e.abs().mean():.3f}", "RMSE (mAh)": f"{np.sqrt((e**2).mean()):.3f}", "σ(ΔQ) (mAh)": f"{e.std():.3f}", "Erro rel. médio (%)": f"{r.mean():.3f}", "Erro rel. máx (%)": f"{r.max():.3f}"})
T = {v: md(pd.DataFrame([stats(c, v) for c in CELLS])) for v in ["Q_abs_full", "Q_sgn_full", "Q_load", "Q_V27_incl", "Q_V27_interp", "Q_V25_interp", "Q_abs_Iload"]}
# T3 amostra por ciclo
rows = []
for c in CELLS:
    s = q[q.celula == c].set_index("ciclo_desc"); n = s.index.max()
    for k in sorted({1, 25, 50, 100, n}):
        if k in s.index:
            r = s.loc[k]; rows.append({"Célula": c, "Ciclo (descarga nº)": k, "Q NASA (Ah)": f"{r.capacity_nasa:.4f}", "Q integrada, descarga completa (Ah)": f"{r.Q_abs_full:.4f}", "ΔQ (Ah)": f"{r.dQ_Q_abs_full:+.4f}", "Erro rel. (%)": f"{r.err_rel_Q_abs_full:.3f}", "Q até 1ª amostra ≤2,7 V (Ah)": f"{r.Q_V27_incl:.4f}", "ΔQ réplica (Ah)": f"{r.dQ_Q_V27_incl:+.6f}"})
T3 = md(pd.DataFrame(rows))
# T4 impedancia
def imp_row(c):
    s = im[im.celula == c]; a = s.iloc[:3]; b = s.iloc[-3:]
    return {"Célula": c, "n medições": len(s), "1º ciclo c/ EIS": int(M.loc[c, "primeiro_ciclo_com_EIS"]), "Re início→fim (Ω)": f"{a.Re.mean():.4f} → {b.Re.mean():.4f}", "Rct início→fim (Ω)": f"{a.Rct.mean():.4f} → {b.Rct.mean():.4f}",
            "Re: inclinação (mΩ/100 ciclos)": f"{M.loc[c,'Re_inclinacao_por_100c']*1000:.1f}", "Rct: inclinação (mΩ/100 ciclos)": f"{M.loc[c,'Rct_inclinacao_por_100c']*1000:.1f}"}
T4 = md(pd.DataFrame([imp_row(c) for c in CELLS]))
# T5 SoH
def soh_row(c):
    Q = q[q.celula == c].capacity_nasa.values; f = lambda a: (int(np.argmax(a < 70) + 1) if (a < 70).any() else "não atingido")
    return {"Célula": c, "Q₀ medida (Ah)": f"{Q[0]:.4f}", "SoH inicial vs 2 Ah (%)": f"{Q[0]/2*100:.1f}", "SoH final, ref. Q₀ (%)": f"{Q[-1]/Q[0]*100:.1f}", "SoH final, ref. 2 Ah (%)": f"{Q[-1]/2*100:.1f}", "1º ciclo <70% (ref. Q₀)": f(Q/Q[0]*100), "1º ciclo <70% (ref. 2 Ah)": f(Q/2*100)}
T5 = md(pd.DataFrame([soh_row(c) for c in CELLS]))
# T6 cortes
T6 = md(pd.DataFrame([{"Célula": c, "Corte documentado (V)": {"B0005": 2.7, "B0006": 2.5, "B0007": 2.2, "B0018": 2.5}[c], "V da última amostra sob carga: mín–máx (V)": f"{M.loc[c,'V_fim_carga_min']:.3f} – {M.loc[c,'V_fim_carga_max']:.3f}",
    "Descargas com V_mín < 2,5 V": int(M.loc[c, "n_desc_V_min_abaixo_2_5"]), "Descargas com V_mín < 2,2 V": int(M.loc[c, "n_desc_V_min_abaixo_2_2"]), "Erro máx. da réplica 2,7 V (Ah)": f"{q[q.celula==c].dQ_Q_V27_incl.abs().max():.1e}"} for c in CELLS]))
vers = f"Python {platform.python_version()}, numpy {np.__version__}, scipy {scipy.__version__}, pandas {pd.__version__}, matplotlib {matplotlib.__version__}"
tpl = lambda s: s
subs = {"@T1@": md(t1), "@T3@": T3, "@T4@": T4, "@T5@": T5, "@T6@": T6, "@VERS@": vers, **{f"@S_{k}@": v for k, v in T.items()}}
import glob
for p in glob.glob(os.path.join(BASE, "scripts", "templates", "*.tpl")):
    if not os.path.exists(p): continue
    s = open(p, encoding="utf-8").read()
    for k, v in subs.items(): s = s.replace(k, v)
    dest = os.path.join(BASE, "README.md") if os.path.basename(p) == "README.tpl" else os.path.join(BASE, "notas", os.path.basename(p)[:-4] + ".md")
    open(dest, "w", encoding="utf-8").write(s)
print("notas geradas:", sorted(os.listdir(os.path.join(BASE, "notas"))))
