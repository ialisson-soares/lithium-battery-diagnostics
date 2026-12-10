# Plano de consolidação do modelo 1RC e validação independente de SoC

**Status:** planejamento metodológico; ainda não há nova execução experimental nem referência independente disponível nos dados CALCE auditados.

## 1. Objetivo e decisão de modelagem

Consolidar o modelo equivalente de Thévenin de primeira ordem (1RC) como **candidato de referência** para a etapa atual do projeto, sem classificá-lo como modelo definitivamente validado. O estimador de SoC permanece baseado em Coulomb Counting (CC) como baseline e EKF com estado [SoC, V1] como candidato de estimação.

A escolha é estrutural, não uma aprovação de um conjunto único de parâmetros. Os valores de R0, R1 e tau ainda dependem do perfil e do procedimento de identificação; em particular, tau apresenta bandas largas e/ou ótimos nos limites das grades investigadas. Portanto:

- não promover os parâmetros experimentais atuais para os JSONs operacionais;
- não declarar tau fisicamente identificado;
- não adicionar estado dinâmico de histerese ao EKF principal;
- manter Rint como baseline de complexidade e CC como baseline de estimação;
- avaliar qualquer ajuste futuro por validação fora da amostra, e não apenas pelo erro de identificação.

## 2. Fundamentação da escolha do 1RC sem histerese

Nos dados CALCE A123 auditados (A1-007 e A1-008, 25 °C), o 1RC reduziu o erro de previsão de tensão em relação ao Rint. Na investigação com parâmetros identificados no DST e transferidos sem reajuste, o RMSE médio foi 48,17 mV para 1RC sem histerese, contra 60,92 mV para Rint.

A implementação dinâmica explícita de histerese reduziu o RMSE médio de tensão em apenas 0,41 mV (0,85%) em relação ao 1RC sem histerese, mas apresentou RMSE médio de SoC de 0,941 pp, contra 0,472 pp para o EKF 1RC sem histerese, sempre em relação à referência operacional CC disponível. Além disso, gamma atingiu o limite superior da grade e as bandas de identificabilidade de gamma e tau foram largas.

A decisão é, portanto, manter o 1RC sem histerese como candidato mais parcimonioso. Isso não significa que a histerese seja desprezível: a separação observada entre as curvas OCV de carga e descarga é da ordem de 55–57 mV. Significa apenas que a implementação dinâmica testada não demonstrou ganho suficiente para justificar sua incorporação ao EKF.

## 3. Limitações que devem permanecer explícitas

1. **Histerese:** a curva OCV média de carga e descarga não representa integralmente a dependência do estado de carga com o histórico de corrente. A tensão terminal pode, portanto, conter erro estrutural não explicado pelo 1RC.
2. **Identificabilidade:** tau varia conforme o perfil e apresenta bandas largas ou ótimo no limite da grade. R1 e tau podem absorver efeitos lentos não separados pela estrutura atual; não devem ser interpretados isoladamente como propriedades físicas inequívocas.
3. **Referência de SoC:** a referência CALCE utilizada até aqui é obtida por integração da mesma corrente e capacidade de referência. O erro nominal de CC é zero por construção. Essa referência não permite demonstrar acurácia absoluta nem superioridade geral do EKF.
4. **Representatividade:** a auditoria considera duas células A123 e uma temperatura (25 °C). Não sustenta generalização para outras células, químicas, temperaturas ou condições de envelhecimento.
5. **Dados públicos:** os arquivos CALCE auditados não apresentam uma série independente de SoC instantâneo medida por instrumento de referência. A capacidade de descarga e as curvas OCV são informações úteis, mas não equivalem, por si só, a uma verdade-terreno dinâmica independente.
6. **NASA:** o conjunto NASA usado no eixo de SoH não deve ser tratado como referência independente de SoC apenas por conter corrente, tensão e temperatura; os dados de capacidade de descarga servem a análises de capacidade/SoH, não fornecem automaticamente rótulos independentes de SoC ao longo do ciclo.

## 4. Estratégia para obter referência independente de SoC

### 4.1 Caminho preferencial: ensaio controlado com instrumento de referência

Para a PoC física, usar um ciclador de bateria ou sistema de aquisição de referência independente do hardware sob teste. O instrumento de referência deve ter medição de corrente calibrada e registro sincronizado de corrente, tensão e temperatura. O estimador embarcado deve usar seu próprio sensor/cadeia de aquisição; não reutilizar os mesmos valores digitais do instrumento de referência.

Procedimento proposto:

1. Caracterizar a capacidade utilizável da célula sob temperatura, corrente e limites de tensão documentados, usando o ciclador de referência.
2. Definir um estado inicial reproduzível por procedimento de carga completa e repouso controlado; registrar os critérios de término e o tempo de repouso.
3. Executar perfis de descarga/carga controlados, incluindo ao menos um perfil dinâmico que não tenha sido usado na identificação do 1RC.
4. Construir a trajetória de referência integrando a corrente medida pelo instrumento de referência, com capacidade caracterizada independentemente. Registrar a incerteza acumulada de corrente, capacidade, sincronização e estado inicial.
5. Executar em paralelo CC e EKF usando exclusivamente os sinais do sistema sob teste.
6. Quando viável, inserir pontos de ancoragem independentes por ciclos de referência completos e repousos suficientemente longos. Em LiFePO4, não usar OCV em repouso como referência única sem caracterizar a curva local e sua baixa sensibilidade em regiões de platô.

A integração de corrente continua sendo uma estimativa, não uma medição direta de SoC. A independência vem da cadeia metrológica separada, da caracterização independente da capacidade e da quantificação de incerteza. O relatório deve chamar esse resultado de **referência metrológica por integração de corrente**, e não de SoC diretamente medido.

### 4.2 Uso exploratório do CALCE: âncoras OCV

As curvas OCV de carga e descarga em C/20 podem ser usadas para investigar estimativas de SoC em pontos de repouso, desde que a regra de repouso, a direção de corrente/histórico e a curva correspondente sejam documentadas. Essa abordagem é apenas complementar: a histerese e o platô de tensão da LiFePO4 reduzem a observabilidade de SoC por OCV em parte da faixa.

Não usar a própria curva OCV média simultaneamente para ajustar o modelo e como única referência de validação sem separar os dados/procedimentos. Não interpolar uma “verdade-terreno” dinâmica a partir de OCV durante trechos sob carga.

### 4.3 Critério de suficiência

Se não houver ciclador ou instrumento de referência disponível, manter a validação como **relativa à referência CC operacional** e limitar as conclusões. Não renomear a referência atual como independente nem afirmar acurácia absoluta.

## 5. Protocolo de validação

| Etapa | Procedimento | Resultado esperado |
|---|---|---|
| A. Caracterização | Capacidade utilizável, temperatura, limites de tensão, corrente e incertezas | Condições de referência reproduzíveis |
| B. Identificação | Ajustar R0, R1 e tau apenas em segmentos/perfis designados | Parâmetros candidatos e diagnóstico de identificabilidade |
| C. Validação de tensão | Aplicar parâmetros sem reajuste em perfil não usado na identificação | RMSE, MAE, erro máximo e resíduos de tensão |
| D. Validação de SoC | Comparar CC e EKF com a referência metrológica independente | MAE, RMSE, erro máximo, bias e deriva temporal |
| E. Robustez | Repetir com estado inicial conhecido, variação de corrente e condições de operação | Sensibilidade e limites de validade |
| F. Incerteza | Propagar incertezas da referência e dos sensores | Intervalo de incerteza da comparação |

### Métricas mínimas

- SoC: MAE, RMSE, erro máximo absoluto, bias médio e deriva do erro ao longo do ensaio, em pontos percentuais.
- Tensão: MAE, RMSE, erro máximo e análise dos resíduos por SoC, corrente e temperatura.
- Modelo: estabilidade dos parâmetros entre repetições, bandas/perfis de custo de tau e desempenho sem reajuste.
- Comparação: CC e EKF devem receber o mesmo conjunto de sinais do sistema sob teste; a referência deve vir da cadeia independente.

### Regras contra vazamento de informação

- Separar identificação e validação por perfil/ensaio completo, não por amostras aleatórias do mesmo ciclo.
- Não reajustar parâmetros, covariâncias ou offsets usando o perfil de teste.
- Documentar previamente os critérios de início/fim, sincronização, exclusão de amostras e cálculo das métricas.
- Reportar resultados por célula e perfil antes de apresentar médias agregadas.

## 6. Próximas ações objetivas

1. Congelar a estrutura do candidato 1RC sem histerese e manter Rint/CC como baselines.
2. Não alterar o EKF principal nem os arquivos JSON de parâmetros nesta etapa.
3. Verificar a disponibilidade de ciclador ou instrumento de referência para a PoC e definir sua incerteza.
4. Se o ensaio independente não estiver disponível, registrar formalmente a limitação e concluir apenas a validação relativa atual.
5. Após obter os dados, executar primeiro a validação de tensão fora da amostra; só então avaliar SoC com referência independente.
6. Reabrir a modelagem de histerese apenas se os resíduos estruturados demonstrarem que ela limita materialmente a previsão de tensão ou a estimação de SoC e houver dados capazes de identificar seus parâmetros.

## 7. Arquivos relacionados

- Resultados e limitações CALCE: [04_resultados_investigacao_soc.md](04_resultados_investigacao_soc.md).
- Notebook complementar: [investigacoes-soc.ipynb](../../03_models/soc/investigacoes-soc.ipynb).
- Notebook principal preservado: [modelagem_bateria_calce_v2.ipynb](../../03_models/soc/modelagem_bateria_calce_v2.ipynb).
- Resultados quantitativos: [10_results/soc](../../10_results/soc/).
