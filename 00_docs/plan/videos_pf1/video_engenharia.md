# Roteiro do vídeo técnico, Parte 1 (cerca de 8 min 40 s)
## Slide 1: Capa (0:00 a 0:25)

Olá! Somos [nomes], da Poli-USP, orientados por [orientador]. Este é nosso projeto de monitoramento e diagnóstico de baterias Li-ion. Nesta primeira parte, focamos no desenvolvimento e na validação computacional dos estimadores.

## Slide 2: Contexto e problema (0:25 a 1:10)

Baterias Li-ion estão em veículos, sistemas de armazenamento e eletrônicos. Tensão, corrente e temperatura podem ser medidas, mas o estado de carga, ou SoC, e o estado de saúde, ou SoH, precisam ser estimados. Nosso desafio é desenvolver métodos que possam rodar em um sistema embarcado.

## Slide 3: Objetivo e soluções existentes (1:10 a 2:05)

O projeto tem duas partes. Na primeira, desenvolvemos e avaliamos modelos e estimadores com dados públicos. Na segunda, no próximo semestre, implementaremos o sistema físico. Indicadores por tensão são simples, mas sensíveis à carga. Circuitos dedicados e BMS comerciais são maduros, mas nem sempre permitem modificar o algoritmo. Buscamos uma abordagem aberta e verificável.

## Slide 4: Arquitetura proposta (2:05 a 2:45)

Na arquitetura proposta, sensores medem a bateria, os sinais são digitalizados e o firmware estima SoC e SoH, com registro e supervisão. Essa é a base para a implementação da segunda parte.

## Slide 5: Modelagem (2:45 a 3:35)

O modelo Rint, com fonte e resistência, é simples, mas representa mal os transitórios. O modelo 1RC acrescenta um ramo resistor-capacitor para a polarização. A tensão terminal é a de circuito aberto menos as quedas em R zero e no ramo RC. Um modelo 2RC só se justificaria se restassem erros sistemáticos.

## Slide 6: Resultados de modelagem (3:35 a 4:10)

Com dados CALCE, a 25 graus, o RMSE médio caiu de 60,92 para 48,17 milivolts com o 1RC, uma redução de 20,9%.

## Slide 7: Estimação de SoC (4:10 a 4:55)

O Coulomb Counting integra a corrente, mas acumula erros e depende da condição inicial. O Filtro de Kalman Estendido usa a tensão medida para corrigir a previsão do modelo. No cenário nominal, os dois concordaram em 0,36 ponto percentual, o que não representa acurácia absoluta.

## Slide 8: Avaliação do estimador (4:55 a 5:45)

Com erro inicial de 20 pontos no SoC, o Coulomb Counting manteve 20 pontos de erro, contra 0,58 do EKF. Já com viés de corrente, os erros foram parecidos: 5,38 e 5,21. Com erro de capacidade, 6,14 e 5,95. Por isso, calibração e capacidade de referência são críticas.

## Slide 9: SoH e diagnóstico (5:45 a 6:35)

Definimos o SoH pela capacidade atual dividida pela primeira capacidade válida. Na base NASA, auditamos 636 descargas de quatro células. Os valores de SoH mostrados vão de 58,25% a 75,75%. Preservamos as oscilações e consideramos as resistências Re e Rct como indicadores complementares.

## Slide 10: Desenvolvimento computacional (6:35 a 7:15)

O desenvolvimento seguiu quatro etapas: preparação dos dados, modelagem da bateria, implementação dos estimadores e comparação dos resultados, incluindo cenários com erros introduzidos.

## Slide 11: Limitações e próximos passos (7:15 a 8:10)

O ponto forte é integrar modelagem, estimação e avaliação com dados experimentais públicos. Como limitação, os resultados vêm de poucas células e condições específicas, e ainda não houve validação em hardware próprio. Na segunda parte, faremos a instrumentação, o firmware, a telemetria e os ensaios físicos.

## Slide 12: Conclusão (8:10 a 8:40)

Nesta primeira parte, o 1RC representou melhor a tensão, o EKF corrigiu o erro inicial e a capacidade mostrou ser um indicador útil de saúde. Com essa base, seguimos para a implementação física. Obrigado!