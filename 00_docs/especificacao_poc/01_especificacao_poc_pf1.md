# D6 — Especificação da prova de conceito (PoC) para PF2

**Projeto:** Monitoramento, Estimação de Estado e Diagnóstico de Baterias Li-ion em Sistemas Embarcados Conectados  
**Etapa de elaboração:** PF1 (PSI3591)  
**Etapa de execução:** PF2 (PSI3592)  
**Data:** 10/12/2026  
**Status:** especificação funcional e arquitetura preliminar. A seleção final de célula, sensores e componentes depende da confirmação de disponibilidade, limites elétricos e orçamento.

## 1. Objetivo da PoC

Projetar e, em PF2, implementar uma plataforma experimental embarcada de baixo custo capaz de:

1. medir tensão, corrente e temperatura de uma célula Li-ion;
2. registrar as grandezas com referência temporal comum;
3. calcular SoC por Coulomb Counting;
4. executar, como ramo comparativo condicionado à validação, um EKF associado ao modelo de Thévenin 1RC;
5. registrar e apresentar os resultados, permitindo comparação posterior com uma referência independente;
6. calcular SoH baseado em capacidade após um ensaio de descarga de referência, sem alegar estimação online contínua.

A PoC é um demonstrador acadêmico de **uma célula**, não um BMS automotivo comercial, não um sistema de gerenciamento de pack e não um dispositivo de proteção certificado. A proteção de segurança da bancada deve ser independente do algoritmo de estimação.

## 2. Escopo e exclusões

### Incluído na PoC
- aquisição de V, I e T;
- processamento local em microcontrolador;
- CC como baseline;
- 1RC como modelo elétrico candidato;
- EKF como experimento comparativo, se a caracterização dos sensores e os ensaios justificarem;
- registro local dos dados;
- interface de comunicação para configuração e visualização;
- indicador SoH_Q offline, atualizado somente após ensaio de capacidade definido;
- comparação com instrumento/referência independente quando disponível.

### Fora do escopo
- balanceamento de células;
- gerenciamento de pack em série/paralelo;
- proteção funcional certificada, BMS automotivo ou homologação;
- controle de carregador ou conversor de potência;
- estimador online de RUL;
- SoH por EIS ou resistência sem protocolo validado;
- aprendizado de máquina e EKF de SoH;
- EKF com estado dinâmico de histerese nesta configuração inicial;
- operação em veículo ou em bateria de tração.

## 3. Premissas e decisões ainda abertas

Não há, até 10/12/2026, uma seleção confirmada de célula física, microcontrolador, sensores ou instrumentos de referência. Também não há disponibilidade confirmada de ciclador de bateria ou instrumento dedicado para validação independente de SoC.

Por isso, esta especificação separa:

- **Requisito:** comportamento que a PoC deverá cumprir.
- **Candidato:** solução técnica sugerida para avaliação; não é compra ou seleção aprovada.
- **A definir:** parâmetro que depende da célula, corrente máxima, orçamento ou disponibilidade.
- **Critério de aceite proposto:** meta inicial para PF2, a ser revisada após escolha dos componentes e análise de incerteza.

### 3.1. Célula e química

**Requisito:** começar com uma única célula de baixa energia, em bancada supervisionada, com datasheet disponível e limites de carga/descarga conhecidos.

**Candidato de química:** LiFePO₄ é uma opção coerente com os dados CALCE A123 usados na modelagem. Isso facilita a correspondência entre química investigada e célula física, mas não obriga a seleção de um modelo A123 específico.

**A definir antes da seleção dos sensores:**
- fabricante e código exato da célula;
- química;
- tensão mínima e máxima permitidas;
- capacidade nominal e corrente contínua/pulsada permitida;
- temperatura de operação;
- método de carga e descarga;
- disponibilidade e estado de conservação.

Não usar os 1,1 Ah do conjunto CALCE como capacidade presumida da célula física. A capacidade utilizável da célula escolhida deverá ser caracterizada sob protocolo documentado.

**Regra de dimensionamento:** todos os componentes de medição e proteção devem ser dimensionados a partir dos limites do datasheet da célula selecionada e da corrente máxima imposta pelo ensaio, com margem de projeto documentada.

## 4. Arquitetura funcional

```mermaid
flowchart LR
    A["Célula Li-ion única"] --> B["Medição de tensão"]
    A --> C["Medição bidirecional de corrente"]
    A --> D["Medição de temperatura"]
    B --> E["Condicionamento e ADC"]
    C --> E
    D --> E
    E --> F["Microcontrolador"]
    F --> G["CC — baseline de SoC"]
    F --> H["ECM 1RC + EKF — candidato"]
    F --> I["Registro local"]
    F --> J["USB / Wi-Fi / BLE"]
    K["Ensaio de capacidade de referência"] --> L["Qref e SoH_Q offline"]
    L --> I
    G --> I
    H --> I
```

A proteção elétrica da bancada (fusível, limitação de corrente, corte independente e supervisão) deve atuar fora do caminho de decisão do algoritmo. Falha do firmware ou perda de comunicação não pode remover a proteção da célula.

## 5. Requisitos funcionais

| ID | Requisito | Prioridade | Verificação prevista em PF2 |
|---|---|---|---|
| RF-01 | Medir tensão terminal da célula | Obrigatório | Comparação com multímetro/instrumento de referência |
| RF-02 | Medir corrente de carga e descarga com sinal e sentido consistentes | Obrigatório | Comparação com shunt/instrumento de referência |
| RF-03 | Medir temperatura de superfície da célula | Obrigatório | Comparação com termômetro de referência |
| RF-04 | Associar timestamp comum às amostras V/I/T | Obrigatório | Ensaio de sincronismo e inspeção dos registros |
| RF-05 | Calcular SoC por CC com capacidade e condição inicial configuráveis | Obrigatório | Testes unitários e comparação com referência |
| RF-06 | Implementar interface para executar 1RC + EKF sem alterar o pipeline de aquisição | Condicional | Comparação CC/EKF em dados gravados |
| RF-07 | Registrar dados brutos e estimativas em arquivo exportável | Obrigatório | Verificação de integridade e reabertura do arquivo |
| RF-08 | Exibir estado da aquisição, erros e limites de operação | Obrigatório | Teste de falhas e interface |
| RF-09 | Calcular SoH_Q após ensaio de capacidade de referência | Desejável | Comparação com capacidade de referência |
| RF-10 | Permitir exportação de dados para análise externa | Obrigatório | Exportação CSV e reprocessamento offline |
| RF-11 | Manter proteção elétrica independente do firmware | Obrigatório | Revisão de circuito e teste de atuação supervisionado |
| RF-12 | Identificar versão de firmware, configuração, célula e ensaio em cada arquivo | Obrigatório | Auditoria de metadados |

## 6. Requisitos de medição e aquisição

### 6.1. Tensão da célula

- Medir a tensão diretamente nos terminais da célula, com conexão Kelvin quando a corrente de ensaio e a queda nos cabos tornarem isso relevante.
- Usar divisor resistivo e condicionamento compatíveis com a tensão máxima da química escolhida; prever proteção contra transientes e ligação incorreta.
- Preferir ADC externo de resolução e referência conhecidas se o ADC interno do microcontrolador não demonstrar precisão, estabilidade e repetibilidade suficientes.
- Dimensionar faixa e resolução após selecionar a célula; não fixar uma faixa universal para químicas diferentes.

**Meta inicial proposta:** erro total de medição de tensão ≤ 10 mV na faixa de operação, após calibração/verificação. Revisar essa meta conforme a resolução OCV–SoC e a incerteza necessária ao EKF.

### 6.2. Corrente bidirecional

- Medir corrente de carga e descarga, com convenção de sinal definida e testada.
- **Candidato:** shunt de precisão com monitor/amplificador bidirecional de corrente. Sensor Hall é alternativa se isolamento galvânico ou menor dissipação no caminho de corrente forem requisitos, após comparação de offset, ruído e custo.
- Dimensionar o shunt por corrente máxima, dissipação, queda de tensão, coeficiente térmico e capacidade de pulso.
- Prever proteção contra sobrecorrente independente do software.

**Regra de faixa:** selecionar faixa de medição para cobrir pelo menos a corrente máxima do ensaio com margem de projeto (recomendação inicial: 25%), sem sacrificar resolução nas correntes menores.

**Meta inicial proposta:** erro de corrente ≤ 1% da leitura na faixa útil, com offset medido e compensado apenas por procedimento rastreável. Validar separadamente carga, descarga e corrente próxima de zero.

### 6.3. Temperatura

- Medir a temperatura da superfície da célula, não apenas a temperatura ambiente ou interna do gabinete.
- **Candidato:** termistor NTC fixado à superfície com interface térmica e circuito de leitura; sensor digital pode ser considerado se sua montagem e tempo de resposta forem adequados.
- Registrar temperatura ambiente em ensaios de caracterização quando disponível.
- Definir limites de alarme e interrupção conforme o datasheet da célula, nunca por um valor genérico aplicado a qualquer química.

**Meta inicial proposta:** erro ≤ ±1 °C na faixa de ensaio, após verificação.

### 6.4. Frequência e sincronismo

- **Meta inicial de projeto:** aquisição de V e I a 10 amostras/s por canal; temperatura a pelo menos 1 amostra/s.
- Registrar timestamp monotônico e preservar os dados brutos.
- Aumentar a frequência se a dinâmica dos pulsos, a resposta do sensor ou o modelo exigirem; reduzir somente após ensaio de sensibilidade com a cadeia real.
- A análise NASA de redução por fator 2 não determina a taxa de firmware da PoC: ela avalia erro numérico de integração em dados históricos, não largura de banda de sensores nem aliasing.
- O ADC deve sustentar a taxa agregada com margem e, quando necessário, amostragem suficientemente simultânea de V e I.

**Verificação:** comparar os timestamps, medir jitter e verificar perda de amostras durante transmissão e gravação.

## 7. Processamento embarcado

### 7.1. Pipeline

1. Ler V, I e T.
2. Validar limites, saturação, desconexão e amostras inválidas.
3. Aplicar calibração/offset documentados.
4. Atualizar CC usando corrente, intervalo temporal e capacidade configurada.
5. Atualizar o estado do modelo 1RC e, se habilitado, executar o EKF.
6. Registrar dados brutos, estados estimados, flags e metadados.
7. Transmitir/exibir dados sem bloquear a aquisição.

### 7.2. Algoritmos

| Função | Decisão para a PoC |
|---|---|
| SoC baseline | Coulomb Counting obrigatório |
| Modelo elétrico | Thévenin 1RC sem histerese como candidato |
| Estimador avançado | EKF [SoC, V1] como ramo experimental; ativar após caracterização e justificativa |
| Comparação de complexidade | Rint como baseline offline |
| SoH | SoH_Q calculado após ensaio de capacidade, não continuamente |
| Histerese dinâmica | Não incluir na primeira versão |
| RUL/ML/SoH por resistência | Fora do escopo |

O EKF não deve ser tratado como automaticamente superior ao CC. Os resultados CALCE atuais não demonstram superioridade geral e não usam referência independente. A implementação embarcada deve permitir desativar o EKF e comparar ambos os resultados no mesmo conjunto de dados.

### 7.3. Inicialização e parâmetros

- Registrar SoC inicial e método de obtenção.
- Registrar capacidade usada no CC e sua origem (nominal, medida ou caracterizada).
- Registrar R0, R1, tau, OCV e covariâncias do EKF com versão e origem.
- Não usar parâmetros identificados em um perfil como universais.
- Não promover os valores exploratórios atuais para uso embarcado sem validação fora da amostra.
- Tratar incerteza de corrente, capacidade, SoC inicial e tensão como parte da análise de erro.

## 8. Microcontrolador, comunicação e armazenamento

### 8.1. Microcontrolador

**Candidato inicial:** placa de desenvolvimento ESP32, pela disponibilidade de interfaces seriais/I²C/SPI e conectividade Wi-Fi/Bluetooth. A escolha não está aprovada; comparar pelo menos:
- resolução e desempenho real de ADC (caso se cogite ADC interno);
- interfaces e número de canais;
- RAM/Flash disponíveis;
- temporização e capacidade de aquisição sem perda;
- consumo e alimentação;
- ferramentas de desenvolvimento e facilidade de depuração;
- custo e disponibilidade.

A medição crítica de V/I não deve depender do ADC interno sem caracterização que comprove atendimento às metas.

### 8.2. Comunicação

- USB serial deve ser a interface inicial de configuração, depuração e transferência de arquivos.
- Wi-Fi ou BLE podem ser usados para telemetria local, sem serem necessários para a segurança ou continuidade da aquisição.
- A perda de conexão não pode interromper a gravação local nem a proteção.
- Protocolo e formato das mensagens devem incluir identificador do ensaio, sequência, timestamp e flags.

### 8.3. Armazenamento

**Requisito:** registro local exportável em CSV (ou formato aberto equivalente), com uma linha por amostra e metadados do ensaio.

Campos mínimos:
- `timestamp_s`, `voltage_V`, `current_A`, `temperature_C`;
- `soc_cc_pct`, `soc_ekf_pct` (quando habilitado);
- `cell_id`, `test_id`, `firmware_version`, `config_version`;
- `Q_reference_Ah`, `Q_measured_Ah`, `SoH_Q_pct` (quando disponíveis);
- `status_flags`, `sampling_interval_s`.

Armazenamento candidato: arquivo em computador via USB durante a primeira versão; microSD local pode ser adicionada se a operação autônoma exigir. Não depender de nuvem para executar os ensaios.

## 9. Alimentação e proteção

### 9.1. Alimentação

- Alimentar a eletrônica por fonte USB/regulada separada da corrente principal da célula sempre que possível.
- Definir referência de terra e topologia de medição antes de conectar USB, PC, fonte e célula simultaneamente.
- Evitar caminhos de corrente parasita pela interface USB.
- Dimensionar regulador e proteção contra inversão/transientes.
- Não carregar a célula a partir do microcontrolador.

### 9.2. Segurança da bancada

A montagem e os ensaios em PF2 devem ter procedimento aprovado pelo orientador/laboratório e supervisão adequada.

Requisitos mínimos:
- célula única e de baixa energia na primeira versão;
- suporte mecânico que evite curto nos terminais;
- fusível próximo ao terminal positivo, dimensionado ao circuito;
- fonte/carregador e carga eletrônica apropriados à química e aos limites da célula;
- limitação de corrente e corte independente do firmware;
- monitoramento de temperatura e interrupção em condição anormal;
- cabos, conectores e shunt dimensionados para a corrente;
- proteção contra polaridade invertida e curto-circuito;
- superfície não combustível e área de ensaio organizada;
- não deixar carga/descarga sem supervisão;
- interromper o ensaio em caso de aquecimento anormal, deformação, odor, vazamento, instabilidade ou leitura incoerente;
- seguir datasheet e regras de segurança do laboratório.

A PoC não deve ser usada para demonstrar proteção de segurança como se fosse certificada. O algoritmo de SoC/SoH não substitui circuitos de proteção.

## 10. Protocolo experimental proposto para PF2

### Fase A — inspeção e caracterização da célula
1. Registrar fabricante, modelo, química, lote, datasheet e histórico conhecido.
2. Inspecionar integridade física e tensão inicial.
3. Definir limites de tensão, corrente e temperatura a partir do fabricante.
4. Medir capacidade utilizável por procedimento de referência, se houver equipamento adequado.
5. Registrar temperatura, repouso, corrente e limite de corte.

### Fase B — verificação da instrumentação
1. Comparar canal de tensão com multímetro de referência em vários pontos da faixa.
2. Comparar canal de corrente com shunt/instrumento de referência em carga e descarga.
3. Comparar temperatura com termômetro de referência.
4. Quantificar offset, ganho, ruído, repetibilidade, deriva, jitter e perda de amostras.
5. Registrar calibração, incerteza e configuração.

### Fase C — aquisição e baseline
1. Executar ensaio de baixa corrente e verificar sinal de corrente.
2. Executar perfil de corrente controlado dentro dos limites da célula.
3. Calcular CC e salvar dados brutos.
4. Reprocessar o CSV offline e comparar com a execução embarcada.

### Fase D — modelo e EKF
1. Separar ensaios completos para identificação e validação.
2. Identificar R0/R1/tau apenas nos ensaios de treinamento.
3. Avaliar previsão de tensão sem reajuste em ensaio separado.
4. Executar EKF e CC com os mesmos sinais do sistema sob teste.
5. Comparar com referência independente; se indisponível, declarar avaliação relativa e não acurácia absoluta.

### Fase E — capacidade e SoH_Q
1. Executar descarga de referência com corrente e corte documentados.
2. Integrar corrente com tratamento de amostragem e corte previamente definidos.
3. Repetir quando viável para estimar repetibilidade.
4. Atualizar Q e SoH_Q em relação à Q_ref caracterizada.
5. Armazenar data, temperatura, corrente, repouso, limites e incerteza.

### Referência independente de SoC

A referência preferencial é uma cadeia de medição independente, com corrente calibrada e capacidade caracterizada separadamente. A trajetória de referência será calculada por integração de corrente e deve ser denominada **referência metrológica por CC**, não medição direta de SoC.

**Restrição atual:** não há ciclador/instrumento de referência dedicado disponível. A obtenção de acesso a laboratório, empréstimo ou equipamento compartilhado é uma dependência de PF2. Se não for possível, a comparação deverá permanecer explicitamente relativa à referência operacional e as conclusões serão limitadas.

## 11. Métricas e critérios de aceite propostos

Os valores abaixo são metas preliminares de engenharia para orientar a seleção dos componentes. Devem ser ratificados após a escolha da célula, sensores e instrumento de referência; não são resultados já obtidos.

| Domínio | Métrica | Meta preliminar | Condição |
|---|---|---:|---|
| Tensão | Erro absoluto após verificação | ≤ 10 mV | Faixa operacional da célula |
| Corrente | Erro relativo na faixa útil | ≤ 1% da leitura | Carga e descarga, offset caracterizado |
| Temperatura | Erro absoluto | ≤ 1 °C | Faixa de ensaio definida |
| Aquisição | Frequência V/I | 10 Hz | Sem perda de amostras no ensaio |
| Aquisição | Frequência T | ≥ 1 Hz | Timestamp comum |
| Sincronismo | Jitter temporal | ≤ 10 ms (meta inicial) | Medido sob gravação/transmissão |
| Integridade | Perda de amostras | 0% no ensaio de aceitação | Ensaio com duração definida |
| SoC | MAE contra referência independente | ≤ 5 pontos percentuais (meta) | Só alegar se referência independente estiver disponível |
| SoH_Q | Erro de capacidade | ≤ 3% (meta) | Comparação com procedimento de capacidade de referência |
| Robustez | Continuidade de registro | Sem interrupção por perda de telemetria | Teste de desconexão |

Não declarar aprovado um critério cujo instrumento de referência não esteja disponível. Reportar também RMSE, erro máximo, bias, deriva temporal e incerteza, não apenas a métrica de aceite.

## 12. Lista preliminar de materiais (BOM funcional)

A BOM final depende da escolha da célula e da corrente máxima de ensaio. A tabela lista funções e candidatos, sem fixar modelos ou quantidades de compra.

| Bloco | Função | Candidato/critério de seleção | Situação |
|---|---|---|---|
| Célula | Unidade sob teste | Uma célula Li-ion; preferencialmente química compatível com CALCE, após confirmar disponibilidade e datasheet | Em aberto |
| MCU | Processamento e comunicação | Placa ESP32; comparar interfaces, temporização e consumo | Candidato |
| Tensão | Medição da tensão terminal | Divisor de precisão, proteção e ADC com referência conhecida | A dimensionar |
| Corrente | Medição bidirecional | Shunt de precisão + monitor/amplificador; Hall como alternativa justificada | A dimensionar |
| Temperatura | Temperatura da célula | NTC de contato ou sensor equivalente, com fixação térmica | A dimensionar |
| ADC | Conversão | Externo se ADC interno não cumprir as metas; resolução e taxa compatíveis | A definir |
| Proteção | Segurança elétrica | Fusível, limitação de corrente, corte independente, proteção de polaridade | Obrigatório |
| Alimentação | Eletrônica | Fonte regulada/USB separada, com topologia de terra definida | A dimensionar |
| Armazenamento | Registro | USB/PC inicialmente; microSD se necessário | Candidato |
| Comunicação | Configuração/telemetria | USB serial obrigatório; Wi-Fi/BLE opcional | Candidato |
| Referência | Verificação metrológica | Multímetro, medição de corrente calibrada e ciclador/equipamento de capacidade, via laboratório | Não disponível confirmado |
| Bancada | Carga/descarga | Fonte/carregador e carga eletrônica compatíveis com a célula | A obter/definir |

**Estimativa de custo:** não apresentada nesta versão porque a célula, corrente máxima, instrumentos disponíveis e fornecedores não foram definidos. Produzir orçamento após fechar esses parâmetros, evitando cotação de componentes incompatíveis.

## 13. Riscos, dependências e decisões de passagem para PF2

| Risco/dependência | Impacto | Mitigação/decisão necessária |
|---|---|---|
| Célula física ainda não escolhida | Impede fechar faixa de tensão, corrente e proteção | Selecionar célula e obter datasheet antes de dimensionar sensores |
| Sem ciclador/instrumento independente confirmado | Impede validação metrológica absoluta de SoC | Buscar laboratório, empréstimo ou parceiro; se inviável, limitar alegações |
| Parâmetros 1RC pouco identificáveis | Pode prejudicar previsão de tensão/EKF | Identificar em ensaios dedicados e validar em ensaios completos separados |
| Erros/offset dos sensores desconhecidos | Podem dominar erro de CC/EKF | Caracterizar a instrumentação antes de comparar estimadores |
| Histerese LiFePO₄ | Pode produzir erro de tensão e correções de SoC | Manter como limitação; reabrir modelagem somente com evidência experimental |
| Segurança de célula | Risco térmico/elétrico | Supervisão, proteção independente e procedimento aprovado |
| Custo/disponibilidade | Pode inviabilizar a configuração candidata | Fazer BOM e orçamento depois de fechar célula e instrumentação |

### Gate de projeto — antes de comprar ou montar

- [ ] Confirmar célula, química, datasheet e limites.
- [ ] Confirmar corrente máxima de carga/descarga da PoC.
- [ ] Confirmar disponibilidade de fonte/carregador e carga eletrônica apropriados.
- [ ] Definir a referência independente e a incerteza pretendida.
- [ ] Selecionar MCU e ADC com base nas taxas e erros exigidos.
- [ ] Dimensionar sensores, shunt, fusível, cabos e proteção.
- [ ] Revisar arquitetura e procedimento de segurança com orientador/laboratório.
- [ ] Aprovar BOM e orçamento.

## 14. Critério de conclusão da especificação em PF1

D6 é considerado documentalmente especificado quando:
- objetivo, escopo e exclusões da PoC estão definidos;
- arquitetura funcional e requisitos V/I/T estão descritos;
- algoritmos e limites de SoC/SoH estão coerentes com os resultados de PF1;
- segurança, aquisição, armazenamento e comunicação estão especificados;
- protocolo de ensaios, métricas, riscos e dependências estão documentados;
- decisões ainda abertas estão identificadas, sem serem apresentadas como escolhas aprovadas.

A seleção final dos componentes, montagem, firmware, calibração e execução dos ensaios são entregas de PF2.

## 15. Documentos relacionados

- [Avaliação integrada e consolidação dos resultados — D5](../avaliacao_integrada_pf1.md)
- [Plano de desenvolvimento PF1](../PLANO_DE_DESENVOLVIMENTO.md)
- [Resultados CALCE/SoC](../auditoria_calce/04_resultados_investigacao_soc.md)
- [Plano de validação independente de SoC](../auditoria_calce/05_plano_validacao_independente_soc.md)
- [Relatório consolidado NASA/SoH](../analise_bibliografica_soh/05_relatorio_consolidado.md)
- [Proposta de reestruturação PF1/PF2](../proposta_restruturada_pf1_e_pf2.md)
