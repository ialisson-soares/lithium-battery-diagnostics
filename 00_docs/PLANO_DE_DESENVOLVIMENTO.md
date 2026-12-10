# Plano de desenvolvimento e acompanhamento do projeto

> **Documento vivo:** atualizar este checklist conforme as atividades forem executadas e verificadas.  
> **Última atualização:** 10/12/2026  
> **Projeto:** Monitoramento, Estimação de Estado e Diagnóstico de Baterias Li-ion em Sistemas Embarcados Conectados.

Este arquivo é o ponto central de acompanhamento do projeto. Ele registra o que foi concluído, o que está em andamento, o que ainda precisa ser feito e onde estão as evidências no repositório.

## Como atualizar este checklist

- `[ ]` **Pendente:** atividade ainda não iniciada ou sem evidência suficiente.
- `[ ] **EM ANDAMENTO**` **Em andamento:** atividade iniciada, mas ainda não concluída.
- `[x]` **Concluído:** atividade executada e verificada; deve haver evidência, resultado ou documento associado sempre que aplicável.
- `[ ] **BLOQUEADO**` **Bloqueado:** depende de recurso, decisão ou informação ainda indisponível.

**Regra de acompanhamento:** não marcar uma atividade como concluída apenas porque foi planejada, discutida ou implementada parcialmente. Ao concluir uma tarefa, atualizar a caixa, acrescentar a evidência (arquivo, commit, resultado ou ensaio) e revisar as tarefas dependentes. Se uma conclusão for revista, reabrir a caixa e registrar o motivo.

O status deve representar o estado real do trabalho, não uma estimativa otimista de progresso. As caixas deste documento não são calculadas automaticamente.

---

## 1. Definição e organização do projeto

- [x] Definir o tema e o objetivo geral do projeto de formatura.
- [x] Delimitar o escopo como plataforma experimental embarcada de baixo custo, sem alegação de BMS automotivo comercial ou homologado.
- [x] Definir aquisição de tensão, corrente e temperatura como base do monitoramento.
- [x] Separar as frentes de trabalho de SoC e SoH entre os integrantes.
- [x] Definir o uso combinado de fundamentação teórica, dados sintéticos, datasets públicos e prova de conceito física.
- [ ] Revisar o escopo final à luz dos resultados de PF1 e das condições reais disponíveis para PF2.
- [ ] Registrar requisitos funcionais e não funcionais verificáveis da plataforma.
- [ ] Definir critérios objetivos de aceite para cada entrega de software, hardware e experimento.

## 2. Fundamentação bibliográfica

### 2.1 SoC

- [x] Organizar as referências centrais de Plett (2004), Hu, Li e Peng (2012) e Xing et al. (2014).
- [x] Elaborar análise bibliográfica e matriz de contribuição das referências.
- [x] Definir a ordem recomendada de leitura e as relações entre OCV, ECM, CC e EKF.
- [x] Consolidar a análise no relatório de SoC.
- [ ] Revisar a fundamentação bibliográfica à luz da validação experimental final.

Evidências: [análise bibliográfica de SoC](analise_bibliografica_soc/01_analise_bibliografica_soc.md) · [relatório consolidado de SoC](analise_bibliografica_soc/04_relatorio_consolidado_soc.md).

### 2.2 SoH

- [x] Organizar e analisar a bibliografia de estimação de SoH.
- [x] Elaborar matriz bibliográfica e registrar a contribuição e as limitações das referências.
- [x] Consolidar a análise bibliográfica e a auditoria NASA em relatório.
- [ ] Revisar citações, referências cruzadas e formatação final do relatório antes de incorporá-lo à entrega acadêmica.

Evidências: [análise bibliográfica de SoH](analise_bibliografica_soh/README.md) · [relatório consolidado de SoH](analise_bibliografica_soh/05_relatorio_consolidado.md).

## 3. Auditoria e preparação dos datasets

### 3.1 CALCE — suporte à modelagem de SoC

- [x] Inventariar os quatro arquivos CALCE A123 utilizados (OCV e perfis dinâmicos de duas células).
- [x] Verificar planilhas, canais, amostragem, sinais de corrente, tensão e capacidade.
- [x] Documentar a seleção das planilhas/canais e suas limitações.
- [x] Caracterizar as curvas OCV de carga e descarga e registrar a presença de histerese.
- [x] Documentar a construção da referência operacional de SoC por integração de corrente.
- [x] Registrar que essa referência não é independente e que o erro nominal de CC é zero por construção.
- [x] Documentar limitações de representatividade: duas células A123 e uma temperatura de ensaio (25 °C).
- [ ] Avaliar se existem dados públicos adicionais com referência de SoC suficientemente independente para uma validação complementar.

Evidências: [auditoria CALCE](auditoria_calce/README.md) · [resultados das investigações](auditoria_calce/04_resultados_investigacao_soc.md).

### 3.2 NASA — suporte à análise de SoH

- [x] Auditar as células B0005, B0006, B0007 e B0018.
- [x] Inventariar operações de carga, descarga e impedância.
- [x] Reproduzir numericamente o campo de capacidade NASA por integração de corrente até o corte de 2,7 V, documentando que essa interpretação foi inferida empiricamente.
- [x] Definir a capacidade inicial de referência por célula e distinguir capacidade nominal de capacidade medida.
- [x] Calcular SoH baseado em capacidade e documentar os resultados por ciclo.
- [x] Avaliar sensibilidade à escolha da capacidade de referência.
- [x] Investigar variações não monotônicas de capacidade e evitar impor suavização ou monotonicidade artificial.
- [x] Analisar os dados EIS como informação complementar, sem assumir equivalência com resistência DC ou criar um SoH baseado em resistência sem validação.
- [x] Investigar cruzamentos de limiares de EOL e documentar a diferença entre limiar relativo à capacidade inicial e limiar absoluto de 1,4 Ah.
- [x] Avaliar sensibilidade da integração à redução da frequência de amostragem.
- [ ] Fazer revisão final de consistência entre tabelas, figuras, citações e conclusões do relatório de SoH.

Evidências: [auditoria NASA](auditoria_nasa/) · [documentação de SoH](analise_bibliografica_soh/).

## 4. Modelagem e estimação de SoC

### 4.1 Modelos elétricos

- [x] Implementar e avaliar o modelo Rint como baseline.
- [x] Implementar identificação do modelo de Thévenin 1RC.
- [x] Investigar a identificação sem viés polinomial e com restrições físicas não negativas para R0 e R1.
- [x] Avaliar transferência de parâmetros identificados no DST para US06 e FUDS sem reajuste.
- [x] Comparar Rint e 1RC usando métricas de erro de tensão.
- [x] Investigar a identificabilidade de tau e registrar bandas largas e resultados nos limites das grades.
- [x] Investigar explicitamente a histerese LiFePO4 e comparar 1RC sem histerese com uma implementação dinâmica com histerese.
- [x] Documentar a decisão de manter o 1RC sem histerese como candidato de referência, sem declarar seus parâmetros definitivamente validados.
- [ ] Reavaliar os parâmetros do 1RC somente após definir dados de identificação e validação independentes e representativos.
- [ ] Validar o modelo em ensaios/células/condições que não tenham sido usados na identificação.

### 4.2 Estimadores de SoC

- [x] Implementar Coulomb Counting como baseline.
- [x] Implementar EKF com estado [SoC, V1] associado ao modelo 1RC.
- [x] Avaliar cenários sintéticos de erro inicial de SoC, bias de corrente, ruído de tensão e erro de capacidade.
- [x] Comparar CC e EKF nos perfis CALCE disponíveis, explicitando as limitações da referência operacional.
- [x] Comparar a atualização de covariância original com a forma de Joseph.
- [x] Investigar EKF com estado adicional de histerese e documentar que a implementação testada não trouxe ganho de SoC frente ao EKF 1RC sem histerese.
- [x] Decidir não aumentar a complexidade do EKF principal nesta etapa.
- [ ] Reavaliar covariâncias e parâmetros do EKF somente após caracterizar o erro dos sensores e a incerteza do modelo.
- [ ] Validar CC e EKF contra uma referência de SoC independente da cadeia de aquisição do sistema sob teste.
- [ ] Quantificar MAE, RMSE, erro máximo, bias, deriva temporal e incerteza da comparação em ensaios não usados no ajuste.

Evidências: [notebook principal](../03_models/soc/modelagem_bateria_calce_v2.ipynb) · [notebook de investigações](../03_models/soc/investigacoes-soc.ipynb) · [plano de validação independente](auditoria_calce/05_plano_validacao_independente_soc.md).

## 5. Modelagem e estimação de SoH

- [x] Definir SoH baseado em capacidade como indicador primário: SoH_Q = capacidade atual / capacidade de referência.
- [x] Definir a NASA como dataset principal para a investigação de envelhecimento e SoH.
- [x] Processar as descargas das quatro células e gerar tabelas de capacidade e SoH por ciclo.
- [x] Investigar resistência EIS como indicador complementar, sem assumir relação universal com perda de capacidade.
- [x] Documentar limitações da referência de capacidade, condições de ensaio e interpretação do campo Capacity.
- [x] Investigar cruzamentos de limiares de degradação sem declarar automaticamente EOL oficial.
- [x] Separar resultados observados, hipóteses e limitações.
- [ ] Consolidar a validação final dos resultados de SoH e sua integração ao relatório acadêmico.
- [ ] Definir como a informação de SoH será apresentada na plataforma embarcada, respeitando o escopo e as limitações de atualização.

Evidências: [relatório consolidado de SoH](analise_bibliografica_soh/05_relatorio_consolidado.md) · [resultados processados](../10_results/soh/).

## 6. Referência independente de SoC — situação e alternativas

**Situação conhecida em 10/12/2026:** não há disponibilidade confirmada de ciclador de baterias ou instrumento de referência dedicado para realizar o ensaio independente proposto. Portanto, a validação absoluta de SoC permanece pendente. Não tratar a referência CC atual do CALCE como independente.

- [x] Identificar e registrar a limitação da referência de SoC atualmente utilizada.
- [x] Elaborar protocolo de validação metrológica com cadeia de medição independente e análise de incerteza.
- [x] Registrar que não há ciclador/instrumento de referência disponível no momento.
- [ ] **[EM ANDAMENTO]** Investigar alternativas de acesso a laboratório, universidade, parceiro ou equipamento emprestado/compartilhado.
- [ ] Avaliar datasets públicos adicionais e verificar criticamente como seus rótulos de SoC foram obtidos, sua independência e incerteza.
- [ ] Avaliar se ensaios de capacidade completa, procedimento de inicialização reproduzível e integração de corrente com sensores independentes permitem construir uma referência metrológica com incerteza quantificada na PoC.
- [ ] Se nenhuma alternativa independente for viável, formalizar a validação como relativa à referência operacional CC e restringir explicitamente as conclusões.
- [ ] Executar a comparação CC/EKF com referência independente, caso se obtenha acesso a uma cadeia de medição adequada.

Documento de referência: [plano de validação independente de SoC](auditoria_calce/05_plano_validacao_independente_soc.md).

## 7. Hardware, firmware e prova de conceito

- [ ] Consolidar os requisitos de medição de tensão, corrente e temperatura.
- [ ] Selecionar sensores, condicionamento de sinal, conversores e microcontrolador compatíveis com a faixa de operação definida.
- [ ] Documentar limites elétricos, proteção, isolamento e segurança do protótipo.
- [ ] Definir arquitetura de aquisição e frequência de amostragem a partir dos requisitos e das análises de sensibilidade.
- [ ] Implementar firmware de aquisição e registro sincronizado de tensão, corrente e temperatura.
- [ ] Verificar calibração, offset, ganho, ruído, resolução e deriva dos canais de medição.
- [ ] Integrar a aquisição com os algoritmos de SoC e a apresentação dos indicadores.
- [ ] Executar testes de bancada de baixa energia com procedimento de segurança documentado.
- [ ] Comparar os dados embarcados com uma aquisição de referência, quando houver instrumento adequado.
- [ ] Registrar esquemáticos, PCB, firmware, versões, configurações e resultados dos ensaios no repositório.

## 8. Integração, resultados e documentação acadêmica

- [ ] Integrar as frentes de SoC e SoH em uma arquitetura coerente com o escopo do projeto.
- [ ] Definir quais indicadores serão efetivamente demonstrados na prova de conceito e quais permanecerão como análise offline.
- [ ] Consolidar tabelas, gráficos e métricas com rastreabilidade aos notebooks, scripts e dados de origem.
- [ ] Revisar reprodutibilidade: ambiente, dependências, caminhos, versões e instruções de execução.
- [ ] Atualizar a documentação da arquitetura de hardware e software.
- [ ] Redigir metodologia experimental e critérios de validação.
- [ ] Redigir discussão de resultados, limitações e ameaças à validade.
- [ ] Revisar referências bibliográficas e citações no documento final.
- [ ] Preparar relatório final e apresentação.
- [ ] Realizar revisão final com orientador e parceiro.
- [ ] Arquivar no repositório a versão final dos documentos, códigos e evidências permitidas.

## 9. Registro de decisões e alterações relevantes

| Data | Decisão ou alteração | Justificativa/evidência |
|---|---|---|
| 10/12/2026 | Manter Thévenin 1RC sem histerese como candidato de referência; Rint e CC permanecem baselines. | Validação de tensão CALCE favorece 1RC frente a Rint; histerese dinâmica trouxe ganho marginal de tensão e não melhorou a comparação de SoC. |
| 10/12/2026 | Não adicionar estado dinâmico de histerese ao EKF principal. | Identificabilidade insuficiente de gamma/tau e pior resultado de SoC relativo à referência operacional. |
| 10/12/2026 | Não declarar validação absoluta de SoC com os resultados CALCE atuais. | Referência construída por integração da mesma corrente e capacidade; não é independente. |
| 10/12/2026 | Planejar validação com cadeia metrológica independente, mas registrar indisponibilidade atual de ciclador/instrumento dedicado. | Restrição de recursos informada para a etapa experimental. |

---

## 10. Histórico de atualização

| Data | Atualização |
|---|---|
| 10/12/2026 | Criação do checklist central; consolidação do status de bibliografia, auditorias NASA/CALCE, investigações de SoC/SoH e planejamento da validação independente. |

**Responsabilidade de manutenção:** a cada avanço relevante, atualizar este arquivo no mesmo commit da entrega correspondente ou em commit imediatamente posterior. Manter os links para evidências e registrar decisões que alterem o escopo ou a metodologia.
