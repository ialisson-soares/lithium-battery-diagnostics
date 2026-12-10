# Resultados da investigação corretiva de SoC

**Execução verificada:** notebook `03_models/soc/investigacoes-soc.ipynb`, Python 3.15.0.  
**Estado:** 17/17 células de código executadas, sem saídas de erro.  
**Dados:** CALCE A123, células A1-007/A1-008, 25 °C.

## 1. Síntese

A identificação sem viés polinomial mantém a equação de tensão consistente com a observação do EKF e restringe R0 e R1 a valores não negativos. O erro de tensão é maior do que o ajuste original em alguns casos? O ponto central, porém, é que o novo ajuste não identifica um valor estável de tau: os mínimos se deslocam para a parte superior da grade e as bandas de 1% são largas.

A validação DST → US06/FUDS mostra que o ramo RC reduz o RMSE de tensão em relação ao Rint, com parâmetros obtidos no DST e sem reajuste nos demais perfis. Isso sustenta o uso do 1RC como candidato para melhorar a previsão de tensão, mas não valida tau como parâmetro físico nem comprova ganho de acurácia de SoC.

## 2. Identificação consistente com a equação do EKF

| Célula | Perfil | R0 (mΩ) | R1 (mΩ) | tau ótimo (s) | Banda tau 1% (s) | RMSE (mV) |
|---|---|---:|---:|---:|---:|---:|
| A1-007 | DST | 159,18 | 74,44 | 247,26 | 114,10–300 | 34,08 |
| A1-007 | US06 | 139,83 | 96,47 | 300,00 | 70,36–300 | 45,50 |
| A1-007 | FUDS | 149,72 | 85,37 | 300,00 | 114,10–300 | 48,72 |
| A1-008 | DST | 196,54 | 75,65 | 247,26 | 103,58–300 | 39,91 |
| A1-008 | US06 | 169,54 | 99,35 | 300,00 | 57,99–300 | 59,19 |
| A1-008 | FUDS | 184,26 | 86,26 | 300,00 | 103,58–300 | 55,19 |

### Interpretação

- Em DST, o ótimo fica em aproximadamente 247 s, mas a banda aceitável começa acima de 100 s e chega ao limite de 300 s.
- Em US06 e FUDS, o ótimo atinge o limite superior de 300 s.
- As bandas de 1% abrangem dezenas ou centenas de segundos. Logo, a grade não contém informação suficiente para distinguir um tau pontual.
- Os R1 estimados (74–99 mΩ) são muito maiores que os 22–30 mΩ da identificação original. A remoção do polinômio redistribui o erro anteriormente absorvido pelo viés entre R0, R1 e tau.
- O número de condição de H (aprox. 2,41–2,58) não indica colinearidade numérica severa entre as duas colunas escaladas do ajuste, mas isso não resolve a falta de curvatura/informação da função objetivo em tau.

**Hipótese física a investigar:** o ramo RC de tau longo pode estar absorvendo parte da histerese, da deriva da curva OCV ou de outros efeitos lentos não representados. Como a diferença média carga–descarga medida anteriormente era de aproximadamente 55–57 mV, não é correto interpretar automaticamente esse ramo como polarização eletroquímica pura.

## 3. Transferência DST → US06/FUDS sem reajuste

Parâmetros ajustados somente no DST foram aplicados aos três perfis da mesma célula. A comparação Rint usa o mesmo R0 do ajuste DST; o 1RC acrescenta o ramo R1/tau.

| Célula | Perfil de teste | RMSE 1RC (mV) | RMSE Rint (mV) | Redução (mV) |
|---|---|---:|---:|---:|
| A1-007 | DST | 34,08 | 51,13 | 17,05 |
| A1-007 | US06 | 47,78 | 62,76 | 14,98 |
| A1-007 | FUDS | 49,57 | 62,01 | 12,45 |
| A1-008 | DST | 39,91 | 55,71 | 15,80 |
| A1-008 | US06 | 62,59 | 73,38 | 10,79 |
| A1-008 | FUDS | 56,47 | 66,99 | 10,52 |

A redução média foi de aproximadamente 13,60 mV (21,9% do RMSE médio do Rint). Nos seis casos o RMSE de tensão do 1RC foi menor.

**O que isso demonstra:** o ramo RC melhora a previsão de tensão nesses perfis e células, inclusive fora do perfil de identificação.

**O que não demonstra:** que tau esteja identificado fisicamente, que os parâmetros generalizem para outras células/temperaturas, ou que o EKF tenha menor erro de SoC. Os seis casos ainda compartilham célula, temperatura, curva OCV e referência integrada.

## 4. Atualização de covariância de Joseph

A comparação da atualização original com a forma de Joseph produziu trajetórias de SoC numericamente idênticas (diferença máxima abaixo de aproximadamente 2×10⁻¹³ ponto percentual nos casos testados). Os RMSEs também foram iguais, na faixa de aproximadamente 7,66–8,26 pp.

Os autovalores mínimos finais da covariância ficaram positivos, entre aproximadamente 5,63×10⁻⁸ e 9,34×10⁻⁸. Portanto, para esses ensaios, não há evidência de que a atualização simplificada da covariância fosse a causa dos erros de SoC. A forma de Joseph pode ser mantida por robustez numérica, mas não deve ser apresentada como correção de acurácia.

## 5. Diagnóstico atualizado

| Questão | Evidência | Decisão |
|---|---|---|
| Viés polinomial na identificação | Não fazia parte da equação do EKF | Remover do fluxo de identificação candidato |
| R0/R1 não físicos | Novo ajuste restringe ambos a valores não negativos | Restrição mantida |
| Tau pouco identificável | Ótimos no limite superior e bandas largas | Não reportar tau pontual como parâmetro validado |
| Ramo RC melhora tensão | Redução de RMSE nos seis casos | Manter 1RC como candidato |
| Histerese | Diferença carga–descarga de 55–57 mV | Investigar explicitamente antes de interpretar R1/tau |
| Covariância EKF | Joseph não alterou trajetórias | Não é causa principal dos erros observados |
| Acurácia absoluta de SoC | Referência baseada em CC com mesma corrente/Q | Não alegar acurácia absoluta nem superioridade do EKF |

## 6. Próximas correções recomendadas

1. **Não substituir ainda os JSONs de parâmetros nem os parâmetros do EKF principal.** O novo ajuste ainda não fornece tau confiável.
2. Ampliar a investigação de identificabilidade com grade de tau maior que 300 s, sem assumir que um ótimo no novo limite será automaticamente físico.
3. Separar a identificação de R0 (resposta imediata a degraus) da dinâmica lenta, usando segmentos de repouso/relaxação e verificando se a duração desses segmentos suporta a estimação.
4. Avaliar um modelo explícito de histerese para LiFePO4. Comparar 1RC sem histerese e 1RC com histerese em dados não usados no ajuste.
5. Validar parâmetros em outra célula e temperatura antes de considerá-los transferíveis.
6. Obter uma referência independente de SoC ou caracterizar a incerteza da referência CC. Sem isso, a avaliação de SoC permanece relativa à referência integrada.

## 7. Artefatos da execução

- `10_results/soc/investigacoes_identificacao_consistente.csv`
- `10_results/soc/investigacoes_validacao_cruzada.csv`
- `10_results/soc/investigacoes_ekf_joseph.csv`
- `10_results/soc/manifesto_investigacoes_soc.json`

Notebook executado: [investigacoes-soc.ipynb](../../03_models/soc/investigacoes-soc.ipynb).

Os arquivos originais CALCE, o notebook principal e os JSONs de parâmetros do estimador não foram alterados por esta análise.
