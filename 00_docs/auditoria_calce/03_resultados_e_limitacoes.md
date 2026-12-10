# Resultados e limitações — CALCE SoC

## Resultados reproduzidos da execução atual

### Capacidade de referência C/20

| Célula | Descarga (Ah) | Carga (Ah) |
|---|---:|---:|
| A1-007 | 1,0636 | 1,0601 |
| A1-008 | 1,0879 | 1,0851 |

### Identificação 1RC original

| Célula | Perfil | R0 (mΩ) | R1 (mΩ) | tau (s) | RMSE tensão (mV) |
|---|---|---:|---:|---:|---:|
| A1-007 | DST | 153,89 | 22,35 | 24,29 | 32,59 |
| A1-007 | US06 | 122,25 | 27,39 | 1,00 | 43,01 |
| A1-007 | FUDS | 147,20 | 24,32 | 29,48 | 47,71 |
| A1-008 | DST | 191,31 | 22,44 | 24,29 | 38,40 |
| A1-008 | US06 | 150,40 | 30,10 | 1,00 | 56,95 |
| A1-008 | FUDS | 181,68 | 24,01 | 32,47 | 53,95 |

A banda de erro de 1% é larga em DST e FUDS; US06 seleciona o limite inferior. A identificação original usa polinômio de viés não presente no EKF.

### Histerese

| Célula | Diferença média carga–descarga | Parcela ôhmica estimada |
|---|---:|---:|
| A1-007 | 55,48 mV | 15,39 mV |
| A1-008 | 56,72 mV | 19,13 mV |

### CC × EKF

- CC nominal: RMSE zero por construção.
- SoC inicial -20 pp: EKF reduz o RMSE a aproximadamente 7,7–8,5 pp; CC mantém 20 pp.
- Bias +50 mA: CC cerca de 5,5–5,8 pp; EKF cerca de 6,8–8,0 pp.
- Capacidade -10%: CC cerca de 6,2–6,6 pp; EKF cerca de 9,4–10,6 pp, variando com janela e perfil.

## Limitações

1. Duas células e uma temperatura.
2. Referência integrada, não independente.
3. OCV média não modela histerese.
4. Identificação original inconsistente com a equação do EKF.
5. Parâmetros pouco identificáveis e sem transferência robusta demonstrada.
6. Sensibilidade à reamostragem ainda não quantificada.
7. Covariâncias do EKF não foram identificadas por ruído real de sensores.

## Critério

Executar o notebook complementar no clone local com os quatro Excel presentes. Avaliar CSVs gerados antes de promover parâmetros. Se a validação cruzada não for satisfatória, não substituir os parâmetros do estimador principal.
