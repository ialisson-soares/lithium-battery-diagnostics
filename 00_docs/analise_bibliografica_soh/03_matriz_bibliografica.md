# 3. Matriz comparativa das referências

## 3.1. Matriz de leitura

| Referência | Tipo e foco principal | Contribuição para o projeto | Relação direta com SoH | Uso recomendado |
|---|---|---|---|---|
| Berecibar et al. (2016) | Revisão crítica de métodos de SoH para aplicações reais | Taxonomia de técnicas experimentais e modelos adaptativos; discussão de precisão, robustez e aplicação em BMS | **Alta** | Referência central para justificar as famílias de métodos e a escolha do indicador |
| Su, Xu e Dong (2024) | Revisão abrangente de SoH do nível de célula ao pack | Compara índices de capacidade, resistência e energia; classifica métodos diretos, baseados em modelo, orientados a dados e híbridos | **Alta** | Referência central e mais recente para definição e escopo por nível hierárquico |
| Plett (2004), Part 1 | Fundamentos de EKF e requisitos de BMS para LiPB | Contextualiza estimação de SoC, power fade e capacity fade em BMS | **Indireta/alta para arquitetura** | Fundamentação de filtros e requisitos de estimação; não usar como única definição de SoH |
| Plett (2004), Part 2 | Modelagem e identificação | Modelos de célula e identificação adaptativa de parâmetros em tempo real | **Indireta** | Fundamentação de ECM e identificação de parâmetros |
| Plett (2004), Part 3 | Estimação de estados e parâmetros | EKF para SoC, power fade, capacity fade e parâmetros associados | **Direta para estimação de parâmetros de saúde** | Discussão de evolução futura; não implica implementar SoH online em PF1 |
| Hu, Li e Peng (2012) | Comparação de modelos de circuito equivalente para Li-ion | Ajuda a justificar a representação elétrica simplificada e escolha de ECM | **Indireta** | Citar na fundamentação de modelagem; não como revisão de SoH |
| Xing et al. (2014) | Estimação de SoC por OCV em diferentes temperaturas | Mostra a influência da temperatura na relação OCV–SoC | **Baixa/indireta** | Contexto de SoC e temperatura; não é evidência central para a definição de SoH |

## 3.2. Comentários críticos por referência

### Berecibar et al. (2016)

É uma das referências centrais do conjunto porque seu objeto é diretamente a estimação de SoH em aplicações reais. A revisão classifica os métodos em técnicas experimentais e modelos adaptativos e discute suas vantagens, limitações e adequação para BMS. É apropriada para sustentar que não existe uma única técnica ótima em qualquer contexto: a escolha depende de requisitos de precisão, dados disponíveis, custo computacional e possibilidade de operação online.

**Como usar:** fundamentar a taxonomia de métodos e a distinção entre medição direta e estimação adaptativa. Complementar com Su et al. (2024), que explicita a diferença entre célula, módulo e pack.

**Cuidado:** uma revisão de 2016 não representa sozinha o estado atual da área. Não transpor desempenho reportado por estudos diferentes sem considerar química, protocolo, tamanho do conjunto de dados e definição de referência.

### Su, Xu e Dong (2024)

É a referência mais recente e abrangente entre os PDFs listados para o tema específico de SoH. O artigo organiza os índices de saúde em capacidade, resistência e energia e compara métodos de medição direta, baseados em modelo, orientados a dados e híbridos. Um ponto especialmente relevante é a análise por nível hierárquico: a definição para uma célula não pode ser automaticamente aplicada a módulos e packs sem considerar topologia e inconsistência entre células.

**Como usar:** apoiar a definição operacional de SoH_Q em nível de célula, justificar a resistência como indicador complementar e delimitar que a auditoria NASA é individual por célula.

**Cuidado:** resultados e acurácias compilados em revisão dependem dos estudos originais; não devem ser tratados como garantia de desempenho no hardware ou no dataset deste TCC.

### Plett (2004), Parts 1–3

A série articula requisitos de BMS, fundamentos do EKF, modelos de bateria, identificação e estimação de estados/parâmetros. A primeira parte introduz a necessidade de estimar SoC, capacidade fade e power fade ao longo da vida do pack. A segunda trata de modelos e identificação; a terceira aborda estimação de estados e parâmetros.

**Como usar:** fundamentar a frente de SoC/EKF e a possibilidade de acompanhar parâmetros que mudam com o envelhecimento. A série também ajuda a mostrar que estimação de capacidade/saúde é problema distinto de simplesmente calcular SoC.

**Cuidado:** não resumir a série como se ela propusesse apenas a razão atual/inicial de capacidade. O foco é a arquitetura de estimação adaptativa por EKF e modelos de célula. A leitura integral deve confirmar as equações e o escopo específico de cada parte antes de citar páginas.

### Hu, Li e Peng (2012)

O artigo compara modelos de circuito equivalente para baterias Li-ion. É útil para a modelagem elétrica da bateria e para justificar a escolha de um ECM de baixa ordem quando se busca compromisso entre fidelidade e simplicidade computacional.

**Como usar:** seção de modelagem, e não seção de definição de SoH. Os parâmetros do ECM podem vir a compor características de saúde, mas isso requer método de estimação e validação adicionais.

**Cuidado:** não apresentar o artigo como método de estimação de SoH sem demonstrar qual resultado do texto sustenta essa afirmação.

### Xing et al. (2014)

O artigo trata de estimação de SoC com base em OCV em diferentes temperaturas, estabelecendo uma tabela OCV–SOC–temperatura e avaliando robustez sob condições de carga dinâmica e valores iniciais distintos.

**Como usar:** fundamentação de SoC, caracterização OCV–SoC e influência de temperatura. Ajuda a explicar por que temperatura e repouso precisam ser controlados ao obter uma tensão de referência.

**Cuidado:** não é uma referência central de SoH. Sua presença no conjunto bibliográfico deve ser entendida como apoio à frente de SoC, não como evidência de uma definição de saúde.

## 3.3. Lacunas bibliográficas identificadas

O conjunto atual é suficiente para justificar a escolha preliminar de SoH baseado em capacidade e situá-la em uma taxonomia de métodos. Ainda assim, há lacunas para uma revisão de literatura mais completa:

1. **Capacidade e protocolo de referência:** incluir uma referência experimental ou normativa que detalhe como capacidade nominal, capacidade medida e condições de referência são definidas para uma química específica.
2. **Curvas IC/DV:** incluir ao menos um estudo primário de incremental capacity/differential voltage, caso essa família seja discutida com profundidade.
3. **Resistência DC versus EIS:** incluir uma fonte que diferencie resistência por pulso, resistência ôhmica e parâmetros de EIS, incluindo dependência com SOC e temperatura.
4. **Variabilidade e recuperação aparente:** incluir literatura específica sobre relaxação/recuperação de capacidade e influência de repouso/temperatura, para evitar atribuir causalidade aos saltos observados no NASA sem evidência.
5. **Validação embarcada:** se o texto final reivindicar operação online ou viabilidade em microcontrolador, incluir estudos que reportem memória, tempo de execução, frequência de atualização e custo computacional.

## 3.4. Nota de escopo

A proposta reestruturada de PF1 delimita o SoH como demonstração preliminar baseada em capacidade em um subconjunto NASA. Estimadores sofisticados, RUL, EIS embarcada e SoH online foram retirados do escopo central. A matriz respeita essa decisão: os artigos de EKF e ECM aparecem como suporte à arquitetura geral, mas não são transformados em tarefas obrigatórias da frente de SoH.
