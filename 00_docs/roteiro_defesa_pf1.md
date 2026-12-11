# Roteiro de defesa e preparação para perguntas — PF1

**Projeto:** Monitoramento, Estimação de Estado e Diagnóstico de Baterias Li-ion em Sistemas Embarcados Conectados  
**Autores:** Ialisson Pereira Soares e João Vitor Sousa  
**Versão:** 1.0 — 11/12/2026

Este roteiro acompanha a apresentação de 15 slides. A duração sugerida abaixo é uma referência de ensaio; ajustar ao tempo oficial da banca.

## 1. Linha narrativa

A defesa deve seguir uma única cadeia lógica:

1. **Problema:** medir V/I/T não revela diretamente SoC, SoH ou anomalias.
2. **Solução:** integrar aquisição, processamento local, estimação, registro e supervisão IoT.
3. **Fundamentação:** modelos elétricos representam parte da dinâmica e apoiam a estimação.
4. **Evidência:** CALCE avalia modelagem/SoC; NASA sustenta SoH por capacidade.
5. **Decisões:** CC como baseline, 1RC como candidato de tensão, EKF como comparativo e SoH_Q offline.
6. **Entrega PF1:** arquitetura e especificação detalhada da PoC de uma célula.
7. **Continuidade:** implementação e validação física posteriores.

A frase que deve permanecer clara durante toda a defesa é: **o objetivo final é a plataforma embarcada conectada; modelagem e datasets são meios para fundamentar e avaliar seus blocos.**

## 2. Tempo sugerido por slide

| Slide | Conteúdo | Tempo |
|---:|---|---:|
| 1 | Capa e apresentação do tema | 20 s |
| 2 | Problema de engenharia | 55 s |
| 3 | Objetivo e resultado pretendido | 45 s |
| 4 | Arquitetura funcional | 70 s |
| 5 | Estados e indicadores | 55 s |
| 6 | Modelo 1RC | 65 s |
| 7 | CC e EKF | 65 s |
| 8 | Dados e metodologia | 55 s |
| 9 | Resultado de previsão de tensão | 70 s |
| 10 | Resultado de estimação SoC | 90 s |
| 11 | Resultado SoH | 70 s |
| 12 | Diagnóstico e limitações | 55 s |
| 13 | Avaliação integrada | 65 s |
| 14 | Especificação da PoC | 90 s |
| 15 | Conclusão PF1/PF2 | 45 s |
| **Total** |  | **12 min** |

Reservar o tempo restante para perguntas. Se a defesa tiver 15 minutos de fala, ampliar principalmente slides 4, 6, 9, 10 e 14.

## 3. Notas de fala por slide

### Slide 1 — Capa
“Nosso projeto trata do desenvolvimento de uma plataforma embarcada conectada para monitorar baterias Li-ion, estimar estados relevantes e apoiar o diagnóstico. Nesta primeira etapa, concentramos o trabalho na fundamentação, avaliação computacional e especificação da prova de conceito.”

### Slide 2 — Problema de engenharia
“Os sensores fornecem tensão, corrente e temperatura. Porém, SoC e SoH são variáveis internas e precisam ser estimadas. A tensão terminal não depende apenas da carga: também varia com corrente, resistência, polarização, temperatura e histórico. Portanto, precisamos combinar medições e modelos.”

### Slide 3 — Objetivo
“O objetivo não é apenas comparar algoritmos. É desenvolver uma plataforma que adquira dados, processe localmente, estime SoC, produza um indicador de SoH e disponibilize informações. Os estudos de modelagem e datasets servem para escolher e avaliar os métodos que poderão ser embarcados.”

### Slide 4 — Arquitetura
“A célula é monitorada por sensores de tensão, corrente e temperatura. Os sinais passam pela aquisição e chegam ao microcontrolador, que executa os algoritmos e registra os dados. A comunicação permite visualizar e armazenar histórico. A aquisição básica deve continuar localmente. A proteção da bancada é independente do firmware.”

### Slide 5 — Estados
“SoC representa a fração de carga disponível. SoH_Q representa a capacidade atual em relação a uma capacidade de referência. V1 é o estado interno de polarização do modelo 1RC. O resíduo é a diferença entre tensão medida e prevista. Nenhum desses estados é uma leitura direta de sensor.”

### Slide 6 — Modelo
“O Rint considera a queda ôhmica, mas não representa a relaxação/polarização. O 1RC adiciona um ramo resistivo-capacitivo. R0 representa a queda instantânea; R1 e C1 descrevem uma dinâmica mais lenta. O estado V1 é calculado pelo modelo. A estrutura 1RC melhorou a previsão de tensão, mas a constante de tempo não ficou bem identificada.”

### Slide 7 — SoC
“O Coulomb Counting integra corrente e é nosso baseline por ser simples e interpretável. Seu erro acumula com offset, capacidade e condição inicial. O EKF combina a dinâmica do modelo com a tensão medida. Ele pode corrigir parte do erro, mas depende da qualidade do modelo e da instrumentação. Por isso, mantemos o EKF como comparativo, não como substituto comprovadamente superior.”

### Slide 8 — Dados
“Usamos CALCE A123 para estudar OCV, modelos e SoC em duas células e três perfis a 25 graus. Para SoH, usamos quatro células NASA e 636 descargas. São bases com objetivos diferentes. A referência de SoC do CALCE foi construída por integração de corrente, então não é uma referência independente.”

### Slide 9 — Modelo 1RC
“Os parâmetros são identificados no DST e transferidos sem reajuste para os perfis da mesma célula. O RMSE médio de tensão cai de 60,92 mV no Rint para 48,17 mV no 1RC, uma redução de 20,9%. O ganho aparece nos seis casos. Isso sustenta o 1RC como candidato, mas não prova que os parâmetros sejam universais. A banda de identificabilidade de tau continua ampla.”

### Slide 10 — SoC
“Na condição nominal, o CC tem erro zero porque ele próprio constrói a referência operacional. Com erro inicial de 20 pontos percentuais, o EKF com V1 inicial igual a zero reduz o RMSE médio para aproximadamente 0,68 ponto percentual. Com bias de corrente e erro de capacidade, a melhora média é mais modesta. Todos os valores são relativos à referência operacional CALCE, não acurácia absoluta.”

### Slide 11 — SoH
“Para SoH, escolhemos a capacidade como indicador principal: capacidade atual dividida pela primeira capacidade válida da própria célula. A auditoria abrange 636 descargas e a reconstrução da capacidade reproduziu o campo NASA com discrepância máxima inferior a 0,00005 Ah. B0006 termina com o menor SoH, 58,25%. O indicador é offline, após ensaio de capacidade.”

### Slide 12 — Diagnóstico
“O resíduo de tensão é uma variável promissora para monitoramento, mas pode aumentar por falha, erro de sensor, parâmetros inadequados, temperatura ou histerese. No PF1 não implementamos um detector validado de falhas. Para isso, precisaríamos definir modos de falha, gerar cenários, caracterizar a condição saudável e medir falsos alarmes e falhas não detectadas.”

### Slide 13 — Avaliação integrada
“Os resultados levam a decisões objetivas: CC como baseline, 1RC como candidato de previsão de tensão, EKF como comparativo e SoH_Q como indicador offline. Também delimitamos as limitações: poucas células, temperatura única no CALCE, ausência de referência independente de SoC e identificabilidade limitada de tau.”

### Slide 14 — PoC
“A especificação recomenda uma célula A123 LiFePO4, ESP32-DevKitC, INA226 com shunt, ADS1115 para tensão e NTC para temperatura. A corrente inicial seria limitada externamente a 0,5 A. A montagem exige equipamento CC/CV e carga eletrônica adequados, proteção independente e calibração dos canais. O fusível não foi arbitrado: depende da corrente de curto e da capacidade de interrupção. A especificação é a entrega do PF1; a montagem e os ensaios são da etapa seguinte.”

### Slide 15 — Conclusão
“O PF1 entrega fundamentação, auditoria, modelos e estimadores avaliados computacionalmente, análise de SoH e especificação de uma PoC executável. A etapa seguinte implementará hardware, caracterizará sensores, integrará firmware e comunicação e fará os ensaios físicos. Assim, concluímos a etapa de projeto sem afirmar uma validação que ainda não ocorreu.”

---

## 4. Perguntas prováveis da banca e respostas recomendadas

### 1. Por que precisamos modelar a bateria?
Porque a tensão terminal não depende apenas do SoC. O modelo representa quedas ôhmicas e dinâmicas de polarização, permitindo prever a tensão e fornecer uma relação entre corrente, estado interno e tensão medida. Isso apoia o EKF e a análise de resíduos. O modelo é uma aproximação, não uma descrição eletroquímica completa.

### 2. O que são estados dinâmicos?
São variáveis internas que evoluem no tempo segundo equações do modelo. No 1RC, V1 representa a tensão associada ao ramo RC de polarização. Ela não é medida diretamente; é propagada pelo modelo e pode ser estimada pelo EKF.

### 3. O que os erros médios de cada modelo representam?
O RMSE de tensão mede a diferença entre a tensão medida no dataset e a tensão prevista pelo modelo, em milivolts. Ele quantifica a qualidade da previsão de tensão nos dados e condições avaliados. Não é RMSE de SoC e não prova acurácia física universal.

### 4. Qual a relação entre o modelo e os dados?
Os dados fornecem corrente, tensão e OCV/referência para identificar parâmetros e avaliar previsões. O modelo recebe corrente e estado, propaga estados internos e calcula uma tensão prevista. A diferença para a tensão medida pode ser usada pelo EKF para corrigir SoC e V1.

### 5. Por que o 1RC foi escolhido em vez do Rint?
Nos seis casos CALCE, com parâmetros identificados no DST e aplicados sem reajuste aos perfis da mesma célula, o 1RC reduziu o RMSE médio de tensão de 60,92 para 48,17 mV, cerca de 20,9%. Ele representa uma dinâmica que o Rint não inclui. A escolha é válida como candidata nas condições testadas; tau continua pouco identificável.

### 6. Por que não usar um modelo 2RC?
Não há evidência consolidada de que o ganho adicional justifique o aumento de parâmetros e complexidade. O 1RC já reduziu o erro frente ao Rint. Um 2RC deve ser considerado somente se ensaios independentes demonstrarem ganho consistente e identificabilidade dos parâmetros.

### 7. O EKF é melhor que o Coulomb Counting?
Não em qualquer condição. CC é baseline e apresenta erro zero no nominal porque constrói a referência operacional. Sob erro inicial de SoC, o EKF com V1(0)=0 corrigiu grande parte da diferença. Sob bias e erro de capacidade, houve melhora média modesta. A referência CALCE não é independente, então não podemos afirmar acurácia absoluta.

### 8. Por que iniciar V1(0)=0?
Foi a configuração mais robusta entre as duas testadas na consolidação. Estimar V1(0) diretamente pela tensão terminal usando OCV(SoC inicial) pode confundir erro inicial de SoC com polarização. Em A1-008/US06, essa alternativa chegou a 51,46 p.p. de RMSE no cenário com erro inicial de −20 p.p. V1(0)=0 é uma hipótese experimental a testar na célula física, não uma verdade universal.

### 9. O que significa tau pouco identificável?
A função objetivo varia pouco em uma faixa extensa de tau. Embora exista um mínimo numérico, muitos valores próximos produzem erro quase igual. A banda de 1% alcança 3000 s, limite superior da grade. Portanto, não há informação suficiente para atribuir um valor físico preciso a tau.

### 10. Por que não incluir histerese?
A histerese carga/descarga é relevante em LiFePO4, com separação média de OCV de aproximadamente 55–57 mV. Porém, o modelo dinâmico testado melhorou a previsão de tensão apenas marginalmente e piorou o RMSE de SoC. Por isso, não foi incluído no estimador principal desta primeira versão.

### 11. Como foi calculado o SoH?
Usamos (SoH_Q=Q_{atual}/Q_{ref}\times100\%), com (Q_{ref}) igual à primeira capacidade válida medida de cada célula. A referência é por célula, permitindo acompanhar a perda relativa daquela unidade. A capacidade nominal de 2 Ah é mantida separadamente para analisar limiares absolutos.

### 12. Por que usar a primeira capacidade como Qref?
Ela evita que a média das primeiras descargas incorpore parte da degradação inicial. A sensibilidade mostrou diferença inferior a 0,6 ponto percentual no SoH final ao comparar Q0 com médias iniciais. Q0 foi escolhida como referência operacional, não como capacidade de fabricação.

### 13. O SoH é estimado em tempo real?
Não. No PF1, SoH_Q é um indicador offline calculado após um ensaio de capacidade com corrente e cutoff definidos. A futura plataforma poderá armazenar o último valor caracterizado, mas não deve apresentá-lo como medição contínua durante operação normal.

### 14. Por que não usar EIS para SoH?
Os dados EIS têm cobertura e tendências úteis, mas os arquivos não documentam suficientemente o procedimento de obtenção de Re/Rct e o vetor de frequências. Além disso, a relação ciclo a ciclo com capacidade não é uniforme. Por isso, EIS fica como informação complementar e não definimos SoH_R.

### 15. Como o sistema detectaria uma anomalia?
Uma abordagem proposta é comparar tensão medida e tensão prevista pelo modelo, formando (r=V_{medida}-V_{modelo}). Um desvio persistente pode gerar um alerta. Mas é preciso caracterizar o resíduo saudável, definir falhas, limiares, persistência e avaliar falsos alarmes. O PF1 não demonstrou um detector validado.

### 16. O que acontece se a internet cair?
A aquisição, o processamento e a proteção devem continuar localmente. A conexão é usada para supervisão e histórico. Na primeira versão, USB serial é a interface principal; Wi-Fi é opcional. A perda de conectividade não pode bloquear a aquisição nem a proteção.

### 17. Por que escolher ESP32?
Pela disponibilidade de I²C, UART, Wi-Fi/BLE e recursos de processamento suficientes para a aquisição e os algoritmos. A medição crítica não depende do ADC interno: a proposta usa INA226 para corrente e ADS1115 para tensão/temperatura. A escolha final depende de testes de temporização, consumo e compatibilidade elétrica.

### 18. Por que INA226 e ADS1115?
O INA226 oferece medição bidirecional de corrente por shunt, resolução de 16 bits e interface I²C. O ADS1115 oferece ADC externo de 16 bits, até 860 SPS e entradas multiplexadas para a tensão escalonada e o NTC. A exatidão final depende do shunt, resistores, offset, ruído, calibração e layout.

### 19. Por que limitar a corrente inicial a 0,5 A?
É uma decisão conservadora de projeto para a primeira PoC. As fichas públicas consultadas divergem na capacidade nominal/mínima do modelo (2,3 a 2,5 Ah); usando 2,4 Ah como mínimo de referência da ficha A123 anterior, 0,5 A equivale a aproximadamente 0,21 C. O datasheet do lote adquirido prevalece. O limite deve ser imposto por equipamento externo, não apenas pelo firmware. Ele será confirmado com a célula, instrumentos e procedimento de bancada.

### 20. Como a segurança será garantida?
Com célula inspecionada, carregador CC/CV adequado à química, carga eletrônica com cutoff, limitação de corrente externa, corte independente, fusível DC dimensionado pela corrente de curto presumida e capacidade de interrupção, cabos adequados, supervisão e procedimento do laboratório. O software de SoC/SoH não é proteção de segurança.

### 21. A PoC foi construída?
Não. No PF1 foi consolidada sua especificação: arquitetura, requisitos, componentes recomendados, segurança, protocolo e métricas. A montagem, calibração, firmware integrado e ensaios físicos são etapas posteriores.

### 22. O que foi validado fisicamente?
Nada da PoC física foi validado no PF1. Os resultados apresentados são de datasets públicos e cenários computacionais. A apresentação distingue explicitamente avaliação computacional de validação experimental.

### 23. Qual é a principal contribuição do PF1?
Transformar o problema em uma arquitetura e especificação de engenharia fundamentadas por avaliação computacional e auditoria de dados. O trabalho seleciona métodos candidatos, identifica limitações e define o que precisa ser construído e medido para uma validação física rigorosa.

### 24. Qual é o principal risco técnico para a próxima etapa?
A incerteza da cadeia de medição e da referência. Offset de corrente pode acumular erro no CC; tensão e temperatura influenciam o EKF/modelo; sem referência independente, não se pode medir acurácia absoluta. Por isso, caracterização metrológica e protocolo de ensaio devem preceder comparações de algoritmo.

---

## 5. Regras para responder durante a banca

- Responder primeiro em uma frase direta; depois explicar a evidência.
- Separar sempre dado medido, variável estimada, hipótese e decisão de projeto.
- Dizer “nos casos avaliados” em vez de generalizar para toda bateria Li-ion.
- Não chamar RMSE de tensão de erro de SoC.
- Não chamar referência CC do CALCE de ground truth.
- Não dizer que EKF é universalmente superior ao CC.
- Não dizer que SoH_Q é estimado continuamente.
- Não afirmar diagnóstico validado sem cenários e métricas.
- Não apresentar a PoC como montada ou testada.
- Se não souber um detalhe, delimitar o que foi especificado e registrar a medição como atividade futura, sem improvisar um valor.

## 6. Fontes de consulta rápida

- Notebook canônico SoC: `03_models/soc/SoC_Consolidação.ipynb`
- Consolidação SoC: `auditoria_calce/06_consolidacao_notebook_soc.md`
- Avaliação integrada D5: `avaliacao_integrada_pf1.md`
- Especificação D6: `especificacao_poc/01_especificacao_poc_pf1.md`
- Relatório final: `relatorio_final_pf1.md`
- Apresentação: `apresentacao_final_pf1.md`
