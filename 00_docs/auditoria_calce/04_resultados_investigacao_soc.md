# Resultados da investigação corretiva de SoC

**Execução verificada:** notebook `03_models/soc/investigacoes-soc.ipynb`, Python 3.15.0.  
**Estado:** 17/17 células de código executadas, sem saídas de erro.  
**Dados:** CALCE A123, células A1-007/A1-008, 25 °C.

## 1. Síntese

A identificação sem viés polinomial mantém a equação de tensão consistente com a observação do EKF e restringe R0 e R1 a valores não negativos. O ponto central é que o novo ajuste não identifica um valor estável de tau: os mínimos se deslocam para a parte superior da grade e as bandas de 1% são largas.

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



## 8. Investigação explícita de histerese LiFePO4

**Execução:** investigação adicionada à seção 9 de `03_models/soc/investigacoes-soc.ipynb`; resultados consultados nos três CSVs atualizados em `10_results/soc/`.

### 8.1 Correção metodológica da condição inicial

Na primeira execução, a identificação otimizava livremente o estado inicial de histerese (`h0`), enquanto a validação calculava `h0` a partir da tensão de repouso anterior ao perfil. Isso fazia com que identificação e validação não compartilhassem a mesma condição inicial no DST.

A função de identificação foi corrigida: agora `h0` é calculado pela mesma regra de repouso usada na validação e permanece fixo durante a busca de `gamma`, `tau`, `R0` e `R1`. Após essa alteração, os RMSEs de identificação DST e validação DST coincidem nos CSVs, como esperado.

Valores de `h0` usados na identificação:
- A1-007: 0,5923;
- A1-008: 0,6040.

### 8.2 Identificação e identificabilidade

| Célula | Modelo | R0 (mΩ) | R1 (mΩ) | tau (s) | gamma (Ah⁻¹) | h0 | RMSE DST (mV) |
|---|---|---:|---:|---:|---:|---:|---:|
| A1-007 | Rint | 177,05 | — | — | — | — | 47,58 |
| A1-007 | 1RC sem histerese | 159,57 | 83,80 | 1280,01 | — | — | 33,98 |
| A1-007 | 1RC com histerese | 157,86 | 51,57 | 165,74 | 50,00 | 0,592 | 33,34 |
| A1-008 | Rint | 214,76 | — | — | — | — | 52,36 |
| A1-008 | 1RC sem histerese | 197,18 | 91,19 | 1799,61 | — | — | 39,78 |
| A1-008 | 1RC com histerese | 195,32 | 54,10 | 165,74 | 50,00 | 0,604 | 39,22 |

O modelo com histerese apresenta o menor RMSE de identificação DST nas duas células, mas a vantagem sobre o 1RC sem histerese é pequena: 0,63 mV na A1-007 e 0,56 mV na A1-008.

A identificabilidade continua insuficiente:
- `gamma` atingiu o limite superior da grade, 50 Ah⁻¹, nas duas células;
- a banda de parâmetros com erro até 1% acima do mínimo para `gamma` foi 0,755–50 Ah⁻¹ na A1-007 e 0,5468–50 Ah⁻¹ na A1-008;
- a banda correspondente de `tau` foi 50,30–3000 s nas duas células;
- o `tau` ótimo de 165,74 s, portanto, não é um valor pontualmente identificado.

O resultado sugere que o ajuste não consegue separar de forma robusta a dinâmica da histerese da dinâmica RC. O limite superior de `gamma` não deve ser interpretado como propriedade física da célula. A amplitude média H(z) estimada foi de aproximadamente 20,5–21,3 mV, conforme a construção adotada a partir da separação das curvas OCV de carga e descarga. Essa amplitude também depende das aproximações do procedimento, incluindo a compensação ôhmica.

### 8.3 Validação de tensão

RMSE médio nos seis casos (duas células × DST, US06 e FUDS), com parâmetros identificados no DST e sem reajuste de R0, R1, tau ou gamma nos perfis de teste:

| Modelo | RMSE médio (mV) | MAE médio (mV) |
|---|---:|---:|
| Rint | 60,92 | 43,68 |
| 1RC sem histerese | 48,17 | 25,86 |
| 1RC com histerese | 47,76 | 24,78 |

O 1RC com histerese reduz o RMSE médio em apenas 0,41 mV (aprox. 0,85%) em relação ao 1RC sem histerese. A melhoria é pequena, embora ocorra nos seis pares célula/perfil:

| Célula | Perfil | 1RC sem histerese (mV) | 1RC com histerese (mV) |
|---|---|---:|---:|
| A1-007 | DST | 33,98 | 33,34 |
| A1-007 | US06 | 47,59 | 47,13 |
| A1-007 | FUDS | 49,25 | 48,94 |
| A1-008 | DST | 39,78 | 39,22 |
| A1-008 | US06 | 62,41 | 62,11 |
| A1-008 | FUDS | 56,01 | 55,82 |

A histerese melhora ligeiramente a reprodução da tensão para esta implementação e estes dados. A magnitude da melhoria, contudo, é pequena frente à incerteza de identificação de gamma e tau. Não é suficiente para concluir que a estrutura dinâmica proposta representa de forma única o fenômeno físico.

### 8.4 Estimação de SoC

Nos 24 registros (duas células × três perfis × dois estados iniciais × dois modelos), as médias agregadas foram:

| Estimador | MAE médio (pp) | RMSE médio (pp) | Máximo médio (pp) |
|---|---:|---:|---:|
| EKF 1RC sem histerese | 0,454 | 0,472 | 0,963 |
| EKF 1RC com histerese | 0,890 | 0,941 | 1,794 |

O EKF com histerese apresentou RMSE médio aproximadamente 99% maior que o EKF 1RC sem histerese. A tendência desfavorável aparece nos 12 pares de comparação correspondentes aos mesmos célula, perfil e cenário inicial.

Assim, a redução marginal do erro de tensão não se traduziu em melhor estimação de SoC. Na implementação testada, o estado adicional de histerese e sua parametrização prejudicaram a estimação relativa à referência de SoC usada no notebook.

**Limitação essencial:** a referência de SoC CALCE continua sendo integrada por Coulomb Counting a partir da mesma corrente e capacidade de referência, não uma medição independente de SoC. Portanto, os valores acima comparam os estimadores com essa referência operacional e não representam erro absoluto validado de SoC.

### 8.5 Decisão sobre o modelo

1. Manter o **Thevenin 1RC sem histerese como modelo candidato de referência** nesta etapa. Ele oferece desempenho de tensão praticamente igual ao modelo com histerese e desempenho superior na comparação de SoC relativa à referência disponível.
2. Não incorporar o modelo explícito de histerese ao EKF principal neste momento.
3. Não interpretar `gamma = 50 Ah⁻¹` nem `tau = 165,74 s` como parâmetros físicos identificados; ambos estão associados a bandas largas ou limites da grade.
4. Preservar a histerese como fenômeno físico observado e limitação do modelo OCV, mas separar essa constatação da validação da estrutura dinâmica específica implementada.
5. Se a histerese voltar a ser investigada, priorizar ensaios com ciclos controlados de carga/descarga e repouso, dados de corrente e tensão com condições iniciais bem caracterizadas, e validação em células/temperaturas não usadas na identificação.

### 8.6 Artefatos da investigação de histerese

- `10_results/soc/investigacao_histerese_identificacao.csv`
- `10_results/soc/investigacao_histerese_validacao_tensao.csv`
- `10_results/soc/investigacao_histerese_estimacao_soc.csv`

A investigação não alterou o notebook principal `modelagem_bateria_calce_v2.ipynb`, os JSONs de parâmetros do estimador nem os dados originais CALCE.

---

## 9. Consolidação do 1RC e validação independente de SoC

A decisão após a investigação de histerese é manter o **Thevenin 1RC sem histerese como candidato de referência**, sem promover ainda um conjunto único de parâmetros para uso operacional. O modelo com histerese melhorou o RMSE médio de tensão em apenas 0,41 mV (0,85%) frente ao 1RC sem histerese e apresentou desempenho pior na comparação de SoC com a referência operacional disponível. A histerese permanece documentada como limitação física da curva OCV média, não como efeito resolvido pelo modelo atual.

A escolha do 1RC é estrutural e provisória: os valores de tau continuam pouco identificáveis, e os resultados disponíveis cobrem duas células A123 a 25 °C. Rint e CC permanecem como baselines. Não se alteram o EKF principal nem os JSONs de parâmetros nesta etapa.

**A principal lacuna é a ausência de referência independente de SoC.** A referência CALCE usada até aqui é integrada por CC com a mesma corrente e capacidade de referência; por isso, o erro nominal de CC é zero por construção e não se pode afirmar acurácia absoluta nem superioridade geral do EKF. Os arquivos CALCE auditados não contêm uma série independente de SoC instantâneo. As curvas OCV em repouso podem oferecer âncoras exploratórias, mas a histerese e o platô LiFePO4 limitam seu uso como verdade-terreno dinâmica. O conjunto NASA de SoH tampouco deve ser tratado como referência independente de SoC.

O próximo passo experimental é obter uma referência metrológica por cadeia independente: ciclador ou instrumento de referência com corrente calibrada, capacidade utilizável caracterizada separadamente, sincronização e incertezas documentadas. A trajetória de referência ainda será calculada por integração de corrente; portanto, deve ser descrita como referência metrológica por CC, não como medição direta de SoC. Se esse instrumento não estiver disponível, a validação deve permanecer explicitamente relativa à referência operacional atual.

O protocolo, métricas, regras contra vazamento de informação e ações estão detalhados em [05_plano_validacao_independente_soc.md](05_plano_validacao_independente_soc.md). Nenhuma nova execução experimental foi realizada nesta etapa.
