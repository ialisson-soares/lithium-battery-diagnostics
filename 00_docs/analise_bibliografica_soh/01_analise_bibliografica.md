# 1. Análise bibliográfica crítica — State of Health (SoH)

## 1.1. O que significa SoH e por que não há uma definição única

O State of Health (SoH) representa a condição de saúde de uma bateria em relação a uma condição de referência. Entretanto, SoH não é uma variável física única, diretamente mensurável e universalmente definida. É um **indicador construído a partir de grandezas observáveis**, cuja interpretação depende do objetivo, do nível do sistema (célula, módulo ou pack), do protocolo de ensaio e da referência escolhida.

A revisão de Berecibar et al. (2016) evidencia que métodos de monitoramento de SoH podem ser agrupados em técnicas experimentais e modelos adaptativos, e que a seleção deve considerar aplicação real, precisão, robustez e viabilidade em BMS. Su, Xu e Dong (2024) atualizam essa visão e organizam definições e métodos por nível hierárquico (célula, módulo e pack), destacando três índices recorrentes: capacidade, resistência e energia.

A consequência para este projeto é importante: qualquer valor de SoH precisa declarar **qual índice está sendo usado**, **qual é a referência**, **como a grandeza foi medida** e **sob quais condições**. Dizer apenas que uma bateria possui “SoH de 80%” é insuficiente para reprodução técnica.

## 1.2. Índices de saúde

### A. SoH baseado em capacidade

A capacidade é a quantidade de carga elétrica que pode ser retirada da bateria entre estados de carga e descarga definidos por um protocolo. Para uma célula, a forma operacional mais comum é:

```math
SoH_Q(k)=\frac{Q(k)}{Q_{ref}}\times100\%
```

- `Q(k)`: capacidade medida no ciclo ou ensaio atual;
- `Q_ref`: capacidade da mesma célula em uma condição de referência;
- `k`: índice do ciclo/ensaio.

**Vantagens:** interpretação física direta; associação clara com perda de autonomia/energia disponível; possibilidade de obter um valor de referência por descarga controlada e integração de corrente; adequado para caracterizar envelhecimento em datasets de ciclagem.

**Limitações:** a medição requer um intervalo de carga/descarga suficientemente conhecido e costuma ser lenta; o resultado depende da corrente, temperatura, limites de tensão, repouso, taxa de amostragem e critério de integração. Uma capacidade medida sob 2 A e 24 °C não deve ser tratada como uma capacidade universal independente das condições.

**Implicação para o TCC:** é o índice mais apropriado para a demonstração offline de envelhecimento proposta em PF1 e para a referência experimental futura, desde que o protocolo seja controlado e documentado.

### B. SoH baseado em resistência

O envelhecimento pode elevar a resistência interna e alterar a resposta dinâmica da célula. Uma definição normalizada possível é:

```math
SoH_R=\frac{R_{EOL}-R(k)}{R_{EOL}-R_{init}}\times100\%
```

Essa expressão atribui 100% à resistência inicial e 0% à resistência de fim de vida. Ela é apenas uma convenção possível; outras publicações usam razões ou indicadores de crescimento de resistência. A fórmula precisa ser acompanhada da definição de `R_init`, `R_EOL`, frequência, temperatura, estado de carga e método de medição.

**Vantagens:** ensaios por pulso podem ser mais rápidos que uma descarga completa; resistência e impedância fornecem informação sobre processos internos e resposta de potência.

**Limitações:** “resistência interna” não é um único valor independente do método. A resistência DC obtida por pulso, a resistência ôhmica de alta frequência e parâmetros estimados por EIS não são intercambiáveis. Os resultados dependem de SOC, temperatura, amplitude/duração do pulso, janela de frequência e modelo equivalente. A relação entre resistência e perda de capacidade não é universal nem necessariamente linear.

**Implicação para o TCC:** utilizar resistência/impedância como variável complementar de diagnóstico e análise de tendência, sem convertê-la automaticamente no indicador principal de SoH.

### C. SoH baseado em energia

O índice energético considera a energia efetivamente entregue em um protocolo:

```math
SoH_E=\frac{E(k)}{E_{ref}}\times100\%, \qquad
E=\int V(t)I_{out}(t)\,dt
```

A energia leva em conta simultaneamente a carga entregue e a tensão ao longo da descarga. É potencialmente mais próxima da energia útil disponível para a aplicação, mas depende ainda mais do perfil de corrente, limites de tensão e condições operacionais. Capacidade e energia não devem ser tratadas como sinônimos.

**Implicação para o TCC:** não adotar como indicador principal nesta etapa, pois o objetivo e os dados de referência disponíveis estão estruturados em torno da capacidade. Pode ser registrada como extensão futura.

## 1.3. Famílias de métodos de estimação

A literatura consultada permite organizar as abordagens em quatro famílias. A classificação é útil para não confundir o índice de saúde (o que se estima) com o algoritmo (como se estima).

| Família | Princípio | Dados/ensaios típicos | Pontos fortes | Limitações para o projeto |
|---|---|---|---|---|
| Medição direta/experimental | Mede capacidade, resistência ou energia em ensaio de referência | Ciclagem CC, pulso de corrente, EIS | Referência física e interpretação clara | Pode exigir tempo, instrumentação e condições controladas; não é necessariamente online |
| Baseada em modelo | Relaciona estados/parâmetros de um modelo elétrico ou eletroquímico a indicadores de degradação | ECM, modelos eletroquímicos, resposta a corrente/tensão | Permite estimativa durante operação e interpretação física | Identificação, observabilidade, parâmetros variáveis e complexidade |
| Orientada a dados | Extrai características de sinais e aprende relação com rótulos de saúde | Curvas V–Q, IC/DV, temperatura, EIS, históricos de ciclo | Pode explorar sinais parciais e relações não lineares | Exige dados representativos e rótulos confiáveis; risco de sobreajuste e baixa generalização |
| Híbrida | Combina restrições/modelos físicos e métodos orientados a dados | ECM + regressão, modelo eletroquímico + ML, filtros com parâmetros adaptativos | Pode equilibrar interpretabilidade e flexibilidade | Maior complexidade de projeto e validação |

### Medição direta

É a abordagem de referência para obter rótulos de capacidade e resistência. A capacidade é obtida por integração de corrente em ensaio de descarga; a resistência pode ser medida por pulso ou EIS. Su et al. (2024) destacam o uso de medições diretas como referência para avaliar métodos estimadores. No projeto, o campo `Capacity` do NASA será tratado como rótulo do dataset, não como uma estimativa online desenvolvida por nós.

### Métodos baseados em modelo e filtros

Os trabalhos de Plett (2004, Parts 1–3) são fundamentais para a arquitetura de BMS baseada em EKF. A série discute requisitos de estimação de SoC, capacidade fade e power fade, modelagem/identificação de células e estimação de estados e parâmetros. A contribuição é relevante para compreender como características variáveis com o envelhecimento podem ser acompanhadas por filtros.

Entretanto, Plett não deve ser citado como se definisse a fórmula operacional de SoH adotada neste TCC. O foco da série é a estrutura de estimação de estados/parâmetros em BMS, incluindo SoC e parâmetros associados a envelhecimento. Para o escopo atual, a aplicação de EKF permanece associada principalmente à frente de SoC; não há necessidade de implementar um estimador online de SoH em PF1.

Hu, Li e Peng (2012) comparam modelos de circuito equivalente para baterias Li-ion. O trabalho sustenta a escolha e o entendimento de modelos equivalentes para representar a dinâmica tensão-corrente, mas seu objeto principal é modelagem elétrica, não uma definição de SoH. Sua relevância para SoH é indireta: modelos ECM podem fornecer parâmetros ou resíduos que, em outros métodos, são usados como características de saúde.

### Métodos orientados a dados e características

Berecibar et al. (2016) revisam técnicas experimentais e modelos adaptativos para aplicações reais, discutindo vantagens, limitações, precisão e requisitos de uso em BMS. A revisão aponta famílias como análise de curvas, modelos adaptativos, redes neurais, lógica fuzzy e técnicas de detecção de falhas. O ponto crítico para este projeto é que uma característica correlacionada com envelhecimento não é automaticamente um rótulo de SoH: a relação precisa ser validada em condições e células representativas.

Su et al. (2024) ampliam a taxonomia ao comparar métodos diretos, baseados em modelo, orientados a dados e híbridos, considerando célula, módulo e pack. A revisão reforça que definições e características adequadas para uma célula não são necessariamente suficientes para um pack, em que desequilíbrio e heterogeneidade entre células tornam-se relevantes. Isso delimita o alcance do presente trabalho: a análise NASA é por célula individual, não uma validação de SoH de pack.

## 1.4. O nível de análise altera a definição

- **Célula:** pode-se comparar a capacidade atual com a capacidade inicial da própria célula, ou acompanhar resistência em condições definidas.
- **Módulo:** entram em jogo topologia série/paralelo, dispersão entre células, desequilíbrio de SOC e envelhecimento não uniforme.
- **Pack:** o indicador precisa refletir a capacidade/energia utilizável do conjunto e suas limitações operacionais; uma média simples dos SoH das células pode não representar o desempenho do pack.

A revisão de Su et al. (2024) destaca explicitamente essa diferença entre níveis hierárquicos. Como o conjunto NASA usado aqui contém quatro células ensaiadas individualmente, a fórmula proposta é uma definição **em nível de célula**. Não se deve extrapolá-la diretamente para um pack sem tratar topologia e dispersão entre células.

## 1.5. Referência: capacidade inicial medida ou capacidade nominal?

Duas normalizações comuns respondem a perguntas diferentes:

```math
SoH_{Q,init}(k)=\frac{Q(k)}{Q_{0,medida}}\times100\%
```

```math
SoH_{Q,nom}(k)=\frac{Q(k)}{Q_{nominal}}\times100\%
```

A primeira normaliza o envelhecimento em relação à condição inicial real da célula. A segunda compara com a especificação nominal do fabricante ou do ensaio. Não são equivalentes quando a capacidade inicial real difere do nominal.

No NASA, a capacidade do primeiro ciclo varia de 1,8550 Ah a 2,0353 Ah, enquanto o valor nominal documentado é 2 Ah. Assim, normalizar todas as células por 2 Ah faz com que algumas iniciem abaixo ou acima de 100%, misturando variabilidade inicial entre células com envelhecimento. Para medir a perda relativa de cada célula ao longo dos ciclos, recomenda-se `Q_ref = Q0 medida`. Para comparar com o critério histórico de EOL de 1,4 Ah (70% de 2 Ah), deve-se apresentar também a normalização nominal, deixando claro que ela responde a uma pergunta distinta.

Uma alternativa mais robusta para reduzir ruído de uma única descarga é definir `Q_ref` como média das primeiras `n` descargas válidas, após verificar estabilidade e protocolo. A auditoria atual ainda não testou essa alternativa; portanto, a recomendação imediata é usar a primeira capacidade válida como baseline reprodutível e incluir a média das primeiras descargas como análise de sensibilidade.

## 1.6. Escolha metodológica para o TCC

**Decisão recomendada:**
1. Indicador principal: `SoH_Q`, baseado em capacidade.
2. Referência: capacidade inicial medida da própria célula, obtida sob o mesmo protocolo.
3. NASA: usar `Capacity` como rótulo de capacidade nas análises offline e documentar que a regra de cálculo foi inferida por reprodução dos dados.
4. Bancada: medir capacidade por integração trapezoidal da corrente de descarga, com limite de tensão fixo e cruzamento interpolado no limite; registrar temperatura, corrente, tensão, tempo e condições de repouso.
5. Indicador complementar: resistência/impedância, sempre identificando método, frequência ou duração do pulso e SOC/temperatura.
6. Não implementar nesta etapa um estimador complexo ou online de SoH. Isso preserva o escopo reduzido de PF1 definido na proposta do projeto.

## 1.7. Síntese crítica

A revisão bibliográfica sustenta que SoH é uma construção operacional e que capacidade, resistência e energia descrevem dimensões diferentes da saúde da bateria. Para uma demonstração de envelhecimento em célula individual, capacidade é o indicador mais direto e mais fácil de rastrear até o ensaio. Resistência pode agregar informação complementar, mas depende fortemente do método de medição. Os métodos baseados em modelo, dados e híbridos são relevantes para evolução futura, mas precisam de rótulos e protocolos consistentes.

A combinação mais coerente com o escopo do projeto é, portanto, uma referência experimental de capacidade, normalizada pela capacidade inicial medida, com análise de resistência como evidência complementar. Essa escolha não afirma que capacidade seja a única definição possível de SoH; afirma que é a definição mais adequada ao objetivo, aos dados e à capacidade de validação atualmente disponíveis.

## 1.8. Referências principais

- Berecibar et al. (2016), revisão crítica de métodos de SoH para aplicações reais. DOI: [10.1016/j.rser.2015.11.042](https://doi.org/10.1016/j.rser.2015.11.042).
- Su, Xu e Dong (2024), revisão de definições e métodos do nível de célula ao pack. DOI: [10.1049/enc2.12125](https://doi.org/10.1049/enc2.12125).
- Plett (2004), série de três artigos sobre EKF em BMS, incluindo modelagem, identificação, estimação de estados e parâmetros. DOIs: [Part 1](https://doi.org/10.1016/j.jpowsour.2004.02.031), [Part 2](https://doi.org/10.1016/j.jpowsour.2004.02.032), [Part 3](https://doi.org/10.1016/j.jpowsour.2004.02.033).
- Hu, Li e Peng (2012), comparação de modelos de circuito equivalente. DOI: [10.1016/j.jpowsour.2011.10.013].
- Xing et al. (2014), estimação de SoC por OCV em diferentes temperaturas; referência de contexto para SoC/OCV, não uma publicação central de SoH. DOI: [10.1016/j.apenergy.2013.07.008].
