# Roteiro — Vídeo técnico de Engenharia | PSI3592 (PF2)

**Duração estimada: 9min30s**  
**Objetivo:** apresentar o desenvolvimento do projeto, justificar as decisões de engenharia, demonstrar os resultados e reconhecer as limitações.

---

## 1. Introdução e problema — 0:00 a 0:50

O projeto tem como tema o monitoramento, a estimação de estado e o diagnóstico de baterias de íons de lítio em sistemas embarcados conectados.

Baterias Li-ion estão presentes em veículos elétricos, sistemas de armazenamento e diversas aplicações eletrônicas. Entretanto, acompanhar apenas a tensão da bateria não é suficiente para conhecer seu estado real de operação e degradação.

Por isso, nosso projeto busca desenvolver uma plataforma de baixo custo capaz de monitorar grandezas elétricas e térmicas, estimar o estado de carga e avaliar indicadores de saúde da bateria.

## 2. Alternativas e decisões de engenharia — 0:50 a 1:45

Uma das primeiras decisões foi definir como representar matematicamente o comportamento da bateria.

Consideramos modelos de diferentes complexidades. O modelo puramente resistivo, conhecido como Rint, é simples e apresenta baixo custo computacional, mas não representa adequadamente os efeitos transitórios.

Por isso, também adotamos o modelo de circuito equivalente de primeira ordem, ou 1RC, que acrescenta uma dinâmica de tensão associada à polarização da bateria.

Para a estimação do estado de carga, avaliamos o método de integração da corrente, conhecido como Coulomb Counting, e o Filtro de Kalman Estendido, ou EKF.

A escolha foi combinar a simplicidade do Coulomb Counting com a capacidade do EKF de corrigir estimativas utilizando o modelo e a tensão medida.

## 3. Arquitetura da solução — 1:45 a 2:35

A arquitetura proposta segue uma sequência integrada.

Primeiro, a bateria é monitorada por sensores de tensão, corrente e temperatura. Os sinais são condicionados e adquiridos pelo sistema embarcado.

O microcontrolador processa essas informações e executa os algoritmos de estimação de estado e diagnóstico.

Os resultados podem ser registrados localmente e transmitidos para uma plataforma de supervisão, permitindo acompanhar o comportamento da bateria ao longo do tempo.

Um aspecto importante é que a conectividade amplia a capacidade de monitoramento, mas não deve ser indispensável para o funcionamento básico do sistema.

**[Exibir diagrama da arquitetura.]**

## 4. Modelagem e estimação de SoC — 2:35 a 4:15

Na etapa de modelagem, comparamos os modelos Rint e 1RC utilizando dados experimentais da base CALCE.

O modelo Rint apresentou RMSE médio de 60,92 milivolts, enquanto o modelo 1RC apresentou 48,17 milivolts.

Isso representa uma redução média de aproximadamente 20,9% no erro de tensão nos casos avaliados.

Para estimar o estado de carga, utilizamos o Coulomb Counting como referência operacional e implementamos o EKF para combinar a dinâmica do modelo com as medições de tensão.

Nos ensaios computacionais, o EKF apresentou concordância média de 0,36 ponto percentual com a referência baseada em Coulomb Counting no cenário nominal.

Também avaliamos situações de erro na condição inicial, viés na medição de corrente e erro na capacidade de referência.

Os resultados mostraram que o EKF foi capaz de reduzir significativamente o impacto de um erro inicial de estado de carga. Entretanto, erros persistentes de corrente e capacidade ainda afetam a estimativa.

É importante destacar que esses resultados representam concordância com uma referência operacional, e não uma comprovação de acurácia absoluta contra uma referência independente.

## 5. Estimação de SoH e diagnóstico — 4:15 a 5:20

Além do estado de carga, o projeto considera o estado de saúde, ou SoH.

Enquanto o SoC indica quanta carga está disponível naquele momento, o SoH representa a condição de envelhecimento da bateria.

Adotamos a capacidade de descarga como principal indicador de saúde, calculando a relação entre a capacidade atual e uma capacidade de referência.

Também analisamos parâmetros de impedância, como a resistência ôhmica e a resistência de transferência de carga, como indicadores complementares.

Na base de dados da NASA, foram auditados quatro conjuntos de células, totalizando 636 operações de descarga.

Os resultados evidenciaram a redução da capacidade ao longo dos ciclos, embora com oscilações que foram preservadas na análise, sem impor artificialmente uma degradação monotônica.

**[Exibir gráfico de capacidade e resultados de SoH.]**

## 6. Desenvolvimento e demonstração da plataforma — 5:20 a 7:20

Com base nos estudos e nas decisões anteriores, avançamos para a implementação da plataforma experimental.

Nesta etapa, o foco é integrar os elementos de hardware e software: aquisição de tensão, corrente e temperatura, processamento embarcado, estimação dos estados e comunicação dos dados.

**[Apresentar os componentes reais utilizados: microcontrolador, sensores, circuito de aquisição e alimentação.]**

O firmware realiza a leitura das grandezas monitoradas e organiza os dados para o processamento e registro.

**[Demonstrar a aquisição das grandezas em tempo real.]**

Em seguida, apresentamos os indicadores calculados pelo sistema, incluindo o estado de carga e os indicadores de saúde implementados.

**[Demonstrar os resultados na interface ou no monitor serial.]**

Por fim, mostramos o registro e a transmissão das informações, evidenciando como a arquitetura permite acompanhar o comportamento da bateria ao longo do tempo.

**[Demonstrar o registro dos dados e a comunicação com a plataforma, se implementados.]**

## 7. Pontos fortes, limitações e próximos passos — 7:20 a 8:35

Entre os principais pontos fortes do projeto estão a integração entre instrumentação, modelagem, estimação e conectividade, além da utilização de métodos com custo computacional compatível com sistemas embarcados.

Também destacamos a utilização de bases experimentais públicas para avaliar os modelos antes da implementação física.

Por outro lado, existem limitações importantes. Os resultados computacionais foram obtidos em condições específicas de ensaio, e ainda é necessário ampliar a validação com diferentes células, temperaturas e condições de operação.

Além disso, a confiabilidade das estimativas depende diretamente da calibração dos sensores, da qualidade das medições e da identificação adequada dos parâmetros da bateria.

Como próximos passos, destacamos a ampliação dos ensaios experimentais, o aprimoramento dos algoritmos de diagnóstico e a avaliação da operação em condições mais próximas das aplicações reais.

## 8. Conclusão — 8:35 a 9:30

Concluímos que o projeto estabeleceu uma abordagem integrada para monitoramento e estimação de estado de baterias Li-ion.

Os estudos demonstraram a importância da modelagem dinâmica, da combinação de medições com algoritmos de estimação e da utilização da capacidade como indicador de saúde.

Mais do que desenvolver um algoritmo isolado, buscamos construir uma plataforma que integre aquisição, processamento, diagnóstico e conectividade.

O resultado é uma base experimental para futuras aplicações de monitoramento inteligente de baterias em sistemas embarcados.

Obrigado!