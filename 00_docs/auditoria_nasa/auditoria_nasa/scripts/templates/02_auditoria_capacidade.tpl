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

@T6@

O erro máximo em módulo é da ordem de 10⁻⁵ Ah nas 636 descargas (tabela abaixo, linha "até 1ª amostra ≤ 2,7 V"). Isso vale também para B0006, B0007 e B0018, cujas descargas **continuaram** abaixo de 2,7 V até seus cortes próprios. A definição "até 2,7 V" da documentação é, portanto, confirmada nos dados.

### Estatísticas de erro por variante de integração (ΔQ = Q_int − Q_NASA)
**(a) Descarga completa, |I_meas|, todas as amostras** (definição do prompt):
@S_Q_abs_full@

**(b) Descarga completa com corrente com sinal físico (−I_meas):**
@S_Q_sgn_full@

**(c) Só período sob carga (até a última amostra com |I| > 0,5 A):**
@S_Q_load@

**(d) Até a 1ª amostra com V ≤ 2,7 V, inclusive — réplica da definição NASA:**
@S_Q_V27_incl@

**(e) Até 2,7 V com cruzamento interpolado linearmente (capacidade padronizada):**
@S_Q_V27_interp@

**(f) Até 2,5 V interpolado** (n menor: só onde a descarga chegou a 2,5 V; em B0005 só 5 ciclos):
@S_Q_V25_interp@

**(g) Diagnóstico: |Current_load|:**
@S_Q_abs_Iload@

### Amostra de ciclos (tabela completa: `dados_processados/capacidade_integrada.csv`)
@T3@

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
