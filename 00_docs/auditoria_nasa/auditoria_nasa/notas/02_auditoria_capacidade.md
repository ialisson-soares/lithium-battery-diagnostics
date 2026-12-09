# 02 — Auditoria da capacidade (NASA × integração numérica)

## Objetivo
Verificar se a integração de corrente e tempo reproduz o campo `Capacity` e, caso não reproduza, entender por quê.

## Fonte e definições
- **DOCUMENTADO** (README original da NASA PCoE, fornecido pelo autor): `Capacity` = capacidade em Ah "para descarga até 2,7 V"; descarga em corrente constante de 2 A até 2,7 / 2,5 / 2,2 / 2,5 V para B0005 / B0006 / B0007 / B0018; carga CC 1,5 A até 4,2 V e depois CV até a corrente cair a 20 mA; fim de vida = perda de 30% da capacidade nominal (2 → 1,4 Ah); `Current_measured` = corrente de saída da bateria; `Current_load` = corrente medida na carga.
- **Corrente escolhida:** `Current_measured` (documentada como corrente de saída da bateria). Em todas as descargas ela é negativa durante a carga (mediana ≈ −2,01 A). `Current_load` **não** foi usada como principal: seu sinal muda dentro do arquivo (negativa em 31 descargas e positiva nas outras, em B0005–B0007; as 31 negativas coincidem com o regime de amostragem lento), o que a torna ambígua. Mantida só como diagnóstico (`Q_abs_Iload`).
- **Integral:** $Q_{int}=\frac{1}{3600}\sum_{k}\frac{|I_k|+|I_{k+1}|}{2}(t_{k+1}-t_k)$, com $t$ em s e $I$ em A.

## Verificações antes de integrar (CALCULADO)
Nas 636 descargas: tempo estritamente crescente, **0** amostras duplicadas, **0** NaN. Passo de amostragem de ~9,4 s na maior parte, e ~18,7 s em 31 descargas de B0005–B0007 (dentro dos ciclos 1–43; não é um bloco contíguo). B0018 não tem regime lento. Cada descarga termina com uma "cauda" de poucas a ~70 amostras com corrente ≈ 0 e tensão em recuperação (a carga é desconectada); em alguns ciclos de B0006/B0007 não há cauda.

## Resultado principal (CALCULADO)
**O campo `Capacity` é reproduzido exatamente pela integral de |`Current_measured`| desde a 1ª amostra até a primeira amostra com `Voltage_measured` ≤ 2,7 V (inclusive, sem interpolar).**

| Célula | Corte documentado (V) | V da última amostra sob carga: mín–máx (V) | Descargas com V_mín < 2,5 V | Descargas com V_mín < 2,2 V | Erro máx. da réplica 2,7 V (Ah) |
|---|---:|---:|---:|---:|---:|
| B0005 | 2.7 | 2.456 – 2.700 | 5 | 0 | 3.8e-05 |
| B0006 | 2.5 | 2.121 – 2.500 | 168 | 4 | 1.9e-05 |
| B0007 | 2.2 | 1.737 – 2.199 | 168 | 168 | 1.4e-05 |
| B0018 | 2.5 | 2.279 – 2.499 | 132 | 0 | 4.8e-05 |

O erro máximo em módulo é da ordem de 10⁻⁵ Ah nas 636 descargas (tabela abaixo, linha "até 1ª amostra ≤ 2,7 V"). Isso vale também para B0006, B0007 e B0018, cujas descargas **continuaram** abaixo de 2,7 V até seus cortes próprios. A definição "até 2,7 V" da documentação é, portanto, confirmada nos dados.

### Estatísticas de erro por variante de integração (ΔQ = Q_int − Q_NASA)
**(a) Descarga completa, |I_meas|, todas as amostras** (definição do prompt):
| Célula | n | ΔQ médio (mAh) | MAE (mAh) | RMSE (mAh) | σ(ΔQ) (mAh) | Erro rel. médio (%) | Erro rel. máx (%) |
|---|---:|---:|---:|---:|---:|---:|---:|
| B0005 | 168 | +3.367 | 3.367 | 3.537 | 1.087 | 0.213 | 0.318 |
| B0006 | 168 | +13.831 | 13.831 | 14.352 | 3.845 | 0.942 | 1.633 |
| B0007 | 168 | +21.484 | 21.484 | 21.879 | 4.150 | 1.328 | 1.722 |
| B0018 | 132 | +13.670 | 13.670 | 14.133 | 3.603 | 0.896 | 1.453 |

**(b) Descarga completa com corrente com sinal físico (−I_meas):**
| Célula | n | ΔQ médio (mAh) | MAE (mAh) | RMSE (mAh) | σ(ΔQ) (mAh) | Erro rel. médio (%) | Erro rel. máx (%) |
|---|---:|---:|---:|---:|---:|---:|---:|
| B0005 | 168 | +3.322 | 3.322 | 3.494 | 1.086 | 0.210 | 0.317 |
| B0006 | 168 | +13.816 | 13.816 | 14.337 | 3.839 | 0.941 | 1.628 |
| B0007 | 168 | +21.476 | 21.476 | 21.870 | 4.147 | 1.328 | 1.722 |
| B0018 | 132 | +13.576 | 13.576 | 14.040 | 3.594 | 0.889 | 1.446 |

**(c) Só período sob carga (até a última amostra com |I| > 0,5 A):**
| Célula | n | ΔQ médio (mAh) | MAE (mAh) | RMSE (mAh) | σ(ΔQ) (mAh) | Erro rel. médio (%) | Erro rel. máx (%) |
|---|---:|---:|---:|---:|---:|---:|---:|
| B0005 | 168 | +0.003 | 0.003 | 0.005 | 0.005 | 0.000 | 0.002 |
| B0006 | 168 | +11.215 | 11.215 | 11.705 | 3.363 | 0.762 | 1.361 |
| B0007 | 168 | +18.827 | 18.827 | 19.128 | 3.389 | 1.165 | 1.519 |
| B0018 | 132 | +10.205 | 10.205 | 10.781 | 3.490 | 0.669 | 1.152 |

**(d) Até a 1ª amostra com V ≤ 2,7 V, inclusive — réplica da definição NASA:**
| Célula | n | ΔQ médio (mAh) | MAE (mAh) | RMSE (mAh) | σ(ΔQ) (mAh) | Erro rel. médio (%) | Erro rel. máx (%) |
|---|---:|---:|---:|---:|---:|---:|---:|
| B0005 | 168 | +0.003 | 0.003 | 0.005 | 0.005 | 0.000 | 0.002 |
| B0006 | 168 | +0.001 | 0.001 | 0.003 | 0.003 | 0.000 | 0.002 |
| B0007 | 168 | +0.001 | 0.001 | 0.003 | 0.002 | 0.000 | 0.001 |
| B0018 | 132 | +0.007 | 0.007 | 0.011 | 0.009 | 0.000 | 0.003 |

**(e) Até 2,7 V com cruzamento interpolado linearmente (capacidade padronizada):**
| Célula | n | ΔQ médio (mAh) | MAE (mAh) | RMSE (mAh) | σ(ΔQ) (mAh) | Erro rel. médio (%) | Erro rel. máx (%) |
|---|---:|---:|---:|---:|---:|---:|---:|
| B0005 | 168 | -3.297 | 3.297 | 4.092 | 2.432 | 0.206 | 0.598 |
| B0006 | 168 | -3.462 | 3.462 | 4.226 | 2.430 | 0.222 | 0.589 |
| B0007 | 168 | -3.494 | 3.494 | 4.170 | 2.282 | 0.210 | 0.577 |
| B0018 | 132 | -3.466 | 3.466 | 3.980 | 1.964 | 0.227 | 0.547 |

**(f) Até 2,5 V interpolado** (n menor: só onde a descarga chegou a 2,5 V; em B0005 só 5 ciclos):
| Célula | n | ΔQ médio (mAh) | MAE (mAh) | RMSE (mAh) | σ(ΔQ) (mAh) | Erro rel. médio (%) | Erro rel. máx (%) |
|---|---:|---:|---:|---:|---:|---:|---:|
| B0005 | 5 | -1.077 | 1.077 | 1.228 | 0.661 | 0.059 | 0.108 |
| B0006 | 168 | +7.898 | 8.087 | 8.619 | 3.460 | 0.560 | 1.262 |
| B0007 | 168 | +6.931 | 7.018 | 7.530 | 2.953 | 0.442 | 0.807 |
| B0018 | 132 | +6.843 | 6.843 | 7.170 | 2.149 | 0.448 | 0.799 |

**(g) Diagnóstico: |Current_load|:**
| Célula | n | ΔQ médio (mAh) | MAE (mAh) | RMSE (mAh) | σ(ΔQ) (mAh) | Erro rel. médio (%) | Erro rel. máx (%) |
|---|---:|---:|---:|---:|---:|---:|---:|
| B0005 | 168 | -7.977 | 7.977 | 8.045 | 1.053 | 0.510 | 0.576 |
| B0006 | 168 | +4.841 | 5.856 | 6.746 | 4.712 | 0.411 | 1.009 |
| B0007 | 168 | +30.227 | 30.227 | 30.473 | 3.872 | 1.860 | 2.251 |
| B0018 | 132 | +5.898 | 5.924 | 7.077 | 3.927 | 0.398 | 0.950 |

### Amostra de ciclos (tabela completa: `dados_processados/capacidade_integrada.csv`)
| Célula | Ciclo (descarga nº) | Q NASA (Ah) | Q integrada, descarga completa (Ah) | ΔQ (Ah) | Erro rel. (%) | Q até 1ª amostra ≤2,7 V (Ah) | ΔQ réplica (Ah) |
|---|---:|---:|---:|---:|---:|---:|---:|
| B0005 | 1 | 1.8565 | 1.8622 | +0.0057 | 0.308 | 1.8565 | +0.000000 |
| B0005 | 25 | 1.8256 | 1.8312 | +0.0056 | 0.306 | 1.8256 | +0.000005 |
| B0005 | 50 | 1.7674 | 1.7701 | +0.0027 | 0.153 | 1.7674 | +0.000002 |
| B0005 | 100 | 1.4859 | 1.4888 | +0.0029 | 0.196 | 1.4859 | +0.000000 |
| B0005 | 168 | 1.3251 | 1.3280 | +0.0029 | 0.219 | 1.3251 | +0.000000 |
| B0006 | 1 | 2.0353 | 2.0467 | +0.0114 | 0.558 | 2.0353 | +0.000004 |
| B0006 | 25 | 1.9014 | 1.9014 | +0.0000 | 0.000 | 1.9014 | +0.000000 |
| B0006 | 50 | 1.7758 | 1.7891 | +0.0134 | 0.754 | 1.7758 | -0.000000 |
| B0006 | 100 | 1.4312 | 1.4498 | +0.0186 | 1.301 | 1.4312 | -0.000000 |
| B0006 | 168 | 1.1857 | 1.2046 | +0.0189 | 1.595 | 1.1857 | +0.000000 |
| B0007 | 1 | 1.8911 | 1.9190 | +0.0280 | 1.479 | 1.8911 | +0.000000 |
| B0007 | 25 | 1.8707 | 1.8818 | +0.0112 | 0.597 | 1.8707 | +0.000000 |
| B0007 | 50 | 1.8002 | 1.8163 | +0.0161 | 0.893 | 1.8002 | +0.000000 |
| B0007 | 100 | 1.5703 | 1.5892 | +0.0189 | 1.203 | 1.5703 | +0.000000 |
| B0007 | 168 | 1.4325 | 1.4565 | +0.0241 | 1.682 | 1.4325 | +0.000000 |
| B0018 | 1 | 1.8550 | 1.8684 | +0.0134 | 0.721 | 1.8550 | +0.000004 |
| B0018 | 25 | 1.7492 | 1.7584 | +0.0091 | 0.522 | 1.7492 | +0.000000 |
| B0018 | 50 | 1.6607 | 1.6702 | +0.0095 | 0.572 | 1.6607 | +0.000007 |
| B0018 | 100 | 1.3786 | 1.3969 | +0.0184 | 1.334 | 1.3786 | +0.000015 |
| B0018 | 132 | 1.3411 | 1.3605 | +0.0195 | 1.453 | 1.3411 | +0.000012 |

## Interpretação
1. **Por que a integral "completa" difere da NASA em B0005?** Ela inclui a cauda após a desconexão. A diferença média (≈ 3 mAh) é praticamente o **trecho de rampa do trapézio** entre a última amostra sob carga (≈ 2 A) e a seguinte (≈ 0 A): o método interpola linearmente um degrau de corrente. Esse trecho sozinho explica 92–98% de (Q_completa − Q_sob-carga) (calculado). Em B0005 o salto de ~5,7 → ~2,8 mAh coincide com a mudança de passo de amostragem (~18,7 s → ~9,4 s), coerente com essa explicação (rampa ∝ passo).
2. **Por que a diferença é maior em B0006, B0007 e B0018?** Porque nessas células a descarga seguiu além de 2,7 V, e a NASA contabiliza só até 2,7 V; a integral completa inclui esse trecho extra. A diferença cresce com a profundidade do corte (B0007, 2,2 V, tem o maior ΔQ). Não é erro da NASA: **os dois métodos medem grandezas distintas** (capacidade até 2,7 V vs capacidade até o fim do registro).
3. **Tendência com o envelhecimento:** em B0005 o ΔQ(completa) fica ≈ constante (≈ 2,8 mAh) após a mudança de passo de amostragem. Em B0006, B0007 e B0018 ele **tende a crescer** com o ciclo (por exemplo, B0007 passa de ~16 para ~24 mAh na faixa de amostragem rápida; ver figura). Hipótese (não testada separadamente): com o aumento da resistência interna a tensão atinge 2,7 V mais cedo, deixando mais carga a ser entregue entre 2,7 V e o corte da célula. Há também oscilação ciclo a ciclo ligada ao ponto exato em que a tensão cruza 2,7 V entre amostras. Em termos relativos o erro é pequeno (≤ ~1,7%), mas **não é aleatório**: é um viés de definição.
4. **Cruzamento interpolado:** como a amostragem é de ~9–19 s e a tensão cai rápido no joelho, "primeira amostra ≤ 2,7 V" **ultrapassa** 2,7 V; interpolando exatamente em 2,7 V a capacidade é em média ≈ 3,3–3,5 mAh menor (linha (e)). Ou seja: o valor da NASA contém uma pequena superestimativa de resolução (~0,2%) em relação a "Q exatamente até 2,7 V".

![Capacidade versus ciclo](../figuras/capacidade_vs_ciclo.png)

![Diferença entre capacidades](../figuras/diferenca_capacidades.png)

![Dispersão e resíduos](../figuras/dispersao_capacidade.png)

## Limitações
- A unidade (Ah) é a documentada e é corroborada pela integral (ordem de grandeza e proporcionalidade exata, não é só coincidência de escala).
- Não encontrei o código da NASA; o critério "1ª amostra ≤ 2,7 V, inclusive" é a **regra empírica** que reproduz os dados, não uma regra documentada.
- Os cortes por célula (README original) são consistentes com os dados (tabela de cortes acima). O README não diz **como** a NASA calculou `Capacity` (nem o tratamento da amostra de cruzamento); isso segue sendo inferido dos dados.
- O limiar 0,5 A para "sob carga" é um parâmetro meu (registrado em `scripts/04`).

## Conclusão
`Capacity` ≡ coulomb counting de |`Current_measured`| até a primeira amostra com V ≤ 2,7 V, para as quatro células (validado em B0005/B0006 e confirmado na Etapa 2 em B0007/B0018).

## Referências
NASA PCoE, *Battery Data Set*, README.txt (arquivo original, fornecido pelo autor); data.gov, *Li-ion Battery Aging Datasets* (https://catalog.data.gov/dataset/li-ion-battery-aging-datasets).
