# Lacunas e plano de aprofundamento — SoC

## Prioridade alta

1. **Histerese LiFePO₄:** estudar um modelo de histerese com estado interno e verificar se os dados CALCE permitem identificar seus parâmetros. Não adicionar estado sem evidência.
2. **Identificabilidade do 1RC:** avaliar perfil de erro em função de tau, correlação entre regressores, restrições físicas e transferência DST → US06/FUDS.
3. **Validação independente:** verificar se o CALCE fornece SoC externo. Se não, tratar os resultados como comparação com referência integrada, não erro absoluto.
4. **Temperatura:** os arquivos usados são de 25 °C; não extrapolar parâmetros.

## Prioridade média

5. Sensibilidade da OCV à janela de suavização e à imposição de monotonicidade.
6. Efeito da reamostragem e do ZOH da corrente sobre os parâmetros.
7. Comparar Rint e 1RC em perfis não usados na identificação.
8. Reavaliar Qref, SoC inicial e eficiência coulômbica com documentação explícita.

## Critérios para aceitar o EKF

- Modelo de tensão validado em perfil independente, sem reajuste.
- Parâmetros positivos e identificáveis, sem solução na borda da grade.
- Erros por perfil e célula.
- Sensibilidade a histerese, ruído, bias, capacidade e SoC inicial.
- Comparação com CC contra referência independente, quando disponível.
- Covariâncias justificadas por ruído medido ou análise, não apenas por dados sintéticos.

## Decisão provisória

Manter CC como baseline transparente e tratar EKF como experimento. Não declarar ganho de acurácia do EKF com os resultados atuais.
