#!/usr/bin/env python3
"""Gera as 5 figuras (PNG, 200 dpi). Le apenas CSVs de dados_processados/. Nenhum ponto e inventado ou interpolado."""
import numpy as np, pandas as pd, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import *
q = pd.read_csv(os.path.join(DADOS, "capacidade_integrada.csv")); im = pd.read_csv(os.path.join(DADOS, "impedancia_por_ciclo.csv"))
col = dict(B0005="tab:blue", B0006="tab:orange", B0007="tab:green", B0018="tab:red")
plt.rcParams.update({"font.size": 10, "axes.grid": True, "grid.alpha": .3})
# G1
fig, ax = plt.subplots(2, 2, figsize=(11, 7), sharex=True, sharey=True)
for a, c in zip(ax.ravel(), CELLS):
    s = q[q.celula == c]
    a.plot(s.ciclo_desc, s.capacity_nasa, "-", c=col[c], lw=1.6, label="Capacity (NASA)")
    a.plot(s.ciclo_desc, s.Q_abs_full, ".", c="k", ms=3, label=r"$Q_{int}$ (trapézio, $|I_{meas}|$, descarga completa)")
    a.axhline(1.4, ls="--", c="gray", lw=1, label="EOL documentado (1,4 Ah)")
    a.set_title(c); a.set_ylabel("Capacidade (Ah)"); a.set_xlabel("Ciclo de descarga (contagem)")
ax[0, 0].legend(fontsize=8, loc="lower left")
fig.suptitle("Capacidade de descarga versus ciclo: NASA vs integração numérica"); fig.tight_layout(); fig.savefig(os.path.join(FIGS, "capacidade_vs_ciclo.png"), dpi=200); plt.close(fig)
# G2, G3
for v, nome, fn in [("Re", r"$R_e$ (Ω)", "re_vs_ciclo.png"), ("Rct", r"$R_{ct}$ (Ω)", "rct_vs_ciclo.png")]:
    fig, a = plt.subplots(figsize=(8, 4.8))
    for c in CELLS:
        s = im[im.celula == c]; a.plot(s.ciclo_ref, s[v], "o-", ms=3, lw=.7, c=col[c], label=f"{c} (n={len(s)})")
    a.set_xlabel("Ciclo de referência (nº de descargas concluídas antes da medição EIS)"); a.set_ylabel(nome)
    a.set_title(f"{v} (campo do .mat, EIS) versus ciclo"); a.legend(); fig.tight_layout(); fig.savefig(os.path.join(FIGS, fn), dpi=200); plt.close(fig)
# G4
fig, ax = plt.subplots(2, 1, figsize=(9, 7), sharex=True)
for c in CELLS:
    s = q[q.celula == c]
    ax[0].plot(s.ciclo_desc, s.dQ_Q_abs_full * 1000, ".-", ms=3, lw=.6, c=col[c], label=c)
    ax[1].plot(s.ciclo_desc, s.dQ_Q_V27_incl * 1000, ".-", ms=3, lw=.6, c=col[c], label=c)
ax[0].set_title(r"$Q_{int}-Q_{NASA}$: integração da descarga completa ($|I_{meas}|$, todas as amostras)"); ax[1].set_title(r"$Q_{int}-Q_{NASA}$: integração até a 1ª amostra com V ≤ 2,7 V (inclusive)")
for a in ax: a.set_ylabel("Diferença (mAh)"); a.axhline(0, c="k", lw=.8)
ax[1].set_xlabel("Ciclo de descarga (contagem)"); ax[0].legend(ncol=4); fig.tight_layout(); fig.savefig(os.path.join(FIGS, "diferenca_capacidades.png"), dpi=200); plt.close(fig)
# G5
fig, ax = plt.subplots(1, 2, figsize=(11, 4.8))
for c in CELLS:
    s = q[q.celula == c]; ax[0].plot(s.capacity_nasa, s.Q_abs_full, ".", ms=4, c=col[c], label=c)
lim = [q.capacity_nasa.min() - .02, q.capacity_nasa.max() + .02]; ax[0].plot(lim, lim, "k--", lw=1, label="y = x")
ax[0].set_xlabel("Capacity NASA (Ah)"); ax[0].set_ylabel(r"$Q_{int}$ (Ah)"); ax[0].set_title("Dispersão"); ax[0].legend()
for c in CELLS:
    ax[1].hist(q[q.celula == c].dQ_Q_abs_full * 1000, bins=25, alpha=.55, color=col[c], label=c)
ax[1].set_xlabel("Resíduo $Q_{int}-Q_{NASA}$ (mAh)"); ax[1].set_ylabel("Nº de descargas"); ax[1].set_title("Distribuição dos resíduos (descarga completa)"); ax[1].legend()
fig.tight_layout(); fig.savefig(os.path.join(FIGS, "dispersao_capacidade.png"), dpi=200); plt.close(fig)
print("figuras:", sorted(os.listdir(FIGS)))
