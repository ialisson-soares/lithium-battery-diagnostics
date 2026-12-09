# 05 — Recomendação de referência de capacidade para o SoH

## Objetivo
Decidir qual capacidade usar em $SoH_Q(k)=Q(k)/Q_{ref}\times100\%$, considerando definição física, padronização, rastreabilidade e reprodução em bancada, e não só o menor erro numérico.

## Evidências usadas (resumo das notas 02 e 04)
1. `Capacity` ≡ coulomb counting até a 1ª amostra com V ≤ 2,7 V (réplica com resíduo ≤ 5×10⁻⁵ Ah em 636 descargas).
2. As quatro células tiveram **cortes de descarga distintos** (2,7/2,5/2,2/2,5 V, README original), mas a `Capacity` usa um **limite comum de 2,7 V**, o que a torna comparável entre células.
3. A capacidade medida inicial varia entre células, e o "SoH vs 2 Ah" mistura variabilidade de fabricação com envelhecimento:

| Célula | Q₀ medida (Ah) | SoH inicial vs 2 Ah (%) | SoH final, ref. Q₀ (%) | SoH final, ref. 2 Ah (%) | 1º ciclo <70% (ref. Q₀) | 1º ciclo <70% (ref. 2 Ah) |
|---|---:|---:|---:|---:|---:|---:|
| B0005 | 1.8565 | 92.8 | 71.4 | 66.3 | 162 | 125 |
| B0006 | 2.0353 | 101.8 | 58.3 | 59.3 | 102 | 109 |
| B0007 | 1.8911 | 94.6 | 75.7 | 71.6 | não atingido | não atingido |
| B0018 | 1.8550 | 92.8 | 72.3 | 67.1 | não atingido | 97 |

Com Q₀ medida, todas as células começam em 100% e o fim de vida de 70% corresponde a limiares diferentes (≈ 1,30 / 1,42 / 1,32 / 1,30 Ah). O critério documentado de 1,4 Ah (70% de 2 Ah) é atingido mais cedo ("mais severo") em B0005, B0007 e B0018 e mais tarde em B0006, em relação a 70% de Q₀. B0007 **não atinge** 70% com nenhuma das referências, e B0018 só atinge com a referência de 2 Ah, dentro dos dados.

## Comparação das alternativas
| Alternativa | Vantagens | Limitações / validade |
|---|---|---|
| **1. `Capacity` NASA** | Reproduz-se exatamente; limite comum (2,7 V) entre células; rastreável ao arquivo; sem processamento | Depende de uma regra não documentada em código (resolução de ~9–19 s, ≈ +0,2% vs "exatamente 2,7 V"); só descargas com corte ≤ 2,7 V |
| **2. Integração completa** | Usa todo o registro | Mistura cortes diferentes entre células (B0007 até 1,7 V) e **inclui a cauda/rampa** pós-desconexão; viés de definição, não de medição |
| **3. Capacidade em intervalo de tensão padronizado (ex.: interpolada exatamente em 2,7 V)** | Definição física limpa e independente do passo de amostragem; reprodutível em qualquer bancada | Em B0005, só 5 descargas chegam a 2,5 V (então 2,7 V é o único limite comum viável); depende da interpolação linear |
| **4. Protocolo de referência (descarga CC lenta, T controlada, periódica)** | Melhor padronização; separa envelhecimento de efeitos de taxa/temperatura | **Não existe no dataset** (descargas sempre a 2 A, 24 °C): precisaria ser feito na bancada |

**Q_ref:** a capacidade inicial **medida** da própria célula é preferível à nominal (2 Ah) para um SoH que quer isolar o envelhecimento, pois elimina a variabilidade de fabricação (ver tabela acima: de 92,8% a 101,8% "no ciclo 1" contra 2 Ah). Ressalva: ela herda o ruído de uma única medição inicial; usar a média das primeiras descargas (n ≥ 3) reduz isso. Isso não foi testado nos dados; é uma sugestão.

## Recomendação
1. **Para validar/treinar estimadores com o dataset NASA:** usar a **`Capacity` NASA** como rótulo de capacidade (por ser reproduzível e de limite comum), e **$Q_{ref}$ = capacidade inicial medida** de cada célula; reportar SoH também com a referência nominal de 2 Ah apenas para comparar com a literatura/EOL de 1,4 Ah.
2. **Para a bancada do TCC (baixo custo):** adotar a definição **3**: coulomb counting de |I| (integração trapezoidal, mesma de `04_integrar_corrente.py`) em descarga **CC**, com limite de tensão fixo (2,7 V sugerido por ser o limite comum documentado), com **cruzamento interpolado exatamente no limite**, temperatura registrada e controlada, e Q_ref medida no mesmo protocolo. Essa definição reproduz a `Capacity` NASA a menos da resolução de amostragem (~0,2% medido aqui) e não depende de o equipamento amostrar mais ou menos rápido.
3. Não usar a integração completa nem a capacidade nominal como Q_ref sem declarar o viés correspondente.

## Verificações ainda necessárias
- Descobrir (ou perguntar ao PCoE) como `Re` e `Rct` foram estimados, já que o README original não descreve o método.
- Quantificar o efeito do passo de amostragem repetindo a integração com subamostragem dos dados (não feito).
- Testar a robustez de Q_ref (1ª descarga vs média das n primeiras).
- Checar na bancada: exatidão do sensor de corrente (correntes residuais de alguns mA aparecem na cauda dos dados NASA), taxa de amostragem e temperatura; verificar se descarga a 2 A (~1C aprox.) é viável com o hardware.
- Confirmar a hipótese de recuperação por repouso (saltos de capacidade) com controle de repouso e temperatura.
- Verificar se 70% de Q₀ ou 1,4 Ah (70% do nominal) será o critério de fim de vida do TCC.

## Limitações
Quatro células, mesma temperatura (24 °C) e mesma corrente de descarga (2 A); resultados não se estendem a outras condições. As recomendações são julgamento de projeto, não resultado calculado.
