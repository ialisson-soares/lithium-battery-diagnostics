# Análise bibliográfica e auditoria NASA — SoH

Esta pasta reúne a fundamentação bibliográfica e a auditoria dos dados de envelhecimento NASA para a frente de *State of Health* (SoH) do projeto.

## Documentos

1. [Análise bibliográfica crítica](01_analise_bibliografica.md)
2. [Auditoria do NASA Battery Aging Dataset](02_auditoria_nasa.md)
3. [Matriz bibliográfica](03_matriz_bibliografica.md)
4. [Pendências e plano de continuidade](04_pendencias_e_plano.md)
5. [Relatório consolidado](05_relatorio_consolidado.md) — síntese integrada das decisões metodológicas, resultados, limitações e recomendações.

## Decisão metodológica central

O indicador principal adotado é baseado em capacidade:

\[
SoH_Q(k)=\frac{Q(k)}{Q_{ref}}\times100\%.
\]

A referência operacional principal é a primeira capacidade válida medida da própria célula (Q₀). A capacidade nominal de 2 Ah é apresentada separadamente para comparação com o critério nominal de EOL de 1,4 Ah. Re/Rct são indicadores complementares; não se calcula SoH_R nesta etapa.

## Rastreabilidade

- Referências bibliográficas: [referencias.bib](referencias.bib)
- Dados originais NASA: [02_data/NASA](../../02_data/NASA/)
- Auditoria detalhada: [00_docs/auditoria_nasa](../auditoria_nasa/)
- Modelagem de SoH: [modelagem-soh.ipynb](../../03_models/soh/modelagem-soh.ipynb)
- Investigações complementares: [investigacoes-soh.ipynb](../../03_models/soh/investigacoes-soh.ipynb)

A síntese bibliográfica não substitui a conferência integral dos PDFs com paginação antes da versão final acadêmica. As regras empíricas de reconstrução do campo NASA `Capacity` e as análises exploratórias estão identificadas como tais nos documentos.
