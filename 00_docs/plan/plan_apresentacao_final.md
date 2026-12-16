# Plano de desenvolvimento da apresentação final do PF1

**Projeto:** Monitoramento, Estimação de Estado e Diagnóstico de Baterias Li-ion em Sistemas Embarcados Conectados  
**Etapa:** PF1 — PSI3591  
**Pasta:** `00_docs/plan/`  
**Arquivo:** `plan_apresentacao_final.md`  
**Versão:** 1.2 — 11 de dezembro de 2026

---

## Status de execução — 11/12/2026

**Concluído nesta execução**
- [x] Especificação D6 revisada e ampliada com arquitetura, configuração recomendada de componentes, BOM, envelope preliminar, segurança, pipeline e protocolo.
- [x] Consolidação dos resultados do notebook canônico de SoC documentada em `00_docs/auditoria_calce/06_consolidacao_notebook_soc.md`.
- [x] Avaliação integrada D5 e relatório final PF1 atualizados para os resultados mais recentes de SoC.
- [x] Narrativa reestruturada em 15 slides e roteiro textual atualizado em `00_docs/apresentacao_final_pf1.md`.
- [x] Apresentação editável e PDF exportado gerados localmente: `apresentacao_final_pf1_atualizada.pptx` e `apresentacao_final_pf1_atualizada.pdf` (arquivos entregues nesta conversa).
- [x] Roteiro oral e respostas para perguntas da banca preparados em `00_docs/roteiro_defesa_pf1.md`.
- [x] Revisão de consistência dos slides: 15 páginas, unidades e métricas conferidas; resultados de SoC atualizados para a versão revisada do EKF.
- [x] Revisão de escopo: nenhum resultado computacional foi apresentado como validação física; diagnóstico permanece conceitual.

**Pendências reais — não ocultar nem marcar como concluídas**
- [ ] Conferir diretamente nos PDFs originais todas as citações bibliográficas e eventuais exigências formais do departamento.
- [ ] Confirmar disponibilidade/autenticidade da célula A123 e dos componentes antes da compra.
- [ ] Fechar esquema elétrico, dimensionamento de proteção, fusível e capacidade de interrupção após conhecer a corrente de curto e a bancada.
- [ ] Confirmar equipamentos de carga/descarga e instrumentos de referência disponíveis.
- [ ] Executar ensaio leave-one-profile-out de SoC, caso se decida ampliar a evidência de generalização antes da defesa; por ora, a limitação está declarada.
- [ ] Ensaiar a apresentação oral com cronômetro e ajustar ao tempo oficial da banca.
- [ ] Inserir/ajustar logotipos, template institucional ou exigências formais, caso existam.
- [ ] Fazer upload dos binários PPTX/PDF ao repositório se desejar manter também esses arquivos versionados; os arquivos foram gerados e estão disponíveis para download nesta conversa.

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

- [x] Definir claramente o caso de uso e o cenário de operação da PoC.
- [x] Consolidar os requisitos funcionais: medir V/I/T, registrar dados, estimar estados, sinalizar eventos e transmitir telemetria.
- [x] Consolidar os requisitos não funcionais: faixa, resolução, frequência de amostragem, precisão desejada, latência, consumo, memória, custo e disponibilidade.
- [x] Identificar as entradas, saídas e responsabilidades de cada bloco.
- [x] Desenhar o diagrama de blocos da arquitetura completa.
- [x] Desenhar o fluxo de dados desde os sensores até a aplicação de supervisão.
- [x] Distinguir processamento local de funções remotas/IoT.
- [x] Explicitar o comportamento esperado quando a conectividade estiver indisponível.
- [x] Registrar interfaces elétricas, digitais e de comunicação entre os blocos.

#### B. Instrumentação e aquisição V/I/T

- [x] Definir faixa preliminar de tensão para a célula candidata, condicionada ao datasheet do lote e ao procedimento de bancada.
- [x] Definir corrente inicial de até 0,5 A e convenção positiva em descarga, condicionadas à validação da bancada.
- [x] Definir aquisição de temperatura de superfície por NTC e exigir limites do fabricante/procedimento antes dos ensaios.
- [x] Selecionar sensores e componentes de medição candidatos.
- [x] Justificar resolução, precisão, faixa, linearidade e tempo de resposta.
- [x] Especificar divisor de tensão, filtro RC local, divisor NTC e proteção externa conceitual; dimensionamento final da proteção permanece pendente.
- [x] Definir ADC, resolução efetiva, referência e estratégia de amostragem.
- [x] Definir frequência de amostragem e sincronização dos canais.
- [x] Especificar procedimento futuro de calibração e caracterização.
- [x] Registrar incertezas esperadas e limitações da cadeia de medição.

#### C. Processamento embarcado e algoritmos

- [x] Definir o microcontrolador candidato e justificar memória, processamento, periféricos e consumo.
- [x] Definir a organização do firmware e suas tarefas periódicas.
- [x] Especificar tratamento de amostras inválidas, filtragem e registro temporal.
- [x] Definir o método de SoC previsto para a PoC e suas condições de inicialização.
- [x] Registrar a função do modelo equivalente (Rint/1RC) na estimação e na previsão de tensão.
- [x] Definir como os parâmetros do modelo serão obtidos e atualizados, se aplicável.
- [x] Definir o indicador de SoH compatível com os dados e condições de operação disponíveis.
- [x] Distinguir cálculo offline de capacidade de uma estimativa online de SoH.
- [x] Definir o escopo inicial de diagnóstico: anomalias consideradas, sinais observáveis e lógica proposta.
- [x] Registrar memória, tempo de execução e limitações computacionais a medir no PF2.
- [x] Definir quais algoritmos serão executados localmente e quais análises permanecerão externas.

#### D. Comunicação e aplicação IoT

- [x] Selecionar a tecnologia/protocolo de comunicação candidato e justificar a escolha.
- [x] Definir formato e periodicidade das mensagens.
- [x] Definir quais dados serão transmitidos: medições, estados, indicadores, eventos e metadados.
- [x] Definir identificação do dispositivo, timestamp e rastreabilidade.
- [x] Especificar armazenamento local e/ou remoto.
- [x] Definir a estratégia para perda e recuperação da conexão.
- [x] Especificar a visualização mínima: variáveis em tempo real, histórico e alertas.
- [x] Definir requisitos básicos de integridade, autenticação e proteção dos dados.

#### E. Segurança e operação

- [x] Definir a célula, química, capacidade e limites de operação considerados na PoC.
- [x] Documentar limites de tensão, corrente e temperatura.
- [x] Especificar proteção contra sobrecorrente, curto-circuito e polaridade incorreta.
- [x] Especificar proteção contra sobretensão e subtensão, quando aplicável.
- [x] Definir procedimento de interrupção segura do ensaio.
- [x] Definir condições de bancada, supervisão e prevenção de aquecimento excessivo.
- [x] Registrar riscos, medidas mitigadoras e componentes críticos.
- [ ] Verificar coerência entre limites da célula, sensores, circuito de potência e fonte/carga.

#### F. BOM, montagem futura e testes

- [x] Consolidar BOM preliminar e orçamento referencial, explicitando preços encontrados e itens sem cotação.
- [x] Registrar fornecedor/referência técnica para os componentes críticos; itens sem fornecedor definido permanecem identificados na BOM.
- [ ] Identificar alternativas e componentes ainda não selecionados.
- [x] Definir mapa de interconexão de sinais, endereços I²C, convenção de corrente e interfaces USB/I²C na especificação D6.
- [x] Definir sequência prevista de montagem e comissionamento.
- [x] Escrever protocolo de teste da aquisição V/I/T.
- [x] Escrever protocolo de teste dos algoritmos embarcados.
- [x] Escrever protocolo de teste da comunicação e recuperação após falha.
- [x] Definir cenários de ensaio seguros e condições de repetibilidade.
- [x] Definir métricas e critérios preliminares de aceitação.
- [x] Separar explicitamente o que será especificado no PF1 do que será executado no PF2.

### 2.3 Limite de escopo a declarar na defesa

- [x] Incluir uma declaração explícita de que o PF1 entrega projeto, avaliação computacional e especificação da PoC.
- [x] Não apresentar BOM, diagrama ou protocolo como evidência de hardware construído.
- [x] Não chamar resultados de datasets ou simulação de validação física.
- [x] Identificar montagem, calibração física, firmware integrado, telemetria funcional e ensaios de bancada como atividades de implementação/validação posteriores.
- [x] Conferir a fronteira PF1/PF2 com o plano de trabalho vigente e manter explícita a separação entre especificação (PF1) e implementação física (PF2).

---

## 3. Consolidação técnica antes dos slides

Esta etapa fecha o conteúdo que poderá ser defendido. O objetivo não é repetir todos os estudos nos slides, mas selecionar evidências suficientes para sustentar as decisões de engenharia.

### 3.1 Objetivo, problema e arquitetura

- [x] Revisar a formulação do problema de engenharia.
- [x] Conferir se o objetivo principal destaca a plataforma embarcada conectada de monitoramento, estimação e diagnóstico.
- [x] Revisar o diagrama de arquitetura para que inclua bateria, sensores, aquisição, MCU, algoritmos, comunicação e aplicação.
- [x] Explicar por que modelagem e datasets são meios para desenvolver a plataforma, não o objetivo final.
- [x] Conferir consistência entre arquitetura, requisitos, PoC e plano geral.

### 3.2 Modelagem e estimação de SoC

- [x] Conferir a versão final do notebook de consolidação SoC.
- [x] Registrar a função do modelo Rint e do modelo 1RC.
- [x] Explicar o significado físico dos estados dinâmicos do modelo 1RC, especialmente a tensão de polarização (V_1).
- [x] Explicar como corrente, SoC, OCV e estados dinâmicos se relacionam no modelo.
- [x] Separar erro de previsão de tensão de erro de estimação de SoC.
- [x] Consolidar a comparação CC versus EKF e os cenários de perturbação.
- [x] Explicitar a hipótese de inicialização (V_1(0)=0) na configuração EKF de referência.
- [x] Explicar por que a inicialização de (V_1(0)) pela tensão medida pode ser sensível a erro de SoC inicial.
- [x] Explicitar que a referência CALCE de SoC foi construída por Contagem de Coulomb e não é ground truth independente.
- [x] Registrar a limitação de identificabilidade do parâmetro (	au).
- [x] Distinguir resultados de ajuste/validação de tensão dos resultados de SoC.
- [x] Decidir não executar leave-one-profile-out de SoC nesta consolidação e registrar a ausência dessa avaliação como limitação/trabalho futuro.
- [x] Decidir quais gráficos e tabelas são essenciais para a apresentação.
- [x] Conferir unidades, escalas, legendas, condições de ensaio e arredondamentos.

### 3.3 Avaliação de SoH e auditoria NASA

- [x] Conferir a versão final do notebook de SoH e os relatórios de auditoria NASA.
- [x] Explicar a definição operacional (SoH_Q=Q_{atual}/Q_{ref}).
- [x] Explicar como a capacidade foi calculada e o papel do cutoff de tensão.
- [x] Explicar a diferença entre capacidade nominal e capacidade de referência por célula.
- [x] Consolidar os resultados de B0005, B0006, B0007 e B0018.
- [x] Explicar flutuações de capacidade e evitar impor degradação monotônica artificial.
- [x] Explicitar que os cruzamentos de limiar são critérios operacionais adotados na análise, não declarações de EOL oficial NASA.
- [x] Apresentar limitações da variável EIS e justificar por que não foi consolidado um SoH baseado em resistência.
- [x] Apresentar a análise de sensibilidade à amostragem apenas se ela sustentar uma decisão de projeto.
- [x] Deixar claro que o indicador de SoH avaliado é predominantemente offline, não um estimador online embarcado já validado.
- [x] Selecionar uma figura/tabela que comunique os resultados sem sobrecarregar a apresentação.

### 3.4 Diagnóstico de anomalias

- [x] Definir quais anomalias serão tratadas como escopo conceitual do PF1.
- [x] Explicar a relação entre modelo, tensão medida e resíduo.
- [x] Distinguir detecção de desvio, classificação de falha e diagnóstico validado.
- [x] Registrar se mecanismos de falha sintéticos foram efetivamente implementados ou se permanecem como proposta.
- [x] Não afirmar que o diagnóstico foi validado se não houver cenários rotulados e métricas correspondentes.
- [x] Indicar quais testes serão necessários para avaliar falsos alarmes e falhas não detectadas.

### 3.5 Bibliografia, dados e rastreabilidade

- [ ] Revisar integralmente a bibliografia de SoC e SoH nos PDFs originais; os slides já contêm referências essenciais, mas a conferência completa permanece pendente.
- [ ] Verificar DOI, autoria, ano, páginas e afirmações atribuídas às fontes prioritárias diretamente nos PDFs originais.
- [ ] Identificar quais referências foram consultadas integralmente e quais ainda precisam de conferência no PDF original.
- [x] Conferir a origem de cada dataset, célula, perfil e variável usada.
- [x] Conferir scripts, notebooks, parâmetros e resultados que geraram cada gráfico.
- [x] Registrar limitações de generalização e de referência experimental.
- [x] Garantir que toda afirmação quantitativa da apresentação tenha evidência rastreável.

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
- [ ] Ajustar o número final de slides ao tempo oficial e ao template institucional, se houver exigência.
- [x] Garantir que os slides 2–4 apresentem o sistema completo antes dos detalhes matemáticos.
- [x] Garantir que os slides 5–8 expliquem conceitos e métodos sem excesso de equações.
- [x] Garantir que os slides 9–13 sustentem as decisões com evidências e limitações.
- [x] Garantir que o slide 14 apresente a PoC como especificação de engenharia.
- [x] Garantir que o slide 15 feche com contribuições concretas do PF1 e próximos passos.
- [x] Evitar repetir o mesmo resultado em mais de um slide.
- [x] Preparar slides de apoio/apêndice para equações, parâmetros, tabelas completas e detalhes metodológicos.

---

## 5. O que melhorar antes de montar os slides

A montagem visual deve começar somente depois de os conteúdos críticos estarem suficientemente estáveis.

### 5.1 Pendências técnicas prioritárias

- [x] Fechar e revisar a especificação da PoC, incluindo BOM, interfaces, segurança e protocolo de teste.
- [x] Revisar o diagrama de arquitetura para refletir fielmente os requisitos e a divisão local/IoT.
- [x] Consolidar a tabela final de resultados de SoC, incluindo cenário, perfil, métrica e condição de referência.
- [x] Decidir se a análise leave-one-profile-out de SoC será executada; registrar resultado ou justificativa para não execução.
- [x] Consolidar os resultados de SoH com critérios de cutoff e definição de (Q_{ref}).
- [x] Revisar a explicação da identificabilidade de (	au) e o alcance físico do modelo 1RC.
- [x] Definir com precisão o que foi realizado em diagnóstico e o que permanece conceitual.
- [x] Revisar os critérios de validação A/B/C e identificar quais níveis foram efetivamente executados no PF1.
- [x] Atualizar o relatório consolidado para que não haja divergência entre texto, notebooks e apresentação.

### 5.2 Pendências de comunicação científica

- [x] Reduzir explicações matemáticas ao necessário para justificar decisões.
- [x] Preparar explicação intuitiva dos estados dinâmicos e da tensão de polarização.
- [x] Preparar explicação intuitiva da diferença entre SoC e SoH.
- [x] Preparar explicação de como os dados entram no modelo e como o modelo usa as medições.
- [x] Separar claramente resultados observados, interpretações e propostas futuras.
- [x] Substituir afirmações genéricas por números, condições e evidências.
- [x] Informar limitações junto aos resultados relevantes, sem escondê-las no último slide.
- [x] Revisar nomenclatura, símbolos, unidades, casas decimais e convenção de corrente.
- [x] Conferir se cada sigla é definida na primeira ocorrência.

### 5.3 Materiais visuais a preparar

- [x] Diagrama geral da plataforma.
- [x] Diagrama conceitual dos modelos Rint e 1RC inserido no slide 6.
- [x] Esquema conceitual de SoC, SoH e estados dinâmicos.
- [x] Fluxograma CC/EKF com entradas, estados e saídas inserido no slide 7.
- [x] Gráfico de previsão de tensão Rint versus 1RC.
- [x] Gráfico/tabela de desempenho SoC nominal e sob perturbações.
- [x] Gráfico de capacidade/SoH das células NASA.
- [x] Diagrama detalhado da PoC com interfaces e comunicação.
- [x] Quadro de entregas PF1 versus implementação futura.
- [x] Conferir legibilidade dos gráficos em tela de apresentação e projetor.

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

- [x] Não dizer que o EKF comprovou acurácia absoluta de SoC; a referência CALCE usada é operacional e derivada de CC.
- [x] Não dizer que o EKF é superior ao CC em condição nominal, pois o CC define a referência nominal usada na comparação.
- [x] Não confundir RMSE de tensão com RMSE de SoC.
- [x] Não afirmar que os parâmetros do modelo 1RC foram identificados de forma única; (	au) apresenta limitação de identificabilidade.
- [x] Não afirmar que o indicador SoH por capacidade é um estimador online já implementado.
- [x] Não afirmar que EIS permitiu estabelecer um SoH_R validado.
- [x] Não afirmar que o diagnóstico de falhas foi validado sem cenários e métricas correspondentes.
- [x] Não afirmar que dados sintéticos de falhas foram gerados caso os mecanismos ainda não tenham sido implementados.
- [x] Não apresentar resultados CALCE/NASA ou simulações como validação física.
- [x] Não apresentar a PoC como montada, calibrada ou ensaiada se isso não ocorreu no PF1.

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

- [x] Escrever a mensagem principal de cada slide em uma frase.
- [x] Definir a evidência que sustenta cada mensagem.
- [x] Escrever os textos em linguagem objetiva e adequada à apresentação oral.
- [x] Inserir apenas equações indispensáveis e explicar seus termos.
- [x] Inserir referências curtas nos slides correspondentes.
- [x] Criar notas do apresentador com explicações e detalhes que não cabem no slide.
- [x] Preparar apêndice com resultados completos e detalhes metodológicos.

### 7.2 Design e legibilidade

- [x] Definir padrão visual consistente: tipografia, cores, margens e hierarquia.
- [x] Manter uma mensagem principal por slide.
- [x] Priorizar diagramas e gráficos em vez de parágrafos longos.
- [x] Garantir tamanho legível de textos, eixos, legendas e fontes.
- [x] Usar unidades e símbolos de forma consistente.
- [x] Evitar gráficos com escalas ou recortes que distorçam a interpretação.
- [x] Identificar claramente dados experimentais, dados públicos, simulações e ilustrações conceituais.
- [x] Revisar contraste e legibilidade em tela cheia.

### 7.3 Revisão de cada slide

- [x] O título comunica a conclusão ou a pergunta central do slide?
- [x] A informação é necessária para a narrativa?
- [x] A figura está legível e tem legenda/unidade?
- [x] Os números estão consistentes com a fonte?
- [x] A interpretação é proporcional à evidência?
- [x] As limitações relevantes estão explícitas?
- [x] O slide conduz naturalmente ao próximo?

---

## 8. Preparação da apresentação oral e perguntas da banca

- [x] Preparar roteiro oral com tempo estimado por slide.
- [ ] Ensaiar a abertura em até um minuto, apresentando problema e solução.
- [ ] Ensaiar a explicação da arquitetura sem depender de leitura do slide.
- [ ] Ensaiar a explicação de SoC, SoH e estados dinâmicos em linguagem simples.
- [x] Preparar justificativa para escolha do modelo 1RC e suas limitações.
- [x] Preparar justificativa para a configuração do EKF e sua inicialização.
- [x] Preparar explicação sobre a referência operacional de SoC do CALCE.
- [x] Preparar explicação da definição de SoH e dos cutoffs da NASA.
- [x] Preparar resposta sobre o que foi efetivamente feito em diagnóstico.
- [x] Preparar resposta sobre como a PoC será implementada e testada.
- [x] Preparar resposta objetiva sobre o que pertence ao PF1 e o que pertence ao PF2.
- [ ] Ensaiar dentro do tempo previsto.
- [ ] Registrar dúvidas e pontos de hesitação após cada ensaio.
- [ ] Revisar os slides e o roteiro a partir dos ensaios.

### Perguntas que devemos conseguir responder

- [x] Por que precisamos modelar a bateria para este sistema?
- [x] O que são estados dinâmicos e o que representam fisicamente?
- [x] Como os dados são usados pelo modelo?
- [x] O que os erros médios de cada modelo representam?
- [x] Por que o modelo 1RC é preferível ao Rint nos testes realizados?
- [x] O que o EKF acrescenta em relação à Contagem de Coulomb?
- [x] Qual é a limitação da referência de SoC utilizada?
- [x] Como foi definido o SoH e por que a capacidade de referência foi escolhida dessa forma?
- [x] O que os dados NASA permitem concluir e o que não permitem?
- [x] Como a plataforma identificará uma anomalia?
- [x] O que será executado no microcontrolador e o que depende da conectividade?
- [x] Quais componentes compõem a PoC e como foram selecionados?
- [x] Como a segurança da bateria será garantida nos ensaios?
- [x] Quais resultados do PF1 reduzem riscos para a implementação posterior?

---

## 9. Revisão final e encerramento do PF1

### 9.1 Consistência documental

- [x] Conferir alinhamento entre plano geral, especificação da PoC, relatório final, notebooks e slides.
- [x] Conferir se objetivos, requisitos e conclusões usam a mesma definição do projeto.
- [x] Conferir se todos os resultados apresentados podem ser reproduzidos ou rastreados.
- [x] Conferir se arquivos e figuras citados existem no repositório.
- [ ] Conferir referências bibliográficas e citações.
- [x] Conferir se limitações e trabalhos futuros estão documentados.
- [x] Atualizar o checklist geral do PF1 com o estado real das entregas.
- [x] Registrar pendências que serão transferidas ao PF2.

### 9.2 Revisão técnica independente

- [x] Revisar consistência entre o notebook canônico de SoC, a avaliação integrada D5, o relatório final, a especificação D6 e os slides.
- [x] Conferir se a narrativa representa o objetivo do sistema embarcado conectado.
- [x] Conferir se os limites PF1/PF2 estão explícitos.
- [x] Conferir as afirmações quantitativas e as respectivas condições de avaliação.
- [x] Registrar pendências externas como dependências, sem simular uma aprovação que não ocorreu.
- [x] Incorporar as correções técnicas e editoriais identificadas nesta revisão.

### 9.3 Arquivos finais e versionamento

- [x] Salvar a apresentação editável no local definido pelo projeto.
- [x] Exportar a versão final em PDF.
- [x] Salvar o roteiro oral e as perguntas/respostas de apoio.
- [x] Salvar os diagramas e figuras-fonte utilizados.
- [x] Atualizar o relatório final do PF1, se necessário.
- [x] Verificar se os arquivos finais estão organizados em diretórios apropriados.
- [x] Conferir o diff antes de qualquer alteração no GitHub.
- [x] Fazer commit em português, descrevendo somente as alterações realizadas.
- [x] Conferir no GitHub os arquivos e o commit após o envio.

### 9.4 Critério de conclusão

O desenvolvimento da apresentação e o fechamento documental do PF1 poderão ser considerados concluídos quando:

- [x] A especificação da PoC estiver completa, coerente e revisada.
- [x] Os resultados técnicos estiverem consolidados e rastreáveis.
- [x] As limitações metodológicas estiverem explicitadas.
- [x] A narrativa conectar problema, solução, evidências, decisões e PoC.
- [x] Os slides estiverem completos, legíveis e revisados.
- [ ] O roteiro oral tiver sido ensaiado dentro do tempo.
- [x] As dúvidas críticas da banca tiverem respostas preparadas.
- [ ] Os arquivos finais estiverem versionados e conferidos.
- [x] Revisão técnica independente de consistência, escopo, resultados e rastreabilidade realizada. A validação institucional externa permanece fora do que pode ser confirmado nesta execução.

---

## 10. Ordem de execução recomendada

A sequência abaixo evita investir tempo no design antes de fechar conteúdo e decisões técnicas.

1. **Fechar a especificação da PoC:** requisitos, arquitetura, sensores, MCU, comunicação, segurança, BOM e testes.
2. **Fechar evidências técnicas:** SoC, SoH, modelagem, auditorias e diagnóstico.
3. **Resolver ou registrar pendências:** especialmente generalização de SoC, identificabilidade, bibliografia e escopo do diagnóstico.
4. **Validar a narrativa:** revisar a sequência dos 15 slides e o foco no sistema embarcado conectado.
5. **Montar os slides:** primeiro conteúdo e figuras, depois refinamento visual.
6. **Preparar a defesa oral:** roteiro, perguntas e ensaios cronometrados.
7. **Revisão técnica independente:** conferir consistência, escopo, métricas, segurança e rastreabilidade; registrar pendências institucionais que não podem ser verificadas aqui.
8. **Encerrar documentalmente o PF1:** relatório, apresentação, PDF, roteiro, rastreabilidade e commits.

**Regra de prioridade:** não atrasar a conclusão do PF1 tentando transformar toda possibilidade de pesquisa em resultado. Pendências que não forem essenciais devem ser registradas como limitações ou trabalhos futuros, sem comprometer a honestidade dos resultados e a clareza da entrega.
