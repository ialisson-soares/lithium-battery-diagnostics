# 04 — Consistência e qualidade dos dados

Nada foi removido. Os pontos abaixo foram apenas sinalizados (`dados_processados/flags_operacoes.csv`, `metricas_consistencia.csv`). Limiares de plausibilidade (parâmetros meus, registrados em `scripts/07`): V ∈ [2,0; 4,25] V, T ≤ 50 °C, carga "curta" < 600 s.

| # | Achado (CALCULADO) | Células | Classificação |
|---|---|---|---|
| 1 | **Carga com V_max ≈ 8,1–8,4 V** (fisicamente impossível para 1 célula), op_idx 84, 582 amostras | B0005, B0006, B0007 | **Limitação/erro de medição** (artefato do registro); não afeta capacidade (é uma carga), mas contamina qualquer estatística de tensão de carga |
| 2 | Última operação (op_idx 615) é uma **carga truncada**: 5 amostras, 12,7 s, V_min ≈ 0 | B0005, B0006, B0007 | **Operação incompleta** |
| 3 | Carga com V_max = 4,30 V (op_idx 139), levemente acima de 4,25 V | B0018 | Variabilidade/medição (não investigada) |
| 4 | **6 valores NaN** (índices 940 e 991 de 993, nas 3 variáveis medidas), op_idx 114 | B0018 | Limitação de medição (carga) |
| 5 | **24 descargas com V_min < 2,0 V** (mín. 1,74 V), embora o corte seja 2,2 V | B0007 | **Limitação de amostragem**: o joelho da curva cai mais rápido que o passo (~9 s); a última amostra ultrapassa o corte. Não é erro de processamento |
| 6 | `Current_load` é **negativa** em 31 descargas e positiva nas demais (B0005–B0007); em B0018 é sempre positiva. As 31 descargas negativas são exatamente as do regime de amostragem lento (item 7) | B0005–B0007 | Inconsistência de convenção entre configurações de aquisição; evitada ao usar `Current_measured` |
| 7 | Passo de amostragem de ~18,7 s em 31 descargas (dentro dos ciclos 1–43) e ~9,4 s no resto | B0005–B0007 | Mudança de configuração de aquisição (hipótese; o motivo não está documentado); afeta o tamanho da rampa do trapézio (ver nota 02) |
| 8 | Dois pares de cargas consecutivas (`CC`), sem descarga entre elas | B0005–B0007 (2), B0018 (1) | Estrutura do protocolo (não investigada) |
| 9 | Nenhum tempo duplicado/não-monotônico, nenhuma capacidade ≤ 0, nenhuma temperatura > 50 °C (máx. de descarga: 38,9–42,3 °C) | todas | Sem problema |
| 10 | Medições EIS só a partir do `ciclo_ref` 19 (B0005–7); B0018 com apenas 53 medições | — | Limitação de cobertura |
| 11 | Calendário idêntico em B0005, B0006 e B0007; B0018 diferente | — | Estrutura do experimento |
| 12 | 4 descargas de B0006 e 168 de B0007 chegam a V < 2,2 V (compatível com os cortes 2,5 e 2,2 V) | B0006, B0007 | Consistente com a documentação |

## Capacidade que "sobe" durante o envelhecimento (CALCULADO)
Há aumentos ciclo a ciclo da capacidade NASA em 36 (B0005), 27 (B0006), 47 (B0007) e 21 (B0018) transições; o maior salto é de 0,088 / 0,152 / 0,098 / 0,131 Ah. Nenhum é erro de extração: a integral independente reproduz os mesmos saltos (ver figuras da nota 02). Os grandes saltos ocorrem preferencialmente após **intervalos longos** entre descargas (a correlação entre o intervalo e a variação de capacidade é de +0,37 a +0,79, e a maioria das altas > 0,03 Ah ocorre após intervalos > 3× a mediana: 4 de 5 em B0005, 5 de 8 em B0006, 4 de 4 em B0007 e 8 de 9 em B0018). Isso é **compatível** com recuperação por repouso, que é um fenômeno físico plausível, mas é uma hipótese: não separei o efeito de outras variáveis (temperatura, etc.).

## Alterações bruscas em Re e Rct
Não há saltos isolados que se destaquem; as maiores variações entre medições consecutivas fazem parte da dispersão descrita na nota 03.

## Sobre erros de extração e processamento
O inventário bate com o total de operações e a ordem cronológica é monotônica (sem erro de extração evidente). O erro "aparente" de ΔQ (completa) vs NASA foi rastreado a uma **diferença de definição** (limite de tensão e rampa do trapézio), não a bug de processamento: a réplica reproduz os valores NASA com resíduo ≤ 5×10⁻⁵ Ah.

## Limitações
Os limiares de plausibilidade são arbitrários e documentados; não foram comparados a registros de bancada da NASA. As ocorrências 3 e 8 não foram investigadas além da sinalização.
