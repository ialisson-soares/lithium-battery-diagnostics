# Análise bibliográfica de SoH e auditoria NASA

**Projeto:** Monitoramento, Estimação de Estado e Diagnóstico de Baterias Li-ion em Sistemas Embarcados Conectados — EPUSP  
**Escopo:** fundamentação do indicador de State of Health (SoH), análise crítica das referências disponíveis no repositório e consolidação da auditoria do NASA Battery Aging Dataset.  
**Versão:** 1.0 — 09/12/2026  
**Branch:** `main`

## Objetivo

Esta pasta reúne a fundamentação e as evidências que sustentam a escolha de uma definição operacional de SoH baseada em capacidade, além da auditoria dos dados NASA B0005, B0006, B0007 e B0018.

A análise distingue explicitamente:
- **documentado:** informação descrita pela publicação, pelo README original do dataset ou pela documentação do repositório;
- **calculado:** resultado reproduzido a partir dos arquivos e tabelas existentes no repositório;
- **interpretação:** leitura crítica das evidências;
- **recomendação:** decisão metodológica proposta para o TCC;
- **pendência:** questão ainda não resolvida ou que exige acesso/ensaio adicional.

> **Limite de rastreabilidade bibliográfica:** os PDFs estão versionados em `01_literature/`, mas o conector GitHub disponível nesta execução não expôs o conteúdo binário dos PDFs para leitura integral. A análise bibliográfica abaixo foi construída a partir dos metadados bibliográficos confirmados e do conteúdo público indexado (resumos, descrição editorial e trechos acessíveis). Portanto, ela é uma análise crítica fundamentada, mas não deve ser confundida com uma revisão página a página dos sete PDFs. A verificação integral de equações, tabelas, condições experimentais e páginas específicas está registrada como pendência.

## Conteúdo

1. [Análise bibliográfica crítica](01_analise_bibliografica.md)
2. [Auditoria do NASA Battery Aging Dataset](02_auditoria_nasa.md)
3. [Matriz comparativa das referências](03_matriz_bibliografica.md)
4. [Pendências e plano de validação](04_pendencias_e_plano.md)
5. [Referências bibliográficas](referencias.bib)

## Conclusão metodológica resumida

Para a etapa atual do TCC, recomenda-se utilizar o **SoH baseado em capacidade** como indicador principal:

```math
SoH_Q(k)=\frac{Q(k)}{Q_{ref}}\times100\%
```

em que `Q(k)` é a capacidade medida no ciclo `k` e `Q_ref` é a capacidade inicial de referência da mesma célula, medida sob protocolo equivalente. A resistência/impedância deve ser tratada como indicador complementar, não como substituto direto da capacidade.

No dataset NASA, recomenda-se usar o campo `Capacity` como rótulo de capacidade para análise offline, pois a auditoria existente reproduz esse campo por integração de `Current_measured` até a primeira amostra com tensão menor ou igual a 2,7 V, com erro máximo de aproximadamente `5×10⁻⁵ Ah` nas 636 descargas. Para uma implementação experimental própria, recomenda-se integração trapezoidal com cruzamento interpolado exatamente no limite de tensão fixo, corrente e temperatura registradas e `Q_ref` medida no mesmo protocolo.

## Como navegar

- A análise bibliográfica discute o significado de SoH, índices de capacidade/resistência/energia e famílias de métodos.
- A auditoria NASA concentra os resultados quantitativos já obtidos; os relatórios originais e arquivos processados permanecem em `00_docs/auditoria_nasa/`.
- A matriz identifica o papel de cada referência e evita atribuir às publicações de SoC/modelagem conclusões que elas não investigam diretamente sobre SoH.
- As pendências separam o que pode ser concluído com os dados atuais do que exige acesso integral às publicações ou novos ensaios.
