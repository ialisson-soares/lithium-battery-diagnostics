# 06 — Respostas às perguntas do prompt (seção 13)

Todos os números abaixo foram calculados dos `.mat` originais (ver notas 01–05 para método, tabelas completas e limitações). Rótulos: **[CALCULADO]**, **[DOCUMENTADO]** (README original da NASA), **[HIPÓTESE]**.

## 1. Quantas operações existem em cada célula e como estão organizadas? [CALCULADO]

| Indicador | B0005 | B0006 | B0007 | B0018 |
|---|---:|---:|---:|---:|
| Total de operações | 616 | 616 | 616 | 319 |
| Operações de carga | 170 | 170 | 170 | 134 |
| Operações de descarga | 168 | 168 | 168 | 132 |
| Operações de impedância | 278 | 278 | 278 | 53 |
| Ciclos de descarga identificados | 168 | 168 | 168 | 132 |
| Temperaturas ambiente observadas (°C) | 24 | 24 | 24 | 24 |
| Operações incompletas (carga < 600 s) | 1 | 1 | 1 | 0 |

Cada `.mat` contém uma struct com o campo `cycle`; cada operação tem `type`, `ambient_temperature` (24 °C em todas), `time` (date vector de início) e `data`. A sequência é majoritariamente carga→descarga, com medições de impedância intercaladas (B0005–B0007 só a partir de 19 descargas; B0018 com apenas 53). Detalhes: `01_inventario_operacoes.md`.

## 2. Como a NASA define a capacidade do dataset? [DOCUMENTADO + CALCULADO]
O README define `Capacity` como a capacidade (Ah) "para descarga até 2,7 V", um escalar por descarga. Nos dados, ela equivale à integral trapezoidal de |`Current_measured`| desde a 1ª amostra até a primeira amostra com V ≤ 2,7 V, inclusive e sem interpolação. A regra de cálculo em si não está documentada; foi inferida dos dados.

## 3. A integral reproduz o campo `Capacity`? [CALCULADO]
**Sim, com a definição acima:** erro máximo ≤ 5×10⁻⁵ Ah nas 636 descargas (B0005: 168; B0006: 168; B0007: 168; B0018: 132). **Não**, se a integral cobre toda a descarga registrada:

| Integral | B0005 | B0006 | B0007 | B0018 |
|---|---:|---:|---:|---:|
| Descarga completa, erro relativo médio (%) | 0,21 | 0,94 | 1,33 | 0,90 |
| Até 1ª amostra ≤ 2,7 V, erro relativo médio (%) | 0,000 | 0,000 | 0,000 | 0,000 |

## 4. Que diferenças decorrem de limites de tensão, protocolos ou extração? [CALCULADO]
- **Limite de tensão/protocolo:** B0006, B0007 e B0018 foram descarregadas além de 2,7 V (cortes 2,5, 2,2 e 2,5 V), e a integral completa inclui esse trecho extra; por isso o erro é maior neles.
- **Método numérico:** em B0005 (corte = 2,7 V) a diferença (~3 mAh) é praticamente a rampa do trapézio na desconexão da carga (explica 92–98% do resíduo).
- **Extração:** nenhum erro de extração evidente (inventário consistente, tempo monotônico, 0 duplicatas). `Current_load` tem sinal inconsistente entre descargas e foi evitada.
- Detalhes: `02_auditoria_capacidade.md`.

## 5. Como Re e Rct evoluem durante o envelhecimento? [CALCULADO]
Em B0005, B0006 e B0007 ambos sobem, ≈ +11 a +18 mΩ por 100 ciclos (regressão linear); em B0018 Re sobe pouco (+3) e Rct fica estável. A dispersão entre medições consecutivas é grande, então a tendência deve ser lida por regressão. Segundo o README, Re e Rct são resistências **estimadas** (eletrólito e transferência de carga), cujo método de estimação não é descrito. Detalhes: `03_auditoria_impedancia.md`.

## 6. Qual capacidade representa melhor a referência experimental de SoH? [julgamento fundamentado nos cálculos]
Usar a **`Capacity` NASA** como capacidade (limite comum de 2,7 V entre células, reproduzível) e **Q_ref = capacidade inicial medida** de cada célula, e não os 2 Ah nominais (a capacidade inicial vai de 92,8% a 101,8% do nominal). Não escolhi pelo menor erro numérico. Detalhes e comparação das 4 alternativas: `05_recomendacao_soh.md`.

## 7. Qual metodologia pode ser reproduzida na bancada de baixo custo? [recomendação]
Coulomb counting de |I| (trapézio) em descarga CC até um limite de tensão fixo (2,7 V sugerido), com o **cruzamento interpolado exatamente no limite**, temperatura registrada e Q_ref medida no mesmo protocolo. Reproduz a `Capacity` NASA a menos de ≈ 0,2% (resolução de amostragem) e não depende da taxa de amostragem. Verificações ainda necessárias (exatidão do sensor de corrente, robustez de Q_ref, efeito do passo de amostragem etc.): `05_recomendacao_soh.md`.
