# 4. Pendências e plano de validação

## 4.1. Pendências bibliográficas

- [ ] Ler integralmente os sete PDFs versionados em `01_literature/` e registrar páginas/equações/tabelas que sustentam cada afirmação.
- [ ] Confirmar título, autoria, DOI e paginação diretamente na primeira página de cada PDF.
- [ ] Extrair de Berecibar et al. (2016) a tabela/classificação exata de métodos e requisitos de aplicação.
- [ ] Extrair de Su et al. (2024) as definições completas de SoH_C, SoH_R e SoH_E e as diferenças entre célula, módulo e pack.
- [ ] Revisar Plett Parts 1–3 para distinguir precisamente a formulação de estados, parâmetros, capacity fade e power fade.
- [ ] Conferir as equações e critérios de comparação de ECM em Hu, Li e Peng (2012).
- [ ] Registrar Xing et al. (2014) na parte de SoC/OCV/temperatura, sem atribuir-lhe contribuição direta sobre SoH.

**Motivo:** nesta versão, o conector permitiu confirmar os PDFs existentes e recuperar metadados e conteúdo público indexado, mas não disponibilizou o conteúdo binário integral dos PDFs para extração de texto. Não foram inventados números de página ou citações literais.

## 4.2. Pendências da auditoria NASA

- [ ] Testar a robustez de `Q_ref`: primeira descarga válida versus média das primeiras 3 ou 5 descargas.
- [ ] Quantificar o efeito do passo de amostragem (~9,4 s versus ~18,7 s) por subamostragem controlada e comparação com integração de referência.
- [ ] Avaliar a sensibilidade da capacidade à interpolação do cruzamento de 2,7 V e à escolha do sinal/canal de corrente.
- [ ] Verificar se o protocolo de descarga a 2 A é comparável ao ensaio futuro da bancada; registrar C-rate efetivo com base na capacidade real da célula.
- [ ] Investigar os aumentos pontuais de capacidade com dados de repouso, temperatura e histórico operacional antes de atribuir causa.
- [ ] Identificar, se possível, a metodologia original da NASA para estimação de Re e Rct, incluindo circuito equivalente, frequência e algoritmo de ajuste.
- [ ] Confirmar a semântica do critério EOL por célula e não pressupor que todas as séries alcancem 1,4 Ah.

## 4.3. Protocolo recomendado para a bancada

O protocolo abaixo é uma proposta metodológica a ser validada com os requisitos de segurança e limites da célula selecionada. Não é uma instrução para operar uma célula sem circuito de proteção, supervisão e instrumentação adequados.

1. Selecionar uma célula e registrar fabricante, modelo, química, capacidade nominal, histórico e limites de operação.
2. Estabelecer condições repetíveis de carga completa, repouso e temperatura.
3. Executar descarga de corrente constante dentro dos limites especificados pelo fabricante.
4. Registrar amostras sincronizadas de tempo, tensão terminal, corrente e temperatura.
5. Encerrar a descarga no limite de tensão definido para o protocolo.
6. Integrar a corrente por regra trapezoidal, incluindo o cruzamento interpolado no limite, sem integrar a cauda após desconexão.
7. Repetir o ensaio de referência inicial para avaliar dispersão e definir `Q_ref`.
8. Repetir a medição periodicamente sob as mesmas condições.
9. Calcular `SoH_Q` e reportar incerteza/variabilidade da medição.
10. Se for medido indicador resistivo, declarar se é pulso DC ou EIS e registrar SOC, temperatura, amplitude, duração ou faixa de frequência.

A escolha de 2,7 V no NASA não deve ser transferida automaticamente para uma célula diferente: o limite de bancada deve respeitar a especificação do fabricante e a química da célula escolhida.

## 4.4. Definições e convenções que devem constar no relatório

| Item | Convenção recomendada |
|---|---|
| Índice principal | SoH baseado em capacidade (`SoH_Q`) |
| Unidade de capacidade | Ah |
| Referência | Capacidade inicial medida da mesma célula sob protocolo equivalente |
| Normalização nominal | Apresentar separadamente, quando necessário para comparação com EOL de fabricante/dataset |
| Corrente integrada | Corrente medida na saída da bateria, com convenção de sinal declarada |
| Método numérico | Integração trapezoidal |
| Limite de descarga | Valor fixo documentado e adequado à célula |
| Cruzamento do limite | Interpolação entre amostras adjacentes |
| Temperatura | Medida e reportada; controlar quando possível |
| Resistência | Indicador complementar; método e condições obrigatoriamente declarados |
| Ciclo | Contagem explícita de descargas válidas, não índice bruto da operação MATLAB |
| Dados ausentes/anômalos | Sinalizar e preservar; nunca remover sem registrar regra e impacto |

## 4.5. Critérios de aceitação da análise

A etapa pode ser considerada documentada quando:
- a fórmula e a referência de SoH estiverem explicitadas;
- a origem e a unidade de cada variável estiverem rastreáveis;
- o método de cálculo da capacidade puder ser reproduzido;
- as condições de ensaio e limitações do dataset estiverem registradas;
- anomalias e ciclos excluídos estiverem justificados;
- resultados de capacidade e resistência não forem confundidos;
- a distinção entre dado documentado, resultado calculado, hipótese e recomendação for mantida.

## 4.6. Decisão final para PF1

A entrega de PF1 deve permanecer no escopo reduzido definido na proposta do projeto: demonstração offline de SoH baseada em capacidade com dados públicos NASA. Não é necessário implementar neste momento RUL, ML, EIS embarcada ou estimação online de SoH. A contribuição esperada é uma definição clara, reprodutível e criticamente justificada, não a construção de um algoritmo complexo sem dados e validação suficientes.
