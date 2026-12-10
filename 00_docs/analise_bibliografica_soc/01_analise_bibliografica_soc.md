# Análise bibliográfica crítica — SoC

**Projeto:** Monitoramento, Estimação de Estado e Diagnóstico de Baterias Li-ion em Sistemas Embarcados Conectados  
**Base documental:** PDFs versionados em `01_literature/`  
**Data da análise:** dezembro de 2026

## 1. Delimitação

A estimação de SoC é um problema de estimação de estado: a fração de carga disponível não é observada diretamente durante a operação. A escolha do método depende da disponibilidade de corrente, tensão, temperatura, de uma referência inicial e de um modelo suficientemente representativo da célula.

Para este projeto, as referências mais diretamente pertinentes são a série de Gregory L. Plett (2004), Hu, Li e Peng (2012) e Xing et al. (2014). Berecibar et al. (2016) e Su, Xu e Dong (2024) tratam principalmente de SoH; podem contextualizar o BMS, mas não devem ser citados como fundamento principal do estimador de SoC.

## 2. Análise das referências

### 2.1 Plett (2004), Part 1 — fundamentos do EKF para BMS

**Título:** *Extended Kalman filtering for battery management systems of LiPB-based HEV battery packs: Part 1. Background*.  
**Periódico:** Journal of Power Sources, 134(2), 252–261.  
**DOI:** [10.1016/j.jpowsour.2004.02.031](https://doi.org/10.1016/j.jpowsour.2004.02.031).

É a referência conceitual para introduzir estimação por filtro de Kalman estendido no contexto de BMS. Fundamenta por que estados internos, como SoC, precisam ser estimados a partir de grandezas medidas e de um modelo dinâmico. Ajuda a relacionar requisitos do BMS, modelo da bateria, incerteza e estimação.

**Uso no projeto:** introdução à arquitetura de estimação; motivação para combinar a dinâmica elétrica com medições de tensão e corrente.

**Limite:** não deve ser usada isoladamente para justificar os valores numéricos de covariância, ruído ou parâmetros escolhidos no notebook. Esses valores precisam de identificação e validação com os dados e sensores efetivamente utilizados.

### 2.2 Plett (2004), Part 2 — modelagem e identificação

**Título:** *Extended Kalman filtering for battery management systems of LiPB-based HEV battery packs: Part 2. Modeling and identification*.  
**Periódico:** Journal of Power Sources, 134(2), 262–276.  
**DOI:** [10.1016/j.jpowsour.2004.02.032](https://doi.org/10.1016/j.jpowsour.2004.02.032).

É a referência central para a representação da célula por modelo elétrico e para a identificação dos parâmetros utilizados pelo estimador. A conexão entre modelo equivalente, parâmetros dinâmicos e estado estimado é direta: um EKF só pode corrigir o SoC de maneira confiável se a equação de tensão reproduzir adequadamente o comportamento da célula na faixa de operação.

**Uso no projeto:** fundamentar o modelo de Thévenin de 1RC, a discretização do ramo de polarização e a identificação de (R_0), (R_1) e (	au=R_1C_1).

**Limite:** um ajuste com erro baixo no conjunto de identificação não demonstra capacidade de generalização. A identificação deve ser seguida por validação em perfis independentes, com restrições físicas e análise de identificabilidade.

### 2.3 Plett (2004), Part 3 — estimação de estados e parâmetros

**Título:** *Extended Kalman filtering for battery management systems of LiPB-based HEV battery packs: Part 3. State and parameter estimation*.  
**Periódico:** Journal of Power Sources, 134(2), 277–292.  
**DOI:** [10.1016/j.jpowsour.2004.02.033](https://doi.org/10.1016/j.jpowsour.2004.02.033).

É a referência mais diretamente ligada à implementação e avaliação de estimação de estados e parâmetros. Sustenta a formulação do EKF e a necessidade de tratar conjuntamente o estado estimado, o modelo de tensão e os parâmetros que podem variar.

**Uso no projeto:** formulação do EKF para o vetor de estado ([SoC,V_1]), atualização por tensão, propagação por corrente e discussão de estimação adaptativa.

**Limite:** a aplicação do EKF não garante melhoria sobre Coulomb Counting. A observabilidade do SoC depende da inclinação da curva OCV–SoC; no platô de uma célula LiFePO₄, a tensão pode conter pouca informação para corrigir o estado. Histerese e erro de modelo podem fazer o filtro convergir para um valor incorreto.

### 2.4 Hu, Li e Peng (2012) — comparação de modelos equivalentes

**Título:** *A comparative study of equivalent circuit models for Li-ion batteries*.  
**Periódico:** Journal of Power Sources, 198, 359–367.  
**DOI:** [10.1016/j.jpowsour.2011.10.013](https://doi.org/10.1016/j.jpowsour.2011.10.013).

Compara doze modelos equivalentes, com parâmetros identificados em dados de duas químicas e três temperaturas, e avalia complexidade, precisão e robustez, inclusive em dados de outras células da mesma química. O artigo é especialmente relevante porque avalia generalização entre células e perfis dinâmicos, não apenas erro de ajuste. Isso reforça a necessidade de validação DST → US06/FUDS sem reajuste no nosso notebook. A decisão entre Rint, 1RC e estruturas mais complexas deve considerar química, temperatura, faixa de SoC e protocolo.

**Uso no projeto:** fundamentar a comparação entre modelo puramente ôhmico e modelo de Thévenin com um ramo RC.

**Limite:** não é uma referência de EKF por si só e não demonstra que um 1RC com parâmetros constantes seja suficiente para todos os perfis dinâmicos.

### 2.5 Xing et al. (2014) — OCV–SoC e temperatura

**Título:** *State of charge estimation of lithium-ion batteries using the open-circuit voltage at various ambient temperatures*.  
**Periódico:** Applied Energy, 113, 106–115.  
**DOI:** [10.1016/j.apenergy.2013.07.008](https://doi.org/10.1016/j.apenergy.2013.07.008).

A referência estabelece uma tabela OCV–SoC–temperatura e propõe um modelo dependente da temperatura; o estudo usa UKF para ajustar parâmetros diante de incertezas e avalia a abordagem sob cargas dinâmicas e diferentes SoC iniciais. É particularmente útil para demonstrar que a curva OCV não deve ser tratada como independente da temperatura. Importante: o artigo usa UKF, não EKF, portanto não é a referência principal para a implementação do EKF do projeto.

**Uso no projeto:** fundamentar a caracterização OCV–SoC e a dependência térmica; justificar que tensão terminal sob carga não é equivalente a OCV.

**Limite:** a curva OCV não deve ser tratada como uma função universal e sem histerese. A média entre trajetórias de carga e descarga pode ocultar uma diferença sistemática que afeta diretamente o EKF.

### 2.6 Berecibar et al. (2016) — revisão de SoH

**Título:** *Critical review of state of health estimation methods of Li-ion batteries for real applications*.

O foco é SoH, não a estimação de SoC. Pode ser citado na introdução geral sobre BMS e coexistência de estimadores de estado e saúde, mas não como fonte primária para o algoritmo CC ou EKF.

### 2.7 Su, Xu e Dong (2024) — revisão de SoH

**Título:** *State-of-health estimation of lithium-ion batteries: A comprehensive literature review from cell to pack levels*.

Também é uma referência de SoH. Sua contribuição para a seção de SoC é contextual, e não metodológica.

## 3. Síntese crítica para o projeto

A série de Plett fornece a espinha dorsal metodológica: modelo dinâmico, identificação e EKF. Hu et al. ajuda a justificar a ordem do modelo elétrico. Xing et al. fundamenta a construção e as limitações da curva OCV–SoC.

Essas fontes, em conjunto, não autorizam assumir que:
- a curva OCV média de carga e descarga representa adequadamente a histerese;
- parâmetros ajustados em DST serão transferíveis a US06 e FUDS;
- um EKF necessariamente supera o Coulomb Counting;
- a referência de SoC obtida por integração da mesma corrente e capacidade é uma verdade independente;
- uma constante de tempo escolhida no mínimo de uma curva de erro é identificável, mesmo quando a função objetivo é quase plana.

Essas ressalvas são centrais para interpretar a execução CALCE e orientam a investigação complementar.

## 4. Conclusão

O conjunto bibliográfico é suficiente para fundamentar a arquitetura preliminar CC + modelo equivalente + EKF, mas precisa ser complementado por estudos específicos sobre histerese de LiFePO₄, identificabilidade de parâmetros em perfis dinâmicos e validação independente de SoC. A escolha do 1RC e a configuração do EKF devem permanecer provisórias até que a validação cruzada sustente sua transferência entre perfis.
