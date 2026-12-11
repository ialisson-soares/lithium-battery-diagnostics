# D6 — Especificação consolidada da prova de conceito (PoC)

**Projeto:** Monitoramento, Estimação de Estado e Diagnóstico de Baterias Li-ion em Sistemas Embarcados Conectados  
**Etapa de projeto:** PF1 (PSI3591)  
**Etapa de implementação e ensaios:** PF2 (PSI3592)  
**Revisão:** 2.0 — 11/12/2026  
**Status:** especificação de referência para orientar a implementação. Os componentes eletrônicos principais estão recomendados; a compra e a montagem dependem da confirmação de disponibilidade, inspeção da célula, orçamento e validação da segurança da bancada.

---

## 1. Decisão de projeto e objetivo da PoC

A PoC será um demonstrador experimental de **uma célula Li-ion**, com aquisição de tensão, corrente e temperatura (V/I/T), processamento local, estimação de SoC, cálculo de um indicador de SoH baseado em capacidade e comunicação para registro/supervisão.

A configuração de referência adotada nesta revisão é:

- **Química/célula candidata:** LiFePO₄ A123 ANR26650M1-B, sujeita à aquisição de unidade autêntica, datasheet vigente e inspeção.
- **Limite inicial de ensaio:** corrente de carga e descarga limitada externamente a 0,5 A (aproximadamente 0,21 C tomando 2,4 Ah como mínimo de referência da ficha A123 anterior).
- **Microcontrolador:** Espressif ESP32-DevKitC V4.
- **Corrente:** monitor INA226 com shunt externo de 10 mΩ, quatro terminais.
- **Tensão e temperatura:** ADC externo ADS1115; divisor resistivo para tensão e NTC de contato para temperatura.
- **Estimador de referência:** Coulomb Counting (CC).
- **Estimador experimental:** EKF com estados [SoC, V1] e modelo 1RC, habilitado somente após caracterização e comparação rastreável.
- **SoH:** SoH_Q offline, calculado após descarga de capacidade de referência.
- **Comunicação inicial:** USB serial para computador; Wi-Fi/MQTT é extensão opcional.
- **Registro inicial:** CSV no computador, com timestamp, dados brutos, estimativas e metadados.

A escolha da célula A123 LiFePO₄ aproxima a PoC da química investigada nos dados CALCE A123. Isso não torna os parâmetros identificados no CALCE automaticamente transferíveis à célula física: parâmetros devem ser identificados/validados na própria célula e nas condições de ensaio.

A PoC **não é** um BMS automotivo, não gerencia um pack, não possui proteção certificada e não será conectada a veículo ou bateria de tração.

## 2. O que o PF1 entrega e o que fica para PF2

### Entrega do PF1

- arquitetura funcional e interfaces;
- requisitos funcionais e não funcionais;
- configuração de referência de hardware e BOM;
- premissas e limites preliminares de operação;
- especificação do pipeline de firmware e algoritmos;
- estratégia de comunicação e registro;
- arquitetura de segurança independente do algoritmo;
- protocolo de caracterização, calibração e ensaios;
- métricas e critérios preliminares de aceitação;
- riscos, dependências e decisões de passagem.

### Implementação de PF2

- compra/inspeção da célula e dos componentes;
- montagem elétrica e mecânica;
- caracterização e calibração da instrumentação;
- firmware de aquisição e processamento;
- comunicação/visualização funcional;
- ensaios de capacidade e perfis controlados;
- comparação com instrumentos de referência;
- avaliação física dos algoritmos e dos critérios de diagnóstico.

**Não declarar no PF1 que a PoC foi montada, calibrada, ensaiada ou validada fisicamente.** A especificação não substitui a autorização de segurança do laboratório.

## 3. Célula e envelope de operação

### 3.1 Célula de referência recomendada

**A123 ANR26650M1-B (LiFePO₄ / Nanophosphate)**, se adquirida de fornecedor rastreável e com datasheet correspondente ao lote.

Dados publicados na ficha técnica consultada:
- tensão nominal: 3,3 V;
- capacidade nominal de referência: 2,5 Ah; uma ficha A123 anterior informa 2,4 Ah como mínimo a 0,5 C;
- energia nominal calculada a partir de 2,5 Ah: 8,25 Wh;
- tensão de carga recomendada: 3,6 V;
- corrente de carga padrão indicada na ficha A123 anterior: 2,5 A; conferir o datasheet do lote;
- corrente máxima contínua de descarga indicada na ficha A123 anterior: 50 A.

As fichas públicas consultadas não são totalmente consistentes: a ficha A123 anterior informa 2,5 Ah nominal/2,4 Ah mínimo a 0,5 C, enquanto a página atual de produto da LithiumWerks apresenta 2,3 Ah. O datasheet correspondente ao lote adquirido deverá prevalecer; a capacidade não será assumida a partir do nome do modelo. A PoC não utilizará as correntes elevadas permitidas pela célula. O limite inicial de 0,5 A é uma decisão conservadora de ensaio, não uma capacidade do circuito já comprovada.

**Condição de compra:** verificar autenticidade, procedência, estado, integridade física e correspondência entre código e datasheet. Não comprar célula usada, sem identificação ou sem histórico minimamente confiável.

### 3.2 Limites operacionais preliminares

| Grandeza | Configuração inicial | Observação |
|---|---:|---|
| Corrente de carga | até 0,5 A | Limitada por equipamento externo em modo CC/CV |
| Corrente de descarga | até 0,5 A | Limitada por carga eletrônica externa |
| Tensão de carga | 3,60 V | Conforme ficha técnica da célula candidata |
| Corte inferior inicial | 2,50 V | Limite conservador de ensaio; confirmar com datasheet vigente e procedimento do laboratório |
| Temperatura | limites do fabricante | Alarmes e cortes devem ser definidos antes do ensaio |

A faixa 2,50–3,60 V é uma janela preliminar de ensaio, não uma declaração de limites universais para LiFePO₄. O datasheet vigente e o procedimento aprovado do laboratório prevalecem. Não executar ensaio se os limites de tensão, temperatura e corrente não estiverem configurados também no equipamento externo de bancada.

### 3.3 C-rate e duração

Com capacidade mínima de referência de 2,4 Ah na ficha A123 anterior, 0,5 A corresponde a aproximadamente 0,21 C. A duração idealizada de uma descarga completa a 0,5 A seria da ordem de 5 h, mas a duração real depende do cutoff, temperatura, estado da célula e perfil aplicado. Esse valor é apenas planejamento de bancada.

## 4. Arquitetura funcional consolidada

```mermaid
flowchart LR
    A["Célula LiFePO4 única"] --> B["Medição de tensão"]
    A --> C["Shunt + INA226"]
    A --> D["NTC de contato"]
    B --> E["ADS1115"]
    D --> E
    C --> F["ESP32-DevKitC V4"]
    E --> F
    F --> G["CC — baseline SoC"]
    F --> H["1RC + EKF — ramo experimental"]
    F --> I["Validação de limites e flags"]
    F --> J["USB serial"]
    J --> K["Computador: CSV e dashboard"]
    L["Descarga de capacidade de referência"] --> M["Q medida / SoH_Q offline"]
    M --> K
```

A proteção elétrica e térmica deve ser independente do firmware. O ESP32, o EKF, o computador e a conexão Wi-Fi não podem ser o único meio de interromper carga ou descarga.

### 4.1 Divisão de responsabilidades

| Bloco | Responsabilidade | Local de execução |
|---|---|---|
| Sensores/AFE | Medir V, I e T | Hardware |
| Aquisição | Timestamp, leitura e validação de amostras | ESP32 |
| CC | Integrar corrente e atualizar SoC | ESP32 |
| 1RC/EKF | Prever tensão e corrigir estado, se habilitado | ESP32 |
| Limites de segurança | Corte independente e limitação de corrente | Equipamento/circuito externo |
| Registro | Dados brutos, estimativas, flags e metadados | PC via USB na versão inicial |
| Supervisão | Gráficos, histórico e alertas informativos | PC; Wi-Fi opcional |
| SoH_Q | Atualização após ensaio de capacidade | Rotina offline no PC inicialmente |

## 5. BOM recomendada

A BOM abaixo é uma escolha de referência para a primeira versão, não uma lista de compra liberada. Módulos comerciais devem ter esquema, faixa de alimentação, nível lógico e procedência conferidos antes da conexão.

| Item | Componente recomendado | Qtd. | Função e justificativa | Observação |
|---|---|---:|---|---|
| 1 | Célula A123 ANR26650M1-B LiFePO₄ | 1 | Química compatível com a linha CALCE A123; 2,5 Ah mínimo publicado | Compra condicionada à autenticidade e inspeção |
| 2 | ESP32-DevKitC V4 (ESP32-WROOM-32E) | 1 | MCU com I²C, UART, Wi-Fi/BLE e recursos suficientes para aquisição e algoritmos | ADC interno não será usado como referência de precisão |
| 3 | INA226 breakout | 1 | Monitor bidirecional de corrente e tensão por I²C | Confirmar shunt removível/externo e tensão lógica de 3,3 V |
| 4 | Shunt 10 mΩ, 4 terminais, 0,1%, ≥1 W | 1 | Medição de corrente com queda pequena | Fixar terminais Kelvin; verificar coeficiente térmico |
| 5 | ADS1115 breakout | 1 | ADC externo de 16 bits, quatro entradas, até 860 SPS | Operar a 3,3 V; verificar endereço e pull-ups I²C |
| 6 | Divisor 100 kΩ / 100 kΩ, resistores 0,1% | 1 par | Escalonar tensão da célula para entrada do ADS1115 | 3,60 V na célula resulta em 1,80 V no ADC |
| 7 | Capacitor 100 nF, C0G/X7R | 1 | Filtro local no nó do divisor | Validar constante de tempo e resposta |
| 8 | NTC Vishay NTCLE100E3103JB0, 10 kΩ | 1 | Temperatura de superfície | R25 ±5%; B25/85 3977 K ±0,75%; calibrar |
| 9 | Resistor 10 kΩ, 0,1%, baixo coeficiente térmico | 1 | Divisor do NTC | Calibrar a cadeia completa |
| 10 | Protoboard/perfboard para sinais e chicote | 1 conjunto | Montagem inicial de baixa corrente | Não usar protoboard para caminho de potência |
| 11 | Cabos de medição, pares trançados e conectores polarizados | 1 conjunto | Reduzir ruído e evitar inversão | Dimensionar bitola/corrente |
| 12 | Fixação térmica eletricamente isolante para NTC | 1 | Contato térmico com a célula | Material compatível e sem danificar o invólucro |
| 13 | Fonte/carregador CC/CV para LiFePO₄ | 1 | Carga controlada | Preferir ciclador ou equipamento de bancada com limites programáveis |
| 14 | Carga eletrônica em modo CC | 1 | Descarga controlada até cutoff | Capacidade mínima de 0,5 A e potência compatível |
| 15 | Multímetro de referência | 1 | Verificação de tensão e continuidade | Calibração/rastreabilidade conhecida, se disponível |
| 16 | Instrumento de corrente de referência | 1 | Verificação do canal de corrente | Shunt calibrado ou instrumento adequado |
| 17 | Fusível, suporte e corte independente | 1 conjunto | Proteção contra falhas elétricas | Valor, curva e capacidade de interrupção só após estudo da corrente de curto e coordenação |
| 18 | Caixa/suporte não combustível | 1 | Organização e prevenção de curto acidental | Manter célula acessível para inspeção térmica |

### 5.1 Por que esta cadeia de medição

**Corrente — INA226 + shunt 10 mΩ.** O INA226 oferece leitura bidirecional, interface I²C, resolução nativa de 16 bits e faixa de tensão de barramento muito superior à célula de uma unidade. Com 10 mΩ, a 0,5 A a queda nominal no shunt é 5 mV e a dissipação é 2,5 mW. O passo nativo de 2,5 µV corresponde a 0,25 mA por LSB. O offset máximo especificado pelo fabricante pode equivaler a aproximadamente 1 mA com esse shunt; por isso, a calibração de zero e a verificação em carga/descarga são obrigatórias.

**Tensão — ADS1115 + divisor.** A tensão da célula é escalonada por 2:1 com resistores de 100 kΩ, de modo que 3,60 V resulte em 1,80 V na entrada. O ADC opera a 3,3 V e usa faixa PGA compatível. A taxa máxima de 860 SPS permite amostragem de 10 Hz com margem. A resolução nominal não deve ser confundida com exatidão do canal completo: tolerância dos resistores, offset, ruído, aterramento e calibração precisam ser medidos.

**Temperatura — NTC 10 kΩ.** O NTC é fixado à superfície da célula com interface térmica eletricamente isolante. A curva Beta é usada como aproximação inicial; a cadeia deve ser calibrada em pelo menos dois pontos com termômetro de referência. O NTCLE100E3103JB0 possui tolerância R25 de ±5%, portanto não se deve alegar ±1 °C sem calibração.

**Microcontrolador — ESP32-DevKitC V4.** É suficiente para temporização, leitura I²C, CC, EKF experimental e comunicação. A aquisição crítica não depende do ADC interno do ESP32.

### 5.2 Dimensionamento preliminar

- Shunt: (R_s=10,m\Omega).
- A (I=0,5,A): (V_s=I R_s=5,mV); (P=I^2R_s=2,5,mW).
- Divisor de tensão: (R_1=R_2=100,k\Omega), (V_{ADC}=V_{cel}/2).
- Para (V_{cel}=3,60,V), (V_{ADC}=1,80,V).
- NTC: 10 kΩ nominal a 25 °C em divisor com resistor de 10 kΩ; usar a equação Beta/Steinhart–Hart após calibração.

Esses cálculos são de dimensionamento inicial. A revisão do esquema elétrico deverá verificar dissipação, tolerâncias, faixa de entrada, proteção, sequência de conexão, aterramento e falhas simples.

### 5.3 Mapa de interconexão elétrica e de sinais (referência)

O mapa abaixo fecha a interconexão funcional da primeira versão de aquisição. Ele não substitui o esquemático de proteção nem o layout de potência, que dependem da revisão da bancada.

| Origem | Destino | Ligação recomendada | Observação |
|---|---|---|---|
| Célula + | Fusível DC e shunt externo | Caminho de potência em série | Fusível deve ser definido por estudo de curto; não montar em protoboard |
| Lado fonte do shunt | INA226 IN+ | Par Kelvin independente | Não conduzir corrente pelo fio de medição |
| Lado carga do shunt | INA226 IN− | Par Kelvin independente | Convenção de sinal deve ser confirmada por teste de carga/descarga |
| Célula + e célula − | Divisor 100 kΩ/100 kΩ | Nó central ao ADS1115 A0 | 3,6 V na célula → 1,8 V em A0 |
| Nó A0 | Capacitor 100 nF para GND | Filtro RC local | Validar resposta e tempo de acomodação |
| ESP32 3V3 | INA226 VS/VCC e ADS1115 VDD | Alimentação lógica 3,3 V | Confirmar a placa breakout e os níveis lógicos |
| ESP32 GND | INA226 GND e ADS1115 GND | Referência comum de sinal | Rever ligação à bancada/USB para evitar caminhos de terra indesejados |
| ESP32 GPIO21 | SDA dos módulos | Barramento I²C | Pull-up efetivo a 3,3 V; verificar resistores já existentes nos módulos |
| ESP32 GPIO22 | SCL dos módulos | Barramento I²C | Pull-up efetivo a 3,3 V; verificar resistores já existentes nos módulos |
| ADS1115 A1 | Nó do divisor NTC | 3V3 → resistor 10 kΩ → A1 → NTC 10 kΩ → GND | Fixar NTC à superfície da célula com isolamento elétrico |
| ESP32 USB/UART | Computador | USB serial | Registrar baud rate, versão de firmware e identificação do ensaio |

**Convenção inicial:** corrente positiva em descarga (saindo do terminal positivo da célula para a carga); corrente negativa em carga. O firmware deverá confirmar essa convenção por ensaio de baixa corrente antes de integrar CC.

**Endereços I²C de referência:** INA226 em 0x40 (se A0/A1 estiverem no endereço padrão); ADS1115 em 0x48 (ADDR em GND). Conferir por varredura I²C no módulo real antes de inicializar o firmware.

**Aterramento e medição high-side:** o INA226 mede a queda no shunt no lado positivo da célula. O negativo da célula será referência do circuito de aquisição na configuração inicial. Antes de conectar fonte, carga eletrônica, osciloscópio ou computador simultaneamente, verificar isolamento e aterramento dos instrumentos. Se houver caminhos de terra paralelos, utilizar isolamento apropriado ou revisar a topologia com o laboratório.

**Não conectar o caminho de potência à protoboard.** Utilizar cabos, terminais e suporte dimensionados, com conexões curtas e protegidas contra contato acidental.

### 5.4 Itens deliberadamente não fixados

Não definir agora o valor nominal do fusível, o modelo do carregador, o modelo da carga eletrônica, o conector de potência ou a bitola final dos cabos sem conhecer a corrente de curto-circuito presumida, o equipamento de bancada disponível, a geometria e o procedimento de segurança. Esses itens exigem coordenação elétrica e validação da bancada; não devem ser escolhidos apenas pelo valor de corrente de operação normal.

## 6. Requisitos funcionais e não funcionais

| ID | Requisito | Prioridade | Verificação |
|---|---|---|---|
| RF-01 | Medir tensão terminal da célula | Obrigatório | Comparar com multímetro de referência |
| RF-02 | Medir corrente bidirecional | Obrigatório | Comparar com shunt/instrumento de referência |
| RF-03 | Medir temperatura de superfície | Obrigatório | Comparar com termômetro de referência |
| RF-04 | Associar timestamp monotônico às amostras | Obrigatório | Medir jitter e sincronismo |
| RF-05 | Calcular SoC por CC configurável | Obrigatório | Testes unitários e reprocessamento offline |
| RF-06 | Permitir execução/desativação do EKF 1RC | Condicional | Comparar CC/EKF sobre os mesmos dados |
| RF-07 | Registrar dados brutos, estimativas e flags | Obrigatório | Conferir CSV e reprocessar |
| RF-08 | Registrar metadados da célula, ensaio e firmware | Obrigatório | Auditoria de arquivos |
| RF-09 | Calcular SoH_Q após descarga de referência | Desejável | Comparar capacidade calculada com referência |
| RF-10 | Exportar os dados em formato aberto | Obrigatório | CSV válido e documentado |
| RF-11 | Manter segurança independente do firmware | Obrigatório | Revisão e teste supervisionado da proteção |
| RF-12 | Continuar aquisição/registro sem Wi-Fi | Obrigatório | Desconectar telemetria durante ensaio |

### 6.1 Metas preliminares de desempenho

| Grandeza | Meta de projeto | Condição |
|---|---:|---|
| Tensão | erro ≤ 10 mV | após calibração/verificação na faixa usada |
| Corrente | erro ≤ 1% da leitura na faixa útil | incluir offset e zero; meta a confirmar |
| Temperatura | erro ≤ ±1 °C | após calibração em dois ou mais pontos |
| V/I | 10 amostras/s por canal | sem perda de amostras |
| Temperatura | ≥ 1 amostra/s | timestamp monotônico |
| Jitter | ≤ 10 ms | meta inicial, medida durante logging |
| Perda de amostras | 0% no ensaio de aceitação | duração e carga de comunicação documentadas |
| SoC | MAE ≤ 5 p.p. | somente se houver referência independente adequada |
| SoH_Q | erro de capacidade ≤ 3% | somente frente a procedimento de referência |
| Telemetria | perda de Wi-Fi não interrompe aquisição | teste de desconexão |

As metas não são resultados obtidos. Não declarar critério aprovado sem instrumento, procedimento e dados que permitam verificá-lo.

## 7. Firmware e processamento local

### 7.1 Pipeline proposto

1. Inicializar sensores, parâmetros e identificação do ensaio.
2. Ler corrente no INA226 e tensão no ADS1115.
3. Ler NTC em frequência reduzida.
4. Associar timestamp monotônico e validar limites/saturação.
5. Aplicar calibração e correções documentadas.
6. Atualizar CC com (I_k), (Delta t), (Q) e SoC inicial.
7. Atualizar o estado 1RC e executar EKF se habilitado.
8. Registrar dados brutos, estimativas, flags e metadados.
9. Transmitir ao PC sem bloquear aquisição e registro.
10. Sinalizar condições anormais; a interrupção de segurança permanece independente.

### 7.2 Algoritmos e decisões

| Função | Decisão |
|---|---|
| SoC baseline | CC obrigatório |
| Modelo elétrico | Thévenin 1RC sem histerese como candidato |
| EKF | ramo experimental [SoC, V1], condicionado a validação |
| Rint | baseline de comparação offline |
| SoH | SoH_Q após ensaio de capacidade |
| Histerese dinâmica | não incluir na primeira versão |
| SoH por EIS/resistência, RUL e ML | fora do escopo inicial |
| Diagnóstico de anomalia | registrar resíduo de tensão como variável exploratória; não declarar classificador validado |

A consolidação CALCE mais recente indica que o EKF com (V_1(0)=0) apresentou RMSE médio aproximado de 0,56 p.p. na condição nominal e desempenho melhor que CC em alguns cenários de perturbação avaliados. CC apresenta RMSE zero por construção na condição nominal porque gera a referência operacional usada. A referência CALCE não é ground truth independente. Portanto, o EKF deve permanecer comparativo, e não ser anunciado como universalmente superior.

### 7.3 Inicialização e parâmetros

- Registrar SoC inicial, método e incerteza.
- Registrar capacidade usada no CC e sua origem.
- Registrar (R_0), (R_1), (	au), curva OCV e parâmetros/covariâncias do EKF.
- Não transferir parâmetros CALCE diretamente para a célula física sem identificação.
- Identificar parâmetros em ensaios separados dos usados para validação.
- Manter (V_1(0)=0) como inicialização experimental de referência, sujeita a teste; não estimar (V_1(0)) pela tensão terminal sem tratar o acoplamento com o erro de SoC inicial.
- Registrar versão e checksum/configuração dos parâmetros usados em cada ensaio.

## 8. Comunicação, dados e supervisão

### 8.1 Primeira versão

- USB serial como canal obrigatório de configuração, depuração e transferência.
- Computador como destino inicial de dados.
- CSV como formato de registro.
- Wi-Fi/MQTT como extensão opcional, somente depois de validar aquisição e logging local.

A perda de Wi-Fi não pode interromper amostragem, processamento, registro local nem proteção. Na primeira versão, a conexão USB pode ser o caminho principal para o computador; se a aquisição depender do PC, a interrupção deve ser registrada como falha de sessão.

### 8.2 Campos mínimos do CSV

`timestamp_s, voltage_V, current_A, temperature_C, soc_cc_pct, soc_ekf_pct, cell_id, test_id, firmware_version, config_version, Q_reference_Ah, Q_measured_Ah, SoH_Q_pct, status_flags, sampling_interval_s`

Campos de SoH ficam vazios quando não houver ensaio de capacidade válido. Não interpolar ou preencher estimativas inexistentes como se fossem medições.

### 8.3 Dashboard mínimo

- tensão, corrente e temperatura em tempo real;
- SoC_CC e SoC_EKF quando habilitado;
- estado da aquisição e taxa de amostragem;
- flags e alarmes informativos;
- exportação do CSV e metadados;
- histórico por ensaio.

O dashboard não é um mecanismo de segurança.

## 9. Segurança e topologia de bancada

A célula A123 candidata é uma célula de alta potência. Mesmo com corrente de ensaio limitada a 0,5 A, sua capacidade de fornecer corrente de falha exige cuidado.

Requisitos obrigatórios antes de energizar:
- inspeção visual e elétrica da célula;
- suporte mecânico que impeça curto nos terminais;
- carregador/fonte CC-CV apropriado a LiFePO₄ e configurado com limites;
- carga eletrônica em modo CC com cutoff de tensão;
- limitação de corrente externa ao firmware;
- corte independente de sobretensão, subtensão e sobretemperatura, conforme procedimento de bancada;
- fusível DC com capacidade de interrupção compatível com a corrente de curto presumida da célula;
- cabos, conectores, shunt e suporte dimensionados;
- proteção contra polaridade invertida;
- NTC em contato térmico com a superfície e eletricamente isolado;
- superfície não combustível, área ventilada e ensaio supervisionado;
- plano de interrupção e resposta a aquecimento, deformação, odor, vazamento ou leitura incoerente.

**Não definir o fusível apenas como “0,5 A” ou “1 A”.** O valor, curva, tensão DC e capacidade de interrupção devem ser coordenados com a corrente de curto presumida e o circuito. Não usar protoboard no caminho de potência. Não deixar carga/descarga sem supervisão.

A ligação USB ao computador pode criar caminhos de terra adicionais. Antes de conectar instrumentos aterrados, revisar a topologia de referência, evitar correntes parasitas pela USB e usar isolamento apropriado se necessário. O firmware não substitui fusível, limitador, cutoff nem supervisão.

## 10. Protocolo de implementação e ensaios em PF2

### Fase 0 — gate de segurança e preparação
1. Confirmar origem, modelo, datasheet e estado da célula.
2. Revisar procedimento e topologia com responsável pelo laboratório.
3. Confirmar equipamento de carga/descarga, limites e cortes independentes.
4. Dimensionar fusível, cabos, conectores e proteção a partir da análise de falhas.
5. Aprovar esquema elétrico antes da montagem.

### Fase A — montagem e verificação estática
1. Montar apenas o circuito de medição e MCU, sem conectar a célula.
2. Verificar alimentação, níveis lógicos, endereços I²C e comunicação.
3. Injetar sinais conhecidos nos canais de tensão e temperatura.
4. Verificar corrente com fonte limitada e carga apropriada, sem exceder o envelope aprovado.

### Fase B — caracterização da instrumentação
1. Comparar tensão em vários pontos da faixa com multímetro de referência.
2. Verificar corrente em carga e descarga, inclusive próximo de zero.
3. Calibrar NTC em pelo menos dois pontos.
4. Quantificar offset, ganho, ruído, repetibilidade, deriva e incerteza.
5. Medir jitter e perda de amostras sob logging.

### Fase C — baseline e aquisição
1. Executar ensaio inicial de baixa corrente.
2. Validar sentido de corrente e convenção de sinal.
3. Comparar CC embarcado com reprocessamento offline do mesmo CSV.
4. Verificar continuidade de registro e metadados.

### Fase D — identificação e EKF
1. Separar ensaios completos de identificação e validação.
2. Identificar R0/R1/(	au) apenas no conjunto de treinamento.
3. Avaliar previsão de tensão em ensaio separado sem reajuste.
4. Executar CC e EKF sobre os mesmos sinais.
5. Comparar com referência metrológica independente, quando disponível.
6. Se não houver referência independente, declarar comparação relativa e não acurácia absoluta.

### Fase E — capacidade e SoH_Q
1. Executar descarga de referência com corrente, temperatura e cutoff documentados.
2. Integrar corrente com timestamps e tratamento de amostras inválidas.
3. Repetir o ensaio quando viável para avaliar repetibilidade.
4. Calcular (SoH_Q=Q_{atual}/Q_{ref}\times100\%).
5. Registrar (Q_{ref}), temperatura, corrente, repouso, cutoff, incerteza e versão do procedimento.

### Fase F — comunicação e robustez
1. Testar USB serial e exportação CSV.
2. Testar desconexão de Wi-Fi, se implementado.
3. Verificar que telemetria não bloqueia aquisição.
4. Testar recuperação após reinicialização e identificação de sessão incompleta.

## 11. Critérios de aceitação e evidências

| ID | Critério | Evidência exigida |
|---|---|---|
| CA-01 | Canal de tensão atende à meta definida | relatório de calibração e comparação |
| CA-02 | Canal de corrente atende à meta na faixa útil | curva erro × corrente, offset e incerteza |
| CA-03 | Temperatura atende à meta | calibração em pontos e montagem documentada |
| CA-04 | Aquisição 10 Hz sem perdas | log de timestamps e contagem de amostras |
| CA-05 | CC embarcado reproduz cálculo offline | teste automatizado com tolerância definida |
| CA-06 | EKF não bloqueia pipeline e pode ser desativado | teste comparativo e medição de tempo |
| CA-07 | CSV tem integridade e metadados | arquivo de ensaio auditado |
| CA-08 | Perda de Wi-Fi não interrompe aquisição | ensaio de desconexão |
| CA-09 | SoH_Q reproduz capacidade de referência | repetição de ensaio e incerteza |
| CA-10 | Proteções independentes atuam | teste documentado e autorizado em bancada |

A meta preliminar de MAE de SoC ≤ 5 p.p. só pode ser avaliada com uma referência independente/metrologicamente caracterizada. A integração da mesma corrente usada pelo estimador não constitui validação independente.

## 12. Riscos e decisões pendentes objetivas

| Item | Situação | Ação antes de compra/montagem |
|---|---|---|
| Célula A123 ANR26650M1-B | recomendada, não confirmada | verificar fornecedor, autenticidade, datasheet vigente e estado |
| Corrente máxima 0,5 A | envelope inicial proposto | confirmar capacidade dos instrumentos e do procedimento |
| INA226 + shunt 10 mΩ | arquitetura recomendada | conferir módulo, shunt real, ligação Kelvin e calibração |
| ADS1115 + divisor | arquitetura recomendada | conferir placa, resistores e faixa PGA |
| NTC 10 kΩ | componente recomendado | adquirir e calibrar cadeia completa |
| Fusível/corte | não dimensionado | análise de corrente de curto, coordenação e interrupção DC |
| Carregador/carga eletrônica | não selecionados por modelo | usar equipamento de bancada compatível e com limites independentes |
| Instrumentos de referência | disponibilidade não confirmada | buscar multímetro, shunt calibrado e ciclador/medidor de capacidade |
| Wi-Fi/MQTT | opcional | implementar somente após USB/logging estáveis |
| Diagnóstico de falhas | não validado | definir mecanismos, cenários e métricas antes de alegar detecção |

## 13. Critério de conclusão da especificação no PF1

A especificação é considerada consolidada documentalmente quando arquitetura, requisitos, configuração recomendada, BOM, envelope preliminar, segurança, pipeline, protocolo, métricas e pendências estão descritos e coerentes com as evidências do PF1.

A seleção final de componentes de proteção, compra, montagem, calibração, firmware integrado e execução dos ensaios dependem da confirmação da célula e da bancada. Esses itens não devem ser marcados como resultados concluídos do PF1.

## 14. Referências técnicas para a seleção preliminar

1. Espressif Systems. **ESP32-DevKitC V4 — User Guide**. Documentação oficial: https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/user_guide.html
2. Texas Instruments. **INA226 — 36-V, 16-Bit, Ultra-Precise I²C Output Current, Voltage and Power Monitor**. Datasheet: https://www.ti.com/lit/ds/symlink/ina226.pdf
3. Texas Instruments. **ADS111x — 16-Bit, 860-SPS, I²C ADCs**. Datasheet: https://www.ti.com/lit/ds/symlink/ads1115.pdf
4. A123 Systems. **ANR26650M1-B — Nanophosphate High Power Lithium Ion Cell**. Ficha técnica histórica: https://e2e.ti.com/cfs-file/__key/communityserver-discussions-components-files/196/ANR-A123-26650.pdf. A página atual de produto da LithiumWerks apresenta capacidade diferente (2,3 Ah): https://lithiumwerksbatteries.com/lithiumwerks-anr26650m1b-3-3-v-2-6-ah-lithium-iron-phosphate-lifepo4-battery/. Confirmar a ficha correspondente ao lote antes da compra.
5. Vishay BCcomponents. **NTCLE100E3 — NTC Thermistors**. Datasheet: https://www.vishay.com/docs/29049/ntcle100e3.pdf

## 15. Documentos relacionados

- [Avaliação integrada D5](../avaliacao_integrada_pf1.md)
- [Plano de desenvolvimento do PF1](../PLANO_DE_DESENVOLVIMENTO.md)
- [Resultados CALCE/SoC](../auditoria_calce/04_resultados_investigacao_soc.md)
- [Plano de validação independente de SoC](../auditoria_calce/05_plano_validacao_independente_soc.md)
- [Relatório consolidado NASA/SoH](../analise_bibliografica_soh/05_relatorio_consolidado.md)
- [Plano de desenvolvimento da apresentação](../plan/plan_apresentacao_final.md)
- [BOM e orçamento referencial](02_bom_orcamento_referencial.md)
