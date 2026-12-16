# Relatório final do Projeto de Formatura I (PF1 — PSI3591)

## Monitoramento, estimação de estado e diagnóstico de baterias Li-ion em sistemas embarcados conectados

**Instituição:** Escola Politécnica da Universidade de São Paulo — EPUSP  
**Departamento:** Engenharia de Sistemas Eletrônicos  
**Autores:** Ialisson Pereira Soares e João Vitor Sousa  
**Orientador:** Sergio Takeo Kofuji  
**Etapa:** Projeto de Formatura I — PSI3591  
**Data de consolidação técnica:** 11 de dezembro de 2026  
**Versão:** 1.1 — atualização técnica de SoC e especificação da PoC

---

## Resumo

Este trabalho investiga uma arquitetura experimental de baixo custo para monitoramento de baterias de íons de lítio (Li-ion), com aquisição de tensão, corrente e temperatura e estimação de estados relevantes para sua operação. O foco do Projeto de Formatura I (PF1) é estabelecer a fundamentação teórica, selecionar e avaliar modelos elétricos equivalentes, implementar métodos computacionais de estimação de Estado de Carga (*State of Charge*, SoC), definir um indicador operacional de Estado de Saúde (*State of Health*, SoH), auditar conjuntos de dados experimentais públicos e especificar uma prova de conceito (PoC) de célula única.

A metodologia foi organizada em duas frentes complementares. Para SoC e modelagem elétrica, foram utilizados dados do CALCE relativos a duas células A123, A1-007 e A1-008, com curvas OCV e perfis dinâmicos DST, US06 e FUDS, em ensaios a 25 °C. Foram implementados o modelo resistivo Rint, o modelo de Thévenin de primeira ordem (1RC), a contagem de Coulomb (CC) e um Filtro de Kalman Estendido (EKF). Para SoH, foram analisadas as células B0005, B0006, B0007 e B0018 do conjunto de envelhecimento da NASA, totalizando 636 descargas e 887 medições de impedância eletroquímica (EIS) inventariadas.

Na consolidação mais recente do notebook canônico, a transferência de parâmetros identificados no perfil DST para DST, US06 e FUDS da mesma célula, sem reajuste nos perfis de teste, resultou em RMSE médio de tensão de 60,92 mV para Rint e 48,17 mV para 1RC sem histerese. A redução média foi de 12,75 mV, aproximadamente 20,9%. A inclusão de um estado dinâmico de histerese reduziu o RMSE médio de tensão apenas marginalmente e piorou a comparação de SoC com a referência operacional utilizada. A referência de SoC do CALCE foi construída por integração de corrente e não é independente; portanto, os resultados não demonstram acurácia absoluta de SoC nem superioridade geral do EKF sobre CC.

Na análise NASA, a integração trapezoidal da corrente medida até a primeira amostra com tensão menor ou igual a 2,7 V reproduziu o campo Capacity com discrepância máxima inferior a 5 × 10⁻⁵ Ah nas 636 descargas. O indicador adotado foi (SoH_Q=Q_{atual}/Q_{ref}\times100\%\), com a primeira capacidade válida de cada célula como referência operacional. Os SoH finais relativos a essa referência foram 71,38% (B0005), 58,25% (B0006), 75,75% (B0007) e 72,29% (B0018). As séries apresentam oscilações e aumentos pontuais de capacidade, preservados na análise. Re e Rct foram considerados indicadores complementares, mas a documentação disponível não permite estabelecer um SoH baseado em resistência com rigor suficiente.

Como resultado do PF1, propõe-se manter CC como baseline, Rint como baseline de complexidade, Thévenin 1RC sem histerese como candidato de modelo para previsão de tensão e EKF como alternativa experimental condicionada a validação independente. Para SoH, recomenda-se um indicador offline baseado em capacidade, atualizado após ensaio de referência, sem prometer estimação online contínua. A PoC foi especificada funcionalmente para uma célula, incluindo arquitetura de aquisição V/I/T, processamento local, registro de dados, requisitos de segurança, métricas e protocolo experimental. A construção física, a caracterização metrológica dos sensores e a validação experimental não fazem parte das evidências executadas neste PF1.

**Palavras-chave:** baterias Li-ion; sistema de gerenciamento de baterias; SoC; SoH; modelo de Thévenin; Coulomb Counting; EKF; CALCE; NASA; sistemas embarcados.

---

## 1. Introdução

### 1.1 Contextualização

Baterias de íons de lítio são utilizadas em aplicações que exigem armazenamento eletroquímico recarregável, elevada densidade de energia e capacidade de fornecer potência sob diferentes condições de operação. Seu desempenho, sua disponibilidade de energia e sua segurança dependem de variáveis internas que não são diretamente observáveis por uma medição isolada. Entre essas variáveis, destacam-se o Estado de Carga (SoC), associado à carga disponível, e o Estado de Saúde (SoH), associado à condição de envelhecimento e à capacidade de desempenho da célula.

Um sistema de gerenciamento de baterias (*Battery Management System*, BMS) pode reunir aquisição de grandezas elétricas e térmicas, estimação de estados, diagnóstico, registro, comunicação e funções de proteção. Entretanto, a tensão terminal não representa exclusivamente o SoC: ela também depende da corrente, da resistência interna, da polarização, da temperatura, do repouso e do histórico de operação. De forma semelhante, o SoH não é uma grandeza única, universal e diretamente mensurável em qualquer condição. Sua avaliação exige uma definição operacional, uma referência e um protocolo de ensaio.

O desenvolvimento de uma plataforma embarcada de baixo custo envolve, portanto, mais do que conectar sensores a um microcontrolador. É necessário definir o modelo que representa a dinâmica elétrica, selecionar métodos de estimação compatíveis com esse modelo, compreender a origem das referências experimentais e quantificar as limitações dos dados e algoritmos.

### 1.2 Problema de pesquisa

O problema central consiste em determinar em que medida grandezas acessíveis a uma plataforma embarcada — tensão, corrente e temperatura — permitem construir uma abordagem computacional consistente para monitorar uma célula Li-ion e estimar seu estado de carga, além de produzir um indicador verificável de saúde baseado em capacidade.

A dificuldade decorre de quatro fatores principais:

1. a tensão terminal depende de fenômenos dinâmicos e condições de operação, não apenas do SoC;
2. a integração da corrente acumula erros de inicialização, offset, ruído e capacidade de referência;
3. modelos elétricos mais complexos podem reduzir o erro de tensão, mas exigem mais parâmetros e podem apresentar problemas de identificabilidade;
4. indicadores de SoH dependem do método de medição, das condições de ensaio e da definição de capacidade ou resistência adotada.

### 1.3 Objetivo geral

Desenvolver e avaliar, em nível computacional, uma arquitetura experimental de baixo custo para monitoramento de baterias Li-ion, baseada na aquisição de tensão, corrente e temperatura, com métodos de modelagem e estimação de SoC e uma definição operacional de SoH baseada em capacidade, culminando na especificação funcional de uma prova de conceito de célula única.

### 1.4 Objetivos específicos

- Fundamentar os fenômenos físicos e elétricos necessários à modelagem e estimação de estados de baterias Li-ion.
- Distinguir variáveis medidas, estados estimados, parâmetros e métricas.
- Caracterizar a relação OCV–SoC e reconhecer a influência de temperatura, repouso e histerese.
- Implementar Rint e Thévenin 1RC como modelos elétricos equivalentes de complexidade progressiva.
- Implementar Coulomb Counting como baseline de SoC.
- Implementar e avaliar um EKF associado ao modelo elétrico.
- Definir SoH operacional baseado em capacidade e analisar resistência/impedância como informação complementar.
- Auditar e processar datasets públicos adequados às perguntas de SoC e SoH.
- Quantificar resultados, incertezas e limitações sem extrapolar as evidências.
- Especificar uma PoC de baixa energia, incluindo arquitetura, aquisição, processamento, segurança, métricas e protocolo de ensaio.

### 1.5 Delimitação do PF1

Este relatório cobre exclusivamente o PF1 (PSI3591), desde a fundamentação e revisão inicial até a avaliação integrada e a especificação da PoC. A PoC é tratada como uma entrega de projeto: arquitetura, requisitos, componentes funcionais, protocolo e critérios de avaliação.

Não são reivindicadas neste relatório a montagem física da plataforma, a implementação final de firmware, a calibração experimental dos sensores, a aquisição de dados próprios em bancada ou a validação física do conjunto. Também não fazem parte do núcleo obrigatório desta etapa a homologação automotiva, o gerenciamento de packs, o balanceamento de células, o acionamento de contatores, a EIS embarcada, a previsão de vida útil remanescente (RUL), o aprendizado de máquina ou um Digital Twin.

O objeto de análise é uma plataforma experimental de monitoramento e estimação, inicialmente em nível de célula. Não se trata de um BMS automotivo comercial, certificado ou apto a gerenciar diretamente uma bateria de tração.

---

## 2. Fundamentação teórica

### 2.1 Grandezas elétricas e térmicas

A arquitetura conceitual distingue as grandezas observadas das variáveis internas estimadas. O vetor de medições é representado por:

[
y(t)=
\begin{bmatrix}
V(t) & I(t) & T(t)
\end{bmatrix}^{T},
]

em que (V(t)) é a tensão terminal, (I(t)) é a corrente e (T(t)) é a temperatura medida. O vetor de estados pode incluir SoC e estados dinâmicos do modelo, enquanto parâmetros como resistência, capacidade e constantes de tempo caracterizam a célula e podem variar com condições e envelhecimento.

A tensão terminal contém a contribuição da tensão de equilíbrio e das quedas associadas à corrente e à dinâmica interna. A corrente é a variável integrada na contagem de Coulomb. A temperatura influencia capacidade disponível, resistência, dinâmica e relação OCV–SoC. A capacidade (Q), por sua vez, depende do estado de envelhecimento e das condições do ensaio.

É importante distinguir capacidade elétrica, expressa em Ah, de energia, expressa em Wh. A energia depende da integral do produto entre tensão e corrente ao longo do tempo, enquanto a capacidade corresponde à integral da corrente. Do mesmo modo, C-rate, profundidade de descarga (DoD), tensão nominal e tensão terminal descrevem aspectos diferentes da operação.

### 2.2 Estado de Carga — SoC

O SoC representa a carga disponível normalizada por uma capacidade de referência. Neste projeto, sua interpretação depende da convenção de corrente, do estado inicial e da capacidade de referência adotada.

A contagem de Coulomb calcula a evolução do estado integrando a corrente:

[
SoC_k=SoC_{k-1}-\frac{\eta I_k\Delta t}{Q},
]

em que (eta) representa a eficiência considerada, (I_k) é a corrente segundo a convenção de sinal adotada, (Delta t) é o intervalo de amostragem e (Q) é a capacidade de referência. O sinal deve ser ajustado de acordo com a convenção de carga e descarga de cada dataset.

A principal vantagem da contagem de Coulomb é sua simplicidade e interpretabilidade. Suas limitações são o erro no estado inicial, o offset do sensor de corrente, o ruído, a incerteza de capacidade e a acumulação de erro ao longo do tempo. Por isso, CC é adequado como baseline, mas não deve ser tratado como uma referência perfeita quando os mesmos sinais são utilizados tanto para gerar a referência quanto para avaliar o algoritmo.

### 2.3 Tensão de circuito aberto — OCV

A tensão de circuito aberto é uma aproximação da tensão de equilíbrio da célula após condições adequadas de repouso. A relação OCV–SoC depende da química, da temperatura e do histórico de carga e descarga. Durante operação dinâmica, a tensão terminal não pode ser igualada diretamente à OCV sem considerar as quedas ôhmicas e a polarização.

As curvas OCV de carga e descarga do conjunto CALCE analisado apresentam separação média da ordem de 55–57 mV. Essa histerese é relevante, sobretudo em regiões de baixa inclinação da curva OCV–SoC, nas quais uma pequena variação de tensão pode corresponder a uma grande incerteza de SoC.

### 2.4 Modelos elétricos equivalentes

Modelos de circuito equivalente (*Equivalent Circuit Models*, ECM) representam o comportamento terminal da bateria por uma fonte de tensão dependente do estado e componentes resistivos e dinâmicos. Sua utilidade está no compromisso entre fidelidade, identificabilidade e custo computacional.

#### 2.4.1 Modelo Rint

O modelo Rint utiliza uma fonte OCV e uma resistência série:

[
V_t=OCV(SoC)-R_0I.
]

É simples e útil como baseline, mas não representa explicitamente a relaxação e a polarização dinâmica após variações de corrente.

#### 2.4.2 Modelo de Thévenin 1RC

O modelo 1RC adiciona um ramo resistivo-capacitivo, representado por um estado de tensão de polarização (V_1):

[
V_t=OCV(SoC)-R_0I-V_1,
]

[
\frac{dV_1}{dt}=-\frac{V_1}{R_1C_1}+\frac{I}{C_1},
qquad
\frac{dSoC}{dt}=-\frac{\eta I}{Q}.
]

O ramo RC introduz uma dinâmica de relaxação ausente no Rint. Seus parâmetros podem depender de SoC e temperatura. Neste trabalho, foram avaliadas aproximações com parâmetros constantes por identificação em perfis específicos. A qualidade do ajuste e a identificabilidade dos parâmetros precisam ser avaliadas separadamente: menor erro terminal não significa que todos os parâmetros tenham sido identificados como propriedades físicas únicas.

#### 2.4.3 Modelo 2RC

Um segundo ramo RC pode representar mais de uma escala temporal, mas aumenta o número de parâmetros e a complexidade de identificação e estimação. O 2RC foi mantido como hipótese de extensão, não como requisito. A evidência obtida com 1RC não justificou ampliar a ordem do modelo nesta etapa.

### 2.5 Estimação por Filtro de Kalman Estendido

O EKF é um estimador recursivo que combina a previsão de um modelo dinâmico com a correção baseada na diferença entre observação e previsão. Em um modelo não linear de bateria, o estado pode incluir SoC e a tensão de polarização do ramo RC. A etapa de previsão propaga o estado e a covariância; a etapa de correção utiliza a tensão medida e a equação de observação linearizada.

O desempenho do EKF depende da qualidade do ECM, dos parâmetros identificados, das matrizes de covariância de processo e medição, da inicialização e da observabilidade das medições. Portanto, o filtro não deve ser tratado como uma caixa-preta nem considerado superior ao CC apenas por ser mais sofisticado.

A forma de Joseph para atualização da covariância foi investigada como alternativa numericamente robusta. Nos casos avaliados, ela não alterou de forma mensurável as trajetórias de SoC em comparação à atualização original, embora seja uma formulação apropriada para preservar propriedades numéricas da matriz de covariância.

### 2.6 Estado de Saúde — SoH

SoH não possui uma única definição independente de aplicação. Os indicadores podem ser baseados em capacidade, resistência ou energia, e sua interpretação depende do nível de análise (célula, módulo ou pack), da referência e do protocolo.

O indicador principal adotado neste trabalho é:

[
SoH_Q(k)=\frac{Q(k)}{Q_{ref}}\times100\%.
]

A referência principal é a primeira capacidade válida medida da própria célula ((Q_{ref}=Q_0)), permitindo acompanhar a perda relativa em relação à condição inicial individual. A capacidade nominal de 2 Ah do conjunto NASA é mantida separadamente para análises em relação ao limiar absoluto de 1,4 Ah. Essas normalizações respondem a perguntas diferentes.

A resistência pode complementar o diagnóstico, mas resistência ôhmica, resistência DC por pulso e parâmetros de EIS não são grandezas intercambiáveis. Dependem de estado de carga, temperatura, amplitude e duração do pulso, frequência e método de ajuste. Por isso, a análise de Re e Rct neste trabalho não foi convertida em um indicador SoH_R.

---

## 3. Revisão bibliográfica e trabalhos relacionados

### 3.1 Estratégia da revisão

A revisão foi organizada por função metodológica, evitando reunir resumos desconectados. Cada referência foi examinada quanto ao problema tratado, dados, método, resultados reportados, limitações e relação com as decisões do projeto. As matrizes bibliográficas e os relatórios temáticos estão versionados no repositório.

### 3.2 Modelagem elétrica: Hu, Li e Peng (2012)

Hu, Li e Peng comparam modelos de circuito equivalente para baterias Li-ion, considerando precisão, complexidade e robustez. A contribuição para este trabalho é sustentar a avaliação progressiva de modelos e a necessidade de justificar a complexidade adicional por um ganho mensurável.

O artigo é utilizado como referência de modelagem elétrica, não como definição direta de SoH. A escolha do modelo deve considerar a qualidade da previsão de tensão e o custo de identificação e execução.

### 3.3 Estimação de SoC: Plett (2004), Partes 1–3

A série de Plett organiza os fundamentos de estimação em BMS, a modelagem e identificação da célula e a estimação de estados e parâmetros por EKF. Sua contribuição é estruturar a relação entre modelo, identificação e filtro, mostrando que o EKF depende de uma representação elétrica coerente e de parâmetros adequados.

A série orienta a implementação do EKF e a análise de parâmetros que podem variar com envelhecimento. Não deve, entretanto, ser citada como origem da definição operacional de SoH_Q utilizada neste relatório.

### 3.4 OCV–SoC e temperatura: Xing et al. (2014)

Xing et al. estudam estimação de SoC por OCV sob diferentes temperaturas. A referência é pertinente à caracterização OCV–SoC e à necessidade de controlar ou modelar a temperatura. No projeto, essa relação é especialmente importante porque os dados CALCE utilizados para a avaliação dinâmica estão restritos a 25 °C.

### 3.5 Estado de Saúde: Berecibar et al. (2016) e Su, Xu e Dong (2024)

Berecibar et al. apresentam uma revisão crítica dos métodos de SoH para aplicações reais, discutindo requisitos, precisão, robustez e adequação a BMS. Su, Xu e Dong ampliam a análise das definições e métodos do nível de célula ao pack, distinguindo índices de capacidade, resistência e energia e famílias diretas, baseadas em modelo, orientadas a dados e híbridas.

Essas referências sustentam a necessidade de declarar o índice, a referência e o nível hierárquico. A escolha de capacidade é coerente com o dataset NASA disponível e com a possibilidade de auditar a integração da corrente. A resistência permanece complementar, pois sua interpretação depende do protocolo.

### 3.6 Síntese da revisão e lacunas

O conjunto bibliográfico sustenta as decisões centrais de modelagem e definição de SoH. Foram identificadas, contudo, lacunas para uma revisão mais abrangente: referências específicas sobre protocolo de capacidade por química; resistência DC versus EIS; recuperação aparente de capacidade e influência do repouso; análise IC/DV, caso venha a ser aprofundada; e estudos de viabilidade embarcada com medidas de RAM, flash e tempo de execução.

A síntese temática está organizada, mas a conferência final de cada citação diretamente nos PDFs — incluindo páginas, equações e correspondência entre afirmação e fonte — deve ser concluída antes da entrega acadêmica definitiva. Este relatório não inventa números de página nem atribui aos artigos resultados que pertencem às análises computacionais do projeto.

---

## 4. Metodologia e especificação experimental

### 4.1 Organização das evidências

A metodologia originalmente prevista contempla três níveis:

- **Nível A — dados sintéticos:** cenários controlados para estudar o efeito de erros iniciais, bias de corrente, ruído de tensão, erro de capacidade, aumento de resistência e perturbações de amostragem.
- **Nível B — datasets experimentais públicos:** CALCE para modelagem e SoC; NASA para envelhecimento e SoH.
- **Nível C — PoC física:** aquisição própria e comparação com instrumentos de referência.

No PF1, foram realizadas investigações computacionais e auditorias dos dados públicos. A PoC física foi especificada, mas não construída ou ensaiada. Resultados sintéticos e resultados de datasets públicos são apresentados separadamente; não se presume que uma simulação substitua validação independente.

### 4.2 Questões de pesquisa

As questões de pesquisa do plano original foram interpretadas conforme a evidência efetivamente disponível:

| ID | Questão | Evidência produzida no PF1 | Situação da resposta |
|---|---|---|---|
| QP1 | Qual a precisão de CC em condições nominais e sob erro inicial? | Implementação de CC e cenários de perturbação; referência CALCE operacional | Parcial: sensibilidade avaliada, mas a referência CALCE não é independente |
| QP2 | Como bias, ruído, capacidade e temperatura afetam a estimação? | Cenários computacionais e análise das condições dos datasets | Parcial: efeitos computacionais investigados; sem cadeia física caracterizada |
| QP3 | ECM + EKF reduz erro acumulado e sensibilidade à inicialização? | Comparação CC/EKF e investigação de histerese | Não demonstrada superioridade geral do EKF |
| QP4 | Rint, 1RC ou 2RC: qual complexidade se justifica? | Comparação de Rint e 1RC em seis casos célula/perfil | 1RC é candidato superior a Rint nos casos avaliados; 2RC não foi justificado |
| QP5 | Qual SoH é verificável com os dados disponíveis? | Auditoria de capacidade NASA e análise EIS | Respondida operacionalmente: SoH_Q offline |
| QP6 | Métodos mantêm desempenho em dados experimentais independentes? | Avaliação em CALCE e NASA, cada qual para sua finalidade | Parcial: dados públicos auditados, mas SoC sem referência independente |
| QP7 | Algoritmos são executáveis em MCU de baixo custo? | Requisitos e arquitetura especificados | Não avaliada em hardware; RAM, flash e tempo permanecem pendentes |
| QP8 | Resultados da PoC são coerentes com níveis anteriores? | Protocolo e critérios definidos | Não avaliada fisicamente no PF1 |

### 4.3 Métricas

Para o modelo de tensão, foram consideradas MAE, RMSE, erro máximo e comportamento dos resíduos. Para SoC, foram utilizados MAE, RMSE e erro máximo em pontos percentuais, sempre identificando a referência de comparação. Para SoH, foram analisados erro de capacidade, evolução do indicador e sensibilidade à referência. Para aquisição futura, foram especificados offset, erro médio, linearidade, repetibilidade e ruído. Para firmware futuro, foram definidos RAM, flash, tempo por iteração e frequência sustentável. Para telemetria, devem ser avaliadas taxa de dados, perda de mensagens e atraso quando pertinente.

---

## 5. Bases de dados e auditoria

### 5.1 CALCE — modelagem e SoC

Foram utilizados dados CALCE de células A123 A1-007 e A1-008. O conjunto analisado contém curvas OCV e perfis dinâmicos DST, US06 e FUDS, em condição de 25 °C.

Os arquivos dinâmicos têm aproximadamente 1 s entre amostras, mas os intervalos não são perfeitamente uniformes. Foi avaliada a dispersão dos intervalos e aplicada reamostragem quando necessário. A convenção de corrente foi verificada; a correlação após inversão do sinal ficou entre 0,999782 e 0,999970 nos sinais comparados. A seleção das planilhas foi realizada por heurística baseada no maior número de linhas com os canais necessários, e essa decisão está documentada como limitação de preparação.

As capacidades obtidas nos ensaios lentos C/20 foram:

| Célula | Capacidade de descarga (Ah) | Capacidade de carga (Ah) | Capacidade nominal (Ah) |
|---|---:|---:|---:|
| A1-007 | 1,0636 | 1,0601 | 1,1 |
| A1-008 | 1,0879 | 1,0851 | 1,1 |

A referência operacional de SoC foi construída por integração da corrente, com SoC inicial de 100% e capacidade de referência obtida no ensaio lento. Os arquivos CALCE auditados não fornecem uma trajetória independente de SoC instantâneo. Consequentemente, o erro nominal do CC é zero por construção e não representa uma medida independente de acurácia.

As curvas OCV de carga e descarga apresentam separação média de aproximadamente 55,48 mV e 56,72 mV para as células analisadas. A contribuição ôhmica aproximada foi estimada em 15,39 mV e 19,13 mV, respectivamente. A diferença entre as curvas OCV médias das duas células foi relativamente pequena, com RMS de aproximadamente 4,8 mV e máximo de 15,1 mV. Esses valores caracterizam o conjunto específico e não devem ser generalizados para toda a química LiFePO4.

**Limitações CALCE:** duas células, uma temperatura de 25 °C, seleção de planilhas por heurística e ausência de referência independente de SoC. Os resultados são úteis para comparar modelos e estimadores relativamente à referência operacional, não para afirmar acurácia absoluta em qualquer célula ou temperatura.

### 5.2 NASA — envelhecimento e SoH

Foram auditados os arquivos B0005, B0006, B0007 e B0018. O conjunto registra operações de carga, descarga e impedância. A auditoria identificou:

| Operação | B0005 | B0006 | B0007 | B0018 |
|---|---:|---:|---:|---:|
| Operações totais | 616 | 616 | 616 | 319 |
| Cargas | 170 | 170 | 170 | 134 |
| Descargas | 168 | 168 | 168 | 132 |
| Medições EIS | 278 | 278 | 278 | 53 |
| Temperatura ambiente registrada | 24 °C | 24 °C | 24 °C | 24 °C |

O protocolo descrito pelo README NASA indica carga CC a 1,5 A até 4,2 V, seguida de CV até corrente de 20 mA; descarga CC a 2 A; limites físicos de descarga diferentes por célula (2,7 V para B0005, 2,5 V para B0006, 2,2 V para B0007 e 2,5 V para B0018); e medições EIS entre 0,1 Hz e 5 kHz. O critério nominal de fim de vida descrito é capacidade inferior a 1,4 Ah, correspondente a 70% de 2 Ah.

O campo Capacity é descrito como capacidade de descarga até 2,7 V, embora o algoritmo exato de cálculo não seja publicado no README. A auditoria reproduziu esse campo integrando, pelo método trapezoidal, o módulo de Current_measured até a primeira amostra com tensão menor ou igual a 2,7 V, inclusive e sem interpolar o cruzamento:

[
Q=\frac{1}{3600}\sum_{i=1}^{N-1}
\frac{|I_i|+|I_{i+1}|}{2}(t_{i+1}-t_i).
]

A discrepância máxima entre a capacidade reconstruída e o campo NASA foi inferior a (5\times10^{-5}\) Ah nas 636 descargas. Trata-se de uma regra inferida empiricamente dos arquivos analisados, não de uma descrição oficial do algoritmo NASA.

A auditoria também registrou irregularidades sem removê-las silenciosamente: intervalos de amostragem distintos em parte das descargas; ocorrências de tensão anômala e registros incompletos em operações de carga; diferenças entre o limite físico de descarga e o corte de 2,7 V usado no campo Capacity; e convenção inconsistente em Current_load em parte das descargas. Por isso, a reconstrução foi baseada em Current_measured.

A temperatura ambiente de 24 °C não representa a temperatura efetiva da célula durante a descarga. As médias medidas foram aproximadamente 32,79 °C em B0005, 32,79 °C em B0006, 32,37 °C em B0007 e 31,09 °C em B0018. Os máximos chegaram a 41,45 °C, 42,01 °C, 42,33 °C e 38,88 °C, respectivamente. Não foi aplicada correção causal de capacidade por temperatura, pois as condições disponíveis não permitem isolar esse efeito de corrente, repouso e demais variáveis.

### 5.3 Integridade e rastreabilidade

Os dados originais foram mantidos separados dos dados processados. A auditoria NASA possui scripts Python, arquivos CSV, figuras e notas que documentam inventário, capacidade, impedância, consistência e recomendações. Para CALCE, os notebooks principais e de investigação registram importação, pré-processamento, identificação e comparação.

A estrutura do repositório separa documentação, literatura, dados brutos, modelos e resultados. Os arquivos processados e os manifestos de execução devem ser considerados parte da evidência: permitem rastrear as tabelas e figuras até os dados e rotinas que as produziram.

---

## 6. Modelagem elétrica e estimação de SoC

### 6.1 Procedimento de identificação

O modelo Rint foi mantido como baseline. O modelo de Thévenin 1RC foi identificado a partir dos perfis CALCE, com investigação de restrições físicas não negativas para R0 e R1 e remoção de um viés polinomial que não fazia parte da equação de observação do EKF candidato.

A avaliação mais relevante aplicou parâmetros identificados no perfil DST aos perfis DST, US06 e FUDS sem reajuste nos perfis de teste. Essa separação é importante: ajustar novamente os parâmetros em cada perfil poderia ocultar a falta de transferência entre condições.

### 6.2 Comparação Rint e 1RC — consolidação mais recente

A versão canônica da análise passou a ser o notebook `03_models/soc/SoC_Consolidação.ipynb`. A identificação foi refeita sem termos polinomiais de viés, com (R_0,R_1\geq0), e a grade de (	au) foi estendida até 3000 s. Os parâmetros são identificados no DST de cada célula e aplicados aos perfis DST, US06 e FUDS da mesma célula sem reajuste no perfil de teste.

| Célula | Perfil de teste | RMSE 1RC (mV) | RMSE Rint (mV) | Redução (mV) |
|---|---|---:|---:|---:|
| A1-007 | DST | 33,98 | 47,58 | 13,60 |
| A1-007 | US06 | 47,59 | 61,78 | 14,19 |
| A1-007 | FUDS | 49,25 | 61,94 | 12,70 |
| A1-008 | DST | 39,78 | 52,36 | 12,58 |
| A1-008 | US06 | 62,41 | 73,99 | 11,58 |
| A1-008 | FUDS | 56,01 | 67,85 | 11,84 |
| **Média** | — | **48,17** | **60,92** | **12,75** |

O 1RC reduziu o RMSE médio de tensão em aproximadamente **20,9%** frente ao Rint nos seis casos avaliados. Esse resultado sustenta o 1RC como candidato para previsão de tensão, não como modelo fisicamente validado nem como prova de acurácia absoluta de SoC.

A identificação DST produziu:

| Célula | (R_0) (mΩ) | (R_1) (mΩ) | (	au) ótimo (s) | Banda de 1% para (	au) (s) |
|---|---:|---:|---:|---:|
| A1-007 | 159,571 | 83,797 | 1280,014 | 139,784–3000 |
| A1-008 | 197,180 | 91,189 | 1799,606 | 117,890–3000 |

Apesar de os mínimos estarem no interior da grade, a banda de 1% alcança o limite superior de 3000 s. Logo, (	au) permanece pouco identificável: não deve ser apresentado como parâmetro físico pontual validado. A estrutura 1RC é útil para comparação de previsão de tensão nas condições estudadas, mas os parâmetros precisam de identificação e validação na célula física.

### 6.3 Investigação de histerese

A separação média entre OCV de carga e descarga foi de aproximadamente 55,48 mV em A1-007 e 56,72 mV em A1-008. A contribuição ôhmica estimada não explica toda a diferença, indicando histerese relevante para a química LiFePO₄.

O modelo com estado dinâmico de histerese reduziu o RMSE de tensão apenas marginalmente (aproximadamente 0,2–0,6 mV, dependendo da comparação), enquanto o EKF de três estados apresentou RMSE de SoC superior ao EKF 1RC de dois estados: média aproximada de 0,77 p.p. contra 0,36 p.p. no cenário nominal e 1,11 p.p. contra 0,58 p.p. com erro inicial de −20 p.p. na investigação específica de histerese.

**Decisão:** não incluir o estado dinâmico de histerese na configuração inicial do EKF. A histerese permanece como limitação da OCV média e hipótese física a reavaliar com ensaios específicos.

### 6.4 Coulomb Counting e EKF — resultados definitivos PF1-D4

O EKF foi reavaliado com a identificação consistente, sem viés polinomial e coerente com a equação de observação. A tabela principal utiliza a janela (t\geq600\,s), com perturbações aplicadas somente às entradas dos estimadores; a referência operacional permanece limpa.

A configuração de referência do EKF nesta comparação utiliza (V_1(0)=0). A revisão do notebook `03_models/soc/SoC_Consolidacao_revisado.ipynb` removeu o polinômio de viés da identificação e restringiu R₀,R₁ a valores não negativos, tornando a equação de identificação consistente com a observação usada pelo EKF. As médias aproximadas dos seis conjuntos célula/perfil são:

| Cenário | CC (RMSE, p.p.) | EKF 1RC, (V_1(0)=0) (RMSE, p.p.) | Interpretação |
|---|---:|---:|---|
| Nominal | 0,00 | 0,36 | CC é zero por construção da referência; EKF apresenta pequeno desacordo residual |
| Erro inicial de SoC −20 p.p. | 20,00 | 0,58 | EKF corrige grande parte do erro inicial nessa configuração |
| Bias de corrente +50 mA | 5,38 | 5,21 | EKF reduz modestamente o erro médio nos casos avaliados |
| Capacidade configurada −10% | 6,14 | 5,95 | EKF reduz modestamente o erro médio nos casos avaliados |

Os valores são RMSE em pontos percentuais de SoC, calculados contra a referência operacional CALCE. A referência é construída por integração de corrente com SoC inicial assumido em 100% e capacidade C/20; não existe ground truth independente de SoC instantâneo nos arquivos auditados. Portanto, esses resultados indicam concordância com a referência operacional sob as perturbações testadas, não acurácia absoluta.

A inicialização alternativa (V_1(0)=OCV(\hat z_0)-R_0I_0-V_{t,0}) mostrou sensibilidade importante ao erro de SoC inicial: no cenário SoC0 −20 p.p., o RMSE chegou a 51,46 p.p. em A1-008/US06. Essa opção não é recomendada como inicialização geral sem tratar o acoplamento entre erro de SoC e tensão de polarização.

Os parâmetros de ruído/covariância do EKF ainda são valores iniciais de projeto, não identificados a partir de uma cadeia física de sensores caracterizada. A forma de Joseph foi mantida por robustez numérica; não deve ser apresentada como responsável por ganho de acurácia.

### 6.5 Decisão de arquitetura de SoC

- **Baseline obrigatório:** Coulomb Counting.
- **Modelo elétrico candidato:** Thévenin 1RC sem histerese, pela redução do RMSE de tensão frente ao Rint nos seis casos avaliados.
- **Estimador comparativo:** EKF de dois estados [SoC, V1], com (V_1(0)=0) como hipótese experimental de referência, não como inicialização universal validada.
- **Modelo baseline de complexidade:** Rint.
- **Não incluir na primeira versão:** estado dinâmico de histerese, 2RC, ML ou RUL.
- **Condição de uso embarcado:** identificar parâmetros e caracterizar sensores na célula física; validar em ensaios separados dos utilizados para identificação.

Não afirmar que EKF é universalmente superior ao CC. O resultado depende da perturbação, da inicialização, do modelo e da referência. O cenário nominal favorece CC por construção, enquanto os cenários sintéticos perturbados mostram benefícios específicos do EKF. A ausência de referência independente continua sendo a principal limitação para qualquer alegação de acurácia absoluta.
---

## 7. Definição e análise de SoH

### 7.1 Indicador adotado

O indicador principal foi definido como:

[
SoH_Q(k)=\frac{Q(k)}{Q_0}\times100\%,
]

em que (Q_0) é a primeira capacidade válida da própria célula. A capacidade nominal de 2 Ah é mantida separadamente para avaliar o critério absoluto de 1,4 Ah. Essa distinção evita confundir variação inicial entre células com degradação ao longo do ensaio.

### 7.2 Resultados por célula

| Célula | Descargas | Q inicial (Ah) | Q final (Ah) | SoH final relativo a Q₀ |
|---|---:|---:|---:|---:|
| B0005 | 168 | 1,8565 | 1,3251 | 71,38% |
| B0006 | 168 | 2,0353 | 1,1857 | 58,25% |
| B0007 | 168 | 1,8911 | 1,4325 | 75,75% |
| B0018 | 132 | 1,8550 | 1,3411 | 72,29% |
| **Total** | **636** | — | — | — |

A sensibilidade à escolha da referência foi avaliada comparando Q₀ com a média das primeiras três e cinco descargas. A diferença máxima no SoH final ficou abaixo de 0,6 ponto percentual. As médias iniciais, entretanto, já incorporam parte da queda observada nas primeiras descargas. Por isso, Q₀ foi mantida como referência operacional principal, com a sensibilidade registrada.

### 7.3 Oscilações e recuperação aparente

As séries de capacidade apresentam oscilações e aumentos entre descargas consecutivas: 36 transições em B0005, 27 em B0006, 47 em B0007 e 21 em B0018. Esses aumentos foram preservados; não foi imposta monotonicidade nem suavização artificial.

Foi investigada a associação entre o intervalo temporal entre operações e a variação de capacidade. A associação foi heterogênea entre células. Como o intervalo inclui carga e outras operações, não equivale a repouso puro. Portanto, não se atribui causalmente o aumento de capacidade ao repouso ou à recuperação eletroquímica.

### 7.4 EOL e limiares

Foram comparados dois critérios: 70% da capacidade inicial individual e 1,4 Ah (70% da capacidade nominal de 2 Ah). Para evitar interpretar cruzamentos isolados como fim de vida, foram separados primeiro cruzamento e início do último trecho contínuo abaixo do limiar.

| Célula | Limiar | Primeiro cruzamento | Início do trecho final abaixo | Comprimento do trecho final |
|---|---|---:|---:|---:|
| B0005 | 70% de Q₀ | 162 | Não há | 0 |
| B0005 | 1,4 Ah | 125 | 125 | 44 |
| B0006 | 70% de Q₀ | 102 | 106 | 63 |
| B0006 | 1,4 Ah | 109 | 122 | 47 |
| B0007 | 70% de Q₀ | Não cruzou | Não há | 0 |
| B0007 | 1,4 Ah | Não cruzou | Não há | 0 |
| B0018 | 70% de Q₀ | Não cruzou | Não há | 0 |
| B0018 | 1,4 Ah | 97 | 123 | 10 |

B0005 cruzou transitoriamente 70% de Q₀ na descarga 162, mas voltou acima do limiar e terminou em 71,38%. B0006 apresentou degradação mais acentuada e trecho final persistente abaixo dos dois critérios. B0007 não cruzou nenhum dos limiares no intervalo observado. B0018 cruzou 1,4 Ah, mas não 70% de Q₀. A regra de persistência é uma análise exploratória da janela disponível e não substitui uma declaração oficial de EOL.

### 7.5 EIS e resistência

Foram inventariadas 887 medições EIS. As inclinações lineares simples de Re e Rct por 100 descargas foram:

| Célula | Medições EIS | Inclinação Re (mΩ/100 descargas) | Inclinação Rct (mΩ/100 descargas) |
|---|---:|---:|---:|
| B0005 | 278 | +10,60 | +12,14 |
| B0006 | 278 | +10,70 | +15,82 |
| B0007 | 278 | +17,98 | +18,15 |
| B0018 | 53 | +3,15 | −0,20 |

B0005–B0007 apresentam tendência crescente de Re e Rct; B0018 possui cobertura EIS menor e comportamento distinto. Embora as tendências em nível possam acompanhar o envelhecimento, as correlações entre primeiras diferenças de resistência e capacidade são pequenas ou inconsistentes. Além disso, os arquivos analisados não documentam integralmente o procedimento de estimação de Re/Rct nem fornecem o vetor de frequências correspondente. Assim, não foi definido SoH_R.

### 7.6 Sensibilidade à amostragem

A análise corrigida de sensibilidade comparou a integração em dados reduzidos com os dados originais no mesmo instante de cruzamento interpolado de 2,7 V. Para fatores de redução 2 a 5, a cobertura foi de 100%.

| Fator de redução | MAE médio (mAh) | RMSE médio (mAh) | Maior erro absoluto (mAh) |
|---:|---:|---:|---:|
| 2 | 3,01 | 3,12 | 7,81 |
| 3 | 3,23 | 4,28 | 17,30 |
| 4 | 4,29 | 5,80 | 27,11 |
| 5 | 5,76 | 7,69 | 37,32 |

O fator 2 é um candidato inicial para investigação de aquisição, não uma taxa de amostragem definida para o firmware. O teste mede erro numérico de integração em dados já adquiridos e não avalia ruído, aliasing, filtros, sensores ou sincronismo da plataforma física.

### 7.7 Decisão de SoH

O resultado de SoH do PF1 é uma série histórica offline e auditável baseada em capacidade. Não foi desenvolvido um estimador online de SoH, nem um método baseado em EKF, aprendizado de máquina, resistência ou EIS. Para a futura PoC, o SoH_Q deverá ser atualizado após um ensaio de capacidade com protocolo definido. Na ausência de um ensaio de referência, o sistema deverá apresentar o último valor caracterizado ou indicar indisponibilidade, nunca sugerir uma medição contínua que não foi realizada.

---

## 8. Avaliação integrada e discussão

### 8.1 Integração das duas frentes

As frentes de SoC e SoH respondem a perguntas diferentes e utilizam datasets distintos. O CALCE fornece dados para investigar OCV–SoC, identificação e previsão de tensão em perfis dinâmicos. O NASA fornece séries de capacidade e impedância para analisar envelhecimento e SoH. Não se combinam os dois conjuntos como se fossem uma única população ou campanha experimental.

A cadeia funcional proposta é:

[
(V,I,T,t)\rightarrow\text{modelo elétrico}\rightarrow\text{estimação de SoC}
]

e, em paralelo,

[
\text{ensaio de descarga de referência}\rightarrow Q\rightarrow SoH_Q.
]

A primeira cadeia é orientada à estimação de estado durante operação. A segunda depende de um ensaio de capacidade definido e, portanto, é tratada como indicador offline.

### 8.2 Síntese das decisões técnicas

| Elemento | Decisão do PF1 | Evidência e ressalva |
|---|---|---|
| Modelo baseline | Rint | Simples; não representa relaxação |
| Modelo candidato | Thévenin 1RC sem histerese | Menor RMSE de tensão que Rint nos seis casos CALCE avaliados |
| Modelo 2RC | Não adotado | Ganho adicional não demonstrado como necessário |
| SoC baseline | Coulomb Counting | Transparente; sensível a inicialização, bias e capacidade |
| SoC alternativo | EKF com [SoC, V1] | Implementado, mas sem superioridade geral demonstrada |
| Histerese | Limitação documentada | Estado dinâmico testado melhora tensão marginalmente e piora comparação de SoC |
| SoH principal | SoH_Q por capacidade | Auditoria reproduzível em 636 descargas NASA |
| Resistência/EIS | Complementar | Sem base suficiente para SoH_R |
| SoH online | Não reivindicado | Indicador offline após ensaio de capacidade |
| PoC | Especificada | Não construída nem validada fisicamente no PF1 |

### 8.3 Resposta consolidada às questões de pesquisa

A QP1 foi parcialmente respondida: a contagem de Coulomb foi implementada e sua sensibilidade a condições iniciais e perturbações foi investigada, mas a referência CALCE não permite medir acurácia absoluta.

A QP2 foi investigada computacionalmente por cenários de perturbação e pela análise das condições dos datasets. A quantificação dos efeitos em uma cadeia física de sensores permanece pendente, pois não houve caracterização metrológica da PoC.

A QP3 não confirmou superioridade geral do EKF. O filtro corrigiu parte de erros iniciais em cenários específicos, mas não superou CC em todas as perturbações avaliadas. A decisão é mantê-lo como candidato experimental, não como método comprovadamente superior.

A QP4 favorece o 1RC em relação ao Rint para previsão de tensão nas condições CALCE estudadas. O ganho foi consistente nos seis casos de transferência de parâmetros DST para DST/US06/FUDS. Não foi demonstrada necessidade de 2RC. A identificabilidade de tau continua limitada.

A QP5 foi respondida operacionalmente: SoH baseado em capacidade é o indicador mais verificável com os dados NASA disponíveis. A regra de reconstrução do campo Capacity foi auditada, e as limitações de referência e protocolo foram documentadas.

A QP6 foi parcialmente respondida. Houve avaliação em datasets públicos independentes da implementação, mas a frente de SoC não dispõe de uma referência independente de SoC instantâneo no CALCE. A frente de SoH possui uma referência de capacidade publicada no dataset, cuja regra foi reproduzida empiricamente.

A QP7 não foi avaliada em hardware. A especificação define requisitos de memória, tempo e frequência que deverão ser medidos quando houver implementação embarcada.

A QP8 não pode ser respondida experimentalmente no PF1 porque a PoC física ainda não foi construída. O PF1 entrega a arquitetura e o protocolo necessários para que essa avaliação seja conduzida de forma controlada posteriormente.

### 8.4 Ameaças à validade

1. **Representatividade CALCE:** somente duas células A123 e ensaios a 25 °C.
2. **Referência de SoC:** integração por CC, não independente dos sinais usados na avaliação.
3. **Identificabilidade:** tau e parâmetros de histerese apresentam bandas largas e/ou ótimos nos limites da grade.
4. **Modelo OCV:** histerese carga/descarga da ordem de 55–57 mV.
5. **EKF:** covariâncias e erros de sensores não foram obtidos de uma cadeia física caracterizada.
6. **Representatividade NASA:** quatro células e condições de ensaio específicas.
7. **Capacity NASA:** regra exata de integração inferida empiricamente, não publicada no README.
8. **EIS:** procedimento e frequências não estão suficientemente documentados nos arquivos analisados.
9. **Amostragem:** sensibilidade numérica offline não substitui avaliação de sensores e firmware.
10. **Bibliografia:** a conferência final dos PDFs, páginas e citações permanece necessária.
11. **PoC:** não há construção, caracterização metrológica ou validação física executada no PF1.

---

## 9. Especificação funcional da prova de conceito

### 9.1 Objetivo e nível de aplicação

A PoC foi especificada como plataforma experimental embarcada de baixo custo para uma célula Li-ion. Deve adquirir tensão, corrente e temperatura, associar as amostras a uma base temporal comum, calcular SoC por CC, permitir a execução comparativa de um EKF associado ao 1RC e registrar os dados para análise. O SoH_Q será calculado após ensaio de capacidade de referência.

A PoC não é um BMS automotivo comercial, não gerencia pack série/paralelo e não fornece proteção certificada. As proteções da bancada devem ser independentes dos algoritmos de estimação.

### 9.2 Arquitetura funcional

A arquitetura proposta contém:

1. **Célula sob teste:** uma célula individual, com limites de tensão, corrente e temperatura definidos previamente.
2. **Aquisição de tensão:** divisor/condicionamento e conversão analógico-digital compatíveis com a faixa da célula e a resolução necessária.
3. **Aquisição de corrente:** sensor adequado à faixa e ao sentido de corrente, com atenção especial ao offset, pois seu erro se acumula na integração de CC.
4. **Aquisição de temperatura:** sensor em posição definida e com acoplamento térmico repetível.
5. **Microcontrolador:** sincronização, aquisição, pré-processamento, CC e eventual EKF.
6. **Armazenamento e comunicação:** registro local de dados brutos e estimados, com timestamp, versão de algoritmo e flags.
7. **Aplicação externa:** visualização, inspeção, exportação e análise histórica.

### 9.3 Requisitos funcionais

- Medir tensão, corrente e temperatura da célula.
- Manter timestamp comum ou sincronização documentada entre canais.
- Registrar dados brutos sem confundi-los com grandezas filtradas ou estimadas.
- Executar CC localmente.
- Permitir a execução do EKF candidato quando a cadeia de medição estiver caracterizada.
- Registrar SoC, versão do algoritmo, parâmetros e flags de operação.
- Continuar a função local de aquisição/estimação sem depender de conectividade externa.
- Armazenar dados localmente e disponibilizar comunicação para configuração e visualização.
- Calcular SoH_Q somente após ensaio de capacidade de referência.

### 9.4 Requisitos de aquisição e metrologia

A faixa elétrica, resolução, frequência de amostragem e exatidão devem ser fechadas após a seleção da célula, da corrente máxima e dos sensores. A análise NASA sugere que a redução por fator 2 apresentou erro médio baixo na integração estudada, mas esse resultado não define a taxa de amostragem do sistema. A decisão deverá considerar dinâmica dos sinais, ruído, largura de banda, filtros, sincronismo, memória e custo computacional.

Antes de avaliar o EKF, a cadeia de medição deve ser caracterizada. São necessários ensaios de offset, linearidade, repetibilidade, ruído e comparação com instrumentos de referência. O offset do sensor de corrente é especialmente crítico para CC.

### 9.5 Algoritmos e processamento

- **Baseline:** CC.
- **Modelo elétrico candidato:** Thévenin 1RC sem histerese.
- **Estimador comparativo:** EKF com estado [SoC, V1], condicionado à caracterização dos sensores e à validação.
- **SoH:** indicador offline SoH_Q após ensaio de capacidade.
- **Não incluídos na configuração inicial:** 2RC, EKF com estado dinâmico de histerese, SoH por EIS/resistência, RUL e aprendizado de máquina.

A especificação não fixa ainda valores finais de componentes, célula, microcontrolador ou sensores. ESP32 e outros componentes citados como possibilidades não devem ser interpretados como seleção aprovada. A escolha depende de disponibilidade, faixa elétrica, orçamento e recursos computacionais.

### 9.6 Segurança

A PoC deve operar em baixa energia e em condições compatíveis com a infraestrutura de bancada. Deve possuir proteção externa apropriada, limites de tensão, corrente e temperatura, condições de parada e supervisão. A proteção de segurança não pode depender exclusivamente do software de estimação. Não se pretende implementar isolamento para alta tensão, acionamento de contatores ou proteção automotiva certificada.

### 9.7 Protocolo experimental proposto

O protocolo futuro deve documentar, para cada ensaio:

- identificação da célula e condições iniciais;
- estado de carga inicial e procedimento para estabelecê-lo;
- corrente, tensão de corte, temperatura e duração;
- período de repouso antes e depois do ensaio;
- frequência de amostragem, sincronismo e filtros;
- instrumento de referência e incertezas;
- critérios de interrupção e segurança;
- variáveis brutas, grandezas estimadas e versão do algoritmo.

Os ensaios devem incluir descarga controlada, repouso, repetição e ao menos um perfil de corrente variável compatível com a infraestrutura. Para SoH_Q, a capacidade deve ser calculada por integração da corrente sob protocolo fixo, com limite de tensão definido e temperatura registrada.

### 9.8 Critérios de avaliação

| Objeto | Métricas/critério |
|---|---|
| Modelo de tensão | MAE, RMSE, erro máximo e análise temporal dos resíduos |
| SoC | MAE, RMSE, erro máximo, erro final e tempo de convergência, com referência identificada |
| SoH | Erro de capacidade e estabilidade do protocolo, quando houver referência |
| Sensores | Offset, erro médio, linearidade, repetibilidade e ruído |
| Firmware | RAM, flash, tempo por iteração e frequência sustentável |
| Telemetria | Taxa de dados, perda de mensagens e atraso |
| Segurança | Limites, condições de parada e independência das proteções |

### 9.9 Riscos e decisões em aberto

A seleção de componentes e o orçamento final permanecem pendentes. Também não há confirmação de ciclador ou instrumento de referência dedicado para SoC. Sem instrumento independente, a avaliação física de SoC deverá continuar descrita como relativa à referência metrológica por integração de corrente, com incertezas explicitadas.

O principal risco técnico é atribuir ao estimador erros que se originam nos sensores ou na referência. Por isso, a caracterização metrológica precede a comparação dos algoritmos. Outro risco é aumentar a complexidade antes de demonstrar necessidade: o gate de decisão exige evidência para 2RC, histerese, EIS ou métodos orientados a dados.

---

## 10. Conclusões

O PF1 estabeleceu uma base teórica, computacional e documental para uma plataforma experimental de monitoramento de baterias Li-ion. Foram organizadas as referências bibliográficas de SoC e SoH, auditados os dados CALCE e NASA, implementados modelos elétricos e estimadores de SoC, definido um indicador operacional de SoH baseado em capacidade, consolidados os resultados e especificada a PoC de célula única.

Na frente de modelagem, o modelo de Thévenin 1RC sem histerese apresentou menor erro de previsão de tensão que o Rint nos seis pares célula/perfil CALCE avaliados, com redução média de aproximadamente 20,9% no RMSE na consolidação mais recente. Esse resultado justifica manter o 1RC como candidato de referência. Contudo, a identificabilidade de tau permanece limitada, de modo que não se afirma que os parâmetros estejam fisicamente validados ou sejam universais.

Na frente de SoC, CC permanece como baseline e o EKF foi implementado e avaliado. A evidência não demonstra superioridade geral do EKF. A referência operacional do CALCE é construída por integração de corrente, sem trajetória independente de SoC, o que impede alegações de acurácia absoluta. A inclusão explícita de histerese trouxe ganho pequeno de previsão de tensão e piorou a comparação de SoC; por isso, o estado adicional não foi incorporado à configuração candidata.

Na frente de SoH, a auditoria NASA reproduziu o campo Capacity com discrepância máxima inferior a 5 × 10⁻⁵ Ah em 636 descargas. O SoH_Q baseado na primeira capacidade válida de cada célula resultou em 71,38% para B0005, 58,25% para B0006, 75,75% para B0007 e 72,29% para B0018 ao final das séries. A análise preservou oscilações reais dos dados e distinguiu limiares relativos e absolutos. Re e Rct foram mantidos como indicadores complementares, sem definir SoH_R devido às limitações de documentação e consistência.

A arquitetura recomendada para a PoC combina aquisição V/I/T, CC como baseline, 1RC como modelo candidato de previsão de tensão e EKF de dois estados como ramo comparativo condicionado à caracterização e validação física. O SoH_Q será tratado como indicador offline, calculado após ensaio de capacidade. A especificação contempla arquitetura, requisitos, aquisição, segurança, armazenamento, comunicação, protocolo e métricas. A construção física e a validação experimental não foram executadas no PF1 e não são necessárias para caracterizar as entregas computacionais e de especificação desta etapa.

Em síntese, o PF1 conclui com uma abordagem tecnicamente fundamentada e avaliada computacionalmente, com decisões de arquitetura justificadas e limitações documentadas. O trabalho não demonstra ainda uma plataforma física validada, uma medição absoluta de SoC ou um estimador online de SoH. Sua contribuição está em estabelecer, com rastreabilidade aos dados e aos resultados, quais métodos são candidatos plausíveis, quais não demonstraram ganho suficiente e quais condições precisam ser atendidas para uma avaliação física rigorosa.

---

## 11. Referências

- BERECIBAR, M. et al. Critical review of state of health estimation methods of Li-ion batteries for real applications. *Renewable and Sustainable Energy Reviews*, v. 56, p. 572–587, 2016. DOI: [10.1016/j.rser.2015.11.042](https://doi.org/10.1016/j.rser.2015.11.042).
- HU, X.; LI, S.; PENG, H. A comparative study of equivalent circuit models for Li-ion batteries. *Journal of Power Sources*, v. 198, p. 359–367, 2012. DOI: [10.1016/j.jpowsour.2011.10.013](https://doi.org/10.1016/j.jpowsour.2011.10.013).
- NASA PROGNOSTICS CENTER OF EXCELLENCE. *Battery Data Set*. NASA PCoE. Disponível em: [DASHlink — Battery Data Set](https://c3.ndc.nasa.gov/dashlink/resources/133/). Consultado conforme documentação armazenada em `02_data/NASA/README.md`.
- PLETT, G. L. Extended Kalman filtering for battery management systems of LiPB-based HEV battery packs: Part 1 — Background. *Journal of Power Sources*, v. 134, n. 2, p. 252–261, 2004. DOI: [10.1016/j.jpowsour.2004.02.031](https://doi.org/10.1016/j.jpowsour.2004.02.031).
- PLETT, G. L. Extended Kalman filtering for battery management systems of LiPB-based HEV battery packs: Part 2 — Modeling and identification. *Journal of Power Sources*, v. 134, n. 2, p. 262–276, 2004. DOI: [10.1016/j.jpowsour.2004.02.032](https://doi.org/10.1016/j.jpowsour.2004.02.032).
- PLETT, G. L. Extended Kalman filtering for battery management systems of LiPB-based HEV battery packs: Part 3 — State and parameter estimation. *Journal of Power Sources*, v. 134, n. 2, p. 277–292, 2004. DOI: [10.1016/j.jpowsour.2004.02.033](https://doi.org/10.1016/j.jpowsour.2004.02.033).
- SU, L.; XU, Y.; DONG, Z. State-of-health estimation of lithium-ion batteries: A comprehensive literature review from cell to pack levels. *Energy Conversion and Economics*, v. 5, n. 4, p. 224–242, 2024. DOI: [10.1049/enc2.12125](https://doi.org/10.1049/enc2.12125).
- XING, Y. et al. State of charge estimation of lithium-ion batteries using the open-circuit voltage at various ambient temperatures. *Applied Energy*, v. 113, p. 106–115, 2014. DOI: [10.1016/j.apenergy.2013.07.008](https://doi.org/10.1016/j.apenergy.2013.07.008).

---

## 12. Rastreabilidade dos artefatos do repositório

O relatório sintetiza os documentos, notebooks, scripts e resultados versionados. Os caminhos abaixo permitem consultar os detalhes e reproduzir as análises.

### 12.1 Planejamento e documentação geral

- `00_docs/PLANO_DE_DESENVOLVIMENTO.md` — checklist e evidências das entregas do PF1.
- `00_docs/avaliacao_integrada_pf1.md` — avaliação integrada D5.
- `00_docs/especificacao_poc/01_especificacao_poc_pf1.md` — especificação funcional D6.
- `00_docs/especificacao_poc/02_bom_orcamento_referencial.md` — BOM e preços referenciais.
- `00_docs/PF1_apresentacao_intermediaria_BMS_v01.pptx` — apresentação intermediária.
- `00_docs/Relatorio_PF1_apresentacao_intermediaria_BMS_v01.docx` — relatório intermediário.
- `00_docs/Reuniões.docx` — registros de reuniões.
- `00_docs/Diagnóstico Inteligente de BMS-ideia_base.docx` — proposta inicial.

### 12.2 Bibliografia

- `01_literature/` — PDFs de referência.
- `00_docs/analise_bibliografica_soc/01_analise_bibliografica_soc.md`
- `00_docs/analise_bibliografica_soc/02_matriz_bibliografica_soc.md`
- `00_docs/analise_bibliografica_soc/03_pendencias_e_plano.md`
- `00_docs/analise_bibliografica_soc/04_relatorio_consolidado_soc.md`
- `00_docs/analise_bibliografica_soh/01_analise_bibliografica.md`
- `00_docs/analise_bibliografica_soh/02_auditoria_nasa.md`
- `00_docs/analise_bibliografica_soh/03_matriz_bibliografica.md`
- `00_docs/analise_bibliografica_soh/04_pendencias_e_plano.md`
- `00_docs/analise_bibliografica_soh/05_relatorio_consolidado.md`
- `00_docs/analise_bibliografica_soh/referencias.bib`

### 12.3 Dados e auditorias

- `02_data/CALCE_A123/` — curvas OCV e perfis dinâmicos CALCE.
- `02_data/NASA/` — arquivos MATLAB das células B0005, B0006, B0007 e B0018 e documentação.
- `00_docs/auditoria_calce/01_auditoria_dados_calce.md`
- `00_docs/auditoria_calce/02_diagnostico_modelagem_soc.md`
- `00_docs/auditoria_calce/03_resultados_e_limitacoes.md`
- `00_docs/auditoria_calce/04_resultados_investigacao_soc.md`
- `00_docs/auditoria_calce/06_consolidacao_notebook_soc.md` — consolidação canônica atualizada.
- `00_docs/auditoria_calce/05_plano_validacao_independente_soc.md`
- `00_docs/auditoria_nasa/README.md`
- `00_docs/auditoria_nasa/notas/01_inventario_operacoes.md`
- `00_docs/auditoria_nasa/notas/02_auditoria_capacidade.md`
- `00_docs/auditoria_nasa/notas/03_auditoria_impedancia.md`
- `00_docs/auditoria_nasa/notas/04_consistencia_dados.md`
- `00_docs/auditoria_nasa/notas/05_recomendacao_soh.md`
- `00_docs/auditoria_nasa/notas/06_respostas_perguntas.md`
- `00_docs/auditoria_nasa/scripts/` — rotinas de inspeção, integração, extração, auditoria e geração de gráficos.
- `00_docs/auditoria_nasa/dados_processados/` — tabelas CSV e métricas derivadas.
- `00_docs/auditoria_nasa/figuras/` — gráficos de capacidade e impedância.

### 12.4 Notebooks e resultados

- `03_models/soc/SoC_Consolidação.ipynb` — notebook canônico mais recente de modelagem e SoC.
- `03_models/soc/investigacoes-soc.ipynb` — investigação complementar de identificação, covariância e histerese.
- `03_models/soh/modelagem-soh.ipynb` — processamento e cálculo de SoH por capacidade.
- `03_models/soh/investigacoes-soh.ipynb` — análises complementares de SoH.
- `10_results/soc/` — parâmetros, curvas OCV e resultados das investigações de SoC.
- `10_results/soh/` — séries de SoH, resumos de capacidade, EIS e resultados de sensibilidade.

As pastas `04_estimators/`, `05_simulation/`, `06_open_datasets/`, `07_firmware/`, `08_hardware/` e `09_experiments/` permanecem como áreas estruturais do repositório; sua presença não significa que existam módulos finais de firmware, hardware ou ensaios físicos executados no PF1.

---

## 13. Pendências editoriais antes da entrega institucional

O conteúdo técnico deste relatório foi consolidado a partir dos artefatos versionados e dos resultados registrados até dezembro de 2026. Antes de protocolar a versão acadêmica final, recomenda-se:

1. conferir diretamente nos PDFs originais todas as citações, equações e metadados bibliográficos;
2. adequar capa, folha de rosto, resumo, abstract, sumário, citações e referências às normas e ao modelo exigido pela Escola/Departamento;
3. inserir e numerar figuras e tabelas finais, garantindo unidade, legenda, fonte e referência cruzada;
4. conferir se todos os números citados correspondem à última execução dos notebooks e aos CSVs versionados;
5. realizar uma revisão final independente de consistência e conformidade institucional;
6. verificar a reprodutibilidade do ambiente, dependências, versões e caminhos de execução.

Essas pendências são editoriais e de revisão/reprodutibilidade. Não alteram as conclusões técnicas acima, mas precisam ser resolvidas para a entrega acadêmica definitiva.
