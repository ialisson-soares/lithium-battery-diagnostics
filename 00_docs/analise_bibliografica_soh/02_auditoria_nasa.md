# 2. Auditoria do NASA Battery Aging Dataset

## 2.1. Fonte, escopo e rastreabilidade

**Fonte:** NASA Prognostics Center of Excellence (PCoE), *Battery Data Set*, quatro arquivos MATLAB disponibilizados no repositório em `02_data/NASA/`:
- `B0005.mat`
- `B0006.mat`
- `B0007.mat`
- `B0018.mat`

A descrição original está em [02_data/NASA/README.md](../../02_data/NASA/README.md). A auditoria computacional e os relatórios originais estão em [00_docs/auditoria_nasa/](../auditoria_nasa/).

O ensaio contém operações de carga, descarga e impedância em temperatura ambiente. O README documenta carga CC a 1,5 A até 4,2 V seguida de CV até 20 mA; descarga CC a 2 A com cortes de 2,7 V (B0005), 2,5 V (B0006), 2,2 V (B0007) e 2,5 V (B0018); e varredura EIS de 0,1 Hz a 5 kHz. O critério nominal de EOL descrito é redução de 30% da capacidade nominal, de 2 Ah para 1,4 Ah.

**Limite importante:** o README descreve o campo `Capacity` como capacidade para descarga até 2,7 V, mas não publica o código ou todos os detalhes numéricos usados para calculá-lo. A regra de integração descrita abaixo é uma inferência reproduzida a partir dos arquivos, não uma especificação explícita do algoritmo original da NASA.

## 2.2. Estrutura dos arquivos MATLAB

Cada arquivo contém uma variável raiz correspondente à célula, com um campo `cycle` (vetor de operações). Cada operação contém:
- `type`: `charge`, `discharge` ou `impedance`;
- `ambient_temperature`: temperatura ambiente;
- `time`: date vector MATLAB `[ano, mês, dia, hora, minuto, segundo]` do início da operação;
- `data`: struct com os sinais e parâmetros específicos do tipo de operação.

O campo `time` **não é o vetor de amostras**. O tempo de cada amostra está em `data.Time`, em segundos.

| Tipo | Principais campos em `data` |
|---|---|
| Carga | `Voltage_measured`, `Current_measured`, `Temperature_measured`, `Current_charge`, `Voltage_charge`, `Time` |
| Descarga | `Voltage_measured`, `Current_measured`, `Temperature_measured`, `Current_load`, `Voltage_load`, `Time`, `Capacity` |
| Impedância | `Sense_current`, `Battery_current`, `Current_ratio`, `Battery_impedance`, `Rectified_Impedance`, `Re`, `Rct` |

`Capacity` é escalar e aparece apenas em descargas. `Re` e `Rct` aparecem apenas em operações de impedância.

## 2.3. Inventário das operações

| Indicador | B0005 | B0006 | B0007 | B0018 |
|---|---:|---:|---:|---:|
| Operações totais | 616 | 616 | 616 | 319 |
| Cargas | 170 | 170 | 170 | 134 |
| Descargas | 168 | 168 | 168 | 132 |
| Impedâncias | 278 | 278 | 278 | 53 |
| Temperatura ambiente observada | 24 °C | 24 °C | 24 °C | 24 °C |
| Cargas com duração < 600 s | 1 | 1 | 1 | 0 |

O índice da operação no vetor `cycle` não equivale ao número do ciclo de descarga. Para esta auditoria, `ciclo_desc` é a contagem sequencial das operações do tipo `discharge`. Trata-se de convenção de análise, pois o arquivo não fornece um campo explícito de número de ciclo.

A sequência é majoritariamente carga–descarga, com pares de cargas consecutivas em alguns pontos e sem pares de descargas consecutivas. B0005, B0006 e B0007 têm calendários idênticos; B0018 possui calendário próprio. A temperatura ambiente registrada é 24 °C em todas as operações.

## 2.4. Auditoria do campo Capacity

### Definição documental e reconstrução empírica

O README original descreve `Capacity` como capacidade em Ah para descarga até 2,7 V. A auditoria testou a integração trapezoidal de `Current_measured`:

```math
Q_{int}=\frac{1}{3600}\sum_{k=1}^{N-1}
\frac{|I_k|+|I_{k+1}|}{2}(t_{k+1}-t_k)
```

com corrente em ampères e tempo em segundos.

A reconstrução que reproduz o campo NASA é integrar desde a primeira amostra até a **primeira amostra com `Voltage_measured ≤ 2,7 V`, inclusive e sem interpolar o cruzamento**. O resíduo máximo observado foi inferior a `5×10⁻⁵ Ah` em todas as 636 descargas.

| Célula | Descargas | Corte físico documentado | Erro máximo da réplica até 2,7 V |
|---|---:|---:|---:|
| B0005 | 168 | 2,7 V | 3,8×10⁻⁵ Ah |
| B0006 | 168 | 2,5 V | 1,9×10⁻⁵ Ah |
| B0007 | 168 | 2,2 V | 1,4×10⁻⁵ Ah |
| B0018 | 132 | 2,5 V | 4,8×10⁻⁵ Ah |

A reconstrução é consistente também para as células cuja descarga prossegue abaixo de 2,7 V: o campo `Capacity` representa o trecho até o limite comum de 2,7 V, não necessariamente toda a descarga física registrada até o corte próprio de cada célula.

### Por que a integração da descarga completa difere?

| Erro relativo médio da integração completa vs. Capacity NASA | B0005 | B0006 | B0007 | B0018 |
|---|---:|---:|---:|---:|
| Erro médio (%) | 0,21 | 0,94 | 1,33 | 0,90 |

A integração completa inclui:
1. a carga entregue abaixo de 2,7 V nas células cujo corte é menor;
2. a cauda pós-desconexão, na qual a corrente se aproxima de zero e a integração trapezoidal pode contabilizar uma rampa entre a última amostra sob carga e a primeira amostra após desconexão.

A diferença cresce principalmente em B0006, B0007 e B0018 por causa do trecho abaixo de 2,7 V. Em B0005, cujo corte nominal é 2,7 V, a diferença residual é explicada em grande parte pela rampa trapezoidal na desconexão. Isso é uma diferença de definição e discretização, não evidência de erro no campo NASA.

A interpolação linear do cruzamento em 2,7 V fornece uma capacidade aproximadamente 3,3–3,5 mAh menor, em média, que a regra empírica da primeira amostra abaixo do limite. Esse efeito é pequeno (~0,2%), mas deve ser considerado ao definir um procedimento próprio de medição.

## 2.5. Capacidade inicial e normalização de SoH

A capacidade do primeiro ciclo difere entre as células:

| Célula | Q₀ medida (Ah) | SoH inicial relativo a 2 Ah |
|---|---:|---:|
| B0005 | 1,8565 | 92,8% |
| B0006 | 2,0353 | 101,8% |
| B0007 | 1,8911 | 94,6% |
| B0018 | 1,8550 | 92,8% |

Essa diferença demonstra por que a capacidade nominal de 2 Ah não deve ser usada como única referência para avaliar a perda relativa de cada célula. Com `Q_ref = Q₀ medida`, todas iniciam em 100%, permitindo acompanhar a perda em relação à condição inicial individual.

| Célula | SoH final com Q₀ (%) | SoH final com 2 Ah (%) | Primeiro ciclo abaixo de 70% com Q₀ | Primeiro ciclo abaixo de 70% com 2 Ah |
|---|---:|---:|---:|---:|
| B0005 | 71,4 | 66,3 | 162 | 125 |
| B0006 | 58,3 | 59,3 | 102 | 109 |
| B0007 | 75,7 | 71,6 | Não atingido | Não atingido |
| B0018 | 72,3 | 67,1 | Não atingido | 97 |

O critério de EOL documental de 1,4 Ah equivale a 70% de 2 Ah. Ele não coincide necessariamente com 70% da capacidade inicial medida de cada célula. B0007 não atinge 70% em nenhuma das duas normalizações dentro dos dados disponíveis. B0018 cruza 70% somente quando normalizada pela capacidade nominal. Portanto, não se deve afirmar que todas as células atingiram o critério de fim de vida.

## 2.6. Auditoria de Re e Rct

O README descreve `Re` como resistência estimada do eletrólito e `Rct` como resistência estimada de transferência de carga, ambas em ohms. A medição de impedância é descrita como EIS entre 0,1 Hz e 5 kHz.

| Célula | Medições EIS | Primeiro ciclo com EIS | Re início→fim (Ω) | Rct início→fim (Ω) | Inclinação Re (mΩ/100 ciclos) | Inclinação Rct (mΩ/100 ciclos) |
|---|---:|---:|---:|---:|---:|---:|
| B0005 | 278 | 19 | 0,0454→0,0556 | 0,0712→0,0824 | +10,6 | +12,1 |
| B0006 | 278 | 19 | 0,0625→0,0749 | 0,0817→0,1025 | +10,7 | +15,8 |
| B0007 | 278 | 19 | 0,0401→0,0647 | 0,0676→0,0917 | +18,0 | +18,2 |
| B0018 | 53 | 0 | 0,0637→0,0657 | 0,0965→0,0904 | +3,1 | -0,2 |

As inclinações são regressões lineares simples de resistência contra `ciclo_ref`; início/fim são médias das três primeiras/últimas medições disponíveis. A associação de uma operação EIS ao número de descargas já concluídas é uma convenção da auditoria, não um campo explícito no arquivo.

Em B0005–B0007, Re e Rct apresentam tendências crescentes. B0018 tem cobertura muito menor e tendência de Rct praticamente nula. A dispersão entre medições consecutivas é elevada; por isso, a tendência deve ser interpretada em escala global, e não como evolução monotônica ponto a ponto.

**Limitação crítica:** não há vetor de frequências por amostra e o README não informa o circuito equivalente, a faixa de ajuste ou o algoritmo que gerou Re e Rct. Além disso, `Battery_impedance` contém 48 pontos e `Rectified_Impedance` contém 39. Não é possível reconstruir ou validar o ajuste de Re/Rct apenas com a documentação disponível. Os valores devem ser tratados como parâmetros estimados fornecidos pela NASA.

## 2.7. Consistência e qualidade

Nada foi removido dos dados. Os eventos abaixo foram sinalizados e devem ser considerados na seleção de sinais/ensaios:

| Achado | Células | Impacto/ação |
|---|---|---|
| Carga com tensão máxima ≈ 8,1–8,4 V | B0005–B0007 | Artefato fisicamente implausível; não usar essas operações em análise de tensão de carga |
| Última carga truncada, 5 amostras e ~12,7 s | B0005–B0007 | Operação incompleta; excluir de estatísticas de carga, sem alterar o arquivo original |
| Carga com tensão máxima de 4,30 V | B0018 | Pequena ultrapassagem do limiar de plausibilidade adotado; não investigada |
| Seis valores NaN em variáveis medidas de uma carga | B0018 | Tratar como ocorrência de medição; não interpolar silenciosamente |
| 24 descargas com tensão mínima abaixo de 2,0 V (mínimo ~1,74 V) | B0007 | Ultrapassagem aparente do corte por resolução de amostragem e queda rápida no joelho |
| Sinal de `Current_load` inconsistente entre descargas | B0005–B0007 | Não usar como corrente principal sem normalização/validação; auditoria priorizou `Current_measured` |
| Passo temporal de ~18,7 s em 31 descargas e ~9,4 s no restante | B0005–B0007 | Mudança de amostragem afeta integração e resolução temporal |
| Pares de cargas consecutivas | Todas | Preservar sequência; não inferir ciclo apenas pelo índice da operação |
| Nenhum tempo duplicado ou não monotônico; nenhuma capacidade ≤ 0 | Todas | Sem anomalia detectada nesses critérios |
| EIS esparsa em B0018 e ausente antes do ciclo 19 em B0005–B0007 | Todas | Limita comparações de impedância entre células |

Os limites de plausibilidade (tensão de 2,0 a 4,25 V, temperatura até 50 °C e carga curta abaixo de 600 s) são critérios de auditoria definidos no projeto, não limites universais da química. As anomalias foram sinalizadas, não corrigidas.

## 2.8. Aumentos pontuais de capacidade durante o envelhecimento

A capacidade apresenta aumentos em transições entre ciclos: 36 em B0005, 27 em B0006, 47 em B0007 e 21 em B0018. Os maiores saltos são de aproximadamente 0,088, 0,152, 0,098 e 0,131 Ah, respectivamente. A integração independente reproduz esses saltos, portanto eles não são explicados por erro simples de extração.

Os aumentos aparecem associados a intervalos maiores entre descargas (correlações reportadas de +0,37 a +0,79). Isso é compatível com recuperação aparente após repouso, mas não prova causalidade: temperatura, histórico de carga, condições internas e outros fatores não foram isolados. Não se deve suavizar ou remover esses aumentos sem justificativa física e metodológica.

## 2.9. Conclusões da auditoria e recomendações

1. **Dataset adequado para demonstração offline de perda de capacidade:** há 636 descargas e o campo `Capacity` pode ser reconstruído com erro muito pequeno por uma regra empírica consistente.
2. **Usar `Capacity` NASA como rótulo de capacidade:** preserva comparabilidade pelo limite de 2,7 V e rastreabilidade aos dados.
3. **Usar capacidade inicial medida como Q_ref:** evita misturar variabilidade inicial entre células com perda relativa de capacidade. Reportar também a referência nominal de 2 Ah quando a comparação com EOL documental for necessária.
4. **Não usar integral da descarga completa sem padronizar:** cortes diferentes e caudas pós-desconexão produzem diferenças sistemáticas.
5. **Para a bancada:** descarga CC com limite de tensão fixo, cruzamento interpolado, integração trapezoidal de corrente medida, temperatura controlada/registrada e referência medida pelo mesmo procedimento.
6. **Re/Rct apenas como indicadores complementares:** a cobertura e a ausência de documentação do ajuste impedem tratá-los como referência independente de SoH.
7. **Não declarar EOL de todas as células:** o critério de 1,4 Ah não é atingido por todas dentro dos registros.

## 2.10. Arquivos de evidência já existentes

- Inventário: [01_inventario_operacoes.md](../auditoria_nasa/notas/01_inventario_operacoes.md)
- Capacidade: [02_auditoria_capacidade.md](../auditoria_nasa/notas/02_auditoria_capacidade.md)
- Impedância: [03_auditoria_impedancia.md](../auditoria_nasa/notas/03_auditoria_impedancia.md)
- Consistência: [04_consistencia_dados.md](../auditoria_nasa/notas/04_consistencia_dados.md)
- Recomendação SoH: [05_recomendacao_soh.md](../auditoria_nasa/notas/05_recomendacao_soh.md)
- Respostas consolidadas: [06_respostas_perguntas.md](../auditoria_nasa/notas/06_respostas_perguntas.md)
- Dados processados: [dados_processados/](../auditoria_nasa/dados_processados/)
- Figuras: [figuras/](../auditoria_nasa/figuras/)
- Scripts: [scripts/](../auditoria_nasa/scripts/)


---

## 2.9. Complemento da auditoria — investigações v2 (dezembro de 2026)

A versão v2 do notebook `03_models/soh/investigacoes-soh.ipynb` corrigiu dois pontos: a sensibilidade à amostragem passou a comparar as integrais no mesmo instante de corte, evitando perda de ciclos por ausência de amostra abaixo de 2,7 V; e a análise de EOL passou a separar cruzamento transitório, sequência de três descargas consecutivas e trecho final abaixo do limiar que persiste até o fim da série.

### Sensibilidade à amostragem

O instante de cruzamento de 2,7 V é localizado nos dados originais por interpolação linear. A integral original e a integral reduzida são calculadas até esse mesmo instante, com interpolação da corrente no ponto final. Todas as fases da grade de subamostragem são avaliadas e a primeira amostra é sempre preservada.

| Fator | MAE médio (mAh) | RMSE médio (mAh) | Maior erro absoluto (mAh) | Cobertura |
|---:|---:|---:|---:|---:|
| 2 | 3,01 | 3,12 | 7,81 | 100% |
| 3 | 3,23 | 4,28 | 17,30 | 100% |
| 4 | 4,29 | 5,80 | 27,11 | 100% |
| 5 | 5,76 | 7,69 | 37,32 | 100% |

Os valores são médias aritméticas simples entre as quatro células. O número de observações válidas inclui combinações de descarga e fase de amostragem. O erro relativo absoluto mediano por célula/fator ficou aproximadamente entre 0,17% e 0,35%.

**Interpretação:** o erro médio permanece pequeno, mas o pior caso cresce com o fator de redução. Fator 2 é apenas candidato inicial para avaliação embarcada. O ensaio não inclui ruído de sensores, filtros, aliasing ou restrições reais do microcontrolador. Além disso, essa referência de integração interpolada no instante de 2,7 V não é idêntica ao campo NASA, reconstruído pela primeira amostra com V ≤ 2,7 V, inclusive e sem interpolação.

### EOL com persistência

| Célula | Limiar | Primeiro cruzamento | Início do trecho final persistente | Comprimento do trecho final |
|---|---|---:|---:|---:|
| B0005 | 70% de Q₀ | 162 | Não há | 0 |
| B0005 | 1,4 Ah | 125 | 125 | 44 |
| B0006 | 70% de Q₀ | 102 | 106 | 63 |
| B0006 | 1,4 Ah | 109 | 122 | 47 |
| B0007 | 70% de Q₀ | Não cruzou | Não há | 0 |
| B0007 | 1,4 Ah | Não cruzou | Não há | 0 |
| B0018 | 70% de Q₀ | Não cruzou | Não há | 0 |
| B0018 | 1,4 Ah | 97 | 123 | 10 |

B0005 cruzou transitoriamente 70% de Q₀ na descarga 162, mas recuperou valor acima do limiar e terminou em 71,38%; portanto, não possui trecho final persistente abaixo de 70% de Q₀. B0006 apresenta trecho final sustentado abaixo dos dois limiares. B0007 não cruzou nenhum deles. B0018 cruzou 1,4 Ah, mas não 70% de Q₀.

A regra de três descargas consecutivas é exploratória. O trecho final persistente é uma descrição da série observada, não uma declaração oficial de EOL pela NASA. O critério nominal de 1,4 Ah e o critério relativo de 70% de Q₀ devem continuar separados.

### Registro da execução

O manifesto v2 registra Python 3.15.0, NumPy 2.5.5, pandas 3.1.2, Matplotlib 3.11.2 e SciPy 1.18.1, com 636 descargas e 887 medições EIS. Os arquivos de saída incluem `resumo_sensibilidade_amostragem_v2.csv`, `sensibilidade_amostragem_por_descarga_v2.csv`, `cruzamentos_eol_v2.csv` e `eol_limiares_comparacao_v2.png`.
