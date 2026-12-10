# Auditoria dos dados CALCE A123 — SoC

**Data:** dezembro de 2026. **Fonte:** arquivos em `02_data/CALCE_A123/` e saídas executadas do notebook SoC.

## 1. Inventário

| Grupo | Arquivo | Tamanho |
|---|---|---:|
| OCV | `OCV25-20120905/A1-007-OCV-25-20120905.xlsx` | 7.139.689 bytes |
| OCV | `OCV25-20120905/A1-008-OCV-25-20120905.xlsx` | 7.276.549 bytes |
| Dinâmico | `DST-US06-FUDS-25/A1-007-DST-US06-FUDS-25-20120827.xlsx` | 7.209.207 bytes |
| Dinâmico | `DST-US06-FUDS-25/A1-008-DST-US06-FUDS-25-20120827.xlsx` | 7.382.985 bytes |

Quatro arquivos Excel, duas células (A1-007/A1-008), ensaios OCV a 25 °C e perfis DST, US06 e FUDS. Duas células e uma temperatura não representam a população de células.

## 2. Seleção de abas

O notebook seleciona a aba com maior número de linhas que contém as colunas requeridas. Foram selecionadas `Channel_1-006` para A1-007 e `Channel_1-005` para A1-008. É uma heurística: maior número de linhas não garante, isoladamente, que a aba seja o canal experimental correto. Abas alternativas devem ser inspecionadas quando houver mudança nos arquivos.

## 3. Perfis dinâmicos

| Célula | Perfil | Amostras | dt mediano (s) | Duração (h) | I máx. (A) | I mín. (A) |
|---|---|---:|---:|---:|---:|---:|
| A1-007 | DST | 7352 | 1,004921 | 2,0520 | 3,849 | -1,925 |
| A1-007 | US06 | 6952 | 1,004155 | 1,9389 | 3,846 | -0,827 |
| A1-007 | FUDS | 7399 | 1,000150 | 2,0553 | 3,849 | -2,061 |
| A1-008 | DST | 7425 | 1,004826 | 2,0722 | 3,850 | -1,925 |
| A1-008 | US06 | 7155 | 1,004063 | 1,9953 | 3,846 | -0,827 |
| A1-008 | FUDS | 7605 | 1,000123 | 2,1125 | 3,850 | -2,061 |

A amostragem é próxima de 1 s, mas não uniforme. Os perfis foram reamostrados quando a dispersão do intervalo excedeu 0,1% do intervalo mediano. A corrente usa retenção do valor anterior (ZOH); tensão usa interpolação linear. O sinal original foi invertido (fator -1) nos seis perfis. A correlação usada na heurística de sinal ficou entre 0,999782 e 0,999970, evidência empírica forte para esses arquivos.

**Limitação:** reamostragem pode alterar degraus rápidos e afetar R0 e a dinâmica RC. A influência de ZOH/interpolação precisa ser testada antes de usar parâmetros em firmware.

## 4. OCV a baixa corrente

O notebook identifica trechos entre 10 e 200 mA e seleciona o trecho de maior capacidade para cada sentido. A corrente média dos trechos escolhidos foi aproximadamente 50 mA.

| Célula | Descarga (Ah) | Carga (Ah) | Nominal (Ah) |
|---|---:|---:|---:|
| A1-007 | 1,0636 | 1,0601 | 1,1 |
| A1-008 | 1,0879 | 1,0851 | 1,1 |

A capacidade de descarga lenta é usada como Qref operacional; não é capacidade de catálogo nem verdade independente de SoC.

## 5. SoC inicial e referência

A referência é integrada por Coulomb Counting, com SoC0=1 e Qref do ensaio lento. A tensão de repouso antes dos perfis foi aproximadamente 3,568–3,569 V, e a inversão da OCV também retornou SoC inicial próximo de 1.

**Limitação fundamental:** nos arquivos auditados não há série independente de SoC verdadeiro para DST, US06 e FUDS. A referência depende da hipótese de carga completa e capacidade conhecida. A comparação nominal CC versus essa referência é circular.

## 6. Integridade e limitações

- Quatro arquivos esperados estão versionados e correspondem aos padrões do notebook.
- As duas células têm os três perfis.
- Dados a 25 °C; não extrapolar parâmetros termicamente.
- Duas células não sustentam inferência populacional.
- A auditoria não é validação metrológica dos sensores ou do protocolo original.
- Manter dados originais imutáveis; derivados em `10_results/soc/`.

## 7. Conclusão

Os dados são adequados para caracterização preliminar de OCV, identificação exploratória de ECM e comparação de algoritmos sob referência integrada. Não permitem declarar acurácia absoluta de SoC.
