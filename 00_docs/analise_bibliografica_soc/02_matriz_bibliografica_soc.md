# Matriz bibliográfica — SoC

| Referência | Tema principal | Aplicação no projeto | Aderência a SoC/EKF | Limite |
|---|---|---|---|---|
| Plett (2004), Part 1 | Fundamentos de EKF e BMS | Contexto de estimação de estados e requisitos do BMS | Alta | Não calibra os ruídos do nosso EKF |
| Plett (2004), Part 2 | Modelagem e identificação | ECM, dinâmica RC e identificação de parâmetros | Alta | Ajuste não substitui validação independente |
| Plett (2004), Part 3 | Estimação de estados e parâmetros | Formulação do EKF e estimação de SoC | Muito alta | Depende da observabilidade e do erro de modelo |
| Hu, Li e Peng (2012) | Comparação de modelos equivalentes | Justificativa de Rint/1RC | Alta para ECM; indireta para EKF | Não é, por si, método de estimação de SoC |
| Xing et al. (2014) | OCV–SoC em diferentes temperaturas | Curva OCV, influência térmica e inicialização | Alta | Histerese e platô OCV precisam ser considerados |
| Berecibar et al. (2016) | Revisão de métodos de SoH | Contexto geral de BMS | Baixa | Não citar como fonte central de CC/EKF |
| Su, Xu e Dong (2024) | Revisão de SoH célula-pack | Contexto geral de BMS | Baixa | Não citar como fonte central de CC/EKF |

## Encadeamento recomendado

1. Plett Part 1: problema de estimação e arquitetura do filtro.
2. Hu et al.: comparação de modelos equivalentes.
3. Plett Part 2: identificação e discretização.
4. Xing et al.: curva OCV–SoC e dependência térmica.
5. Plett Part 3: implementação e interpretação do EKF.

## Lacunas

- Fonte específica para histerese de LiFePO₄ e modelos de histerese no ECM.
- Observabilidade de SoC em platôs OCV e propagação de erro.
- Validação independente de SoC em células A123/LiFePO₄ sob DST, US06 e FUDS.
- Projeto de ensaios e identificabilidade formal de R0, R1 e C1.
- Documentação primária do CALCE sobre SoC inicial, convenção de sinal e protocolo exato.

A classificação se refere ao escopo dos PDFs versionados. Não atribuir resultados numéricos específicos aos artigos sem conferir equação, hipótese e página da fonte original.
