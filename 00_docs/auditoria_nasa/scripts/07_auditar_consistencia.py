#!/usr/bin/env python3
"""Auditoria de consistencia. NAO remove nenhum ponto: apenas sinaliza e conta.
Saidas: dados_processados/metricas_consistencia.csv (metricas por celula) e flags_operacoes.csv (flags por operacao)."""
import sys, numpy as np, pandas as pd
from common import *
cells = sys.argv[1:] or CELLS
inv = pd.read_csv(os.path.join(DADOS, "inventario_operacoes.csv"))
q = pd.read_csv(os.path.join(DADOS, "capacidade_integrada.csv"))
imp = pd.read_csv(os.path.join(DADOS, "impedancia_por_ciclo.csv"))
CH_MIN_DUR = 600.0      # s: carga com menos de 10 min e considerada 'incompleta' (parametro registrado)
V_LO, V_HI, T_HI = 2.0, 4.25, 50.0   # limites de plausibilidade (parametros registrados)
met, flags = [], []
for c in cells:
    s = inv[inv.celula == c].reset_index(drop=True); d = s[s.tipo == "discharge"]; ch = s[s.tipo == "charge"]; ii = s[s.tipo == "impedance"]
    qq = q[q.celula == c].reset_index(drop=True); im = imp[imp.celula == c].reset_index(drop=True)
    seq = "".join(s.tipo.map({"charge": "C", "discharge": "D", "impedance": "I"}))
    # --- estrutura da sequencia
    cc = seq.count("CC"); dd = seq.count("DD")
    ch_curta = ch[ch.duracao_s < CH_MIN_DUR]
    # --- capacidade (NASA)
    cap = qq.capacity_nasa.values; dcap = np.diff(cap); inc = int((dcap > 0).sum())
    # quanto a capacidade sobe (regeneracao): maior alta
    # --- amostragem
    reg_lento = int((qq.dt_med > 15).sum()); reg_rapido = int((qq.dt_med <= 15).sum())
    corte = qq.V_fim_carga
    # --- tensao/corrente/temperatura
    v_out = int(((d.V_min < V_LO) | (d.V_max > V_HI)).sum() + ((ch.V_min < V_LO) | (ch.V_max > V_HI)).sum())
    t_out = int((pd.concat([d.T_med_max, ch.T_med_max]) > T_HI).sum())
    # --- impedancia: o que precede cada medicao
    prev = s.tipo.shift(1)[s.tipo == "impedance"].value_counts().to_dict()
    # Re/Rct: alternancia entre medicoes consecutivas (variacao relativa mediana e sinal alternado)
    dre = im.Re.diff().dropna(); drct = im.Rct.diff().dropna()
    alt_re = float((np.sign(dre.values[1:]) != np.sign(dre.values[:-1])).mean()); alt_rct = float((np.sign(drct.values[1:]) != np.sign(drct.values[:-1])).mean())
    # tendencia (regressao linear de Re e Rct em n_imp -> inclinacao por 100 ciclos)
    kk = im.ciclo_ref.values.astype(float)
    sl_re = np.polyfit(kk, im.Re.values, 1)[0] * 100; sl_rct = np.polyfit(kk, im.Rct.values, 1)[0] * 100
    # monotonia da tensao no inicio: V_ini
    met.append(dict(celula=c, n_ops=len(s), n_charge=len(ch), n_discharge=len(d), n_impedance=len(ii),
        n_pares_CC=cc, n_pares_DD=dd, n_cargas_curtas=len(ch_curta), n_desc_n_amostras_min=int(d.n_amostras.min()), n_desc_n_amostras_max=int(d.n_amostras.max()),
        regime_dt_lento_n=reg_lento, regime_dt_rapido_n=reg_rapido, V_fim_carga_min=corte.min(), V_fim_carga_max=corte.max(),
        V_min_global_desc=d.V_min.min(), n_desc_V_min_abaixo_2_5=int((d.V_min < 2.5).sum()), n_desc_V_min_abaixo_2_2=int((d.V_min < 2.2).sum()),
        cap_min=cap.min(), cap_max=cap.max(), cap_primeira=cap[0], cap_ultima=cap[-1], n_cap_nao_pos=int((cap <= 0).sum()),
        n_aumentos_cap=inc, maior_aumento_cap=float(dcap.max()), cap_ciclo_max=int(np.argmax(cap) + 1),
        ciclos_ate_Q_lt_1p4=(int(np.argmax(cap < 1.4) + 1) if (cap < 1.4).any() else np.nan),
        n_V_fora_limites=v_out, n_T_acima_50C=t_out, T_med_max_desc=d.T_med_max.max(), T_amb_unicas=str(sorted(s.T_amb.unique())),
        n_NaN_sinais=int(s.n_nan.fillna(0).sum()), n_Re_NaN=int(im.Re_nan.sum()), n_Rct_NaN=int(im.Rct_nan.sum()),
        n_timestamp_dup=int(s.timestamp.duplicated().sum()), cronologia_monotona=bool(pd.to_datetime(s.timestamp, format="ISO8601").is_monotonic_increasing),
        antes_de_impedancia=str(prev), Re_inclinacao_por_100c=sl_re, Rct_inclinacao_por_100c=sl_rct, frac_sinal_alternado_Re=alt_re, frac_sinal_alternado_Rct=alt_rct,
        primeiro_ciclo_com_EIS=int(im.ciclo_ref.min())))
    f = s[["celula", "op_idx", "tipo"]].copy(); f["carga_curta"] = (s.tipo == "charge") & (s.duracao_s < CH_MIN_DUR)
    flags.append(f)
M = pd.DataFrame(met); M.to_csv(os.path.join(DADOS, "metricas_consistencia.csv"), index=False)
pd.concat(flags).to_csv(os.path.join(DADOS, "flags_operacoes.csv"), index=False)
pd.set_option("display.width", 250); pd.set_option("display.max_colwidth", 80)
print(M.set_index("celula").T.to_string())
# cross-celula: B0005 x B0006 x B0007 mesmo calendario?
ts = {c: inv[inv.celula == c].timestamp.tolist() for c in cells}
for a in cells:
    for b in cells:
        if a < b: print(f"timestamps identicos {a} x {b}: {ts[a]==ts[b]}" + ("" if len(ts[a])!=len(ts[b]) else f" (n_iguais={sum(x==y for x,y in zip(ts[a],ts[b]))}/{len(ts[a])})"))
