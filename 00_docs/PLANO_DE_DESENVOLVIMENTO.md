# Plano de desenvolvimento — PF1 (PSI3591)

> **Escopo deste documento:** exclusivamente as atividades e entregas do PF1, desde **Fundamentos e revisão inicial** até **Especificação da PoC**.  
> **Última atualização:** 10/12/2026  
> **Projeto:** Monitoramento, Estimação de Estado e Diagnóstico de Baterias Li-ion em Sistemas Embarcados Conectados.

Este checklist acompanha a conclusão do PF1. O foco é consolidar a fundamentação, as auditorias dos dados, as modelagens e avaliações de SoC/SoH e a especificação técnica da prova de conceito (PoC).

**Fora do escopo deste plano:** fabricação/montagem da PoC, aquisição física de dados, implementação final de firmware, calibração experimental dos sensores e validação física. Essas atividades pertencem à etapa seguinte do projeto (PF2). No PF1, devem ser produzidos os requisitos, a arquitetura proposta e o planejamento dos ensaios necessários à PoC.

## Como atualizar o checklist

- [ ] **Pendente:** atividade ainda não iniciada ou sem evidência suficiente.
- [ ] **EM ANDAMENTO:** atividade iniciada, mas ainda não concluída.
- [x] **Concluído:** atividade executada e verificada, com evidência associada sempre que aplicável.
- [ ] **BLOQUEADO:** depende de recurso, decisão ou informação ainda indisponível.

Não marcar uma atividade como concluída apenas porque foi planejada ou parcialmente implementada. Ao concluí-la, atualizar a caixa e manter o link para o documento, notebook, resultado ou decisão que comprova a conclusão. Se uma conclusão for revista, reabrir a tarefa e registrar o motivo.

---

## D1 — Fundamentos e revisão inicial

### Delimitação do projeto
- [x] Definir o tema, o problema e o objetivo geral do projeto.
- [x] Delimitar o escopo como plataforma experimental embarcada de baixo custo para monitoramento e estimação de estados de baterias Li-ion.
- [x] Definir SoC como foco principal da estimação e SoH como indicador complementar.
- [x] Separar as frentes de trabalho de SoC e SoH entre os integrantes.
- [x] Distinguir resultados de simulação, avaliação em datasets públicos e futura demonstração física.
- [x] Consolidar objetivos específicos e perguntas de pesquisa na redação final do PF1 (`relatorio_final_pf1.md`).
- [x] Consolidar requisitos e critérios de sucesso que orientarão a especificação da PoC (`relatorio_final_pf1.md` e `especificacao_poc/01_especificacao_poc_pf1.md`).

### Fundamentação bibliográfica
- [x] Organizar e analisar as referências centrais de SoC, modelos de circuito equivalente, OCV, Coulomb Counting e EKF.
- [x] Elaborar a matriz bibliográfica de SoC e registrar contribuições e limitações das referências.
- [x] Organizar e analisar a bibliografia de SoH.
- [x] Elaborar a matriz bibliográfica de SoH e registrar as limitações dos métodos.
- [x] Consolidar os relatórios bibliográficos de SoC e SoH.
- [ ] Revisar citações, referências cruzadas, padronização e formatação dos relatórios para a entrega acadêmica.
- [x] Integrar a fundamentação de SoC e SoH em uma narrativa única e coerente no relatório de PF1 (`relatorio_final_pf1.md`).

Evidências:
- [Análise bibliográfica de SoC](analise_bibliografica_soc/01_analise_bibliografica_soc.md)
- [Relatório consolidado de SoC](analise_bibliografica_soc/04_relatorio_consolidado_soc.md)
- [Análise bibliográfica de SoH](analise_bibliografica_soh/README.md)
- [Relatório consolidado de SoH](analise_bibliografica_soh/05_relatorio_consolidado.md)

## D2 — Auditoria e preparação dos dados

### CALCE — suporte à modelagem de SoC
- [x] Inventariar os arquivos OCV e os perfis dinâmicos das células A1-007 e A1-008.
- [x] Verificar planilhas/canais selecionados, amostragem, sinais, tensão, corrente e capacidade.
- [x] Documentar critérios heurísticos de seleção de planilhas e suas limitações.
- [x] Caracterizar curvas OCV de carga e descarga e registrar a histerese observada.
- [x] Construir e documentar a referência operacional de SoC por integração de corrente.
- [x] Registrar que a referência atual não é independente e que o erro nominal de CC é zero por construção.
- [x] Documentar as limitações de representatividade: duas células A123 e ensaios a 25 °C.
- [x] Finalizar a descrição dos dados, pré-processamento, convenções de sinais e limitações no relatório de PF1 (`relatorio_final_pf1.md`).

### NASA — suporte à análise de SoH
- [x] Auditar as células B0005, B0006, B0007 e B0018.
- [x] Inventariar operações de carga, descarga e impedância.
- [x] Reproduzir numericamente o campo Capacity por integração até o corte de 2,7 V e documentar que a interpretação foi inferida empiricamente.
- [x] Definir a capacidade inicial de referência por célula e distingui-la da capacidade nominal.
- [x] Gerar tabelas de capacidade e SoH por ciclo.
- [x] Investigar variações não monotônicas de capacidade sem impor suavização ou monotonicidade artificial.
- [x] Avaliar EIS como informação complementar, sem assumir equivalência com resistência DC ou criar SoH baseado em resistência.
- [x] Investigar limiares de degradação e distinguir limiar relativo a Qref do limiar absoluto de 1,4 Ah.
- [x] Avaliar a sensibilidade da integração à redução da frequência de amostragem.
- [ ] Revisar a consistência final entre tabelas, figuras, métodos e conclusões da auditoria NASA.
- [x] Integrar a auditoria NASA e suas limitações à redação final do PF1 (`relatorio_final_pf1.md`).

Evidências:
- [Auditoria CALCE](auditoria_calce/README.md)
- [Resultados das investigações CALCE/SoC](auditoria_calce/04_resultados_investigacao_soc.md)
- [Auditoria NASA](auditoria_nasa/)
- [Documentação bibliográfica e análise de SoH](analise_bibliografica_soh/)

## D3 — Modelagem elétrica e estimação de SoC

### Modelo elétrico
- [x] Implementar o modelo Rint como baseline.
- [x] Implementar identificação do modelo de Thévenin 1RC.
- [x] Investigar identificação sem viés polinomial e com restrições não negativas para R0 e R1.
- [x] Avaliar transferência de parâmetros identificados no DST para US06 e FUDS sem reajuste.
- [x] Comparar Rint e 1RC por métricas de erro de tensão.
- [x] Investigar a identificabilidade de tau e documentar bandas largas e soluções nos limites da grade.
- [x] Investigar explicitamente a histerese LiFePO4 e comparar 1RC sem histerese com a implementação dinâmica testada.
- [x] Documentar a decisão de manter 1RC sem histerese como candidato de referência, sem declarar seus parâmetros definitivamente validados.
- [x] Consolidar no relatório a formulação, o procedimento de identificação, os parâmetros candidatos, as métricas e as limitações do modelo (`relatorio_final_pf1.md`).

### Estimadores de SoC
- [x] Implementar Coulomb Counting como baseline.
- [x] Implementar EKF associado ao modelo 1RC.
- [x] Avaliar cenários sintéticos de erro inicial de SoC, bias de corrente, ruído de tensão e erro de capacidade.
- [x] Comparar CC e EKF nos perfis CALCE disponíveis, explicitando as limitações da referência operacional.
- [x] Comparar a atualização de covariância original com a forma de Joseph.
- [x] Investigar EKF com estado adicional de histerese e documentar que a implementação testada não melhorou a estimação de SoC frente ao EKF 1RC sem histerese.
- [x] Decidir não aumentar a complexidade do EKF principal nesta etapa.
- [x] Consolidar no relatório as equações, parâmetros, condições iniciais, métricas e resultados de CC/EKF (`relatorio_final_pf1.md`).
- [x] Delimitar claramente quais resultados são sintéticos, quais são avaliações CALCE e quais não constituem validação absoluta de SoC (`relatorio_final_pf1.md`).
- [x] Definir e justificar a configuração candidata de modelo/estimador que será especificada para a PoC (`relatorio_final_pf1.md`).

Evidências:
- [Notebook principal de SoC](../03_models/soc/modelagem_bateria_calce_v2.ipynb)
- [Notebook de investigações de SoC](../03_models/soc/investigacoes-soc.ipynb)
- [Resultados e limitações CALCE](auditoria_calce/04_resultados_investigacao_soc.md)

## D4 — Modelagem e análise de SoH

- [x] Definir SoH baseado em capacidade como indicador primário: SoH_Q = capacidade atual / capacidade de referência.
- [x] Definir a NASA como dataset principal para a investigação de envelhecimento e SoH.
- [x] Processar as descargas das quatro células e gerar resultados de capacidade e SoH por ciclo.
- [x] Avaliar a sensibilidade à escolha da capacidade de referência.
- [x] Investigar variações de capacidade e possíveis recuperações aparentes, sem impor monotonicidade.
- [x] Analisar Re e Rct de EIS como indicadores complementares, sem assumir relação universal com perda de capacidade.
- [x] Documentar condições de ensaio, interpretação do campo Capacity e limitações dos dados.
- [x] Investigar cruzamentos de limiares sem declarar automaticamente EOL oficial.
- [x] Consolidar método, resultados, tabelas e limitações na redação final do PF1 (`relatorio_final_pf1.md`).
- [x] Definir quais informações de SoH podem ser apresentadas pela PoC e com que frequência/condições de atualização, sem prometer um estimador online não desenvolvido (`relatorio_final_pf1.md`).

Evidências:
- [Relatório consolidado de SoH](analise_bibliografica_soh/05_relatorio_consolidado.md)
- [Resultados processados de SoH](../10_results/soh/)

## D5 — Avaliação integrada e consolidação dos resultados

- [x] Reunir resultados de SoC e SoH em uma visão integrada do sistema proposto.
- [x] Consolidar os principais resultados quantitativos e manter rastreabilidade aos notebooks, auditorias e dados de origem.
- [x] Relacionar os resultados à fundamentação bibliográfica, distinguindo síntese temática de citações que ainda exigem conferência nos PDFs.
- [x] Registrar ameaças à validade: quantidade de células, temperatura, condições dos datasets, referências operacionais e identificabilidade dos parâmetros.
- [x] Distinguir evidências sintéticas, avaliações em dados públicos e atividades físicas ainda não executadas.
- [ ] Revisar integralmente a reprodutibilidade (dependências, versões, caminhos e instruções) na máquina de execução da equipe.
- [x] Redigir discussão integrada, conclusões e limitações técnicas do PF1.
- [ ] Realizar revisão técnica com orientador e parceiro.

Evidência principal: [avaliação integrada e consolidação dos resultados — D5](avaliacao_integrada_pf1.md).

## D6 — Especificação da PoC

> **Entrega de PF1:** especificar o que será construído e avaliado na PoC. A montagem, firmware final, calibração física e ensaios pertencem ao PF2.

### Requisitos e arquitetura
- [x] Definir objetivo, escopo de célula única e exclusões da PoC.
- [x] Definir grandezas V/I/T e metas preliminares de precisão, deixando as faixas elétricas finais condicionadas à escolha da célula.
- [x] Definir frequência inicial de aquisição, sincronismo, armazenamento e interfaces de comunicação.
- [x] Elaborar diagrama funcional da arquitetura de hardware e software.
- [x] Especificar funções candidatas de MCU, sensores, condicionamento, ADC, alimentação e comunicação.
- [x] Definir interfaces entre aquisição, CC, EKF/1RC candidato, SoH_Q offline e registro.
- [x] Especificar o uso do 1RC e do EKF candidato, com condições de inicialização e limitações.
- [x] Definir SoH por capacidade como indicador offline, sem prometer estimação contínua.
- [x] Definir campos mínimos de registro e metadados para rastreabilidade.

### Segurança, validação e critérios de aceite
- [x] Especificar princípios de segurança, proteção independente do firmware e operação supervisionada.
- [x] Definir critérios de seleção de componentes; a escolha dos modelos exatos depende da célula e da corrente máxima.
- [x] Especificar o procedimento futuro de verificação/calibração de V/I/T.
- [x] Elaborar protocolo experimental por fases para PF2.
- [x] Definir a referência independente desejada e registrar que não há ciclador/instrumento dedicado disponível no momento.
- [x] Definir métricas e metas preliminares de aceitação, explicitamente sujeitas à ratificação em PF2.
- [x] Identificar riscos, dependências e alternativas para a ausência de instrumento de referência.
- [x] Elaborar BOM funcional preliminar; modelos, quantidades e orçamento permanecem pendentes da seleção da célula.
- [x] Consolidar a especificação funcional e a arquitetura em documento versionado.

### Decisões ainda abertas para início do PF2
- [ ] Confirmar célula, química, datasheet e limites elétricos.
- [ ] Confirmar corrente máxima de ensaio e dimensionar sensores/proteção.
- [ ] Selecionar modelos exatos de MCU, ADC e sensores.
- [ ] Confirmar acesso à fonte/carga e à referência metrológica independente.
- [ ] Aprovar BOM, orçamento e procedimento de segurança.

Evidência principal: [especificação da PoC para PF2](especificacao_poc/01_especificacao_poc_pf1.md).

## Entregáveis finais de PF1

- [ ] **PF1-D1 — Fundamentação e revisão bibliográfica:** problema, objetivos, escopo e fundamentação de SoC/SoH.
- [ ] **PF1-D2 — Auditoria e preparação dos dados:** documentação CALCE/NASA, pré-processamento, referências e limitações.
- [ ] **PF1-D3 — Modelagem e estimação de SoC:** Rint/1RC, CC/EKF, avaliações e limitações.
- [ ] **PF1-D4 — Análise de SoH:** capacidade, SoH por ciclo, análise complementar de EIS e limitações.
- [x] **PF1-D5 — Avaliação integrada:** síntese dos resultados, comparação temática com literatura, limitações e rastreabilidade documentadas em [avaliação integrada](avaliacao_integrada_pf1.md).
- [x] **PF1-D6 — Especificação da PoC:** requisitos, arquitetura funcional, candidatos de componentes, segurança, plano de ensaios e critérios preliminares documentados em [especificação da PoC](especificacao_poc/01_especificacao_poc_pf1.md). A seleção final de hardware e orçamento fica como decisão de passagem para PF2.
- [ ] **EM ANDAMENTO — Relatório de PF1:** primeira redação consolidada criada em [relatorio_final_pf1.md](relatorio_final_pf1.md); revisão bibliográfica, conferência de figuras/referências e revisão com orientador/parceiro ainda pendentes.

## Registro de decisões de PF1

| Data | Decisão | Justificativa/evidência |
|---|---|---|
| 10/12/2026 | Manter Thévenin 1RC sem histerese como candidato de referência; Rint e CC permanecem baselines. | Avaliações CALCE favorecem 1RC frente a Rint em erro de tensão; a implementação dinâmica de histerese trouxe ganho marginal de tensão e não melhorou a comparação de SoC. |
| 10/12/2026 | Não adicionar estado dinâmico de histerese ao EKF candidato nesta etapa. | Identificabilidade insuficiente dos parâmetros testados e resultado de SoC desfavorável frente ao EKF 1RC sem histerese. |
| 10/12/2026 | Não declarar validação absoluta de SoC com a referência CALCE atual. | Referência construída por integração da mesma corrente e capacidade; não é independente. |
| 10/12/2026 | Especificar a necessidade de validação independente na PoC, sem pressupor disponibilidade atual de ciclador/instrumento dedicado. | Restrição de recursos informada para a etapa experimental. |
| 10/12/2026 | Consolidar D5 em relatório integrado e D6 em especificação funcional da PoC para PF2. | Relatórios versionados; escolhas exatas de hardware permanecem abertas até confirmar célula, corrente máxima, disponibilidade e orçamento. |

## Histórico de atualização

| Data | Atualização |
|---|---|
| 10/12/2026 | Checklist delimitado exclusivamente às tarefas e entregas de PF1, de fundamentos e revisão inicial à especificação da PoC. |
| 10/12/2026 | Concluídas documentalmente as entregas D5 (avaliação integrada) e D6 (especificação funcional da PoC); revisão final e decisões de hardware permanecem pendentes. |
| 10/12/2026 | Criada a primeira redação consolidada do relatório final de PF1, integrando fundamentação, auditorias CALCE/NASA, modelagem/estimação de SoC, análise de SoH, discussão e especificação da PoC. Revisões bibliográfica e acadêmica permanecem pendentes. |

**Manutenção:** atualizar este checklist conforme as entregas de PF1 forem concluídas. As atividades de construção, firmware e validação física não devem ser adicionadas aqui; pertencem ao planejamento de PF2.
