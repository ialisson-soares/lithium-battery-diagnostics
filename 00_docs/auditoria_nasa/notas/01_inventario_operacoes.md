# 01 — Inventário das operações

## Objetivo
Descrever a estrutura dos arquivos `.mat` originais e inventariar todas as operações (carga, descarga, impedância), preservando a ordem original.

## Fonte dos dados
`B0005.mat`, `B0006.mat`, `B0007.mat`, `B0018.mat` (NASA PCoE, arquivos originais enviados; lidos com `scipy.io.loadmat`, sem alteração). Cabeçalho dos arquivos: MATLAB v5, criados em 01/10/2008. Cálculos em `scripts/01` e `scripts/02`; tabela completa em `dados_processados/inventario_operacoes.csv` (1 linha por operação, na ordem original).

## Estrutura MATLAB (CALCULADO)
Variável raiz com o nome da célula → struct com **um único campo**, `cycle` (1×N). Cada elemento de `cycle` tem 4 campos: `type`, `ambient_temperature`, `time` e `data`. O campo `time` é um *date vector* `[ano mês dia hora min seg]` (início da operação), **não** um vetor de amostras.

| Tipo | Campos de `data` (todos vetores 1×n, salvo indicação) |
|---|---|
| `charge` | `Voltage_measured`, `Current_measured`, `Temperature_measured`, `Current_charge`, `Voltage_charge`, `Time` |
| `discharge` | `Voltage_measured`, `Current_measured`, `Temperature_measured`, `Current_load`, `Voltage_load`, `Time`, **`Capacity` (escalar 1×1)** |
| `impedance` | `Sense_current`, `Battery_current`, `Current_ratio` (complexos 1×48), `Battery_impedance` (complexo 48×1), `Rectified_Impedance` (complexo **39×1**), `Re`, `Rct` (escalares 1×1) |

- `Capacity` existe **somente** em operações `discharge`, como escalar por descarga.
- `Re` e `Rct` existem **somente** em `impedance`, como escalares por medição.
- Comparação explícita entre arquivos: as assinaturas (nomes de campos por tipo) são **idênticas nas quatro células**, mas o conteúdo não é: B0018 tem 319 operações contra 616 nas demais. A estrutura de B0005 e B0006 foi inspecionada em detalhe (`dados_processados/inspecao_estrutura_B0005_B0006.txt`) antes da expansão; B0007 e B0018 foram então validadas pela mesma checagem de assinaturas.

## Resumo quantitativo (CALCULADO)
| Indicador | B0005 | B0006 | B0007 | B0018 |
|---|---:|---:|---:|---:|
| Total de operações | 616 | 616 | 616 | 319 |
| Operações de carga | 170 | 170 | 170 | 134 |
| Operações de descarga | 168 | 168 | 168 | 132 |
| Operações de impedância | 278 | 278 | 278 | 53 |
| Ciclos de descarga identificados | 168 | 168 | 168 | 132 |
| Temperaturas ambiente observadas (°C) | 24 | 24 | 24 | 24 |
| Operações incompletas (carga < 600 s) | 1 | 1 | 1 | 0 |

Notas: "operação incompleta" aqui é um critério operacional meu (carga com duração < 600 s); outros problemas estão em `04_consistencia_dados.md`. A temperatura ambiente (`ambient_temperature`) é 24 °C em todas as operações das quatro células.

## Organização e calendário
- **Índice da operação ≠ ciclo.** `op_idx` é a posição no vetor `cycle`. Neste trabalho, o "ciclo de descarga" (`ciclo_desc`) é a contagem das operações `discharge` (1, 2, …). Esse critério é uma convenção minha: o arquivo não traz número de ciclo.
- A sequência é majoritariamente `C D C D …`, com **2 pares de cargas consecutivas (`CC`)** em B0005, B0006 e B0007 e 1 em B0018. Não há `DD`.
- **B0005, B0006 e B0007:** a 1ª medição de impedância está na posição 40 (após 19 descargas); depois ocorrem 278 medições. **B0018:** impedância desde a posição 1, mas apenas 53 medições.
- Os `time` das 616 operações de **B0005, B0006 e B0007 são idênticos** (as células foram ciclados em paralelo, hipótese compatível com o testbed de 4 canais descrito pela NASA). B0018 tem calendário próprio. A ordem cronológica é monotônica nas quatro células, sem timestamps duplicados.
- Duração das descargas: 179–371 amostras em B0005–B0007 e 200–366 em B0018 (campo `n_amostras` no CSV).

## Limitações
- O arquivo não informa o critério de numeração de ciclos; o aqui adotado é convencional.
- Datas/horas não foram verificadas contra nenhum registro externo.

## Referências
NASA PCoE, *Battery Data Set*, README.txt (original, fornecido pelo autor), que confirma a estrutura de campos descrita acima; *Li-ion Battery Aging Datasets* (DASHlink, https://c3.ndc.nasa.gov/dashlink/resources/133/; catálogo https://catalog.data.gov/dataset/li-ion-battery-aging-datasets).
