# Apresentação final — PF1

**Projeto:** Monitoramento, Estimação de Estado e Diagnóstico de Baterias Li-ion em Sistemas Embarcados Conectados  
**Autores:** Ialisson Pereira Soares e João Vitor Sousa  
**Orientador:** Prof. Dr. Sergio Takeo Kofuji  
**Instituição:** Escola Politécnica da Universidade de São Paulo — Engenharia Elétrica  
**Etapa:** PF1 — PSI3591  
**Data de consolidação:** 11/12/2026

> Esta versão substitui o roteiro anterior de 13 slides. A narrativa passa a apresentar primeiro o sistema embarcado conectado e, em seguida, os estudos de SoC/SoH como evidências que fundamentam suas escolhas. Os resultados são computacionais; a PoC física não foi construída nem validada no PF1.

---

## Slide 1 — Capa

**Monitoramento, estimação de estado e diagnóstico de baterias Li-ion em sistemas embarcados conectados**

Projeto de Formatura I — PF1 / PSI3591  
Ialisson Pereira Soares · João Vitor Sousa  
Orientador: Prof. Dr. Sergio Takeo Kofuji  
Escola Politécnica — Universidade de São Paulo  
Dezembro de 2026

**Nota de apresentação:** abrir com a ideia central: desenvolver uma plataforma embarcada conectada que transforma medições elétricas e térmicas em informações úteis sobre o estado da bateria.

## Slide 2 — O problema de engenharia

- Tensão, corrente e temperatura são mensuráveis.
- SoC e SoH não são observáveis diretamente por uma única medição.
- A tensão terminal depende de corrente, resistência, polarização, temperatura e histórico.
- O envelhecimento altera a capacidade e o comportamento elétrico.
- Uma plataforma útil precisa integrar aquisição, processamento, estimação, registro e supervisão.

**Mensagem principal:** medir V/I/T é necessário, mas não suficiente para conhecer o estado da bateria.

**Nota de apresentação:** distinguir variáveis medidas de estados estimados. A plataforma não pretende medir diretamente SoC ou SoH; ela calcula indicadores a partir das medições e de modelos/protocolos.

## Slide 3 — Objetivo e resultado pretendido

**Objetivo:** desenvolver e avaliar uma plataforma embarcada conectada, de baixo custo, para monitoramento, estimação de estado e diagnóstico de baterias Li-ion.

A plataforma proposta deve:

1. adquirir tensão, corrente e temperatura;
2. processar localmente e estimar SoC;
3. calcular indicadores de SoH a partir de ensaios de capacidade;
4. acompanhar desvios e eventos;
5. registrar dados e disponibilizá-los por comunicação/IoT.

**Escopo da PoC:** uma célula, em bancada, para demonstração acadêmica. Não é BMS automotivo nem sistema de proteção certificado.

**Nota de apresentação:** enfatizar que o objeto de engenharia é a plataforma integrada. Modelos e datasets são meios para selecionar e avaliar os métodos que serão executados nela.

## Slide 4 — Arquitetura funcional proposta

```text
Célula Li-ion
    │
    ├── Sensor de tensão ─┐
    ├── Sensor de corrente ├─> Aquisição/ADC ─> ESP32
    └── Sensor de temperatura ┘                  │
                                                 ├─ CC (SoC)
                                                 ├─ 1RC + EKF (comparativo)
                                                 ├─ flags/resíduo de tensão
                                                 └─ registro local
                                                       │
                                                USB serial / Wi-Fi
                                                       │
                                              PC: CSV, histórico,
                                              dashboard e alertas
```

- Processamento essencial local.
- Comunicação amplia supervisão, mas não deve ser requisito para aquisição básica.
- Proteção elétrica independente do firmware.

**Nota de apresentação:** explicar o fluxo da célula até a aplicação. A conectividade não substitui a instrumentação nem executa a função de segurança.

## Slide 5 — O que o sistema estima?

| Grandeza | Significado | Como é obtida |
|---|---|---|
| SoC | Fração de carga disponível | Integração de corrente e correção baseada em modelo/tensão |
| SoH_Q | Capacidade atual relativa à referência | Ensaio de capacidade e razão (Q/Q_{ref}) |
| (V_1) | Estado dinâmico de polarização do modelo 1RC | Estado interno estimado pelo modelo/EKF |
| Resíduo (r) | Diferença entre tensão medida e prevista | (r=V_{medida}-V_{modelo}) |

**Mensagem principal:** estados e indicadores são calculados; não são leituras diretas de sensores.

**Nota de apresentação:** (V_1) não é um sensor nem uma propriedade isolada diretamente medida. É uma variável interna que representa a queda dinâmica no ramo RC equivalente.

## Slide 6 — Modelo elétrico: por que 1RC?

**Rint**
- OCV e resistência ôhmica.
- Simples, mas não representa a dinâmica de polarização.

**Thévenin 1RC**
- (R_0): queda ôhmica instantânea.
- (R_1C_1): dinâmica de polarização.
- (V_1): tensão associada ao ramo RC.
- (	au=R_1C_1): constante de tempo.

[
V_t=OCV(SoC)-R_0I-V_1
]

**Nota de apresentação:** o modelo aproxima a resposta elétrica observada. Não reproduz toda a eletroquímica nem todos os mecanismos de envelhecimento. O 1RC foi escolhido como candidato por reduzir o erro de previsão de tensão frente ao Rint.

## Slide 7 — Estratégia de estimação de SoC

**Coulomb Counting (baseline)**
- Integra a corrente ao longo do tempo.
- Simples e interpretável.
- Sensível a SoC inicial, capacidade e offset de corrente.

**EKF + 1RC (comparativo)**
- Propaga SoC e (V_1) pelo modelo.
- Usa a diferença entre tensão medida e prevista para corrigir o estado.
- Depende de OCV, parâmetros, covariâncias e qualidade dos sensores.

**Decisão PF1:** CC permanece baseline; EKF de dois estados é candidato experimental. Não se afirma superioridade universal.

**Nota de apresentação:** explicar que o EKF combina modelo e medição de tensão. Se o modelo ou sensor estiver enviesado, a correção pode piorar a estimativa.

## Slide 8 — Metodologia e dados

**SoC / modelagem — CALCE A123**
- Células A1-007 e A1-008.
- Ensaios a 25 °C.
- Perfis DST, US06 e FUDS.
- OCV e corrente/tensão para identificação e avaliação.

**SoH — NASA**
- Células B0005, B0006, B0007 e B0018.
- 636 descargas e 887 medições EIS inventariadas.
- Capacidade e impedância analisadas separadamente.

**Limite metodológico:** a referência CALCE de SoC foi construída por CC; não é ground truth independente. CALCE e NASA respondem a perguntas distintas.

**Nota de apresentação:** explicar que a auditoria de dados foi parte do trabalho, não apenas uma etapa de limpeza. Ela definiu o que podia ser comparado e quais conclusões eram permitidas.

## Slide 9 — Resultado de modelagem: 1RC reduz erro de tensão

**Validação sem reajuste:** parâmetros identificados no DST de cada célula e aplicados aos perfis DST, US06 e FUDS da mesma célula.

| Célula/perfil | Rint (mV) | 1RC (mV) |
|---|---:|---:|
| A1-007 DST | 47,58 | 33,98 |
| A1-007 US06 | 61,78 | 47,59 |
| A1-007 FUDS | 61,94 | 49,25 |
| A1-008 DST | 52,36 | 39,78 |
| A1-008 US06 | 73,99 | 62,41 |
| A1-008 FUDS | 67,85 | 56,01 |
| **Média** | **60,92** | **48,17** |

**Redução média do RMSE: 20,9%.**

**Nota de apresentação:** o resultado mostra ganho consistente de previsão de tensão nos seis casos. Não prova que os parâmetros sejam universais ou fisicamente identificados. A banda de 1% de (	au) é ampla e alcança 3000 s.

## Slide 10 — Resultado de estimação: EKF sob perturbações

RMSE médio nos seis conjuntos CALCE, janela oficial (t≥600 s e 0,1≤SoCref≤0,9):

| Cenário | CC (p.p.) | EKF 1RC, (V_1(0)=0) (p.p.) |
|---|---:|---:|
| Nominal | 0,00 | 0,36 |
| SoC inicial −20 p.p. | 20,00 | 0,58 |
| Bias de corrente +50 mA | 5,38 | 5,21 |
| Capacidade configurada −10% | 6,14 | 5,95 |

- CC = 0 no nominal por construção da referência; não representa erro absoluto nulo.
- EKF corrige grande parte do erro inicial na configuração testada.
- Ganhos sob bias e erro de capacidade são modestos.
- (V_1(0)=0) foi a inicialização mais robusta entre as duas testadas.

**Nota de apresentação:** deixar explícito que são erros relativos à referência operacional CALCE. Não chamar esses valores de acurácia absoluta. A inicialização de (V_1) calculada a partir da tensão pode ser muito sensível a erro inicial de SoC.

## Slide 11 — Resultado de SoH: capacidade nas células NASA

[
SoH_Q(k)=\frac{Q(k)}{Q_{ref}}\times100\%
]

| Célula | Descargas | Q inicial (Ah) | Q final (Ah) | SoH final |
|---|---:|---:|---:|---:|
| B0005 | 168 | 1,8565 | 1,3251 | 71,38% |
| B0006 | 168 | 2,0353 | 1,1857 | 58,25% |
| B0007 | 168 | 1,8911 | 1,4325 | 75,75% |
| B0018 | 132 | 1,8550 | 1,3411 | 72,29% |

- 636 descargas auditadas.
- Capacidade reconstruída por integração até 2,7 V, com discrepância máxima inferior a (5\times10^{-5}) Ah frente ao campo NASA.
- Qref = primeira capacidade válida de cada célula.
- Indicador offline, não estimador contínuo.

**Nota de apresentação:** explicar que o valor final é relativo à primeira capacidade medida da própria célula, e não à capacidade nominal de 2 Ah. Oscilações observadas foram preservadas.

## Slide 12 — Diagnóstico: o que está proposto e o que foi demonstrado?

**Abordagem proposta**
1. prever tensão pelo modelo;
2. calcular resíduo (r=V_{medida}-V_{modelo});
3. acompanhar magnitude, persistência e contexto do resíduo;
4. sinalizar desvios para investigação.

**Ainda não demonstrado**
- detecção de modos de falha específicos;
- classificação de falhas;
- taxa de falsos alarmes e falhas não detectadas;
- robustez a variações de temperatura, célula e envelhecimento.

**Mensagem principal:** o PF1 fundamenta uma estratégia de diagnóstico, mas não reivindica um detector de falhas validado.

**Nota de apresentação:** um resíduo elevado pode vir de falha, erro de sensor, parâmetro inadequado, histerese ou mudança de temperatura. É necessário definir cenários e critérios antes de chamar o resultado de diagnóstico.

## Slide 13 — Avaliação integrada: decisões e limites

**Decisões**
- CC como baseline de SoC.
- 1RC sem histerese como candidato de previsão de tensão.
- EKF [SoC, V1] como ramo comparativo.
- SoH_Q por capacidade como indicador offline.
- Aquisição e estimação locais; IoT para supervisão.

**Limitações**
- CALCE: duas células e 25 °C.
- SoC sem referência independente.
- (	au) pouco identificável.
- NASA: quatro células e protocolo específico.
- EIS sem documentação suficiente para SoH_R.
- Sem PoC física ou caracterização de sensores no PF1.

**Nota de apresentação:** mostrar maturidade metodológica: resultados positivos e limitações são apresentados juntos. A banca deve entender o que a evidência sustenta e onde ela termina.

## Slide 14 — PoC especificada: materiais e protocolo

**Configuração de referência**
- Célula única LiFePO₄ A123 ANR26650M1-B (condicionada à autenticidade e disponibilidade).
- ESP32-DevKitC V4.
- INA226 + shunt 10 mΩ / 4 terminais.
- ADS1115 + divisor 100 kΩ / 100 kΩ para tensão.
- NTC Vishay 10 kΩ para temperatura.
- USB serial e CSV no PC; Wi-Fi opcional.
- Limite inicial proposto de 0,5 A, com carga/descarga controladas por equipamento externo.

**Protocolo futuro**
1. gate de segurança e inspeção;
2. verificação/calibração V/I/T;
3. ensaio de aquisição e CC;
4. identificação e validação do modelo/EKF;
5. descarga de capacidade para SoH_Q;
6. testes de comunicação e robustez.

**Nota de apresentação:** componentes são a configuração recomendada no documento D6, mas compra e montagem ainda dependem da confirmação da célula, dos instrumentos e da proteção. O valor de 0,5 A é limite de projeto inicial, não resultado de ensaio.

## Slide 15 — Conclusão e fronteira PF1/PF2

**PF1 entrega**
- fundamentação e auditoria dos dados;
- modelos e estimadores avaliados computacionalmente;
- indicador SoH_Q auditado;
- decisões técnicas justificadas;
- arquitetura, BOM de referência, requisitos, segurança e protocolo da PoC.

**PF2 deverá executar**
- montagem física;
- caracterização e calibração dos sensores;
- firmware integrado;
- comunicação e dashboard;
- ensaios controlados e validação independente.

**Conclusão:** o PF1 transforma a investigação em uma especificação de plataforma experimental executável, com decisões e limitações rastreáveis.

**Nota de apresentação:** terminar com a contribuição de engenharia: o PF1 não é apenas uma comparação de modelos; é a etapa que fundamenta e especifica a plataforma que será implementada e testada.

---

## Referências essenciais para os slides

- PLETT, G. L. (2004). *Extended Kalman filtering for battery management systems of LiPB-based HEV battery packs*, Parts 1–3. Journal of Power Sources.
- HU, X.; LI, S.; PENG, H. (2012). *A comparative study of equivalent circuit models for Li-ion batteries*. Journal of Power Sources.
- BERECIBAR, M. et al. (2016). *Critical review of state of health estimation methods of Li-ion batteries for real applications*. Renewable and Sustainable Energy Reviews.
- CALCE Battery Research Group — dados A123 A1-007/A1-008.
- NASA Prognostics Center of Excellence — Battery Data Set, B0005/B0006/B0007/B0018.
- Documentação técnica dos componentes recomendados: Espressif ESP32-DevKitC V4; Texas Instruments INA226 e ADS1115; Lithium Werks/A123 ANR26650M1-B; Vishay NTCLE100E3.

## Materiais de apoio

- [Relatório final PF1](relatorio_final_pf1.md)
- [Avaliação integrada D5](avaliacao_integrada_pf1.md)
- [Especificação consolidada da PoC D6](especificacao_poc/01_especificacao_poc_pf1.md)
- [Resultados consolidados SoC](auditoria_calce/06_consolidacao_notebook_soc.md)
- [Plano da apresentação final](plan/plan_apresentacao_final.md)
