# Plano de desenvolvimento da apresentação final do PF1

**Projeto:** Monitoramento, Estimação de Estado e Diagnóstico de Baterias Li-ion em Sistemas Embarcados Conectados  
**Etapa:** PF1 — PSI3591  
**Pasta:** `00_docs/plan/`  
**Arquivo:** `plan_apresentacao_final.md`  
**Versão:** 1.0 — dezembro de 2026

---

## 1. Objetivo deste plano

Organizar, em uma sequência verificável, as atividades necessárias para concluir o desenvolvimento técnico do PF1, consolidar as especificações da prova de conceito (PoC), preparar a narrativa da defesa e produzir a apresentação final.

O plano deve garantir que:

- a apresentação represente o objetivo de engenharia do projeto como um todo, e não apenas os estudos isolados de modelagem;
- cada resultado apresentado tenha origem rastreável em código, dados, relatório ou documento técnico;
- limitações, hipóteses e referências operacionais sejam explicitadas;
- a PoC seja apresentada como **projetada e especificada no PF1**, sem sugerir que foi construída ou validada fisicamente;
- as decisões técnicas estejam justificadas e sejam suficientes para orientar a continuidade do projeto.

### Convenção de acompanhamento

- [ ] Pendente.
- [x] Concluído e conferido.
- [ ] **EM ANDAMENTO** — atividade iniciada, ainda sem conclusão.
- [ ] **BLOQUEADO** — depende de informação, decisão ou revisão externa.

Marcar uma atividade como concluída somente quando houver evidência verificável. Quando necessário, registrar o link do arquivo, notebook, commit ou resultado correspondente.

---

## 2. Escopo da entrega do PF1: o que deve existir como PoC

### 2.1 Entrega esperada

No PF1, a PoC deve existir como uma **especificação de engenharia consolidada**, e não necessariamente como um equipamento físico montado. O documento deve permitir que outra pessoa compreenda o que será construído, por que cada bloco foi escolhido, como os blocos se conectam e como a solução será testada.

A especificação deve contemplar:

- arquitetura funcional e fluxo de dados;
- requisitos funcionais e não funcionais;
- seleção preliminar de componentes e justificativas;
- cadeia de medição de tensão, corrente e temperatura (V/I/T);
- condicionamento, conversão, aquisição e processamento;
- microcontrolador e distribuição das funções entre hardware e firmware;
- métodos de estimação/avaliação selecionados e suas condições de uso;
- comunicação, telemetria, armazenamento e visualização;
- segurança elétrica, térmica e operacional;
- protocolo de ensaios e critérios preliminares de aceitação;
- lista preliminar de materiais (BOM), interfaces, riscos e pendências.

### 2.2 Checklist da especificação da PoC

#### A. Requisitos e arquitetura

- [ ] Definir claramente o caso de uso e o cenário de operação da PoC.
- [ ] Consolidar os requisitos funcionais: medir V/I/T, registrar dados, estimar estados, sinalizar eventos e transmitir telemetria.
- [ ] Consolidar os requisitos não funcionais: faixa, resolução, frequência de amostragem, precisão desejada, latência, consumo, memória, custo e disponibilidade.
- [ ] Identificar as entradas, saídas e responsabilidades de cada bloco.
- [ ] Desenhar o diagrama de blocos da arquitetura completa.
- [ ] Desenhar o fluxo de dados desde os sensores até a aplicação de supervisão.
- [ ] Distinguir processamento local de funções remotas/IoT.
- [ ] Explicitar o comportamento esperado quando a conectividade estiver indisponível.
- [ ] Registrar interfaces elétricas, digitais e de comunicação entre os blocos.

#### B. Instrumentação e aquisição V/I/T

- [ ] Definir a faixa de tensão compatível com a célula ou conjunto de células escolhido.
- [ ] Definir a faixa de corrente e o sentido positivo adotado.
- [ ] Definir a faixa de temperatura e os pontos de medição relevantes.
- [ ] Selecionar sensores e componentes de medição candidatos.
- [ ] Justificar resolução, precisão, faixa, linearidade e tempo de resposta.
- [ ] Especificar condicionamento de sinais, filtros e proteção das entradas.
- [ ] Definir ADC, resolução efetiva, referência e estratégia de amostragem.
- [ ] Definir frequência de amostragem e sincronização dos canais.
- [ ] Especificar procedimento futuro de calibração e caracterização.
- [ ] Registrar incertezas esperadas e limitações da cadeia de medição.

#### C. Processamento embarcado e algoritmos

- [ ] Definir o microcontrolador candidato e justificar memória, processamento, periféricos e consumo.
- [ ] Definir a organização do firmware e suas tarefas periódicas.
- [ ] Especificar tratamento de amostras inválidas, filtragem e registro temporal.
- [ ] Definir o método de SoC previsto para a PoC e suas condições de inicialização.
- [ ] Registrar a função do modelo equivalente (Rint/1RC) na estimação e na previsão de tensão.
- [ ] Definir como os parâmetros do modelo serão obtidos e atualizados, se aplicável.
- [ ] Definir o indicador de SoH compatível com os dados e condições de operação disponíveis.
- [ ] Distinguir cálculo offline de capacidade de uma estimativa online de SoH.
- [ ] Definir o escopo inicial de diagnóstico: anomalias consideradas, sinais observáveis e lógica proposta.
- [ ] Registrar memória, tempo de execução e limitações computacionais a medir no PF2.
- [ ] Definir quais algoritmos serão executados localmente e quais análises permanecerão externas.

#### D. Comunicação e aplicação IoT

- [ ] Selecionar a tecnologia/protocolo de comunicação candidato e justificar a escolha.
- [ ] Definir formato e periodicidade das mensagens.
- [ ] Definir quais dados serão transmitidos: medições, estados, indicadores, eventos e metadados.
- [ ] Definir identificação do dispositivo, timestamp e rastreabilidade.
- [ ] Especificar armazenamento local e/ou remoto.
- [ ] Definir a estratégia para perda e recuperação da conexão.
- [ ] Especificar a visualização mínima: variáveis em tempo real, histórico e alertas.
- [ ] Definir requisitos básicos de integridade, autenticação e proteção dos dados.

#### E. Segurança e operação

- [ ] Definir a célula, química, capacidade e limites de operação considerados na PoC.
- [ ] Documentar limites de tensão, corrente e temperatura.
- [ ] Especificar proteção contra sobrecorrente, curto-circuito e polaridade incorreta.
- [ ] Especificar proteção contra sobretensão e subtensão, quando aplicável.
- [ ] Definir procedimento de interrupção segura do ensaio.
- [ ] Definir condições de bancada, supervisão e prevenção de aquecimento excessivo.
- [ ] Registrar riscos, medidas mitigadoras e componentes críticos.
- [ ] Verificar coerência entre limites da célula, sensores, circuito de potência e fonte/carga.

#### F. BOM, montagem futura e testes

- [ ] Consolidar a BOM preliminar com componente, quantidade, função, especificação e custo estimado.
- [ ] Registrar fornecedor ou referência técnica para cada componente crítico.
- [ ] Identificar alternativas e componentes ainda não selecionados.
- [ ] Definir diagrama de interconexão e interfaces.
- [ ] Definir sequência prevista de montagem e comissionamento.
- [ ] Escrever protocolo de teste da aquisição V/I/T.
- [ ] Escrever protocolo de teste dos algoritmos embarcados.
- [ ] Escrever protocolo de teste da comunicação e recuperação após falha.
- [ ] Definir cenários de ensaio seguros e condições de repetibilidade.
- [ ] Definir métricas e critérios preliminares de aceitação.
- [ ] Separar explicitamente o que será especificado no PF1 do que será executado no PF2.

### 2.3 Limite de escopo a declarar na defesa

- [ ] Incluir uma declaração explícita de que o PF1 entrega projeto, avaliação computacional e especificação da PoC.
- [ ] Não apresentar BOM, diagrama ou protocolo como evidência de hardware construído.
- [ ] Não chamar resultados de datasets ou simulação de validação física.
- [ ] Identificar montagem, calibração física, firmware integrado, telemetria funcional e ensaios de bancada como atividades de implementação/validação posteriores.
- [ ] Confirmar com a orientação se a fronteira PF1/PF2 está descrita corretamente.

---

## 3. Consolidação técnica antes dos slides

Esta etapa fecha o conteúdo que poderá ser defendido. O objetivo não é repetir todos os estudos nos slides, mas selecionar evidências suficientes para sustentar as decisões de engenharia.

### 3.1 Objetivo, problema e arquitetura

- [ ] Revisar a formulação do problema de engenharia.
- [ ] Conferir se o objetivo principal destaca a plataforma embarcada conectada de monitoramento, estimação e diagnóstico.
- [ ] Revisar o diagrama de arquitetura para que inclua bateria, sensores, aquisição, MCU, algoritmos, comunicação e aplicação.
- [ ] Explicar por que modelagem e datasets são meios para desenvolver a plataforma, não o objetivo final.
- [ ] Conferir consistência entre arquitetura, requisitos, PoC e plano geral.

### 3.2 Modelagem e estimação de SoC

- [ ] Conferir a versão final do notebook de consolidação SoC.
- [ ] Registrar a função do modelo Rint e do modelo 1RC.
- [ ] Explicar o significado físico dos estados dinâmicos do modelo 1RC, especialmente a tensão de polarização (V_1).
- [ ] Explicar como corrente, SoC, OCV e estados dinâmicos se relacionam no modelo.
- [ ] Separar erro de previsão de tensão de erro de estimação de SoC.
- [ ] Consolidar a comparação CC versus EKF e os cenários de perturbação.
- [ ] Explicitar a hipótese de inicialização (V_1(0)=0) na configuração EKF de referência.
- [ ] Explicar por que a inicialização de (V_1(0)) pela tensão medida pode ser sensível a erro de SoC inicial.
- [ ] Explicitar que a referência CALCE de SoC foi construída por Contagem de Coulomb e não é ground truth independente.
- [ ] Registrar a limitação de identificabilidade do parâmetro (	au).
- [ ] Distinguir resultados de ajuste/validação de tensão dos resultados de SoC.
- [ ] Avaliar se a validação leave-one-profile-out de SoC será concluída antes da defesa; se não, registrar como limitação/trabalho futuro.
- [ ] Decidir quais gráficos e tabelas são essenciais para a apresentação.
- [ ] Conferir unidades, escalas, legendas, condições de ensaio e arredondamentos.

### 3.3 Avaliação de SoH e auditoria NASA

- [ ] Conferir a versão final do notebook de SoH e os relatórios de auditoria NASA.
- [ ] Explicar a definição operacional (SoH_Q=Q_{atual}/Q_{ref}).
- [ ] Explicar como a capacidade foi calculada e o papel do cutoff de tensão.
- [ ] Explicar a diferença entre capacidade nominal e capacidade de referência por célula.
- [ ] Consolidar os resultados de B0005, B0006, B0007 e B0018.
- [ ] Explicar flutuações de capacidade e evitar impor degradação monotônica artificial.
- [ ] Explicitar que os cruzamentos de limiar são critérios operacionais adotados na análise, não declarações de EOL oficial NASA.
- [ ] Apresentar limitações da variável EIS e justificar por que não foi consolidado um SoH baseado em resistência.
- [ ] Apresentar a análise de sensibilidade à amostragem apenas se ela sustentar uma decisão de projeto.
- [ ] Deixar claro que o indicador de SoH avaliado é predominantemente offline, não um estimador online embarcado já validado.
- [ ] Selecionar uma figura/tabela que comunique os resultados sem sobrecarregar a apresentação.

### 3.4 Diagnóstico de anomalias

- [ ] Definir quais anomalias serão tratadas como escopo conceitual do PF1.
- [ ] Explicar a relação entre modelo, tensão medida e resíduo.
- [ ] Distinguir detecção de desvio, classificação de falha e diagnóstico validado.
- [ ] Registrar se mecanismos de falha sintéticos foram efetivamente implementados ou se permanecem como proposta.
- [ ] Não afirmar que o diagnóstico foi validado se não houver cenários rotulados e métricas correspondentes.
- [ ] Indicar quais testes serão necessários para avaliar falsos alarmes e falhas não detectadas.

### 3.5 Bibliografia, dados e rastreabilidade

- [ ] Revisar a bibliografia de SoC e SoH e conferir as referências citadas nos slides.
- [ ] Verificar DOI, autoria, ano e afirmações atribuídas às fontes prioritárias.
- [ ] Identificar quais referências foram consultadas integralmente e quais ainda precisam de conferência no PDF original.
- [ ] Conferir a origem de cada dataset, célula, perfil e variável usada.
- [ ] Conferir scripts, notebooks, parâmetros e resultados que geraram cada gráfico.
- [ ] Registrar limitações de generalização e de referência experimental.
- [ ] Garantir que toda afirmação quantitativa da apresentação tenha evidência rastreável.

---

## 4. Nova estrutura proposta para a apresentação

Estrutura-base de 15 slides. A quantidade final poderá ser ajustada ao tempo de defesa, preservando a sequência lógica.

| Nº | Slide | Conteúdo principal | Evidência visual sugerida |
|---:|---|---|---|
| 1 | Capa | Título, integrantes, orientação, instituição e disciplina | Identidade visual simples |
| 2 | Visão geral do projeto | O que será desenvolvido e qual resultado de engenharia se busca | Esquema da plataforma |
| 3 | Problema de engenharia | O que é medido diretamente e o que precisa ser estimado/diagnosticado | Relação V/I/T → estados |
| 4 | Arquitetura proposta | Instrumentação, aquisição, MCU, algoritmos, IoT e supervisão | Diagrama de blocos completo |
| 5 | Estados da bateria | SoC, SoH e estados dinâmicos; diferenças e relevância | Ilustração conceitual dos estados |
| 6 | Modelagem elétrica | Rint versus 1RC; significado de (R_0), (R_1), (C_1) e (V_1) | Circuitos equivalentes e resposta |
| 7 | Estratégia de SoC | CC como baseline e EKF baseado no modelo | Fluxo/diagrama do estimador |
| 8 | Estratégia de SoH e diagnóstico | SoH por capacidade e conceito de diagnóstico por resíduos | Fórmula SoH e fluxo de resíduo |
| 9 | Metodologia e dados | CALCE, NASA, células, perfis, critérios e níveis de validação | Mapa metodológico |
| 10 | Resultados da modelagem SoC | Comparação de previsão de tensão Rint/1RC | Gráfico comparativo enxuto |
| 11 | Resultados da estimação SoC | CC/EKF em condição nominal e sob perturbações | Gráfico/tabela de RMSE |
| 12 | Resultados de SoH | Evolução de capacidade e indicadores nas células NASA | Gráfico de capacidade/SoH |
| 13 | Avaliação integrada e limitações | O que foi demonstrado, o que não foi e principais riscos | Quadro evidência × limite |
| 14 | Especificação da PoC | Componentes funcionais, aquisição, processamento, segurança e IoT | Arquitetura detalhada + BOM resumida |
| 15 | Conclusão e continuidade | Contribuições do PF1, decisões e transição para implementação física | Síntese PF1 → PF2 |

### Checklist de estrutura

- [ ] Confirmar o tempo total disponível para a defesa.
- [ ] Ajustar a quantidade de slides ao tempo e às regras da disciplina.
- [ ] Garantir que os slides 2–4 apresentem o sistema completo antes dos detalhes matemáticos.
- [ ] Garantir que os slides 5–8 expliquem conceitos e métodos sem excesso de equações.
- [ ] Garantir que os slides 9–13 sustentem as decisões com evidências e limitações.
- [ ] Garantir que o slide 14 apresente a PoC como especificação de engenharia.
- [ ] Garantir que o slide 15 feche com contribuições concretas do PF1 e próximos passos.
- [ ] Evitar repetir o mesmo resultado em mais de um slide.
- [ ] Preparar slides de apoio/apêndice para equações, parâmetros, tabelas completas e detalhes metodológicos.

---

## 5. O que melhorar antes de montar os slides

A montagem visual deve começar somente depois de os conteúdos críticos estarem suficientemente estáveis.

### 5.1 Pendências técnicas prioritárias

- [ ] Fechar e revisar a especificação da PoC, incluindo BOM, interfaces, segurança e protocolo de teste.
- [ ] Revisar o diagrama de arquitetura para refletir fielmente os requisitos e a divisão local/IoT.
- [ ] Consolidar a tabela final de resultados de SoC, incluindo cenário, perfil, métrica e condição de referência.
- [ ] Decidir se a análise leave-one-profile-out de SoC será executada; registrar resultado ou justificativa para não execução.
- [ ] Consolidar os resultados de SoH com critérios de cutoff e definição de (Q_{ref}).
- [ ] Revisar a explicação da identificabilidade de (	au) e o alcance físico do modelo 1RC.
- [ ] Definir com precisão o que foi realizado em diagnóstico e o que permanece conceitual.
- [ ] Revisar os critérios de validação A/B/C e identificar quais níveis foram efetivamente executados no PF1.
- [ ] Atualizar o relatório consolidado para que não haja divergência entre texto, notebooks e apresentação.

### 5.2 Pendências de comunicação científica

- [ ] Reduzir explicações matemáticas ao necessário para justificar decisões.
- [ ] Preparar explicação intuitiva dos estados dinâmicos e da tensão de polarização.
- [ ] Preparar explicação intuitiva da diferença entre SoC e SoH.
- [ ] Preparar explicação de como os dados entram no modelo e como o modelo usa as medições.
- [ ] Separar claramente resultados observados, interpretações e propostas futuras.
- [ ] Substituir afirmações genéricas por números, condições e evidências.
- [ ] Informar limitações junto aos resultados relevantes, sem escondê-las no último slide.
- [ ] Revisar nomenclatura, símbolos, unidades, casas decimais e convenção de corrente.
- [ ] Conferir se cada sigla é definida na primeira ocorrência.

### 5.3 Materiais visuais a preparar

- [ ] Diagrama geral da plataforma.
- [ ] Diagrama do modelo Rint e do modelo 1RC.
- [ ] Esquema conceitual de SoC, SoH e estados dinâmicos.
- [ ] Fluxograma CC/EKF com entradas, estados e saídas.
- [ ] Gráfico de previsão de tensão Rint versus 1RC.
- [ ] Gráfico/tabela de desempenho SoC nominal e sob perturbações.
- [ ] Gráfico de capacidade/SoH das células NASA.
- [ ] Diagrama detalhado da PoC com interfaces e comunicação.
- [ ] Quadro de entregas PF1 versus implementação futura.
- [ ] Conferir legibilidade dos gráficos em tela de apresentação e projetor.

---

## 6. Narrativa recomendada para a defesa

### 6.1 Mensagem central

A defesa deve contar a história de um problema de engenharia: **como transformar medições de tensão, corrente e temperatura em informações úteis sobre o estado e o comportamento de uma bateria, usando uma plataforma embarcada conectada e de baixo custo?**

A sequência narrativa recomendada é:

1. **Motivação e problema:** medir V/I/T não é suficiente para conhecer diretamente SoC, SoH e comportamentos anormais.
2. **Solução proposta:** uma plataforma que adquire dados, processa localmente, estima estados e disponibiliza informações via IoT.
3. **Fundamentação técnica:** modelos equivalentes representam a dinâmica elétrica e apoiam os algoritmos de estimação.
4. **Avaliação computacional:** dados CALCE e NASA permitem investigar partes específicas da solução, respeitando suas limitações.
5. **Decisões de engenharia:** resultados orientam a escolha preliminar dos métodos e os requisitos da plataforma.
6. **Entrega do PF1:** arquitetura e especificação da PoC, com componentes, interfaces, segurança e protocolo de testes.
7. **Continuidade:** implementação física, firmware integrado e validação experimental como próximos passos.

### 6.2 Distribuição sugerida da ênfase

- **Abertura:** apresentar o sistema que se pretende desenvolver e o problema que ele resolve.
- **Desenvolvimento técnico:** mostrar somente os estudos que justificam escolhas da plataforma.
- **Resultados:** destacar o que os dados permitem concluir e o que não permitem.
- **PoC:** mostrar como a investigação se converte em uma especificação executável.
- **Conclusão:** sintetizar entregas reais do PF1 e deixar clara a continuidade.

### 6.3 Afirmações que devem ser evitadas

- [ ] Não dizer que o EKF comprovou acurácia absoluta de SoC; a referência CALCE usada é operacional e derivada de CC.
- [ ] Não dizer que o EKF é superior ao CC em condição nominal, pois o CC define a referência nominal usada na comparação.
- [ ] Não confundir RMSE de tensão com RMSE de SoC.
- [ ] Não afirmar que os parâmetros do modelo 1RC foram identificados de forma única; (	au) apresenta limitação de identificabilidade.
- [ ] Não afirmar que o indicador SoH por capacidade é um estimador online já implementado.
- [ ] Não afirmar que EIS permitiu estabelecer um SoH_R validado.
- [ ] Não afirmar que o diagnóstico de falhas foi validado sem cenários e métricas correspondentes.
- [ ] Não afirmar que dados sintéticos de falhas foram gerados caso os mecanismos ainda não tenham sido implementados.
- [ ] Não apresentar resultados CALCE/NASA ou simulações como validação física.
- [ ] Não apresentar a PoC como montada, calibrada ou ensaiada se isso não ocorreu no PF1.

### 6.4 Conclusão que a apresentação deve sustentar

Ao final, a banca deve conseguir identificar:

- qual problema de engenharia o projeto aborda;
- qual plataforma está sendo proposta;
- quais fundamentos e métodos foram estudados;
- quais avaliações computacionais foram realizadas;
- quais decisões foram tomadas com base nos resultados;
- quais são as limitações ainda abertas;
- o que exatamente o PF1 entrega para viabilizar a implementação e validação posteriores.

---

## 7. Produção dos slides

### 7.1 Conteúdo

- [ ] Escrever a mensagem principal de cada slide em uma frase.
- [ ] Definir a evidência que sustenta cada mensagem.
- [ ] Escrever os textos em linguagem objetiva e adequada à apresentação oral.
- [ ] Inserir apenas equações indispensáveis e explicar seus termos.
- [ ] Inserir referências curtas nos slides correspondentes.
- [ ] Criar notas do apresentador com explicações e detalhes que não cabem no slide.
- [ ] Preparar apêndice com resultados completos e detalhes metodológicos.

### 7.2 Design e legibilidade

- [ ] Definir padrão visual consistente: tipografia, cores, margens e hierarquia.
- [ ] Manter uma mensagem principal por slide.
- [ ] Priorizar diagramas e gráficos em vez de parágrafos longos.
- [ ] Garantir tamanho legível de textos, eixos, legendas e fontes.
- [ ] Usar unidades e símbolos de forma consistente.
- [ ] Evitar gráficos com escalas ou recortes que distorçam a interpretação.
- [ ] Identificar claramente dados experimentais, dados públicos, simulações e ilustrações conceituais.
- [ ] Revisar contraste e legibilidade em tela cheia.

### 7.3 Revisão de cada slide

- [ ] O título comunica a conclusão ou a pergunta central do slide?
- [ ] A informação é necessária para a narrativa?
- [ ] A figura está legível e tem legenda/unidade?
- [ ] Os números estão consistentes com a fonte?
- [ ] A interpretação é proporcional à evidência?
- [ ] As limitações relevantes estão explícitas?
- [ ] O slide conduz naturalmente ao próximo?

---

## 8. Preparação da apresentação oral e perguntas da banca

- [ ] Preparar roteiro oral com tempo estimado por slide.
- [ ] Ensaiar a abertura em até um minuto, apresentando problema e solução.
- [ ] Ensaiar a explicação da arquitetura sem depender de leitura do slide.
- [ ] Ensaiar a explicação de SoC, SoH e estados dinâmicos em linguagem simples.
- [ ] Preparar justificativa para escolha do modelo 1RC e suas limitações.
- [ ] Preparar justificativa para a configuração do EKF e sua inicialização.
- [ ] Preparar explicação sobre a referência operacional de SoC do CALCE.
- [ ] Preparar explicação da definição de SoH e dos cutoffs da NASA.
- [ ] Preparar resposta sobre o que foi efetivamente feito em diagnóstico.
- [ ] Preparar resposta sobre como a PoC será implementada e testada.
- [ ] Preparar resposta objetiva sobre o que pertence ao PF1 e o que pertence ao PF2.
- [ ] Ensaiar dentro do tempo previsto.
- [ ] Registrar dúvidas e pontos de hesitação após cada ensaio.
- [ ] Revisar os slides e o roteiro a partir dos ensaios.

### Perguntas que devemos conseguir responder

- [ ] Por que precisamos modelar a bateria para este sistema?
- [ ] O que são estados dinâmicos e o que representam fisicamente?
- [ ] Como os dados são usados pelo modelo?
- [ ] O que os erros médios de cada modelo representam?
- [ ] Por que o modelo 1RC é preferível ao Rint nos testes realizados?
- [ ] O que o EKF acrescenta em relação à Contagem de Coulomb?
- [ ] Qual é a limitação da referência de SoC utilizada?
- [ ] Como foi definido o SoH e por que a capacidade de referência foi escolhida dessa forma?
- [ ] O que os dados NASA permitem concluir e o que não permitem?
- [ ] Como a plataforma identificará uma anomalia?
- [ ] O que será executado no microcontrolador e o que depende da conectividade?
- [ ] Quais componentes compõem a PoC e como foram selecionados?
- [ ] Como a segurança da bateria será garantida nos ensaios?
- [ ] Quais resultados do PF1 reduzem riscos para a implementação posterior?

---

## 9. Revisão final e encerramento do PF1

### 9.1 Consistência documental

- [ ] Conferir alinhamento entre plano geral, especificação da PoC, relatório final, notebooks e slides.
- [ ] Conferir se objetivos, requisitos e conclusões usam a mesma definição do projeto.
- [ ] Conferir se todos os resultados apresentados podem ser reproduzidos ou rastreados.
- [ ] Conferir se arquivos e figuras citados existem no repositório.
- [ ] Conferir referências bibliográficas e citações.
- [ ] Conferir se limitações e trabalhos futuros estão documentados.
- [ ] Atualizar o checklist geral do PF1 com o estado real das entregas.
- [ ] Registrar pendências que serão transferidas ao PF2.

### 9.2 Revisão com orientador e parceiro

- [ ] Enviar a versão consolidada do material para revisão.
- [ ] Validar com a orientação a narrativa e a fronteira de escopo PF1/PF2.
- [ ] Validar decisões críticas da especificação da PoC.
- [ ] Registrar comentários recebidos.
- [ ] Incorporar correções acordadas.
- [ ] Obter confirmação de que a apresentação está adequada à defesa.

### 9.3 Arquivos finais e versionamento

- [ ] Salvar a apresentação editável no local definido pelo projeto.
- [ ] Exportar a versão final em PDF.
- [ ] Salvar o roteiro oral e as perguntas/respostas de apoio.
- [ ] Salvar os diagramas e figuras-fonte utilizados.
- [ ] Atualizar o relatório final do PF1, se necessário.
- [ ] Verificar se os arquivos finais estão organizados em diretórios apropriados.
- [ ] Conferir o diff antes de qualquer alteração no GitHub.
- [ ] Fazer commit em português, descrevendo somente as alterações realizadas.
- [ ] Conferir no GitHub os arquivos e o commit após o envio.

### 9.4 Critério de conclusão

O desenvolvimento da apresentação e o fechamento documental do PF1 poderão ser considerados concluídos quando:

- [ ] A especificação da PoC estiver completa, coerente e revisada.
- [ ] Os resultados técnicos estiverem consolidados e rastreáveis.
- [ ] As limitações metodológicas estiverem explicitadas.
- [ ] A narrativa conectar problema, solução, evidências, decisões e PoC.
- [ ] Os slides estiverem completos, legíveis e revisados.
- [ ] O roteiro oral tiver sido ensaiado dentro do tempo.
- [ ] As dúvidas críticas da banca tiverem respostas preparadas.
- [ ] Os arquivos finais estiverem versionados e conferidos.
- [ ] A orientação tiver revisado ou validado a versão final, conforme combinado.

---

## 10. Ordem de execução recomendada

A sequência abaixo evita investir tempo no design antes de fechar conteúdo e decisões técnicas.

1. **Fechar a especificação da PoC:** requisitos, arquitetura, sensores, MCU, comunicação, segurança, BOM e testes.
2. **Fechar evidências técnicas:** SoC, SoH, modelagem, auditorias e diagnóstico.
3. **Resolver ou registrar pendências:** especialmente generalização de SoC, identificabilidade, bibliografia e escopo do diagnóstico.
4. **Validar a narrativa:** revisar a sequência dos 15 slides e o foco no sistema embarcado conectado.
5. **Montar os slides:** primeiro conteúdo e figuras, depois refinamento visual.
6. **Preparar a defesa oral:** roteiro, perguntas e ensaios cronometrados.
7. **Revisar com a orientação:** incorporar comentários e congelar a versão final.
8. **Encerrar documentalmente o PF1:** relatório, apresentação, PDF, rastreabilidade e commits.

**Regra de prioridade:** não atrasar a conclusão do PF1 tentando transformar toda possibilidade de pesquisa em resultado. Pendências que não forem essenciais devem ser registradas como limitações ou trabalhos futuros, sem comprometer a honestidade dos resultados e a clareza da entrega.
