# Relatório consolidado — bibliografia e modelagem de SoC

## Resumo executivo

A fundamentação de SoC está concentrada na série de Plett (2004), Hu, Li e Peng (2012) e Xing et al. (2014). Plett cobre arquitetura EKF, modelagem e estimação; Hu et al. apoia a seleção de modelos equivalentes; Xing et al. sustenta OCV–SoC e influência da temperatura. Berecibar et al. (2016) e Su et al. (2024) são referências de SoH, não fundamentos primários de SoC.

A execução CALCE não demonstra superioridade geral do EKF. O erro nominal do CC é zero por construção, pois a referência é integrada com a mesma corrente e capacidade. Com perturbações, o EKF corrige parte de um erro inicial de SoC, mas apresenta desempenho pior que CC nos cenários de erro de capacidade e bias de corrente avaliados. A histerese carga-descarga é da ordem de 55–57 mV, relevante para a correção por tensão.

O Thevenin 1RC sem histerese é mantido como **candidato de referência**, não como modelo definitivamente validado. Nos perfis CALCE avaliados, reduz o RMSE de tensão frente ao Rint; adicionar o estado dinâmico de histerese trouxe ganho médio de tensão de apenas 0,41 mV (0,85%) e piorou a comparação de SoC relativa à referência disponível. Os parâmetros, especialmente tau, ainda apresentam identificabilidade limitada. A principal lacuna para avançar na validação de SoC é obter uma referência metrológica independente.

## 1. Referências

| Referência | Função |
|---|---|
| Plett (2004), Part 1 | Fundamentos do EKF e arquitetura BMS |
| Plett (2004), Part 2 | Modelagem equivalente e identificação |
| Plett (2004), Part 3 | Estimação de estados e parâmetros |
| Hu, Li e Peng (2012) | Comparação de ECMs |
| Xing et al. (2014) | OCV–SoC e temperatura |
| Berecibar et al. (2016), Su et al. (2024) | Contexto de SoH |

## 2. Decisões consolidadas

- CC permanece como baseline de estimação.
- Rint permanece como baseline de complexidade do modelo.
- Thévenin 1RC sem histerese é o candidato de referência para a próxima etapa, sem aprovação de um conjunto único de parâmetros.
- Não incorporar o estado dinâmico de histerese ao EKF principal nesta etapa.
- A histerese permanece como limitação física observada: a curva OCV média de carga/descarga não representa integralmente o histórico eletroquímico.
- Tau não deve ser reportado como parâmetro físico validado enquanto persistirem bandas largas ou ótimos nos limites da grade.
- Não alterar o EKF principal nem os JSONs operacionais antes de uma validação fora da amostra.
- A referência CALCE integrada por CC não é independente; não permite alegar acurácia absoluta nem superioridade geral do EKF.

## 3. Investigação complementar

O notebook `03_models/soc/investigacoes-soc.ipynb` compara identificação de modelos, transferência DST → US06/FUDS sem reajuste, atualização de covariância de Joseph e inclusão explícita de histerese. O 1RC reduz o RMSE de tensão frente ao Rint nos casos avaliados. A histerese dinâmica melhora marginalmente o RMSE de tensão, mas não melhora a estimação de SoC relativa à referência operacional usada. Os resultados e as limitações estão em [auditoria CALCE](../auditoria_calce/04_resultados_investigacao_soc.md).

## 4. Referência independente de SoC

Os arquivos CALCE auditados não fornecem uma série independente de SoC instantâneo. As curvas OCV de carga/descarga em repouso podem ser usadas como âncoras exploratórias, mas não como verdade-terreno dinâmica sem ressalvas, devido à histerese e ao platô de tensão da LiFePO4. O conjunto NASA empregado na análise de SoH também não fornece automaticamente rótulos independentes de SoC.

O caminho preferencial é um ensaio controlado com ciclador ou instrumento de referência independente, corrente calibrada, capacidade utilizável caracterizada separadamente, sincronização e incertezas documentadas. A referência será uma trajetória metrológica por integração de corrente, não uma medição direta de SoC. Na ausência desse instrumento, as conclusões devem permanecer relativas à referência CC operacional atual.

O protocolo de aquisição, métricas, regras contra vazamento de informação e próximos passos estão em [05_plano_validacao_independente_soc.md](../auditoria_calce/05_plano_validacao_independente_soc.md).

## 5. Conclusão

O projeto dispõe de um candidato 1RC com evidência preliminar de melhor previsão de tensão que o Rint nos perfis avaliados, mas ainda não de um estimador EKF validado em acurácia absoluta. O avanço prioritário não é adicionar estados ao filtro: é obter uma referência independente, separar identificação e validação por ensaios completos e quantificar a incerteza. Até lá, CC e Rint permanecem baselines, 1RC permanece candidato e histerese permanece limitação documentada.
