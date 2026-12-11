# Apresentação final — PF1

> Material de apoio e roteiro dos slides. A versão editável em PowerPoint foi gerada localmente como `apresentacao_final_pf1.pptx`; este arquivo registra a estrutura e o conteúdo textual da apresentação.

## Slide 1 — Diagnóstico de baterias de íons de lítio
**Subtítulo:** Avaliação computacional de métodos de SoC e SoH e especificação funcional de uma prova de conceito.

- Projeto de Formatura — PF1 / PSI3591
- POLI-USP — Engenharia Elétrica
- Dezembro de 2026
- Integrantes e orientador(a): preencher antes da defesa.

## Slide 2 — Por que diagnosticar uma bateria?
- Baterias de íons de lítio operam com variáveis internas que não são diretamente observáveis.
- SoC indica a carga disponível; SoH expressa a condição de saúde em relação a uma referência.
- Estimativas apoiam operação, monitoramento, manutenção e decisões de uso.
- A qualidade do diagnóstico depende dos dados, dos modelos e da validação.

## Slide 3 — Objetivos e entregas do PF1
1. **Fundamentar:** revisar métodos de SoC e SoH e relacionar escolhas de modelagem à literatura.
2. **Avaliar:** auditar dados públicos e comparar modelos/indicadores em CALCE e NASA.
3. **Especificar:** definir arquitetura funcional e protocolo futuro para uma prova de conceito.

**Escopo:** análise bibliográfica, auditoria de dados, implementação e avaliação computacional. Não houve validação física da PoC.

## Slide 4 — Conceitos e abordagens investigadas
- **SoC:** OCV, contagem de Coulomb, modelo equivalente e EKF.
- **Modelo elétrico:** Rint e 1RC para representar a resposta dinâmica de tensão.
- **SoH:** capacidade relativa (SoH_Q) e indicadores de impedância (Re/Rct).
- Modelos simplificam o comportamento eletroquímico; ajuste computacional não equivale, por si só, à validação física.

## Slide 5 — Do dado bruto à avaliação
- **CALCE:** células A1-007 e A1-008, a 25 °C; perfis DST, US06 e FUDS.
- **NASA:** células B0005, B0006, B0007 e B0018; 636 descargas.
- Auditoria de sinais, unidades, consistência e reconstrução de capacidade.
- Implementação dos modelos Rint, 1RC e EKF; avaliação de SoH_Q e EIS.
- A referência de SoC CALCE foi gerada por contagem de Coulomb; não é ground truth independente.

## Slide 6 — SoC: o modelo 1RC reduziu o erro de previsão de tensão
| Perfil / célula | Rint (mV) | 1RC (mV) |
|---|---:|---:|
| DST / A1-007 | 51,13 | 34,08 |
| US06 / A1-007 | 62,76 | 47,78 |
| FUDS / A1-007 | 62,01 | 49,57 |
| DST / A1-008 | 55,71 | 39,91 |
| US06 / A1-008 | 73,38 | 62,59 |
| FUDS / A1-008 | 66,99 | 56,47 |
| **Média** | **62,00** | **48,40** |

- Redução média de RMSE: **21,94%**.
- Avaliação cruzada entre perfis, sem refit no perfil de teste.
- Resultado válido para as células, temperatura e perfis avaliados.

## Slide 7 — SoC: a histerese não melhorou a estimação
- EKF sem histerese: RMSE de SoC = **0,4720 p.p.**
- EKF com histerese: RMSE de SoC = **0,9405 p.p.**
- Na previsão de tensão, a melhora da histerese foi marginal: cerca de **0,85%** sobre o 1RC sem histerese.
- Decisão: manter 1RC sem estado explícito de histerese como candidato principal.
- **Ressalva:** erros calculados contra referência operacional de Coulomb; não representam erro absoluto frente a SoC verdadeiro.

## Slide 8 — SoH: capacidade relativa diferencia o envelhecimento
`SoH_Q = Q_atual / Q_referência × 100%`

| Célula | Capacidade inicial (Ah) | Capacidade final (Ah) | SoH final |
|---|---:|---:|---:|
| B0005 | 1,8565 | 1,3251 | 71,38% |
| B0006 | 2,0353 | 1,1857 | 58,25% |
| B0007 | 1,8911 | 1,4325 | 75,75% |
| B0018 | 1,8550 | 1,3411 | 72,29% |

- 636 descargas avaliadas em quatro células NASA.
- B0006 apresentou o menor SoH final; B0007, o maior.
- Oscilações de capacidade foram preservadas; não foi imposta queda monotônica.
- Indicador calculado offline, com Qref definida pela primeira capacidade válida de cada célula.

## Slide 9 — Auditoria NASA e indicadores EIS
- Reconstrução da capacidade por integração da corrente apresentou discrepância máxima inferior a **0,00005 Ah** frente ao campo NASA `Capacity`.
- Re e Rct apresentaram tendências distintas entre as células.
- Resistência isolada não sustentou um indicador alternativo confiável de SoH.
- Não foi definido SoH_R: método e frequência de EIS não estavam documentados nos arquivos avaliados.

## Slide 10 — Avaliação integrada
**Demonstrado**
- O 1RC reduziu o RMSE de tensão nos perfis CALCE avaliados.
- SoH_Q distinguiu níveis de capacidade nas quatro células NASA analisadas.

**Não demonstrado**
- Superioridade geral do EKF.
- Acurácia absoluta de SoC.
- Estimativa online de SoH.

**Limites**
- Duas células CALCE a 25 °C.
- Quatro células NASA em condições específicas.
- Ausência de referência independente de SoC.
- Sem validação experimental/física do sistema.

## Slide 11 — Especificação funcional da PoC
Fluxo proposto:

1. **Sensores:** medição de tensão, corrente e temperatura.
2. **Aquisição:** ADC, amostragem e sincronização.
3. **Processamento:** SoC com candidato 1RC/EKF; SoH_Q por capacidade.
4. **Registro:** dados brutos, estimativas e eventos.
5. **Validação futura:** instrumentos de referência e ensaios controlados.

A especificação inclui requisitos, segurança, comunicação, protocolo de testes e BOM preliminar. O hardware ainda não foi selecionado definitivamente; a PoC não foi construída nem validada fisicamente.

## Slide 12 — Conclusões e próximos passos
- A auditoria dos dados foi essencial para interpretar corretamente os resultados.
- O 1RC foi o melhor candidato avaliado para previsão de tensão nos perfis CALCE.
- SoH_Q foi útil como indicador offline de capacidade nas células NASA analisadas.
- A avaliação integrada delimitou o que pode — e o que não pode — ser afirmado.

**Continuidade:** revisão de reprodutibilidade; conferência bibliográfica; revisão com orientador; seleção de hardware; ensaios físicos com referências independentes.

## Slide 13 — Referências e observações
- Plett, G. L. (2004). *Extended Kalman filtering for battery management systems*. Parts 1–3. Journal of Power Sources.
- Hu, X.; Li, S.; Peng, H. (2012). *A comparative study of equivalent circuit models for Li-ion batteries*. Journal of Power Sources.
- Xing, Y. et al. (2014). Trabalho sobre estimação de SoC com OCV e filtro de Kalman.
- Berecibar, M. et al. (2016). *State of health estimation algorithms of lithium-ion batteries: A survey and comparison*.
- CALCE Battery Research Group — células A1-007 e A1-008.
- NASA Ames — Battery Data Set: B0005, B0006, B0007 e B0018.

> Antes da defesa, conferir dados bibliográficos completos, DOI, páginas e padrão institucional. Preencher nomes, orientador(a), logotipos e eventuais exigências da banca.
