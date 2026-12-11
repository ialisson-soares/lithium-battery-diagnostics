# Plano geral do projeto

**Projeto:** Monitoramento, Estimação de Estado e Diagnóstico de Baterias Li-ion em Sistemas Embarcados Conectados  
**Instituição:** Escola Politécnica da Universidade de São Paulo (EPUSP)  
**Versão:** 2.0 — dezembro de 2026

---

## 1. Visão e objetivo do projeto

O objetivo do projeto é **desenvolver e avaliar uma plataforma embarcada conectada, de baixo custo, para monitoramento, estimação de estado e diagnóstico de baterias de íons de lítio (Li-ion)**.

A plataforma deverá adquirir grandezas elétricas e térmicas da bateria — principalmente tensão, corrente e temperatura (V/I/T) —, processar essas informações localmente para estimar estados relevantes, identificar comportamentos anormais e disponibilizar dados por meio de uma camada de comunicação/IoT.

O foco de engenharia está na integração entre:

- instrumentação e aquisição de dados;
- modelagem do comportamento elétrico da bateria;
- algoritmos embarcados de estimação de SoC e avaliação de SoH;
- mecanismos de diagnóstico de anomalias;
- firmware e processamento local;
- comunicação IoT, armazenamento e visualização dos dados.

A modelagem matemática, a comparação de estimadores e a análise de datasets não constituem o objetivo final isolado do trabalho. São etapas necessárias para compreender o comportamento da bateria, selecionar e avaliar métodos que possam ser executados no sistema embarcado e fundamentar o desenvolvimento da plataforma.

O projeto tem caráter acadêmico e experimental. Não se propõe a desenvolver um BMS automotivo comercial, certificado ou homologado.

## 2. Problema de engenharia

Grandezas como tensão, corrente e temperatura podem ser medidas diretamente. Entretanto, estados importantes para a operação e a avaliação da bateria não são observáveis por uma medição direta simples.

Entre eles estão:

- **Estado de Carga (SoC):** fração da capacidade disponível em relação a uma referência;
- **Estado de Saúde (SoH):** condição da bateria em relação a uma condição de referência, podendo ser representado por capacidade, resistência ou outros indicadores;
- **estados dinâmicos internos:** polarização e demais fenômenos representados pelos elementos dinâmicos de modelos equivalentes;
- **anomalias e degradação:** alterações de comportamento que podem ser percebidas pela relação entre medições, modelo e histórico de operação.

O desafio é transformar medições acessíveis em informações úteis e confiáveis, considerando limitações de sensores, incertezas, custo, memória, processamento e conectividade.

## 3. Arquitetura funcional pretendida

A arquitetura de referência é organizada em camadas:

1. **Bateria e instrumentação:** célula ou conjunto de células sob ensaio e sensores de tensão, corrente e temperatura.
2. **Condicionamento e aquisição:** proteção, adequação de sinais, conversão analógico-digital e sincronização das amostras.
3. **Unidade embarcada:** microcontrolador responsável pela aquisição, processamento, gerenciamento dos dados e execução dos algoritmos.
4. **Estimação e diagnóstico local:** cálculo de SoC, indicadores de SoH e avaliação de resíduos ou regras de detecção de anomalias.
5. **Comunicação IoT:** transmissão de telemetria, estados estimados, eventos e informações de diagnóstico.
6. **Camada de aplicação:** recepção, armazenamento, histórico, visualização e apresentação de alertas.

**Princípio arquitetural:** as funções essenciais de aquisição, estimação e monitoramento devem operar localmente. A conectividade deve ampliar a observabilidade e permitir histórico e supervisão remota, mas sua indisponibilidade não pode impedir o funcionamento básico do sistema.

A arquitetura é uma referência funcional. A seleção final de componentes, interfaces e protocolos deve ser justificada pelos requisitos e pelos resultados dos ensaios.

## 4. Objetivos específicos

1. Definir requisitos funcionais e não funcionais da plataforma, incluindo faixa de medição, resolução, frequência de amostragem, consumo, segurança e comunicação.
2. Caracterizar o comportamento da bateria e estudar modelos elétricos equivalentes adequados ao nível de complexidade e aos recursos do microcontrolador.
3. Implementar e avaliar métodos de estimação de SoC, inicialmente com Contagem de Coulomb e métodos baseados em modelo, como EKF, quando justificados.
4. Definir indicadores operacionais de SoH, priorizando métodos cuja entrada e custo computacional sejam compatíveis com a plataforma.
5. Projetar mecanismos de diagnóstico de anomalias com base em medições, comportamento esperado, resíduos de modelo e histórico.
6. Avaliar os métodos com dados sintéticos controlados e datasets públicos, documentando as limitações de cada referência.
7. Especificar e construir uma prova de conceito física de baixa energia, com aquisição V/I/T e processamento embarcado.
8. Integrar comunicação IoT e uma camada de supervisão para disponibilizar medições, estados estimados e eventos.
9. Avaliar a plataforma integrada quanto à qualidade das medições, desempenho dos algoritmos, recursos computacionais, robustez e funcionamento com e sem conectividade.

## 5. Papel da modelagem e dos dados

A modelagem da bateria tem duas funções principais:

- **Compreensão e estimação:** representar a resposta elétrica da bateria e apoiar o desenvolvimento de métodos que relacionem medições a estados internos.
- **Planta virtual para simulação:** permitir a geração de dados sintéticos e a avaliação de cenários controlados, antes ou em complemento aos ensaios físicos.

Um modelo elétrico equivalente, por si só, não representa automaticamente todos os modos de falha. Para estudar diagnóstico com dados sintéticos, será necessário definir e implementar explicitamente mecanismos de falha ou perturbação, seus parâmetros, condições de ativação e efeitos observáveis nas grandezas medidas.

Os dados públicos permitem avaliar aspectos específicos dos métodos, mas não substituem a validação da plataforma física. Referências de SoC derivadas de Contagem de Coulomb, por exemplo, devem ser identificadas como referências operacionais e não como ground truth independente.

## 6. Estratégia de validação

O desenvolvimento utiliza três níveis complementares:

### Nível A — Modelagem e dados sintéticos

- Implementar e verificar modelos elétricos.
- Definir condições iniciais, parâmetros e perfis de corrente.
- Gerar respostas sintéticas de tensão e estados internos conhecidos pelo simulador.
- Acrescentar mecanismos de falha de forma explícita para estudar cenários de diagnóstico.
- Avaliar sensibilidade a ruído, incertezas paramétricas, frequência de amostragem e condições de operação.

### Nível B — Datasets públicos

- Utilizar bases como CALCE e NASA conforme a finalidade de cada conjunto.
- Auditar estrutura, unidades, convenções de sinal, condições de ensaio e consistência dos campos.
- Avaliar modelos e estimadores somente dentro dos limites das informações disponíveis.
- Distinguir referência operacional, variável medida e ground truth independente.
- Documentar critérios de seleção, exclusões, transformações e limitações de generalização.

### Nível C — Prova de conceito física

- Construir uma plataforma experimental de baixa energia.
- Caracterizar sensores e cadeia de aquisição.
- Verificar medições de tensão, corrente e temperatura.
- Executar os algoritmos no microcontrolador.
- Comparar o comportamento embarcado com referências obtidas por instrumentação ou procedimentos de laboratório.
- Testar comunicação, armazenamento, recuperação após falhas e operação sem conexão.
- Realizar ensaios controlados e seguros, respeitando os limites elétricos e térmicos dos componentes.

Os níveis são complementares: resultados de simulação e datasets públicos não devem ser apresentados como validação física.

## 7. Estimação de SoC

A Contagem de Coulomb será utilizada como método de referência operacional e como baseline:

\[
SoC(t)=SoC(t_0)-\frac{\eta}{Q_{ref}}\int_{t_0}^{t} I(\tau)\,d\tau
\]

A convenção de sinal da corrente, a eficiência coulômbica, a capacidade de referência e a condição inicial devem ser documentadas em cada experimento.

Modelos equivalentes, como Rint e 1RC, podem apoiar a previsão de tensão e a estimação baseada em modelo. Métodos como EKF serão avaliados quanto à estabilidade, erro, sensibilidade e custo computacional.

A escolha de um estimador para o firmware deverá considerar não apenas métricas de erro, mas também observabilidade, disponibilidade de referência independente, complexidade, memória, tempo de execução e robustez.

## 8. Avaliação de SoH

O indicador primário inicialmente adotado é baseado em capacidade:

\[
SoH_Q=\frac{Q_{atual}}{Q_{ref}}\times100\%
\]

A capacidade de referência deve ser definida operacionalmente e não confundida com a capacidade nominal ou com uma capacidade de fabricação garantida.

Indicadores de resistência ou impedância podem complementar a análise, desde que exista suporte experimental e que limitações de medição, frequência, temperatura e protocolo sejam explicitadas.

A avaliação atual de SoH baseada em capacidade é predominantemente offline. Sua transformação em estimativa embarcada/online depende de definir como a capacidade será atualizada em operação e quais condições de observação serão necessárias.

## 9. Diagnóstico de anomalias

O diagnóstico deverá evoluir a partir de uma definição explícita de quais anomalias são relevantes para a aplicação e quais sinais permitem observá-las.

Uma abordagem possível é utilizar resíduos entre tensão medida e tensão prevista pelo modelo:

\[
r(k)=V_{medida}(k)-V_{modelo}(k)
\]

O resíduo não é, isoladamente, um diagnóstico de falha. Será necessário estabelecer:

- quais falhas ou anomalias serão investigadas;
- como cada cenário será provocado ou representado;
- quais efeitos são esperados em tensão, corrente e temperatura;
- como ruído, transientes e incertezas normais serão distinguidos de anomalias;
- critérios de limiar, persistência e classificação;
- métricas de detecção, falsos alarmes e falhas não detectadas.

Não se considera demonstrado um sistema de diagnóstico apenas por calcular o resíduo. A capacidade diagnóstica deve ser avaliada em cenários definidos e, quando possível, em ensaios físicos seguros.

## 10. Plataforma embarcada e IoT

A implementação deverá contemplar, no mínimo:

- aquisição periódica e sincronizada de V/I/T;
- calibração e caracterização da cadeia de medição;
- filtragem e tratamento de amostras inválidas;
- estimação local de SoC e cálculo/atualização dos indicadores de SoH compatíveis com os dados disponíveis;
- diagnóstico local conforme o escopo de anomalias definido;
- registro local de medições, estados e eventos;
- comunicação de telemetria e recuperação após perda de conexão;
- identificação temporal e rastreabilidade dos dados;
- supervisão remota, histórico e visualização;
- mecanismos básicos de segurança elétrica, térmica e de software.

A escolha do microcontrolador, sensores, condicionamento, conversores, fonte, interfaces e tecnologia de comunicação deverá ser registrada com justificativas técnicas, limites e alternativas consideradas.

## 11. Organização das etapas e entregas

### PF1 — PSI3591: estudo, avaliação e especificação

O PF1 concentra a fundamentação e a redução de riscos técnicos antes da construção física. Suas entregas incluem:

1. revisão bibliográfica e definição do problema de engenharia;
2. requisitos e arquitetura funcional da plataforma;
3. caracterização e modelagem da bateria;
4. implementação e avaliação computacional dos métodos de SoC;
5. definição e avaliação operacional de indicadores de SoH;
6. investigação inicial de estratégias de diagnóstico e dos cenários necessários;
7. auditoria e avaliação de datasets públicos;
8. simulações e análises de sensibilidade pertinentes;
9. especificação da prova de conceito, incluindo arquitetura, componentes, interfaces, segurança, protocolo de testes e BOM preliminar;
10. relatório e apresentação com resultados, limitações e decisões justificadas.

**Limite do PF1:** a especificação da prova de conceito deve ser detalhada o suficiente para orientar sua implementação, mas não implica que o hardware tenha sido construído, caracterizado ou validado fisicamente.

### PF2 — PSI3592: implementação e validação da plataforma

O PF2 deverá partir da especificação consolidada no PF1 e contemplar:

1. aquisição e montagem do hardware;
2. caracterização e calibração da instrumentação V/I/T;
3. desenvolvimento e integração do firmware;
4. implementação dos algoritmos selecionados no microcontrolador;
5. integração da comunicação IoT e da camada de supervisão;
6. execução de testes físicos e cenários controlados;
7. avaliação integrada de desempenho, robustez e limitações;
8. documentação final e demonstração da prova de conceito.

A divisão detalhada poderá ser refinada com a orientação, sem alterar a distinção entre especificar/avaliar computacionalmente e construir/validar fisicamente.

## 12. Critérios de sucesso

O projeto será avaliado por evidências verificáveis, não apenas pela implementação nominal de funcionalidades:

- medições V/I/T com erro, resolução e faixa caracterizados;
- aquisição estável e rastreável;
- estimadores avaliados com referências e limitações explicitadas;
- indicadores de SoH reproduzíveis e com definição operacional clara;
- cenários de anomalia definidos e avaliação diagnóstica com métricas;
- algoritmos executáveis nos recursos disponíveis do microcontrolador;
- telemetria e histórico funcionais;
- operação local básica preservada sem conectividade;
- ensaios físicos conduzidos dentro de limites de segurança;
- documentação que permita reproduzir análises e compreender decisões de projeto.

Os valores numéricos de aceitação deverão ser definidos na especificação da PoC e ajustados após a caracterização dos sensores e dos componentes selecionados.

## 13. Riscos e cuidados metodológicos

- **Referência de SoC não independente:** evitar interpretar concordância com Contagem de Coulomb como acurácia absoluta.
- **Identificação de parâmetros:** avaliar identificabilidade e sensibilidade; bom ajuste de tensão não garante parâmetros físicos únicos.
- **Generalização:** separar identificação e validação e testar perfis/células distintos quando os dados permitirem.
- **SoH operacional:** explicitar capacidade de referência, cutoff e protocolo de descarga.
- **Diagnóstico:** não confundir resíduo ou limiar com detecção validada de falha.
- **Dados sintéticos:** declarar hipóteses e mecanismos de falha implementados; não extrapolar para falhas reais não modeladas.
- **Conectividade:** evitar dependência da nuvem para funções essenciais.
- **Segurança:** priorizar baixa energia, proteção contra sobrecorrente, sobretensão, subtensão e temperatura, além de procedimentos de ensaio.
- **Complexidade:** selecionar métodos compatíveis com os recursos do hardware e com a qualidade dos sinais disponíveis.

## 14. Diretriz de organização e rastreabilidade

Cada etapa deverá manter separados:

- dados brutos e dados processados;
- código de processamento e resultados gerados;
- parâmetros de configuração e métricas;
- evidências de simulação, datasets públicos e ensaios físicos;
- decisões tomadas, justificativas e limitações.

Toda alteração de metodologia deve ser registrada. Resultados preliminares, hipóteses e funcionalidades planejadas não devem ser descritos como entregas concluídas.

---

## Síntese

O projeto busca entregar uma plataforma experimental embarcada e conectada capaz de monitorar uma bateria Li-ion, estimar estados relevantes e apoiar o diagnóstico de anomalias. Modelagem, estimadores e datasets são instrumentos para projetar, selecionar e avaliar os componentes dessa solução. O PF1 fundamenta, avalia computacionalmente e especifica a prova de conceito; o PF2 implementa, integra e valida fisicamente a plataforma.
