# Consolidação atualizada de modelagem e estimação de SoC — CALCE A123

**Data:** 11/12/2026  
**Fonte canônica:** `03_models/soc/SoC_Consolidação.ipynb`  
**Células:** A1-007 e A1-008 · **Temperatura:** 25 °C · **Perfis:** DST, US06 e FUDS

Este documento registra a revisão mais recente dos resultados de SoC e substitui, para fins de apresentação e síntese do PF1, os números anteriores de modelagem/estimação. A investigação anterior permanece no histórico, mas o notebook `SoC_Consolidação.ipynb` é a fonte de verdade para os resultados consolidados.

---

## 1. Decisões metodológicas consolidadas

- A identificação principal do 1RC não inclui polinômio de viés na equação de observação.
- (R_0) e (R_1) são restringidos a valores não negativos.
- A grade de (	au) foi estendida de 1 a 3000 s.
- Os parâmetros principais são identificados no perfil DST de cada célula.
- A avaliação de previsão de tensão aplica os parâmetros DST aos perfis DST, US06 e FUDS da mesma célula, sem reajuste no perfil de teste.
- CC permanece baseline.
- EKF [SoC, (V_1)] permanece comparativo experimental.
- A forma de Joseph é mantida por robustez numérica, não por ganho de acurácia.
- Histerese dinâmica não foi incluída no EKF principal.

## 2. Identificação do modelo 1RC

O modelo de observação é:

[
V_t=OCV(z)-R_0I-V_1,
qquad
V_1=R_1 f(	au),
]

com (R_0,R_1\geq0). Os parâmetros identificados no DST foram:

| Célula | (R_0) (mΩ) | (R_1) (mΩ) | (	au) ótimo (s) | Banda de 1% para (	au) (s) |
|---|---:|---:|---:|---:|
| A1-007 | 159,571 | 83,797 | 1280,014 | 139,784–3000 |
| A1-008 | 197,180 | 91,189 | 1799,606 | 117,890–3000 |

**Interpretação:** os mínimos estão no interior da grade estendida, mas a banda de 1% alcança o limite superior de 3000 s. O parâmetro (	au) continua pouco identificável. Não se deve interpretar o valor ótimo como constante de tempo física precisamente determinada. O ramo RC pode absorver fenômenos lentos não separados pelo modelo, inclusive efeitos associados à histerese.

## 3. Previsão de tensão: 1RC versus Rint

Parâmetros identificados somente no DST de cada célula, sem reajuste nos perfis de teste:

| Célula | Perfil | RMSE 1RC (mV) | RMSE Rint (mV) | Redução (mV) |
|---|---|---:|---:|---:|
| A1-007 | DST | 33,98 | 47,58 | 13,60 |
| A1-007 | US06 | 47,59 | 61,78 | 14,19 |
| A1-007 | FUDS | 49,25 | 61,94 | 12,70 |
| A1-008 | DST | 39,78 | 52,36 | 12,58 |
| A1-008 | US06 | 62,41 | 73,99 | 11,58 |
| A1-008 | FUDS | 56,01 | 67,85 | 11,84 |
| **Média** | — | **48,17** | **60,92** | **12,75** |

A redução média do RMSE foi de aproximadamente **20,9%**. O 1RC apresentou RMSE menor nos seis casos. Isso justifica manter a estrutura 1RC como candidata para previsão de tensão nas condições avaliadas. Não comprova validade física dos parâmetros, generalização para outras células/temperaturas ou ganho absoluto de SoC.

## 4. Comparação CC × EKF — tabela definitiva PF1-D4

A tabela abaixo usa a janela (t\geq600\,s). As perturbações são aplicadas somente às entradas dos estimadores; a referência (SoC_{ref}) permanece sem perturbação. Os parâmetros do 1RC vêm do DST da própria célula.

### 4.1 Resultados por célula e perfil

RMSE de SoC em pontos percentuais:

| Célula/perfil | Cenário | CC | EKF (V_1(0)=0) | EKF (V_1(0)) medido |
|---|---|---:|---:|---:|
| A1-007 DST | Q −10% | 6,54 | 5,71 | 5,76 |
| A1-007 DST | SoC0 −20 pp | 20,00 | 0,69 | 20,27 |
| A1-007 DST | bias +50 mA | 5,81 | 4,86 | 4,92 |
| A1-007 DST | nominal | 0,00 | 0,56 | 0,58 |
| A1-007 FUDS | Q −10% | 6,49 | 5,68 | 5,70 |
| A1-007 FUDS | SoC0 −20 pp | 20,00 | 0,62 | 18,27 |
| A1-007 FUDS | bias +50 mA | 5,82 | 5,04 | 5,08 |
| A1-007 FUDS | nominal | 0,00 | 0,57 | 0,57 |
| A1-007 US06 | Q −10% | 6,49 | 5,70 | 5,73 |
| A1-007 US06 | SoC0 −20 pp | 20,00 | 0,75 | 32,89 |
| A1-007 US06 | bias +50 mA | 5,50 | 4,92 | 4,98 |
| A1-007 US06 | nominal | 0,00 | 0,55 | 0,58 |
| A1-008 DST | Q −10% | 6,45 | 6,03 | 6,06 |
| A1-008 DST | SoC0 −20 pp | 20,00 | 0,61 | 26,87 |
| A1-008 DST | bias +50 mA | 5,73 | 5,40 | 5,47 |
| A1-008 DST | nominal | 0,00 | 0,56 | 0,56 |
| A1-008 FUDS | Q −10% | 6,50 | 5,51 | 5,53 |
| A1-008 FUDS | SoC0 −20 pp | 20,00 | 0,55 | 20,71 |
| A1-008 FUDS | bias +50 mA | 5,84 | 4,94 | 4,98 |
| A1-008 FUDS | nominal | 0,00 | 0,40 | 0,41 |
| A1-008 US06 | Q −10% | 6,55 | 5,89 | 5,94 |
| A1-008 US06 | SoC0 −20 pp | 20,00 | 0,87 | 51,46 |
| A1-008 US06 | bias +50 mA | 5,53 | 5,16 | 5,23 |
| A1-008 US06 | nominal | 0,00 | 0,63 | 0,68 |

### 4.2 Médias dos seis conjuntos

| Cenário | CC (pp) | EKF (V_1(0)=0) (pp) | Interpretação |
|---|---:|---:|---|
| Nominal | 0,00 | 0,55 | CC é zero por construção da referência; EKF tem desacordo residual |
| SoC0 −20 pp | 20,00 | 0,68 | EKF corrige grande parte do erro inicial nesta configuração |
| Bias +50 mA | 5,71 | 5,05 | melhora média modesta |
| Q −10% | 6,50 | 5,75 | melhora média modesta |

A inicialização (V_1(0)) calculada pela tensão medida é sensível ao erro inicial de SoC, pois usa (OCV(\hat z_0)). No cenário SoC0 −20 pp, o RMSE chegou a 51,46 pp em A1-008/US06. Portanto, não é a configuração recomendada sem uma estratégia adicional para desacoplar os erros de SoC e polarização.

### 4.3 Interpretação correta

- No nominal, CC apresenta RMSE zero porque a referência operacional é construída por CC com a mesma corrente/capacidade e SoC inicial assumido. Isso não representa acurácia absoluta.
- Com erro inicial de SoC, EKF (V_1(0)=0) corrige a maior parte da diferença nos seis casos testados.
- Com bias +50 mA e capacidade −10%, EKF apresenta melhora média modesta em relação ao CC nos seis casos apresentados.
- Os resultados são específicos às células, temperatura, perfis, parâmetros e sintonia testados.
- A referência não é ground truth independente; os resultados devem ser chamados de erro relativo à referência operacional CALCE.

## 5. Por que o EKF antigo apresentava erro nominal alto?

A identificação anterior incluía um polinômio de viés (b_0+b_1z+b_2z^2), que não fazia parte da equação de observação usada pelo EKF. Esse viés absorvia parte da diferença entre OCV média e tensão sob carga e deslocava artificialmente (	au) para valores curtos. O filtro tentava compensar a inconsistência atribuindo o erro a SoC.

A identificação consistente removeu esse polinômio e impôs (R_0,R_1\geq0). No resultado anterior com viés, o RMSE nominal do EKF ficava aproximadamente entre 7,66 e 8,25 pp. Na consolidação nova com (V_1(0)=0), o RMSE nominal fica entre 0,40 e 0,63 pp. Essa comparação documenta a correção de consistência entre identificação e equação do EKF.

## 6. Histerese e forma de Joseph

A separação média carga–descarga de OCV foi 55,48 mV em A1-007 e 56,72 mV em A1-008. O modelo dinâmico de histerese melhorou a previsão de tensão apenas marginalmente (aproximadamente 0,2–0,6 mV), mas piorou o RMSE de SoC:
- nominal: 0,77 pp com histerese contra 0,36 pp sem histerese;
- SoC inicial −20 pp: 1,11 pp com histerese contra 0,58 pp sem histerese.

Decisão: não incluir estado dinâmico de histerese no EKF de referência desta etapa. A forma de Joseph foi mantida por estabilidade numérica; nos testes comparados, não alterou materialmente as trajetórias.

## 7. Conclusões e limites

1. O 1RC reduz o RMSE de previsão de tensão frente ao Rint nos seis casos CALCE avaliados.
2. A constante (	au) permanece pouco identificável; os parâmetros não são universais nem validados fisicamente.
3. O EKF com (V_1(0)=0) é um candidato comparativo promissor sob erro inicial e algumas perturbações, mas não é declarado superior em qualquer condição.
4. CC é baseline necessário e sua referência CALCE não é independente.
5. Histerese é relevante para LiFePO₄, mas a implementação testada não justificou a complexidade adicional.
6. A validação física exige instrumentação caracterizada, identificação na célula escolhida e referência independente/metrologicamente caracterizada.

**Decisão para a PoC:** CC obrigatório; 1RC como candidato de modelo; EKF [SoC, (V_1)] experimental com (V_1(0)=0) como hipótese inicial; sem estado dinâmico de histerese na primeira versão.

## 8. Rastreabilidade

- Notebook canônico: `03_models/soc/SoC_Consolidação.ipynb`
- Auditoria CALCE: `00_docs/auditoria_calce/`
- Especificação da PoC: `00_docs/especificacao_poc/01_especificacao_poc_pf1.md`
- Avaliação integrada: `00_docs/avaliacao_integrada_pf1.md`
- Relatório final: `00_docs/relatorio_final_pf1.md`
