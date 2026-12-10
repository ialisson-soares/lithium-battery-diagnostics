# Auditoria dos datasets NASA de envelhecimento de baterias Li-ion (B0005, B0006, B0007, B0018)

TCC — Monitoramento, Estimação de Estado e Diagnóstico de Baterias Li-ion em Sistemas Embarcados Conectados (EPUSP).

**Ambiente:** Python 3.12.3, numpy 2.5.4, scipy 1.18.1, pandas 3.0.6, matplotlib 3.11.2. Arquivos `.mat` lidos em modo leitura, sem alteração.

**Respostas diretas às 7 perguntas do prompt:** `notas/06_respostas_perguntas.md`.

## Conclusões principais
1. **Estrutura:** cada `.mat` tem uma struct com o campo `cycle` (616 operações em B0005/6/7; 319 em B0018); cada operação tem `type`, `ambient_temperature`, `time` (date vector) e `data`. Detalhes: `notas/01`.
2. **Capacity:** reproduzida a ≤ 5×10⁻⁵ Ah em todas as 636 descargas pela integral de |`Current_measured`| até a 1ª amostra com V ≤ 2,7 V (consistente com a documentação "descarga até 2,7 V"), mesmo em células descarregadas além disso. Detalhes: `notas/02`.
3. **A integral de toda a descarga difere da NASA** em 0,2% (B0005) a 1,3% (B0007) em média, por **diferença de definição** (corte de tensão e rampa do trapézio), não por erro da NASA.
4. **Impedância:** Re e Rct sobem em B0005–B0007 (≈ +11 a +18 mΩ/100 ciclos); Re/Rct são, segundo o README original, resistências estimadas do eletrólito e de transferência de carga (Ω); o método de estimação não é documentado. Detalhes: `notas/03`.
5. **Qualidade:** artefatos como V ≈ 8 V numa carga (B0005–7), cargas truncadas, NaN em B0018. Nada foi removido. Detalhes: `notas/04`.
6. **SoH:** recomendação em `notas/05` (Q_ref = capacidade inicial medida; capacidade até limite de tensão fixo, com cruzamento interpolado).

## Como reproduzir
```bash
cd scripts
python3 01_inspecionar_mat.py B0005 B0006   # estrutura (Etapa 1)
python3 02_inventario_operacoes.py          # inventário
python3 03_extrair_capacidade.py
python3 04_integrar_corrente.py             # parâmetro I_LIM = 0,5 A
python3 05_extrair_impedancia.py
python3 07_auditar_consistencia.py
python3 06_gerar_graficos.py
python3 08_gerar_notas.py                   # regenera tabelas das notas a partir dos CSVs
```
Os arquivos `.mat` devem estar em `/mnt/user-data/uploads` (ajustável em `scripts/common.py`).

## Parâmetros e decisões registradas
`I_LIM` = 0,5 A (período sob carga); carga "curta" < 600 s; plausibilidade V ∈ [2,0; 4,25] V, T ≤ 50 °C; `ciclo_desc` = contagem de descargas; `ciclo_ref` (EIS) = descargas já concluídas antes da medição.

## Fontes
NASA PCoE, *Battery Data Set*, README.txt (original, fornecido pelo autor); DASHlink (https://c3.ndc.nasa.gov/dashlink/resources/133/); data.gov (https://catalog.data.gov/dataset/li-ion-battery-aging-datasets). **Limitação:** o README não descreve como `Capacity`, `Re` e `Rct` foram calculados.
