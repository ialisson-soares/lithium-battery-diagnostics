# Relatório consolidado — análise bibliográfica e auditoria NASA para SoH

**Projeto:** Monitoramento, Estimação de Estado e Diagnóstico de Baterias Li-ion em Sistemas Embarcados Conectados  
**Instituição:** Escola Politécnica da Universidade de São Paulo (EPUSP)  
**Escopo deste documento:** fundamentação bibliográfica, definição operacional de SoH, auditoria dos dados NASA B0005/B0006/B0007/B0018 e investigações complementares executadas até dezembro de 2026.

---

## Resumo executivo

Este relatório consolida a fundamentação e as evidências computacionais disponíveis para a frente de *State of Health* (SoH) do projeto. A principal decisão metodológica é adotar um indicador de saúde baseado em capacidade, calculado por

\[
SoH_Q(k)=\frac{Q(k)}{Q_{ref}}\times100\%.
\]

O indicador é definido em nível de **célula**. Para acompanhar a degradação relativa de cada célula, recomenda-se usar como referência operacional a primeira capacidade válida medida da própria célula (`Q_ref = Q_0`). A capacidade nominal de 2 Ah deve ser mantida em análises separadas, especialmente ao discutir o critério histórico de fim de vida (EOL) de 1,4 Ah. Essas duas referências respondem a perguntas diferentes e não devem ser misturadas.

A auditoria abrangeu 636 descargas e 887 medições EIS. A regra de integração trapezoidal de |corrente medida| até a primeira amostra com tensão menor ou igual a 2,7 V, inclusive e sem interpolação, reproduz o campo `Capacity` do NASA com discrepância máxima inferior a 5×10⁻⁵ Ah. Essa regra foi **inferida empiricamente** dos arquivos: o README do dataset informa que `Capacity` corresponde à descarga até 2,7 V, mas não publica o algoritmo exato.

As capacidades finais relativas a Q₀ foram 71,38% (B0005), 58,25% (B0006), 75,75% (B0007) e 72,29% (B0018). As séries apresentam oscilações e aumentos pontuais; não se aplicou suavização nem imposição de monotonicidade. O cruzamento isolado de um limiar não foi tratado automaticamente como EOL sustentado.

A investigação corrigida de sensibilidade à amostragem comparou sinais reduzidos e sinais originais no mesmo instante de corte de 2,7 V. Para fatores de redução 2 a 5, a cobertura foi de 100% em todas as células. O erro absoluto médio entre ciclos e fases variou aproximadamente de 3,01 mAh (fator 2) a 5,76 mAh (fator 5), enquanto o pior erro individual aumentou de 7,81 mAh para 37,32 mAh. A redução por fator 2 é um candidato inicial para estudos embarcados, não uma decisão final de taxa de amostragem.

Os parâmetros EIS Re e Rct mostram tendências crescentes em B0005–B0007, mas a associação entre suas variações ciclo a ciclo e a capacidade não é uniforme. A documentação da NASA não informa o procedimento de estimação de Re/Rct nem fornece o vetor de frequências nos arquivos analisados. Portanto, resistência/impedância permanece como evidência complementar; não se define um SoH_R nesta etapa.

**Conclusão:** o resultado atual é uma série histórica offline, reproduzível e auditada de SoH baseado em capacidade. Não é ainda um estimador online de SoH, nem uma validação de BMS automotivo ou de pack.

---

## 1. Escopo e relação com o projeto

O projeto desenvolve uma plataforma experimental embarcada de baixo custo para monitoramento de baterias Li-ion, com aquisição de tensão, corrente e temperatura, estimação de SoC e avaliação complementar de SoH. A frente de SoH deste relatório está delimitada à definição de um indicador operacional, auditoria de dados públicos de envelhecimento e análise das evidências disponíveis para orientar futuras medições de bancada.

A análise NASA é realizada por célula individual. Os resultados não devem ser extrapolados diretamente para módulos ou packs, nos quais topologia série/paralelo, dispersão entre células, desequilíbrio e limitações do conjunto afetam a capacidade/energia utilizável.

### 1.1. O que está incluído

- Revisão crítica das referências bibliográficas presentes em `01_literature/`.
- Definição operacional de SoH baseada em capacidade.
- Auditoria da estrutura, integridade e semântica dos quatro arquivos NASA.
- Reconstrução do campo NASA `Capacity`.
- Sensibilidade à referência Q₀ versus médias iniciais.
- Análises complementares de temperatura, intervalo entre descargas e EIS.
- Avaliação exploratória de limiares de EOL.
- Sensibilidade numérica à redução da amostragem.

### 1.2. O que não está demonstrado

- Estimador online de SoH em firmware.
- Estimador de SoH por EKF ou aprendizado de máquina.
- Previsão de vida útil remanescente (RUL).
- Estimativa validada de SoH por resistência.
- Diagnóstico de pack ou BMS automotivo comercial/homologado.
- Correção causal da capacidade por temperatura ou repouso.

---

## 2. Análise bibliográfica crítica

### 2.1. SoH é uma definição operacional

SoH não é uma grandeza física única, independente do protocolo e diretamente mensurável em qualquer condição. É um indicador construído a partir de grandezas observáveis, cuja interpretação depende do objetivo, do nível de análise, da referência e das condições de medição.

Berecibar et al. (2016) discutem métodos de avaliação de SoH para aplicações reais e destacam que a escolha deve considerar precisão, robustez, requisitos experimentais e viabilidade de implementação em BMS. Su, Xu e Dong (2024) organizam a literatura por índices de saúde e por níveis hierárquicos, do nível de célula ao pack. A implicação prática é que todo resultado deve declarar o índice utilizado, a referência, o protocolo e as condições de ensaio.

### 2.2. Índices de saúde

| Índice | Definição operacional | Vantagem | Limitação relevante |
|---|---|---|---|
| Capacidade (`SoH_Q`) | Capacidade atual dividida pela capacidade de referência | Interpretação direta e vínculo com carga disponível | Depende de corrente, temperatura, tensão de corte, repouso e integração |
| Resistência (`SoH_R`) | Indicador construído a partir de resistência medida em protocolo definido | Pode refletir perda de potência e mudanças internas | “Resistência” depende de método, SOC, temperatura e janela temporal/frequencial |
| Energia (`SoH_E`) | Energia atual entregue dividida pela energia de referência | Considera carga e tensão ao longo da descarga | Depende do perfil de operação e não é equivalente à capacidade |

A capacidade foi escolhida como índice principal porque os dados NASA fornecem um campo `Capacity` por descarga e permitem uma auditoria numérica independente. Resistência e energia podem complementar a caracterização, mas não substituem automaticamente a capacidade.

### 2.3. Famílias de métodos

A literatura permite distinguir quatro famílias, que não devem ser confundidas com o próprio índice de saúde:

1. **Experimentais/diretos:** descarga de referência para capacidade, pulso para resistência DC e EIS para impedância. São úteis para produzir referências, mas podem exigir ensaios demorados e condições controladas.
2. **Baseados em modelo:** relacionam estados e parâmetros de modelos elétricos/eletroquímicos com indicadores de degradação. Podem permitir acompanhamento durante operação, mas dependem de identificação, observabilidade e parâmetros adequados.
3. **Orientados a dados:** extraem características de curvas V–Q, IC/DV, temperatura, EIS ou históricos e aprendem relações com rótulos de saúde. Exigem dados representativos e rótulos confiáveis.
4. **Híbridos:** combinam modelos físicos e dados, potencialmente com maior flexibilidade, ao custo de maior complexidade e esforço de validação.

Uma correlação entre uma característica e envelhecimento não a transforma automaticamente em rótulo de SoH. A relação deve ser validada em células, protocolos e condições representativas.

### 2.4. Papel das referências disponíveis

| Referência | Contribuição útil | Uso correto neste projeto | Limite de interpretação |
|---|---|---|---|
| Berecibar et al. (2016) | Revisão crítica de métodos de SoH para aplicações reais | Taxonomia, requisitos e critérios de seleção de métodos | Não fornece por si só o protocolo experimental NASA utilizado aqui |
| Su, Xu e Dong (2024) | Revisão de definições e métodos do nível de célula ao pack | Comparação de índices e distinção entre níveis de sistema | A definição operacional do projeto ainda precisa ser fixada pelo protocolo adotado |
| Plett (2004), Parts 1–3 | Modelagem, identificação e estimação de estados/parâmetros em BMS com EKF | Base conceitual para estimadores e parâmetros variáveis; principalmente relevante à frente de SoC | Não é a origem da fórmula de SoH_Q deste relatório |
| Hu, Li e Peng (2012) | Comparação de modelos de circuito equivalente para Li-ion | Fundamentação da modelagem elétrica e de parâmetros dinâmicos | Não é uma definição direta de SoH |
| Xing et al. (2014) | Estimação de SoC por OCV em diferentes temperaturas | Referência contextual para SoC/OCV e dependência térmica | Não é referência central de SoH |

**Nota de rastreabilidade bibliográfica:** os PDFs estão versionados em `01_literature/` e os metadados bibliográficos estão em `referencias.bib`. A síntese acima segue a análise crítica registrada nos documentos do projeto. A leitura integral com conferência de página, equação e citação textual de cada PDF não foi concluída/validada pelo conector na revisão anterior. Por isso, este relatório não atribui números de página nem reproduz citações literais. Antes da versão final acadêmica, recomenda-se conferir diretamente nos PDFs os trechos específicos usados em cada afirmação.

### 2.5. Decisão sobre Q_ref

Duas normalizações respondem a perguntas diferentes:

\[
SoH_{Q,Q_0}(k)=\frac{Q(k)}{Q_{0,medida}}\times100\%,\qquad
SoH_{Q,nom}(k)=\frac{Q(k)}{Q_{nominal}}\times100\%.
\]

A referência Q₀ medida permite acompanhar a perda relativa da própria célula. A referência nominal compara a capacidade com a especificação nominal e é útil para interpretar um limiar absoluto, como 1,4 Ah para uma célula nominal de 2 Ah.

No conjunto analisado, Q₀ varia de 1,8550 Ah a 2,0353 Ah. Assim, normalizar todas as células por 2 Ah mistura a condição inicial individual com o envelhecimento. A decisão operacional é usar Q₀ como baseline principal e apresentar a normalização nominal separadamente quando a comparação com o EOL nominal for relevante.

### 2.6. Escolha metodológica

- Indicador principal: SoH baseado em capacidade.
- Referência principal: primeira capacidade válida medida da própria célula.
- Dataset NASA: campo `Capacity` como capacidade de referência por descarga, com a regra de reconstrução documentada como inferência empírica.
- Bancada: integração trapezoidal de corrente em protocolo controlado, com limite de tensão fixo, cruzamento interpolado, temperatura registrada e condições de repouso documentadas.
- Resistência/impedância: apenas complementar, sempre identificando método e condições.
- Estimadores complexos/online de SoH: fora do núcleo desta etapa, sujeitos a justificativa e validação posterior.

---

## 3. Auditoria do NASA Battery Aging Dataset

### 3.1. Fonte e protocolo documentado

Foram analisados os arquivos `B0005.mat`, `B0006.mat`, `B0007.mat` e `B0018.mat`, do NASA Prognostics Center of Excellence. O README disponível no repositório descreve:
- carga CC a 1,5 A até 4,2 V, seguida de CV até a corrente cair a 20 mA;
- descarga CC a 2 A;
- cortes físicos de 2,7 V (B0005), 2,5 V (B0006), 2,2 V (B0007) e 2,5 V (B0018);
- EIS entre 0,1 Hz e 5 kHz;
- critério nominal de EOL de 30% de perda em relação a 2 Ah, isto é, 1,4 Ah.

O campo `Capacity` é descrito no README como capacidade até 2,7 V. O algoritmo exato não é especificado.

### 3.2. Inventário e integridade

| Indicador | B0005 | B0006 | B0007 | B0018 |
|---|---:|---:|---:|---:|
| Operações totais | 616 | 616 | 616 | 319 |
| Cargas | 170 | 170 | 170 | 134 |
| Descargas | 168 | 168 | 168 | 132 |
| Medições de impedância | 278 | 278 | 278 | 53 |
| Temperatura ambiente registrada | 24 °C | 24 °C | 24 °C | 24 °C |

A contagem sequencial das operações do tipo `discharge` foi adotada como número de descarga para análise; o arquivo não traz um campo explícito de ciclo. O campo `time` da operação é a data/hora de início, enquanto o vetor de amostras está em `data.Time`.

Achados relevantes da auditoria:
- tempos de amostra estritamente crescentes, sem timestamps duplicados e sem NaN nas séries de descarga analisadas;
- 31 descargas de B0005–B0007 apresentam passo aproximado de 18,7 s, enquanto a maior parte das demais usa cerca de 9,4 s;
- há registros de tensão anômala em algumas operações de carga, uma carga truncada no fim de B0005–B0007 e seis valores NaN em uma operação de carga de B0018; esses achados não foram confundidos com erros nas capacidades de descarga;
- em B0007, algumas amostras ultrapassam o corte nominal por causa da resolução temporal no joelho da curva;
- `Current_load` apresenta convenção inconsistente em parte das descargas; por isso a reconstrução usa `Current_measured`.

Nenhum dado foi removido silenciosamente. As ocorrências foram documentadas nos arquivos de auditoria.

### 3.3. Reconstrução de Capacity

A integração trapezoidal utilizada é:

\[
Q=\frac{1}{3600}\sum_{i=1}^{N-1}
\frac{|I_i|+|I_{i+1}|}{2}(t_{i+1}-t_i),
\]

com corrente em ampères e tempo em segundos.

A reconstrução que reproduz o campo NASA consiste em integrar desde a primeira amostra até a **primeira amostra com tensão menor ou igual a 2,7 V, inclusive e sem interpolar o cruzamento**. O erro máximo observado foi inferior a 5×10⁻⁵ Ah nas 636 descargas.

Essa é uma conclusão empírica sobre os arquivos analisados, não uma descrição oficial do código NASA. A integração até o fim físico da descarga produz valores maiores, pois inclui trechos abaixo de 2,7 V em células com corte mais baixo e pode incluir a cauda de desconexão.

### 3.4. Capacidade e SoH final

| Célula | Descargas | Q₀ (Ah) | Q final (Ah) | SoH final relativo a Q₀ | SoH final relativo a 2 Ah |
|---|---:|---:|---:|---:|---:|
| B0005 | 168 | 1,8565 | 1,3251 | 71,38% | 66,25% |
| B0006 | 168 | 2,0353 | 1,1857 | 58,25% | 59,28% |
| B0007 | 168 | 1,8911 | 1,4325 | 75,75% | 71,62% |
| B0018 | 132 | 1,8550 | 1,3411 | 72,29% | 67,05% |

A diferença entre Q₀ e 2 Ah é material. A normalização por Q₀ responde à pergunta “quanto da capacidade inicial medida desta célula permanece?”. A normalização nominal responde à pergunta “qual a capacidade medida em relação ao valor nominal de 2 Ah?”.

### 3.5. Sensibilidade de Q_ref

| Célula | Q₁ (Ah) | Média Q₃ (Ah) | Média Q₅ (Ah) | SoH final com Q₁ | SoH final com Q₃ | SoH final com Q₅ |
|---|---:|---:|---:|---:|---:|---:|
| B0005 | 1,8565 | 1,8461 | 1,8416 | 71,38% | 71,78% | 71,95% |
| B0006 | 2,0353 | 2,0246 | 2,0175 | 58,25% | 58,56% | 58,77% |
| B0007 | 1,8911 | 1,8841 | 1,8825 | 75,75% | 76,03% | 76,09% |
| B0018 | 1,8550 | 1,8459 | 1,8402 | 72,29% | 72,65% | 72,87% |

As médias iniciais reduzem ligeiramente o SoH final calculado? Não: como as médias Q₃/Q₅ são menores que Q₁, o SoH final fica ligeiramente maior. A variação máxima observada entre Q₁ e Q₅ é inferior a 0,6 ponto percentual. Contudo, as primeiras cinco descargas já apresentam tendência de queda de aproximadamente 0,61% a 1,71% entre Q₁ e a média Q₅. Assim, a média inicial pode incorporar degradação precoce; Q₁ permanece a referência operacional principal, com a sensibilidade reportada.

### 3.6. Oscilações de capacidade

Foram observadas transições com aumento de capacidade entre descargas consecutivas: 36 em B0005, 27 em B0006, 47 em B0007 e 21 em B0018. Os aumentos não foram eliminados nem suavizados.

A associação entre intervalo temporal e variação de capacidade é heterogênea. A correlação de Spearman entre o intervalo do fim de uma descarga ao início da seguinte e ΔQ foi:
- B0005: ρ = 0,098; p = 0,215;
- B0006: ρ = 0,355; p ≈ 3,27×10⁻⁶;
- B0007: ρ = 0,116; p = 0,141;
- B0018: ρ = 0,527; p ≈ 9,80×10⁻¹¹.

O intervalo inclui carga e outras operações, portanto **não equivale a repouso puro**. Os resultados são associações, não evidência causal de recuperação por repouso. Temperatura, estado de carga, protocolo e outras variáveis podem interferir.

### 3.7. Temperatura

Embora a temperatura ambiente registrada seja 24 °C em todas as operações, a temperatura medida na célula durante as descargas é superior:
- B0005: média 32,79 °C; máximo 41,45 °C;
- B0006: média 32,79 °C; máximo 42,01 °C;
- B0007: média 32,37 °C; máximo 42,33 °C;
- B0018: média 31,09 °C; máximo 38,88 °C.

Isso demonstra que temperatura ambiente não substitui temperatura da célula. A temperatura deve ser registrada no protocolo de bancada. Não foi aplicada correção matemática da capacidade por temperatura, pois corrente, repouso, estado de carga e demais condições não foram controlados de forma suficiente para isolar um efeito causal.

### 3.8. EIS: Re e Rct

| Célula | Medições EIS | Inclinação Re (mΩ/100 descargas) | Inclinação Rct (mΩ/100 descargas) |
|---|---:|---:|---:|
| B0005 | 278 | +10,60 | +12,14 |
| B0006 | 278 | +10,70 | +15,82 |
| B0007 | 278 | +17,98 | +18,15 |
| B0018 | 53 | +3,15 | −0,20 |

As inclinações são regressões lineares simples contra uma referência de descarga atribuída pela ordem das operações. Em B0005–B0007, Re e Rct aumentam ao longo do ensaio. B0018 possui cobertura EIS muito menor e comportamento distinto.

A associação em nível entre resistência e capacidade é fortemente negativa em B0005–B0007, mas as correlações entre primeiras diferenças são pequenas ou inconsistentes:
- B0005: ΔRe ρ = +0,200; ΔRct ρ = −0,127;
- B0006: ΔRe ρ = +0,132; ΔRct ρ = −0,198;
- B0007: ΔRe ρ = +0,316; ΔRct ρ = +0,025;
- B0018: ΔRe ρ = +0,036; ΔRct ρ = −0,311.

As correlações em nível podem refletir tendências temporais comuns. As primeiras diferenças não sustentam uma relação uniforme entre variações de EIS e variações de capacidade. Além disso, o README não documenta o modelo/frequências usados para estimar Re/Rct, e os arquivos analisados não fornecem o vetor de frequências correspondente. EIS e resistência DC obtida por pulso também não são grandezas intercambiáveis.

**Decisão:** Re/Rct são indicadores complementares de diagnóstico; não calcular SoH_R com estes dados.

---

## 4. Análise de EOL

O README descreve EOL nominal como capacidade abaixo de 1,4 Ah (70% de 2 Ah). Para evitar declarar EOL a partir de um cruzamento isolado, a análise v2 distingue:
1. primeiro cruzamento do limiar;
2. primeira sequência de três descargas consecutivas abaixo do limiar;
3. início do último trecho abaixo do limiar que persiste até a última descarga observada.

| Célula | Limiar | Primeiro cruzamento | Início do trecho final sustentado | Comprimento do trecho final | SoH final Q₀ |
|---|---|---:|---:|---:|---:|
| B0005 | 70% de Q₀ | 162 | Não há | 0 | 71,38% |
| B0005 | 1,4 Ah | 125 | 125 | 44 | 71,38% |
| B0006 | 70% de Q₀ | 102 | 106 | 63 | 58,25% |
| B0006 | 1,4 Ah | 109 | 122 | 47 | 58,25% |
| B0007 | 70% de Q₀ | Não cruzou | Não há | 0 | 75,75% |
| B0007 | 1,4 Ah | Não cruzou | Não há | 0 | 75,75% |
| B0018 | 70% de Q₀ | Não cruzou | Não há | 0 | 72,29% |
| B0018 | 1,4 Ah | 97 | 123 | 10 | 72,29% |

Interpretação:
- **B0005:** cruzou transitoriamente 70% de Q₀ na descarga 162, mas voltou acima do limiar; terminou em 71,38%. Não há trecho final sustentado abaixo de 70% de Q₀. Já o limiar absoluto de 1,4 Ah foi ultrapassado e permaneceu abaixo nas últimas 44 descargas.
- **B0006:** apresenta degradação mais acentuada; o trecho final abaixo de 70% de Q₀ começa na descarga 106 e abaixo de 1,4 Ah começa na 122.
- **B0007:** não cruzou nenhum dos dois limiares no intervalo observado.
- **B0018:** não cruzou 70% de Q₀; cruzou 1,4 Ah na descarga 97, mas o trecho final contínuo abaixo começa na 123 e tem 10 descargas.

A regra de três descargas consecutivas é exploratória, não um padrão oficial NASA. O último trecho persistente é evidência mais forte de permanência dentro da janela observada, mas não transforma automaticamente o resultado em uma declaração oficial de EOL. O dataset pode terminar antes ou depois do comportamento de interesse, e os critérios relativo e absoluto não são equivalentes.

---

## 5. Sensibilidade à amostragem — versão corrigida

### 5.1. Correção metodológica

A primeira análise de sensibilidade podia perder descargas quando a subamostragem não preservava uma amostra abaixo de 2,7 V. A versão v2 corrige isso:
- localiza o instante de cruzamento de 2,7 V nos dados originais em resolução completa, com interpolação linear;
- integra os dados originais e reduzidos até o mesmo instante;
- interpola a corrente no ponto final comum;
- testa todas as fases da grade de subamostragem, mantendo sempre a primeira amostra;
- compara a integral reduzida com a integral de referência em resolução completa.

Assim, a análise mede erro numérico de integração sob redução de amostragem no mesmo intervalo temporal. **Não mede a reprodução exata do campo NASA**, que foi reconstruído por uma regra diferente: primeira amostra com V ≤ 2,7 V, inclusive e sem interpolação.

### 5.2. Resultados médios por fator de redução

Médias aritméticas simples das quatro células:

| Fator de redução | MAE médio (mAh) | RMSE médio (mAh) | Maior erro absoluto observado (mAh) | Cobertura |
|---:|---:|---:|---:|---:|
| 2 | 3,01 | 3,12 | 7,81 | 100% |
| 3 | 3,23 | 4,28 | 17,30 | 100% |
| 4 | 4,29 | 5,80 | 27,11 | 100% |
| 5 | 5,76 | 7,69 | 37,32 | 100% |

A cobertura de 100% indica que todos os ciclos e fases previstos foram avaliados; `n_validas` conta combinações ciclo–fase, não apenas ciclos únicos.

O erro relativo absoluto mediano por célula/fator ficou aproximadamente entre 0,17% e 0,35%. Apesar do erro médio baixo, o pior caso cresce de forma importante com a redução da amostragem.

### 5.3. Implicação para a plataforma embarcada

O fator 2 é um candidato razoável para um próximo experimento de bancada, pois apresentou o menor erro entre as opções avaliadas. Entretanto, não se deve converter diretamente esse resultado em uma taxa de amostragem de firmware. A decisão precisa considerar:
- dinâmica dos sinais e resolução temporal no joelho de tensão;
- largura de banda e ruído dos sensores;
- filtragem analógica/digital;
- precisão do relógio e sincronismo entre canais;
- capacidade de processamento e memória do microcontrolador;
- consumo energético e requisitos de telemetria;
- erro de capacidade tolerável no sistema final.

A validação deve ser repetida com a cadeia real de aquisição e com diferentes correntes, temperaturas e células.

---

## 6. Limitações gerais

1. **Amostra limitada:** quatro células, com protocolo e condições específicas; não representa toda a variabilidade de química, fabricante, formato ou uso.
2. **Temperatura:** ambiente constante em 24 °C, mas temperatura da célula varia durante a descarga; não há desenho experimental para isolar efeito térmico.
3. **Corrente:** descargas NASA a 2 A; não se demonstrou generalização para outras taxas.
4. **Capacity:** regra de cálculo reproduzida empiricamente, sem código original NASA; há diferença de definição entre o campo NASA e integração com cruzamento interpolado.
5. **Q_ref:** Q₀ é operacional e reprodutível, mas depende de uma única descarga inicial; Q₃/Q₅ são apenas análises de sensibilidade e já incorporam declínio inicial.
6. **EOL:** cruzamentos dependem da referência e do limiar; persistência foi analisada dentro da janela observada e a regra de três descargas é exploratória.
7. **EIS:** método de obtenção de Re/Rct não documentado; ausência de vetor de frequência; B0018 possui cobertura muito menor; associação EIS–descarga é convencional.
8. **Correlação:** associações entre intervalos, temperatura, capacidade e EIS não estabelecem causalidade.
9. **Amostragem:** a sensibilidade v2 avalia integração numérica em dados NASA já adquiridos, não ruído, aliasing, filtros nem limitações de sensores reais.
10. **Bibliografia:** a síntese temática está organizada, mas a conferência integral dos PDFs com páginas e citações diretas permanece pendente.

---

## 7. Recomendações para continuidade

### Prioridade 1 — protocolo experimental de capacidade
Definir um procedimento de referência para bancada:
- descarga CC com corrente especificada;
- limite de tensão fixo e cruzamento interpolado;
- temperatura da célula medida e faixa de aceitação definida;
- repouso prévio e posterior documentado;
- aquisição sincronizada de corrente, tensão, temperatura e tempo;
- calibração e verificação de offset do sensor de corrente;
- repetição do ensaio para estimar repetibilidade;
- Q_ref obtida pelo mesmo protocolo da capacidade atual.

### Prioridade 2 — validação da aquisição
Usar fator 2 apenas como hipótese inicial e repetir a comparação com a eletrônica, sensores e firmware reais. Avaliar o erro de capacidade em função da frequência de amostragem, ruído e filtragem.

### Prioridade 3 — investigar temperatura e repouso
Separar experimentalmente tempo de repouso, duração de carga e temperatura. Não usar o intervalo entre descargas como sinônimo de repouso.

### Prioridade 4 — caracterização complementar de resistência
Se a bancada permitir, executar ensaios de pulso DC com SOC, temperatura, amplitude e duração definidos. Tratar esse resultado como resistência DC, não como EIS. Para EIS, documentar instrumento, faixa de frequência, amplitude, SOC, temperatura e método de ajuste.

### Prioridade 5 — estimador online somente após baseline
Primeiro consolidar a referência de capacidade e sua incerteza. Só então avaliar se características de tensão, corrente, temperatura ou parâmetros de ECM justificam um estimador online de SoH. Qualquer EKF/ML deve demonstrar ganho sobre o baseline e validação fora das condições de treinamento.

---

## 8. Conclusões

A revisão bibliográfica e a auditoria apontam para uma definição de SoH baseada em capacidade como escolha mais defensável para a etapa atual do projeto. O indicador é transparente, reproduzível e compatível com o objetivo de acompanhar envelhecimento por célula. A capacidade nominal deve ser mantida para comparações com especificações e EOL absoluto, enquanto Q₀ deve ser a referência primária para a perda relativa individual.

A auditoria reproduz o campo NASA `Capacity` com erro inferior a 5×10⁻⁵ Ah em 636 descargas, mas deixa explícito que o algoritmo de integração foi inferido. A análise corrigida de amostragem mostra que a redução por fator 2 preserva boa aproximação numérica neste conjunto, ainda que não determine sozinha a taxa apropriada ao hardware.

Os resultados de EIS são informativos como tendência, mas insuficientes para definir um segundo indicador de SoH. A análise de EOL também exige cautela: B0005, por exemplo, cruza transitoriamente 70% de Q₀ e termina acima desse limiar. B0006 apresenta perda sustentada, enquanto B0007 e B0018 não cruzam 70% de Q₀ no intervalo observado.

Portanto, o produto desta etapa é uma **referência offline de SoH por capacidade, acompanhada de auditoria e limitações explícitas**. A próxima evolução tecnicamente prioritária é validar um protocolo de capacidade na bancada e caracterizar a incerteza da cadeia de aquisição, antes de aumentar a complexidade do estimador.

---

## 9. Referências

- BERECIBAR, M. et al. Critical review of state of health estimation methods of Li-ion batteries for real applications. *Renewable and Sustainable Energy Reviews*, v. 56, p. 572–587, 2016. DOI: [10.1016/j.rser.2015.11.042](https://doi.org/10.1016/j.rser.2015.11.042).
- HU, X.; LI, S.; PENG, H. A comparative study of equivalent circuit models for Li-ion batteries. *Journal of Power Sources*, v. 198, p. 359–367, 2012. DOI: [10.1016/j.jpowsour.2011.10.013](https://doi.org/10.1016/j.jpowsour.2011.10.013).
- NASA PROGNOSTICS CENTER OF EXCELLENCE. *Battery Data Set*. README do conjunto NASA PCoE, disponível em `02_data/NASA/README.md`. [NASA PCoE / DASHlink](https://c3.ndc.nasa.gov/dashlink/resources/133/).
- PLETT, G. L. Extended Kalman filtering for battery management systems of LiPB-based HEV battery packs: Parts 1–3. *Journal of Power Sources*, v. 134, n. 2, p. 252–292, 2004. DOI: [Part 1](https://doi.org/10.1016/j.jpowsour.2004.02.031), [Part 2](https://doi.org/10.1016/j.jpowsour.2004.02.032), [Part 3](https://doi.org/10.1016/j.jpowsour.2004.02.033).
- SU, L.; XU, Y.; DONG, Z. State-of-health estimation of lithium-ion batteries: A comprehensive literature review from cell to pack levels. *Energy Conversion and Economics*, v. 5, n. 4, p. 224–242, 2024. DOI: [10.1049/enc2.12125](https://doi.org/10.1049/enc2.12125).
- XING, Y. et al. State of charge estimation of lithium-ion batteries using the open-circuit voltage at various ambient temperatures. *Applied Energy*, v. 113, p. 106–115, 2014. DOI: [10.1016/j.apenergy.2013.07.008](https://doi.org/10.1016/j.apenergy.2013.07.008).

---

## 10. Arquivos de apoio e reprodutibilidade

### Documentação
- `01_analise_bibliografica.md`: análise bibliográfica crítica.
- `02_auditoria_nasa.md`: auditoria detalhada do dataset.
- `03_matriz_bibliografica.md`: matriz de referências e contribuição.
- `04_pendencias_e_plano.md`: pendências e plano de continuidade.
- `referencias.bib`: metadados bibliográficos.

### Notebooks
- `03_models/soh/modelagem-soh.ipynb`: série histórica offline de SoH por capacidade.
- `03_models/soh/investigacoes-soh.ipynb`: investigações complementares, incluindo sensibilidade v2.

### Resultados principais
- `10_results/soh/resumo_soh_por_celula.csv`
- `10_results/soh/sensibilidade_qref.csv`
- `10_results/soh/resumo_resistencia_eis.csv`
- `10_results/soh/investigacoes/estabilidade_qref_primeiras5.csv`
- `10_results/soh/investigacoes/resumo_associacao_intervalo_deltaQ.csv`
- `10_results/soh/investigacoes/correlacao_exploratoria_eis_capacidade.csv`
- `10_results/soh/investigacoes/resumo_sensibilidade_amostragem_v2.csv`
- `10_results/soh/investigacoes/cruzamentos_eol_v2.csv`
- `10_results/soh/investigacoes/manifesto_execucao_v2.json`

### Auditoria de origem
- `00_docs/auditoria_nasa/notas/`: inventário, capacidade, impedância, consistência e recomendação de SoH.
- `02_data/NASA/README.md`: descrição do protocolo e dos campos do dataset.

A execução v2 registrada no manifesto utiliza Python 3.15.0, NumPy 2.5.5, pandas 3.1.2, Matplotlib 3.11.2 e SciPy 1.18.1. O manifesto registra 636 descargas e 887 medições EIS.
