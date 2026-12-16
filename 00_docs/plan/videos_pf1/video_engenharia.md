# Roteiro — Vídeo técnico | Banca de Engenharia
**Projeto:** Monitoramento, Estimação de Estado e Diagnóstico de Baterias Li-ion em Sistemas Embarcados Conectados  
**Duração planejada:** 14 minutos

---

## 1. Introdução e contextualização — 0:00 a 0:50

**Narração:**

O armazenamento de energia em baterias de íons de lítio tornou-se fundamental em aplicações como veículos elétricos, sistemas de armazenamento estacionário e equipamentos eletrônicos.

Apesar de sua ampla utilização, acompanhar o estado real de uma bateria ainda é um desafio. Grandezas como tensão, corrente e temperatura podem ser medidas diretamente, mas informações importantes, como o estado de carga, o estado de saúde e possíveis condições anormais de operação, precisam ser estimadas a partir dessas medições.

Nesse contexto, nosso projeto desenvolve uma plataforma embarcada e conectada para monitoramento, estimação de estado e diagnóstico de baterias Li-ion.

A proposta integra instrumentação, modelagem elétrica, algoritmos de estimação, processamento embarcado e comunicação de dados.

## 2. Problema e relevância — 0:50 a 2:00

**Narração:**

O problema central é que a tensão terminal de uma bateria não representa, isoladamente, seu estado de carga.

Ela varia com a corrente de operação, a resistência interna, os fenômenos de polarização, a temperatura e o histórico de utilização.

Além disso, com o envelhecimento, a bateria perde capacidade e suas características elétricas se modificam.

Uma estratégia baseada apenas em limites fixos de tensão pode, portanto, fornecer informações insuficientes sobre o estado da bateria.

Isso cria a necessidade de uma solução capaz de acompanhar continuamente as variáveis elétricas e térmicas, estimar estados internos e identificar desvios em relação ao comportamento esperado.

A relevância está em possibilitar um monitoramento mais informativo, apoiar a manutenção e fornecer dados para decisões sobre utilização e vida útil das baterias.

## 3. Alternativas tecnológicas consideradas — 2:00 a 3:15

**Narração:**

Para desenvolver a solução, avaliamos diferentes alternativas de modelagem e estimação.

Inicialmente, consideramos o modelo elétrico de resistência interna, conhecido como modelo Rint. Ele representa a bateria por uma fonte de tensão em circuito aberto e uma resistência série. Sua principal vantagem é a simplicidade computacional, mas ele não representa adequadamente a dinâmica de polarização.

Por isso, também avaliamos o modelo de Thévenin de primeira ordem, ou modelo 1RC, que acrescenta um ramo resistivo-capacitivo e permite representar uma dinâmica transitória da tensão.

Para estimação do estado de carga, consideramos o método de Coulomb Counting, que integra a corrente ao longo do tempo. É um método simples e eficiente, mas sensível a erros de inicialização, capacidade nominal e offset do sensor de corrente.

Como alternativa, avaliamos um Filtro de Kalman Estendido, o EKF, associado ao modelo 1RC. Ele combina a previsão do modelo com as medições de tensão para corrigir a estimativa do estado.

Também optamos por uma arquitetura na qual o processamento essencial acontece localmente no dispositivo embarcado. A conectividade é utilizada para supervisão e armazenamento, sem tornar o funcionamento básico dependente da internet.

## 4. Arquitetura da solução — 3:15 a 4:20

**Narração:**

A arquitetura proposta segue o fluxo:

Bateria, sensores de tensão, corrente e temperatura, sistema de aquisição, processamento embarcado, estimação de estado, diagnóstico e comunicação com uma plataforma de supervisão.

As medições são recebidas pelo microcontrolador, que executa os algoritmos de processamento e estimação.

O sistema calcula o estado de carga, pode acompanhar indicadores de saúde baseados em capacidade e utiliza desvios entre o comportamento medido e o previsto pelo modelo como informações para diagnóstico.

Os dados também podem ser armazenados localmente e enviados a uma plataforma externa para visualização e análise histórica.

Uma decisão importante de projeto foi separar as funções de monitoramento e diagnóstico das proteções elétricas. A segurança da bancada não pode depender exclusivamente do firmware ou da conectividade.

## 5. Modelagem elétrica e estimação de SoC — 4:20 a 6:15

**Narração:**

A modelagem elétrica foi uma etapa importante porque permite relacionar as variáveis medidas aos estados internos da bateria.

No modelo 1RC, a tensão terminal é representada pela tensão de circuito aberto, subtraída da queda ôhmica e da tensão associada à polarização.

A equação utilizada é:

V terminal igual à OCV em função do SoC, menos R zero vezes a corrente, menos V um.

O estado V um representa a dinâmica de polarização do ramo RC.

Na avaliação dos dados CALCE, o modelo 1RC apresentou erro médio de previsão de tensão de 48,17 milivolts, enquanto o modelo Rint apresentou 60,92 milivolts. Isso corresponde a uma redução média de aproximadamente 20,9% no RMSE.

Para estimar o SoC, combinamos a propagação do estado com o EKF.

O filtro utiliza o modelo para prever a evolução do estado e a equação de observação para comparar a tensão prevista com a tensão medida. Essa diferença é utilizada para corrigir a estimativa.

Na revisão da metodologia, removemos termos polinomiais de viés da identificação dos parâmetros do modelo 1RC. Essa mudança tornou a identificação mais coerente com a equação de observação empregada pelo EKF.

A configuração de referência utiliza V um inicial igual a zero, sob a hipótese de que a bateria permaneceu em repouso antes do início da estimação.

## 6. Avaliação computacional do SoC — 6:15 a 7:30

**Narração:**

A avaliação do estimador foi realizada com dados CALCE de duas células A123, em três perfis de corrente: DST, FUDS e US06, a 25 graus Celsius.

Na janela oficial de avaliação, considerando instantes a partir de 600 segundos e estados de carga entre 10% e 90%, o EKF apresentou RMSE médio de 0,36 ponto percentual em relação à referência operacional baseada em Coulomb Counting.

Nos testes com erro inicial de 20 pontos percentuais, o EKF apresentou RMSE médio de 0,58 ponto percentual, enquanto o Coulomb Counting apresentou 20 pontos percentuais.

Nos cenários com erro de corrente e capacidade, os resultados foram mais limitados: para bias de corrente de 50 miliampères, o RMSE médio do EKF foi de 5,21 pontos percentuais; para capacidade 10% inferior à referência, foi de 5,95 pontos percentuais.

É importante destacar que a referência utilizada foi construída por Coulomb Counting. Portanto, esses resultados demonstram concordância com uma referência operacional, e não uma comprovação de acurácia absoluta do SoC.

Essa distinção orienta os próximos ensaios experimentais.

## 7. Estimação de SoH e estratégia de diagnóstico — 7:30 a 8:45

**Narração:**

Para o estado de saúde, adotamos a capacidade disponível como indicador principal.

O SoH baseado em capacidade é calculado pela razão entre a capacidade atual e uma capacidade de referência, multiplicada por 100%.

A avaliação utilizou dados do conjunto NASA, com as células B0005, B0006, B0007 e B0018, totalizando 636 descargas auditadas.

Os valores finais de SoH calculados em relação à primeira capacidade válida de cada célula foram aproximadamente 71,38%, 58,25%, 75,75% e 72,29%, respectivamente.

Esses resultados demonstram a possibilidade de acompanhar a degradação da capacidade ao longo dos ciclos.

Para o diagnóstico, a estratégia proposta utiliza o resíduo entre a tensão medida e a tensão prevista pelo modelo, considerando sua magnitude, persistência e contexto operacional.

Entretanto, o resíduo isoladamente não identifica uma falha específica. A classificação de mecanismos de falha e a validação de taxas de falso alarme permanecem como trabalhos futuros.

## 8. Desenvolvimento e implementação da solução — 8:45 a 10:15

**Narração:**

O desenvolvimento foi dividido em etapas.

Primeiro, realizamos a revisão bibliográfica e definimos os requisitos funcionais e de segurança.

Em seguida, desenvolvemos os modelos elétricos e os algoritmos de estimação, utilizando bases públicas para avaliar seu comportamento.

A partir dessas análises, definimos a arquitetura da prova de conceito, os componentes de referência, a instrumentação e o fluxo de processamento.

Na etapa de implementação, a solução foi organizada em módulos: aquisição das grandezas elétricas e térmicas, processamento embarcado, estimação de estado, registro de dados e comunicação.

**[Inserir aqui a descrição real da implementação do PF2: microcontrolador utilizado, sensores, circuito de aquisição, firmware, protocolos de comunicação, armazenamento e interface desenvolvida.]**

Essa organização modular facilita a manutenção, a evolução dos algoritmos e a integração de novas funcionalidades.

## 9. Pontos fortes, limitações e trabalhos futuros — 10:15 a 11:45

**Narração:**

Entre os pontos fortes da solução estão a integração entre instrumentação e algoritmos de estimação, a possibilidade de processamento local, a arquitetura modular e o uso de modelos computacionais avaliados com bases experimentais públicas.

A proposta também busca reduzir a dependência de infraestrutura externa, permitindo que o monitoramento essencial aconteça no próprio dispositivo.

Por outro lado, existem limitações importantes.

Os resultados computacionais de SoC foram avaliados com duas células, em uma única temperatura, e utilizam uma referência baseada em Coulomb Counting.

O modelo 1RC é uma aproximação e não representa todos os fenômenos eletroquímicos, como a histerese de forma completa.

Além disso, a estratégia de diagnóstico ainda precisa de ensaios específicos para validar a identificação de falhas.

Como trabalhos futuros, destacamos a ampliação dos ensaios para diferentes temperaturas e condições iniciais, a utilização de uma referência independente de SoC, a calibração dos sensores, a validação da capacidade e a avaliação da robustez do sistema em operação prolongada.

Também é possível ampliar a plataforma para múltiplas células e integrar indicadores adicionais de saúde.

## 10. Demonstração da solução implementada — 11:45 a 13:40

**Narração e demonstração em vídeo:**

Agora vamos apresentar o funcionamento da solução implementada.

Primeiro, mostramos a célula e o circuito de aquisição, identificando os sensores responsáveis pelas medições de tensão, corrente e temperatura.

**[Mostrar a bateria, os sensores, o circuito e as conexões.]**

Em seguida, apresentamos o dispositivo embarcado em funcionamento e o processo de aquisição das grandezas.

**[Mostrar o microcontrolador e a leitura dos valores reais de tensão, corrente e temperatura.]**

Com o sistema em operação, vamos observar o processamento dos dados e a atualização dos indicadores calculados.

**[Mostrar a saída do firmware ou interface: SoC, indicadores de SoH disponíveis, estados e mensagens de diagnóstico. Exibir somente funcionalidades efetivamente implementadas.]**

Na sequência, demonstramos o registro e a transmissão dos dados.

**[Mostrar comunicação serial, arquivo de dados, dashboard ou plataforma IoT efetivamente implementada.]**

Por fim, realizamos uma condição controlada de operação, observando como as medições e os indicadores respondem à variação de carga ou descarga.

**[Mostrar um ensaio real, respeitando os limites de corrente, tensão e temperatura definidos para a bancada. Apresentar os dados medidos e a resposta do sistema.]**

Essa demonstração permite observar a integração entre aquisição, processamento, estimação e supervisão.

## 11. Conclusão — 13:40 a 14:00

**Narração:**

Concluímos que o projeto resultou em uma plataforma integrada para monitoramento e estimação de estado de baterias Li-ion, apoiada por modelagem elétrica, algoritmos de estimação e comunicação embarcada.

Além dos resultados computacionais, a implementação permite avançar na avaliação experimental da solução e identificar os pontos que ainda precisam ser aprimorados.

Agradecemos à banca e a todos que contribuíram para o desenvolvimento do projeto.