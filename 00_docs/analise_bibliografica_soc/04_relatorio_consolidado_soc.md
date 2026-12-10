# Relatório consolidado — bibliografia e modelagem de SoC

## Resumo executivo

A fundamentação de SoC está concentrada na série de Plett (2004), Hu, Li e Peng (2012) e Xing et al. (2014). Plett cobre arquitetura EKF, modelagem e estimação; Hu et al. apoia a seleção de modelos equivalentes; Xing et al. sustenta OCV–SoC e influência da temperatura. Berecibar et al. (2016) e Su et al. (2024) são referências de SoH, não fundamentos primários de SoC.

A execução CALCE não demonstra superioridade geral do EKF. O erro nominal do CC é zero por construção, pois a referência é integrada com a mesma corrente e capacidade. Com perturbações, o EKF corrige parte de um erro inicial de SoC, mas apresenta desempenho pior que CC nos cenários de erro de capacidade e bias de corrente avaliados. A histerese carga-descarga é da ordem de 55–57 mV, relevante para a correção por tensão.

O 1RC apresenta identificabilidade insuficiente: US06 seleciona tau=1 s, limite inferior; FUDS tem banda de 1 a 300 s; e a validação cruzada apresenta erros de tensão elevados. A identificação original usa termos polinomiais de viés que não estão presentes na equação de observação do EKF.

## 1. Referências

| Referência | Função |
|---|---|
| Plett (2004), Part 1 | Fundamentos do EKF e arquitetura BMS |
| Plett (2004), Part 2 | Modelagem equivalente e identificação |
| Plett (2004), Part 3 | Estimação de estados e parâmetros |
| Hu, Li e Peng (2012) | Comparação de ECMs |
| Xing et al. (2014) | OCV–SoC e temperatura |
| Berecibar et al. (2016), Su et al. (2024) | Contexto de SoH |

## 2. Decisões

- CC permanece como baseline.
- Thévenin 1RC é candidato, não modelo validado.
- A curva OCV média de carga/descarga não representa o estado de histerese.
- A referência integrada não é independente.
- Transferência de parâmetros entre perfis deve ser demonstrada sem reajuste.

## 3. Investigação complementar

O notebook `03_models/soc/investigacoes-soc.ipynb` compara a identificação original (com polinômio de viés) com uma identificação restrita e consistente com a equação de tensão do EKF. Impõe R0,R1 não negativos, remove o polinômio e avalia transferência DST → US06/FUDS sem reajuste.

A identificação restrita não é automaticamente melhor: remover o polinômio expõe desajuste de OCV/histerese. O critério é validação fora da amostra, não erro de treinamento. A investigação também preserva explicitamente a ausência de referência independente.

## 4. Conclusão

O protótipo é útil para pesquisa, mas ainda não sustenta a alegação de EKF validado. O avanço deve reduzir a inconsistência entre modelo e dados e obter referência independente de SoC. Não ajustar covariâncias para compensar erro estrutural do modelo.
