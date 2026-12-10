# Monitoramento, Estimação de Estado e Diagnóstico de Baterias Li-ion

Repositório do projeto de formatura **“Monitoramento, Estimação de Estado e Diagnóstico de Baterias Li-ion em Sistemas Embarcados Conectados”**, desenvolvido na Escola Politécnica da Universidade de São Paulo (EPUSP).

O projeto investiga e desenvolve uma plataforma experimental embarcada, de baixo custo, para monitoramento de baterias Li-ion, com aquisição de tensão, corrente e temperatura, estimação do **Estado de Carga (SoC)** e avaliação do **Estado de Saúde (SoH)**. A abordagem combina fundamentação teórica, modelagem elétrica, algoritmos de estimação, dados sintéticos, datasets públicos e uma prova de conceito física de baixa energia.

O foco é documentar e avaliar métodos e sua viabilidade em sistemas embarcados. O repositório não representa, por si só, um BMS automotivo comercial ou homologado.

## Organização do repositório

A estrutura é organizada por etapas e funções do projeto. As pastas ainda em preparação contêm atualmente apenas um arquivo `.gitkeep`.

```text
lithium-battery-diagnostics/
├── 00_docs/
│   ├── auditoria_nasa/
│   │   └── auditoria_nasa/
│   │       ├── dados_processados/
│   │       ├── figuras/
│   │       ├── notas/
│   │       └── scripts/
│   │           └── templates/
│   ├── documentos de planejamento, reuniões e apresentações
│   └── glossário e proposta do projeto
│
├── 01_literature/
│   └── artigos e referências técnicas em PDF
│
├── 02_data/
│   ├── CALCE_A123/
│   │   ├── DST-US06-FUDS-25/
│   │   └── OCV25-20120905/
│   └── NASA/
│
├── 03_models/
│   ├── modelagem_bateria_calce.ipynb
│   ├── models.py
│   └── test_models.py
│
├── 04_estimators/
├── 05_simulation/
├── 06_open_datasets/
├── 07_firmware/
├── 08_hardware/
├── 09_experiments/
└── 10_results/
```

## Índice das pastas

| Pasta | Conteúdo |
|---|---|
| **[`00_docs/`](00_docs/)** | Documentação geral do projeto: plano de trabalho, proposta, glossário, atas/reuniões, apresentações e relatórios intermediários. Também reúne a documentação da auditoria dos dados NASA. |
| **[`00_docs/auditoria_nasa/auditoria_nasa/`](00_docs/auditoria_nasa/auditoria_nasa/)** | Auditoria exploratória dos arquivos NASA B0005, B0006, B0007 e B0018, incluindo inventário de operações, extração de capacidade e impedância, análise de consistência, gráficos, notas e scripts de reprodução. A repetição do nome `auditoria_nasa` faz parte do caminho atualmente existente no repositório. |
| **[`00_docs/auditoria_nasa/auditoria_nasa/dados_processados/`](00_docs/auditoria_nasa/auditoria_nasa/dados_processados/)** | Tabelas CSV e arquivos de texto gerados durante a auditoria: inventário de operações, capacidade, impedância, flags e métricas de consistência. |
| **[`00_docs/auditoria_nasa/auditoria_nasa/figuras/`](00_docs/auditoria_nasa/auditoria_nasa/figuras/)** | Gráficos produzidos na auditoria, como evolução da capacidade e dos parâmetros de impedância ao longo dos ciclos. |
| **[`00_docs/auditoria_nasa/auditoria_nasa/notas/`](00_docs/auditoria_nasa/auditoria_nasa/notas/)** | Relatórios em Markdown com inventário, auditoria de capacidade, auditoria de impedância, consistência dos dados, recomendações para SoH e respostas às perguntas da análise. |
| **[`00_docs/auditoria_nasa/auditoria_nasa/scripts/`](00_docs/auditoria_nasa/auditoria_nasa/scripts/)** | Scripts Python para inspecionar os arquivos MATLAB, inventariar operações, extrair capacidade e impedância, integrar corrente, verificar consistência, gerar gráficos e atualizar notas. |
| **[`00_docs/auditoria_nasa/auditoria_nasa/scripts/templates/`](00_docs/auditoria_nasa/auditoria_nasa/scripts/templates/)** | Modelos de texto utilizados pelos scripts para gerar os relatórios em Markdown. |
| **[`01_literature/`](01_literature/)** | Referências bibliográficas em PDF sobre estimação de SoC, diagnóstico de SoH, modelagem de baterias e filtros/estimadores, incluindo trabalhos de Berecibar, Hu, Plett, Su e Xing. |
| **[`02_data/`](02_data/)** | Dados experimentais utilizados no projeto, separados por fonte. |
| **[`02_data/CALCE_A123/`](02_data/CALCE_A123/)** | Dados de células A123 disponibilizados pelo CALCE, utilizados principalmente para caracterização OCV–SoC, identificação de modelos e avaliação de perfis de operação. |
| **[`02_data/CALCE_A123/DST-US06-FUDS-25/`](02_data/CALCE_A123/DST-US06-FUDS-25/)** | Planilhas com dados dos perfis dinâmicos DST, US06 e FUDS em condição de 25 °C. |
| **[`02_data/CALCE_A123/OCV25-20120905/`](02_data/CALCE_A123/OCV25-20120905/)** | Planilhas de ensaios OCV em 25 °C, usadas na caracterização da relação entre tensão de circuito aberto e SoC. |
| **[`02_data/NASA/`](02_data/NASA/)** | Dataset de envelhecimento de baterias Li-ion da NASA (B0005, B0006, B0007 e B0018), com operações de carga, descarga e impedância. É a principal fonte pública considerada para a análise de degradação e SoH. O README desta pasta descreve a estrutura original dos dados. |
| **[`03_models/`](03_models/)** | Modelagem elétrica e identificação de parâmetros a partir dos dados CALCE. Contém notebook de análise, implementação dos modelos e testes. |
| **[`04_estimators/`](04_estimators/)** | Destinada aos algoritmos de estimação de estado, incluindo os métodos de SoC e suas avaliações. |
| **[`05_simulation/`](05_simulation/)** | Destinada às simulações e à geração/avaliação de cenários com dados sintéticos. |
| **[`06_open_datasets/`](06_open_datasets/)** | Destinada a análises e experimentos complementares com datasets públicos, organizados separadamente dos dados brutos. |
| **[`07_firmware/`](07_firmware/)** | Destinada ao firmware da plataforma embarcada, incluindo aquisição, processamento local e comunicação. |
| **[`08_hardware/`](08_hardware/)** | Destinada aos arquivos e à documentação do hardware da prova de conceito, como esquemáticos, placas e especificações de instrumentação. |
| **[`09_experiments/`](09_experiments/)** | Destinada aos procedimentos, registros e dados dos experimentos físicos da plataforma. |
| **[`10_results/`](10_results/)** | Destinada aos resultados consolidados, métricas, tabelas e figuras produzidos nas etapas de simulação, datasets públicos e validação experimental. |

## Fluxo metodológico

O desenvolvimento segue, em linhas gerais, a sequência:

1. **Fundamentação teórica:** revisão de métodos de monitoramento, modelagem e diagnóstico de baterias Li-ion.
2. **Modelagem:** caracterização da bateria e avaliação de modelos elétricos equivalentes.
3. **Estimação de SoC:** implementação e comparação de métodos, com contagem de Coulomb como referência inicial e avaliação de métodos baseados em filtros quando justificável.
4. **Análise de SoH:** definição operacional do indicador, extração de capacidade e investigação complementar de resistência/impedância.
5. **Validação computacional:** avaliação com dados sintéticos e datasets públicos, respeitando os protocolos e limitações de cada fonte.
6. **Prova de conceito:** integração de sensores, processamento embarcado e comunicação, seguida de testes físicos de baixa energia.
7. **Avaliação:** comparação de desempenho, limitações e viabilidade de execução no sistema embarcado.

## Indicadores e escopo

- **SoC:** estimação da fração de carga disponível, com comparação a uma referência definida para cada ensaio.
- **SoH:** indicador primário baseado em capacidade, definido operacionalmente como:

  \[
  SoH_Q = \frac{Q_{atual}}{Q_{referência}} \times 100\%
  \]

  A resistência/impedância pode ser analisada como indicador complementar, sem pressupor uma relação universal entre sua variação e a perda de capacidade.
- **Monitoramento:** aquisição de tensão, corrente e temperatura.
- **Implementação embarcada:** avaliação de recursos computacionais, execução local e possibilidade de telemetria.

O escopo prioriza uma plataforma experimental de baixo custo e a validação dos métodos propostos. Funcionalidades avançadas — como balanceamento, estimação de vida útil remanescente (RUL), EIS embarcada e diagnóstico baseado em aprendizado de máquina — não são requisitos centrais e dependem de justificativa e resultados das etapas anteriores.

## Dados e reprodutibilidade

- Preserve os arquivos brutos e registre qualquer transformação aplicada aos dados.
- Documente unidades, convenção de sinal da corrente, frequência de amostragem, temperatura, química da célula e condições de ensaio.
- Diferencie capacidade nominal, capacidade de referência e capacidade medida em cada ciclo.
- Registre parâmetros, critérios de seleção de ciclos e versões dos scripts utilizados para gerar tabelas e figuras.
- Consulte os READMEs específicos das fontes antes de interpretar seus campos e indicadores.

## Ambiente de desenvolvimento

Os scripts de auditoria NASA foram desenvolvidos em Python. O ambiente registrado no relatório da auditoria utiliza Python 3.12 e bibliotecas como NumPy, SciPy, pandas e Matplotlib. As dependências e versões devem ser mantidas documentadas conforme os demais módulos forem incorporados.

## Repositório

- GitHub: https://github.com/ialisson-soares/lithium-battery-diagnostics
