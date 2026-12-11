# D5 — Avaliação integrada e consolidação dos resultados do PF1

**Projeto:** Monitoramento, Estimação de Estado e Diagnóstico de Baterias Li-ion em Sistemas Embarcados Conectados  
**Etapa:** PF1 (PSI3591)  
**Data de consolidação:** 11/12/2026  
**Status:** consolidação técnica dos resultados computacionais disponíveis; consolidação técnica atualizada; conferência bibliográfica e editorial ainda necessária.

## 1. Objetivo e critério de integração

Este documento reúne as evidências das frentes de SoC e SoH e avalia o que elas permitem concluir sobre a viabilidade da abordagem proposta para uma futura prova de conceito embarcada.

A cadeia técnica considerada é:

\\[
(V,I,T,t) \rightarrow \text{modelo elétrico} \rightarrow \text{estimação de SoC}
\qquad\text{e}\qquad
\text{descargas de referência} \rightarrow Q \rightarrow SoH_Q.
\\]

As evidências são separadas em três níveis:

1. **Dados sintéticos:** verificam o comportamento dos algoritmos sob perturbações controladas. Não constituem validação externa do modelo que gerou os dados.
2. **Datasets públicos:** CALCE sustenta a investigação de SoC/modelagem; NASA sustenta a análise histórica offline de SoH.
3. **PoC física:** ainda não executada. Sua arquitetura e protocolo são especificados separadamente para PF2.

Não se combinam os datasets CALCE e NASA como se fossem uma única população ou uma única campanha experimental. Eles respondem a perguntas distintas.

## 2. Síntese integrada das evidências

| Frente | Fonte/evidência | Resultado principal | Conclusão permitida |
|---|---|---|---|
| Modelo elétrico | CALCE A123, A1-007/A1-008, 25 °C | 1RC reduziu o erro de previsão de tensão frente a Rint nos seis casos célula/perfil avaliados com parâmetros identificados no DST e transferidos sem reajuste | 1RC é candidato mais adequado que Rint para a PoC, dentro das condições avaliadas |
| Identificação | CALCE, DST/US06/FUDS | Bandas de identificabilidade de tau amplas e/ou próximas ao limite superior da grade; parâmetros variam com perfil | A estrutura 1RC é candidata, mas não há conjunto de parâmetros universal validado |
| Estimação de SoC | CALCE e cenários sintéticos | EKF 1RC com V1(0)=0 apresentou RMSE médio aproximado de 0,68 p.p. sob erro inicial de −20 p.p., 5,06 p.p. sob bias +50 mA e 5,74 p.p. sob erro de capacidade −10%; CC é zero por construção no nominal | CC permanece baseline; EKF deve ser mantido como candidato experimental, sem alegação de superioridade |
| Histerese | OCV CALCE e investigação dinâmica | Separação média carga–descarga de aproximadamente 55–57 mV; o estado dinâmico testado melhora tensão apenas marginalmente e piora o erro de SoC relativo à referência operacional | Histerese é limitação física relevante, mas a implementação testada não justifica maior complexidade do EKF |
| SoH | NASA B0005/B0006/B0007/B0018 | 636 descargas auditadas; SoH por capacidade reproduzível por célula | SoH_Q é indicador offline demonstrável com os dados disponíveis |
| Resistência/impedância | NASA EIS | Re/Rct têm tendências em algumas células, mas associação ciclo a ciclo com capacidade não é uniforme e método NASA não está documentado | EIS permanece análise complementar; não definir SoH_R |
| Aquisição | Sensibilidade numérica NASA | Redução de amostragem por fator 2 apresentou MAE médio de 3,01 mAh no ensaio numérico analisado | É referência inicial para dimensionamento; não define a taxa do firmware |

## 3. Modelagem e estimação de SoC

### 3.1. Base de dados e condições de avaliação

A auditoria CALCE utilizou duas células A123 (A1-007 e A1-008), com arquivos OCV e perfis DST, US06 e FUDS, todos associados a ensaios a 25 °C. A amostragem dos perfis dinâmicos é próxima de 1 s, mas não perfeitamente uniforme. A seleção de planilhas foi feita por heurística de maior número de linhas com colunas requeridas, e essa limitação está documentada.

As capacidades de descarga lenta usadas como referência operacional foram:

| Célula | Descarga C/20 (Ah) | Carga C/20 (Ah) | Capacidade nominal informada (Ah) |
|---|---:|---:|---:|
| A1-007 | 1,0636 | 1,0601 | 1,1 |
| A1-008 | 1,0879 | 1,0851 | 1,1 |

A referência de SoC foi construída por integração de corrente, com SoC inicial de 100% e capacidade de referência obtida no ensaio lento. Os arquivos auditados não contêm uma trajetória independente de SoC instantâneo. Portanto, o erro nominal de CC é zero por construção e não pode ser interpretado como acurácia absoluta.

### 3.2. Escolha do modelo elétrico — notebook canônico atualizado

Rint permanece como baseline de simplicidade. O modelo de Thévenin 1RC sem histerese é mantido como candidato para previsão de tensão. A identificação foi refeita sem termos polinomiais de viés, com (R_0,R_1\geq0), grade de (	au) de 1 a 3000 s e parâmetros identificados no DST de cada célula.

Os parâmetros do DST foram aplicados a DST, US06 e FUDS da mesma célula sem reajuste no perfil de teste:

| Célula | Perfil | RMSE 1RC (mV) | RMSE Rint (mV) | Redução (mV) |
|---|---|---:|---:|---:|
| A1-007 | DST | 33,98 | 47,58 | 13,60 |
| A1-007 | US06 | 47,59 | 61,78 | 14,19 |
| A1-007 | FUDS | 49,25 | 61,94 | 12,70 |
| A1-008 | DST | 39,78 | 52,36 | 12,58 |
| A1-008 | US06 | 62,41 | 73,99 | 11,58 |
| A1-008 | FUDS | 56,01 | 67,85 | 11,84 |
| **Média** | — | **48,17** | **60,92** | **12,75** |

A redução média de RMSE de tensão foi de aproximadamente **20,9%**. O resultado sustenta a escolha estrutural do 1RC para previsão de tensão nas condições avaliadas, mas não comprova validade física dos parâmetros nem acurácia de SoC.

| Célula (identificação DST) | (R_0) (mΩ) | (R_1) (mΩ) | (	au) ótimo (s) | Banda de 1% para (	au) (s) |
|---|---:|---:|---:|---:|
| A1-007 | 159,571 | 83,797 | 1280,014 | 139,784–3000 |
| A1-008 | 197,180 | 91,189 | 1799,606 | 117,890–3000 |

As bandas de 1% alcançam o limite superior da grade. Portanto, (	au) continua pouco identificável, apesar de o mínimo estar no interior da grade. Não se deve reportá-lo como parâmetro físico pontual validado ou universal.

### 3.3. Coulomb Counting, EKF e histerese — resultados definitivos PF1-D4

O EKF [SoC, V1] foi reavaliado com a identificação consistente. As métricas abaixo são RMSE de SoC em pontos percentuais, na janela (t\geq600\,s), médias aproximadas dos seis conjuntos célula/perfil. As perturbações são aplicadas às entradas dos estimadores; a referência permanece limpa.

| Cenário | CC (pp) | EKF 1RC, (V_1(0)=0) (pp) | Leitura |
|---|---:|---:|---|
| Nominal | 0,00 | 0,56 | CC é zero por construção da referência; EKF tem desacordo residual |
| SoC inicial −20 p.p. | 20,00 | 0,68 | EKF corrige grande parte do erro inicial nesta configuração |
| Bias de corrente +50 mA | 5,72 | 5,06 | redução média modesta com EKF |
| Capacidade configurada −10% | 6,50 | 5,74 | redução média modesta com EKF |

A referência CALCE é construída por integração de corrente com SoC inicial assumido em 100% e capacidade C/20. Não existe trajetória independente de SoC instantâneo nos arquivos auditados. Assim, os resultados demonstram concordância com a referência operacional nos cenários testados, não acurácia absoluta.

A inicialização alternativa (V_1(0)=OCV(\hat z_0)-R_0I_0-V_{t,0}) mostrou sensibilidade ao erro inicial de SoC: no cenário SoC0 −20 p.p., o RMSE atingiu 51,46 p.p. em A1-008/US06. A configuração (V_1(0)=0) será mantida como hipótese experimental de referência, sem alegação de universalidade.

A forma de Joseph foi mantida por robustez numérica; a comparação não mostrou ganho de acurácia. Os parâmetros de covariância permanecem valores iniciais de projeto e precisam ser revistos após caracterização física dos sensores.

A investigação de histerese encontrou separação média de OCV carga/descarga de aproximadamente 55–57 mV. O estado dinâmico de histerese melhorou a previsão de tensão apenas marginalmente (aproximadamente 0,2–0,6 mV) e piorou a comparação de SoC: RMSE médio de aproximadamente 0,77 p.p. contra 0,36 p.p. no EKF 1RC sem histerese em cenário nominal, e 1,11 contra 0,58 p.p. com erro inicial de −20 p.p. Não incluir o estado de histerese na primeira versão do EKF.

### 3.4. Decisão de SoC para a PoC

- **Baseline obrigatório:** Coulomb Counting.
- **Modelo elétrico candidato:** Thévenin 1RC sem histerese.
- **Estimador experimental:** EKF [SoC, V1], com (V_1(0)=0) como hipótese de inicialização a testar.
- **Baseline de complexidade:** Rint.
- **Não incluir inicialmente:** estado dinâmico de histerese, 2RC, ML, RUL ou SoH por EKF.
- **Condição de passagem para hardware:** identificar parâmetros na célula física, caracterizar sensores e validar em ensaios separados.
- **Limite de interpretação:** sem referência independente, reportar erro relativo à referência operacional, nunca acurácia absoluta.

O EKF não é declarado universalmente superior ao CC. A comparação nominal favorece CC por construção da referência, enquanto os cenários perturbados avaliados mostram benefícios específicos do EKF.
## 4. Análise e indicador de SoH

### 4.1. Definição operacional

O indicador principal é baseado em capacidade, por célula:

\\[
SoH_Q(k)=\frac{Q(k)}{Q_{ref}}\times100\%.
\\]

A referência operacional principal é a primeira capacidade válida medida da própria célula (Q₀). A capacidade nominal de 2 Ah é mantida separadamente para comparações com o limiar absoluto de 1,4 Ah. Não se misturam essas duas normalizações.

### 4.2. Auditoria NASA

Foram auditadas 636 descargas e 887 medições EIS das células B0005, B0006, B0007 e B0018. A integração trapezoidal de |corrente medida| até a primeira amostra com tensão menor ou igual a 2,7 V, inclusive e sem interpolação, reproduziu o campo NASA `Capacity` com discrepância máxima inferior a 5×10⁻⁵ Ah. A regra exata foi inferida empiricamente dos arquivos; o README do conjunto não descreve o algoritmo de cálculo.

| Célula | Descargas | Q inicial (Ah) | Q final (Ah) | SoH final relativo a Q₀ |
|---|---:|---:|---:|---:|
| B0005 | 168 | 1,8565 | 1,3251 | 71,38% |
| B0006 | 168 | 2,0353 | 1,1857 | 58,25% |
| B0007 | 168 | 1,8911 | 1,4325 | 75,75% |
| B0018 | 132 | 1,8550 | 1,3411 | 72,29% |

A sensibilidade à referência Q₀ versus média das primeiras cinco capacidades alterou o SoH final em menos de 0,6 ponto percentual para as quatro células. Q₀ foi mantida como referência operacional para evitar incorporar degradação inicial na média de referência.

As séries apresentam oscilações e aumentos pontuais de capacidade. Não foi imposta monotonicidade nem suavização. Um cruzamento isolado de limiar não foi tratado automaticamente como EOL sustentado. Os resultados são históricos e offline, não um estimador online de SoH.

### 4.3. Resistência, EIS e amostragem

Re e Rct foram mantidos como variáveis complementares. A tendência de nível pode refletir envelhecimento compartilhado com a capacidade, mas as correlações das primeiras diferenças não sustentam uma relação uniforme entre aumento de resistência e perda de capacidade. Além disso, o método de obtenção de Re/Rct e o vetor de frequências não foram recuperados nos arquivos analisados. Não se calcula SoH_R.

Na sensibilidade numérica à redução da amostragem, fator 2 apresentou MAE médio de 3,01 mAh, RMSE de 3,12 mAh e máximo de 7,81 mAh; fatores maiores aumentaram o pior erro. O experimento compara integração em um mesmo instante de corte sobre dados já adquiridos. Não avalia ruído, aliasing, filtros ou sensores físicos. Portanto, fator 2 é apenas uma hipótese inicial para ensaio posterior, não uma taxa de amostragem definida.

### 4.4. Decisão de SoH para a PoC

- Apresentar SoH_Q como indicador baseado em uma capacidade de descarga de referência, com protocolo e condições registrados.
- Não prometer atualização contínua de SoH durante operação normal.
- Não implementar SoH por resistência, EIS, EKF ou aprendizado de máquina nesta etapa.
- Registrar Q_ref, Q medida, condições do ensaio, data e versão do procedimento.
- Se não houver descarga de referência executada na etapa física, apresentar o indicador como indisponível ou último valor caracterizado, nunca como medição em tempo real.

## 5. Arquitetura integrada proposta

A arquitetura funcional decorrente dos resultados é:

\\[
\boxed{\text{Célula}}\rightarrow
\boxed{\text{Aquisição de }V,I,T}\rightarrow
\boxed{\text{Pré-processamento}}\rightarrow
\boxed{\text{CC + EKF/1RC candidato}}\rightarrow
\boxed{\text{Registro e apresentação}}
\\]

Em paralelo, uma rotina de ensaio de capacidade fornece (Q(k)), que atualiza o indicador offline (SoH_Q). A especificação detalhada de hardware, interfaces, segurança e protocolo está em [Especificação da PoC](especificacao_poc/01_especificacao_poc_pf1.md).

A arquitetura não equivale a um BMS automotivo completo. O escopo é uma plataforma experimental de baixo custo, inicialmente em nível de célula, sem alegação de homologação, balanceamento de pack ou proteção funcional de segurança certificada.

## 6. Limitações e ameaças à validade

1. **CALCE:** duas células A123 e uma temperatura de ensaio (25 °C); não sustentam generalização populacional ou térmica.
2. **Referência SoC:** trajetória integrada por CC com a mesma corrente e capacidade usadas na avaliação; não independente.
3. **Identificabilidade:** tau e, em algumas estruturas, gamma apresentam bandas largas ou soluções nos limites da grade.
4. **Histerese:** diferença OCV carga/descarga de aproximadamente 55–57 mV; a estrutura média usada não a representa integralmente.
5. **EKF:** covariâncias e erros de sensores não foram estimados a partir de uma cadeia física caracterizada.
6. **NASA:** quatro células, condições de ensaio específicas e reconstrução empírica do campo Capacity; não generalizar diretamente para packs.
7. **EIS:** procedimento e frequências não documentados nos arquivos analisados; B0018 possui cobertura EIS menor.
8. **Amostragem:** análise numérica offline não substitui ensaio com sensores e firmware reais.
9. **Bibliografia:** a síntese temática está organizada, mas a conferência final de todos os PDFs, páginas e citações deve ser concluída antes da versão acadêmica definitiva.
10. **PoC:** ainda não há construção física, caracterização de sensores ou validação experimental. Também não há ciclador/instrumento de referência dedicado disponível no momento.

## 7. Comparação com a fundamentação bibliográfica

A escolha de um modelo equivalente simples e de um estimador recursivo é coerente com a linha de modelagem e estimação de Plett (2004). A comparação entre circuitos equivalentes encontra suporte metodológico em Hu, Li e Peng (2012). A dependência da estimação OCV–SoC com temperatura e condições de equilíbrio, discutida por Xing et al. (2014), reforça a necessidade de não extrapolar as curvas CALCE de 25 °C.

Para SoH, Berecibar et al. (2016) e Su, Xu e Dong (2024) sustentam a necessidade de definir explicitamente o índice, referência e condições de medição. A escolha de capacidade como indicador primário é coerente com a disponibilidade do campo Capacity no NASA e com a possibilidade de auditoria numérica. A análise EIS foi mantida como complementar, pois os arquivos não permitem reconstruir integralmente o procedimento metrológico.

A comparação acima é uma síntese temática. Antes da entrega acadêmica, conferir nos PDFs originais os trechos específicos, páginas e metadados citados, sem atribuir às referências resultados experimentais que pertencem aos notebooks do projeto.

## 8. Conclusão do D5

O PF1 produziu evidência computacional suficiente para selecionar uma arquitetura candidata simples: aquisição de tensão, corrente e temperatura; CC como baseline de SoC; modelo de Thévenin 1RC sem histerese como candidato de previsão de tensão; EKF como ramo experimental condicionado à validação; e SoH_Q baseado em capacidade como indicador offline.

O resultado mais sólido da frente SoH é a auditoria reproduzível das capacidades NASA e a construção de séries históricas por célula. Na frente SoC, o 1RC apresentou menor erro de tensão que Rint nos perfis CALCE avaliados, mas a identificação de parâmetros e a referência de SoC ainda limitam as conclusões. Não foi demonstrada acurácia absoluta de SoC nem superioridade geral do EKF.

Assim, a resposta de PF1 é: **a abordagem é tecnicamente plausível para ser levada a uma PoC de célula única, desde que a etapa física caracterize a instrumentação e use uma referência independente para avaliar SoC.** A PoC especificada não deve ser apresentada como construída ou validada nesta etapa.

## 9. Rastreabilidade dos artefatos

### SoC
- [Relatório consolidado de SoC](analise_bibliografica_soc/04_relatorio_consolidado_soc.md)
- [Auditoria CALCE](auditoria_calce/README.md)
- [Resultados das investigações CALCE](auditoria_calce/04_resultados_investigacao_soc.md)
- [Consolidação mais recente do notebook SoC](auditoria_calce/06_consolidacao_notebook_soc.md)
- [Plano de validação independente](auditoria_calce/05_plano_validacao_independente_soc.md)
- [Notebook canônico atualizado](../03_models/soc/SoC_Consolidação.ipynb)
- [Notebook de investigações](../03_models/soc/investigacoes-soc.ipynb)

### SoH
- [Relatório consolidado de SoH](analise_bibliografica_soh/05_relatorio_consolidado.md)
- [Auditoria NASA](auditoria_nasa/README.md)
- [Notebook de modelagem](../03_models/soh/modelagem-soh.ipynb)
- [Notebook de investigações](../03_models/soh/investigacoes-soh.ipynb)
- [Resultados processados](../10_results/soh/)

### Especificação
- [Especificação da PoC para PF2](especificacao_poc/01_especificacao_poc_pf1.md)

## 10. Pendências para a entrega acadêmica

- [ ] Conferir PDFs originais e páginas das citações bibliográficas.
- [ ] Revisar figuras, legendas, unidades, arredondamentos e referências cruzadas.
- [ ] Integrar este documento ao relatório formal de PF1, adaptando a estrutura às normas e orientações do curso.
- [x] Revisar consistência interna entre a consolidação SoC, o relatório D5, a especificação D6 e o roteiro de slides. A validação externa/institucional não foi realizada.
- [ ] Verificar se os resultados citados correspondem à última execução dos notebooks e aos CSVs versionados.
