# Diagnóstico da modelagem atual de SoC

## 1. Identificação e estimação usam modelos diferentes

A identificação original ajusta

`Vt - OCV(z) = b0 + b1 z + b2 z² - R0 I - R1 f(tau)`

mas o EKF usa `Vt = OCV(z) - R0 I - V1`, sem o polinômio. O polinômio pode absorver histerese, erro da OCV e deriva da referência, deslocando os parâmetros. A investigação compara a formulação original com ajuste restrito sem viés, consistente com a equação do EKF.

## 2. Identificabilidade insuficiente de tau

| Célula | Perfil | tau (s) | Banda 1% (s) | Diagnóstico |
|---|---|---:|---:|---|
| A1-007 | DST | 24,29 | 10,18–63,88 | Banda ampla |
| A1-007 | US06 | 1,00 | 1,00–1,79 | Limite inferior |
| A1-007 | FUDS | 29,48 | 1–300 | Quase não identificado |
| A1-008 | DST | 24,29 | 8,39–77,51 | Banda ampla |
| A1-008 | US06 | 1,00 | 1,00–2,17 | Limite inferior |
| A1-008 | FUDS | 32,47 | 1–300 | Quase não identificado |

Repousos medianos têm cerca de 14–21 s; ajustes de relaxação frequentemente chegam ao limite superior de 300 s. Não há suporte para tratar um único tau como parâmetro físico bem determinado em todos os perfis.

## 3. Histerese não modelada

A diferença média entre curvas lentas de carga e descarga foi 55,48 mV (A1-007) e 56,72 mV (A1-008). A parcela ôhmica estimada foi 15,39 mV e 19,13 mV. A diferença restante não é explicada apenas pela queda ôhmica. No platô OCV, dezenas de mV podem equivaler a muitos pontos percentuais de SoC.

A curva média permanece uma aproximação para comparação, mas não elimina a histerese. Um estado de histerese só deve ser adicionado se seus parâmetros forem identificáveis nos dados.

## 4. Validação circular e interpretação do EKF

A referência de SoC é integrada com a mesma corrente e Qref utilizados pelo CC. Portanto, o RMSE nominal zero do CC é uma identidade matemática, não evidência de acurácia absoluta.

Sem janela inicial, o CC apresenta RMSE de aproximadamente 5,5–5,8 pp com bias de +50 mA e 6,45–6,55 pp com capacidade -10%. O EKF apresenta cerca de 6,8–8,0 pp no cenário de bias e 9,8–10,6 pp no cenário de capacidade. O EKF reduz erro inicial de 20 pp para aproximadamente 7,7–8,5 pp, mas isso não se generaliza às outras perturbações.

Não declarar superioridade geral do EKF. CC permanece baseline; EKF, experimento.

## 5. Correção implementada na investigação

O notebook `03_models/soc/investigacoes-soc.ipynb` adiciona identificação restrita com R0,R1 não negativos, sem polinômio de viés, mesma equação de observação do EKF, varredura de tau e avaliação DST → US06/FUDS sem reajuste. Compara também modelo Rint.

A remoção do polinômio não é automaticamente melhor: pode aumentar o erro de tensão ao expor histerese/erro OCV. O critério é desempenho fora da amostra e identificabilidade, não erro de treinamento.

## 6. O que permanece sem solução física

- Histerese e modelo OCV dinâmico.
- Referência independente de SoC.
- Identificabilidade de tau em todos os perfis.
- Dependência dos parâmetros com SoC, temperatura e perfil.
- Incerteza real dos sensores.

A solução correta é restringir as alegações e não tratar parâmetros frágeis como validados.
