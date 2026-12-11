# Monitoramento, Estimação de Estado e Diagnóstico de Baterias Li-ion

Repositório do projeto de formatura **“Monitoramento, Estimação de Estado e Diagnóstico de Baterias Li-ion em Sistemas Embarcados Conectados”**, desenvolvido na Escola Politécnica da Universidade de São Paulo (EPUSP).

## Objetivo do projeto

O objetivo é **desenvolver e avaliar uma plataforma embarcada conectada, de baixo custo, para monitoramento, estimação de estado e diagnóstico de baterias de íons de lítio (Li-ion)**.

A plataforma deverá adquirir tensão, corrente e temperatura (V/I/T), processar essas informações localmente para estimar estados relevantes e identificar comportamentos anormais, e disponibilizar medições, estimativas e eventos por uma camada de comunicação/IoT.

O foco de engenharia está na integração entre instrumentação, aquisição de dados, modelagem da bateria, algoritmos embarcados, diagnóstico, firmware, comunicação e supervisão remota. **Modelos, estimadores e datasets são meios para desenvolver e avaliar a plataforma; não constituem o objetivo final isolado do projeto.**

O projeto tem caráter acadêmico e experimental. Não representa um BMS automotivo comercial, certificado ou homologado.

## Arquitetura funcional de referência

```text
Bateria Li-ion
     │
     ▼
Sensores de tensão, corrente e temperatura (V/I/T)
     │
     ▼
Condicionamento e aquisição de dados
     │
     ▼
Microcontrolador
     ├── Estimação local de SoC
     ├── Indicadores de SoH
     ├── Diagnóstico de anomalias
     └── Registro local de medições e eventos
              │
              ▼
       Comunicação IoT
              │
              ▼
  Armazenamento, histórico, dashboard e alertas
```

As funções essenciais de aquisição, estimação e monitoramento devem operar localmente. A conectividade amplia a supervisão e o acesso ao histórico, mas sua indisponibilidade não deve impedir o funcionamento básico da plataforma.

## Organização do repositório

```text
lithium-battery-diagnostics/
├── README.md
├── docs/
│   └── plan/
│       └── plano_projeto.md
├── 00_docs/
│   ├── auditorias/
│   ├── análises bibliográficas/
│   ├── especificações/
│   ├── relatórios/
│   └── apresentações/
├── 01_literature/
├── 02_data/
│   ├── CALCE_A123/
│   └── NASA/
├── 03_models/
├── 04_estimators/
├── 05_simulation/
├── 06_open_datasets/
├── 07_firmware/
├── 08_hardware/
├── 09_experiments/
└── 10_results/
```

> A árvore acima é uma visão funcional resumida. Consulte as pastas para ver os arquivos e subdiretórios efetivamente existentes. A documentação histórica e técnica já armazenada em `00_docs/` é preservada; os planejamentos gerais do projeto passam a ser organizados em `docs/plan/`.

## Índice das pastas

| Pasta | Conteúdo |
|---|---|
| [`docs/plan/`](docs/plan/) | Planejamentos gerais, versões do plano de projeto, cronogramas e organização de etapas. |
| [`00_docs/`](00_docs/) | Documentação técnica e acadêmica: auditorias, análises bibliográficas, especificações, relatórios, atas e apresentações. |
| [`01_literature/`](01_literature/) | Artigos e referências técnicas sobre baterias, modelagem, estimação e diagnóstico. |
| [`02_data/`](02_data/) | Dados experimentais, organizados por fonte. |
| [`03_models/`](03_models/) | Modelagem elétrica e identificação de parâmetros. |
| [`04_estimators/`](04_estimators/) | Algoritmos de estimação de estados, incluindo métodos de SoC e indicadores de SoH. |
| [`05_simulation/`](05_simulation/) | Simulações, cenários controlados e geração/avaliação de dados sintéticos. |
| [`06_open_datasets/`](06_open_datasets/) | Análises complementares com datasets públicos. |
| [`07_firmware/`](07_firmware/) | Firmware de aquisição, processamento local e comunicação. |
| [`08_hardware/`](08_hardware/) | Esquemáticos, placas, instrumentação e documentação do hardware. |
| [`09_experiments/`](09_experiments/) | Procedimentos, registros e dados de ensaios físicos. |
| [`10_results/`](10_results/) | Resultados consolidados, métricas, tabelas e figuras. |

## Estratégia de desenvolvimento e validação

O trabalho combina três níveis de avaliação:

1. **Modelagem e dados sintéticos:** desenvolvimento de modelos, simulação de condições controladas e, quando aplicável, implementação explícita de mecanismos de falha para estudar diagnóstico.
2. **Datasets públicos:** avaliação de métodos com bases como CALCE e NASA, respeitando as variáveis disponíveis, os protocolos e as limitações de cada fonte.
3. **Prova de conceito física:** instrumentação V/I/T, processamento embarcado, comunicação IoT e ensaios controlados de baixa energia.

Esses níveis são complementares, mas não intercambiáveis. Resultados de simulação ou datasets públicos não devem ser apresentados como validação física. Um modelo elétrico também não representa automaticamente todos os modos de falha: cada cenário de diagnóstico precisa ser definido e implementado explicitamente.

## Fronteira entre PF1 e PF2

- **PF1 (PSI3591):** fundamentação, requisitos, arquitetura, modelagem, avaliação computacional de estimadores e indicadores, análise de dados e especificação detalhada da prova de conceito, incluindo componentes, segurança e protocolo de testes.
- **PF2 (PSI3592):** construção do hardware, caracterização da instrumentação, firmware, implementação embarcada, integração IoT e validação física.

Portanto, a especificação da PoC no PF1 não significa que o hardware já tenha sido construído ou validado.

## Indicadores de referência

**Estado de Carga (SoC):** estimativa da fração de carga disponível, com método de referência e condições iniciais explicitados. A Contagem de Coulomb pode ser utilizada como baseline operacional, mas não deve ser tratada automaticamente como ground truth independente.

**Estado de Saúde (SoH):** indicador primário inicialmente baseado em capacidade:

[
SoH_Q = \frac{Q_{atual}}{Q_{referência}} \times 100\%
]

A resistência/impedância pode ser analisada como informação complementar, sem pressupor relação universal com a perda de capacidade.

**Diagnóstico:** uma abordagem possível compara tensão medida e tensão prevista pelo modelo:

[
r(k)=V_{medida}(k)-V_{modelo}(k)
]

O resíduo, isoladamente, não comprova diagnóstico de falha. É necessário definir cenários, critérios de detecção e métricas de falsos alarmes e falhas não detectadas.

## Reprodutibilidade e qualidade dos dados

- Preserve os arquivos brutos e registre as transformações aplicadas.
- Documente unidades, convenção de sinal da corrente, frequência de amostragem, temperatura, química e condições de ensaio.
- Diferencie capacidade nominal, capacidade de referência e capacidade medida.
- Registre parâmetros, critérios de seleção, versões dos scripts e configurações.
- Identifique se cada referência é medida, calculada, operacional ou ground truth independente.
- Separe resultados de simulação, datasets públicos e ensaios físicos.

## Planejamento

O plano geral e suas futuras revisões estão em [`docs/plan/plano_projeto.md`](docs/plan/plano_projeto.md). Esse documento define o objetivo, a arquitetura funcional, a estratégia de validação, as entregas de PF1/PF2 e os critérios metodológicos do projeto.

## Repositório

- GitHub: https://github.com/ialisson-soares/lithium-battery-diagnostics
