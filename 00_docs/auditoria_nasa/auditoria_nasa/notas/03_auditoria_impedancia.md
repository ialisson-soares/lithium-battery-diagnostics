# 03 — Auditoria da impedância (Re e Rct)

## Objetivo
Extrair `Re` e `Rct`, documentar o critério de associação a ciclos e descrever a evolução com o envelhecimento.

## Fonte e definições
Dados: operações `impedance` dos `.mat` (script `05_extrair_impedancia.py`; CSV `dados_processados/impedancia_por_ciclo.csv`).

- **DOCUMENTADO** (README): `Battery_impedance` = impedância (Ω) calculada dos dados brutos; `Rectified_impedance` = impedância calibrada e suavizada (Ω); `Sense_current` e `Battery_current` = correntes nos ramos de medição e da bateria (A); `Current_ratio` = razão entre elas.
- **DOCUMENTADO** (README original): `Re` = resistência do eletrólito *estimada* (Ω) e `Rct` = resistência de transferência de carga *estimada* (Ω); a medição é uma varredura EIS de 0,1 Hz a 5 kHz. As ordens de grandeza observadas (≈ 0,04–0,11) são compatíveis com Ω. O README **não descreve o método de estimação** (modelo de circuito equivalente, faixa de frequência do ajuste, critério); portanto Re/Rct são valores estimados pela NASA e não reproduzíveis a partir do arquivo.
- **Observado:** `Battery_impedance` tem 48 pontos e `Rectified_Impedance` tem 39 (vetores de comprimentos diferentes). O README também não explica essa diferença, e não há vetor de frequências no arquivo (só se sabe que a varredura vai de 0,1 Hz a 5 kHz), então **não é possível mapear pontos a frequências** nem reproduzir Re/Rct a partir deles sem hipóteses adicionais. Isso fica como limitação.

## Critério de associação a ciclos (decisão registrada)
Cada medição EIS é associada ao número de descargas **já concluídas antes dela** na ordem do arquivo (`ciclo_ref`). Medições consecutivas recebem o mesmo `ciclo_ref`. O CSV também traz `ciclo_apos` (= `ciclo_ref` + 1). Os gráficos usam `ciclo_ref`. O critério é convencional; não há campo no `.mat` que ligue a impedância a um ciclo.

## Disponibilidade (CALCULADO)
- B0005, B0006, B0007: 278 medições, a partir do `ciclo_ref` 19 (nenhuma antes); 1–2 medições por `ciclo_ref`; 142 valores distintos de `ciclo_ref`.
- B0018: apenas 53 medições, desde o `ciclo_ref` 0, 1–2 por `ciclo_ref`, mas esparsas (49 valores distintos em 130 ciclos).
- Nenhum `Re`/`Rct` ausente (NaN) nem `Rct` ≤ 0. Temperatura ambiente 24 °C.

## Resultados (CALCULADO)
Início/fim = média das 3 primeiras/3 últimas medições. Inclinação = regressão linear (sem pesos) de Re ou Rct contra `ciclo_ref`.

| Célula | n medições | 1º ciclo c/ EIS | Re início→fim (Ω) | Rct início→fim (Ω) | Re: inclinação (mΩ/100 ciclos) | Rct: inclinação (mΩ/100 ciclos) |
|---|---:|---:|---:|---:|---:|---:|
| B0005 | 278 | 19 | 0.0454 → 0.0556 | 0.0712 → 0.0824 | 10.6 | 12.1 |
| B0006 | 278 | 19 | 0.0625 → 0.0749 | 0.0817 → 0.1025 | 10.7 | 15.8 |
| B0007 | 278 | 19 | 0.0401 → 0.0647 | 0.0676 → 0.0917 | 18.0 | 18.2 |
| B0018 | 53 | 0 | 0.0637 → 0.0657 | 0.0965 → 0.0904 | 3.1 | -0.2 |

![Re versus ciclo](../figuras/re_vs_ciclo.png)

![Rct versus ciclo](../figuras/rct_vs_ciclo.png)

## Discussão
- Em B0005, B0006 e B0007, Re e Rct **sobem** com o envelhecimento (≈ +11 a +18 mΩ por 100 ciclos), enquanto B0018 mostra aumento pequeno de Re (+3 mΩ/100 ciclos) e Rct ≈ estável. Não verifiquei causas para a diferença de B0018 (que tem protocolo de corte e cobertura de EIS distintos); qualquer explicação seria hipótese.
- **Dispersão:** o sinal da variação entre medições consecutivas alterna em 65–98% dos casos (mais em Rct), ou seja, a dispersão medição-a-medição é comparável ao avanço entre ciclos vizinhos; tendências devem ser lidas por regressão, não ponto a ponto. Testei se a alternância viria de a medição seguir uma carga ou uma descarga: a diferença média entre os dois grupos é ≈ 0 (|ΔRe| ≤ 0,0005 Ω; |ΔRct| ≤ 0,004 Ω), então **essa hipótese não se sustenta**; a causa da dispersão não foi identificada.
- Não relacionei Re/Rct com a capacidade (não foi pedido, e envolveria mais hipóteses).

## EIS × resistência DC de pulso
Não são equivalentes. Re e Rct vêm de ajuste a uma curva de impedância medida em **frequência** (excitação senoidal de pequeno sinal, em um estado e temperatura definidos); Re representa a resistência ôhmica/de eletrólito (intercepto em alta frequência) e Rct a resistência de transferência de carga (arco de semicírculo). A resistência DC de um ensaio de pulso é uma razão ΔV/ΔI num intervalo de tempo escolhido e **soma** vários processos (ôhmico, transferência de carga, parte da difusão) dependentes da duração do pulso, do SoC e da temperatura. Podem estar correlacionadas, mas têm valores e dinâmicas diferentes e não devem ser intercambiadas (conhecimento geral de eletroquímica, não extraído dos dados).

## Limitações
Método de estimação de Re/Rct não documentado; ausência do vetor de frequência; associação ciclo–impedância convencional; amostragem EIS irregular e esparsa em B0018.

## Referências
NASA PCoE, *Battery Data Set*, README.txt (arquivo original, fornecido pelo autor); https://c3.ndc.nasa.gov/dashlink/resources/133/.
