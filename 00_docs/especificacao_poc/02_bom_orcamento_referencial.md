# BOM e orçamento referencial da PoC — PF1

**Data da consulta:** 11/12/2026  
**Aplicação:** PoC de uma célula LiFePO₄ A123 ANR26650M1-B  
**Status:** referência de orçamento, não cotação nem autorização de compra.

## 1. Decisão de arquitetura

Manter a configuração recomendada em D6:
- ESP32-DevKitC V4;
- INA226 para corrente bidirecional, com shunt externo 10 mΩ e ligação Kelvin;
- ADS1115 para tensão e NTC;
- NTC Vishay NTCLE100E3103JB0;
- USB serial/CSV como primeira interface;
- célula A123 ANR26650M1-B, condicionada à confirmação de autenticidade e disponibilidade.

A montagem de potência e a proteção devem ser definidas depois de conhecer a célula física, a bancada e a corrente de curto presumida. O orçamento abaixo não autoriza compra de célula nem montagem.

## 2. Preços de referência encontrados

| Item | Referência comercial consultada | Preço exibido | Observação |
|---|---|---:|---|
| ESP32-DevKitC V4 WROOM-32D | Smart Kits | R$ 56,90 | Módulo genérico compatível; confirmar chip USB, pinagem e procedência |
| ADS1115 16 bits | Piscaled | R$ 18,40 | Módulo OEM; confirmar CI original, pull-ups e alimentação a 3,3 V |
| INA226 CJMCU226 | Eletrônica da China | R$ 26,47 | Listagem de módulo genérico; conferir shunt embarcado e terminais IN+/IN− antes de usar |
| NTCLE100E3103JB0 | TME | US$ 0,38 | Preço unitário listado; frete, tributos e câmbio não incluídos |
| Célula A123 ANR26650M1-B | LiFePO4 Cells / Litio Store | Sob consulta | Fornecedor informa pedido mínimo de 4 unidades e envio da China; solicitar cotação e documentação do lote |
| Shunt externo 10 mΩ, 4 terminais, 0,1% | A definir | Sem preço confirmado | Exigir tolerância, coeficiente térmico, potência e conexão Kelvin |
| Resistores 100 kΩ 0,1%, 10 kΩ 0,1%, capacitor 100 nF | A definir | Sem preço consolidado | Comprar em distribuidor com especificação e tolerância identificáveis |
| Fusível DC, suporte, desconexão independente, cabos e conectores | A definir | Sem preço confirmado | Seleção depende da corrente de curto e capacidade de interrupção |
| Fonte/carregador CC-CV LiFePO₄ e carga eletrônica CC | Laboratório/compra | Sem preço confirmado | Verificar disponibilidade no laboratório antes de comprar |
| Multímetro e referência de corrente/temperatura | Laboratório/compra | Sem preço confirmado | A calibração exige instrumentos adequados e incerteza conhecida |

**Subtotal dos três módulos com preço em reais (ESP32 + ADS1115 + INA226): R$ 101,77.** Esse subtotal não representa o custo da PoC. Exclui célula, NTC, shunt, passivos, montagem, proteção, cabos, instrumentos e equipamentos de carga/descarga. O preço do NTC está em dólar e não foi convertido.

## 3. Recomendações de compra

1. Comprar primeiro os módulos de aquisição somente após conferir os esquemas e as dimensões dos breakout boards.
2. Para o INA226, não assumir que o shunt que acompanha o módulo atende ao projeto. O shunt final é 10 mΩ, 4 terminais, 0,1%; pode ser necessário substituir/remover o shunt da placa e refazer as conexões Kelvin.
3. Não comprar célula A123 em marketplace sem rastreabilidade. Solicitar foto do código gravado, datasheet correspondente ao lote, origem e condição de armazenamento.
4. Não comprar carregador genérico para Li-ion NMC. A célula candidata é LiFePO₄ e requer perfil de carga compatível com sua ficha técnica.
5. Não comprar fusível com valor arbitrado de 0,5 A ou 1 A. Dimensionar corrente nominal, curva, tensão DC e capacidade de interrupção após estimar a corrente de curto e revisar a topologia.
6. Consultar o laboratório antes de adquirir fonte, carga eletrônica, multímetro ou instrumentos que talvez já estejam disponíveis.

## 4. Referências de preço e produto

- ESP32-DevKitC V4: [Smart Kits — ESP32](https://www.smartkits.com.br/embarcados/esp32)
- ADS1115: [Piscaled — módulo ADS1115](https://www.piscaled.com.br/modulo-conversor-analogico-digital-ads1115)
- INA226: [Eletrônica da China — módulo CJMCU226](https://eletronicadachina.com.br/produto/iic-i2c-interface-bi-direcional-zero-drift-breakout-board-para-arduino-sensor-de-monitoramento-de-tensao-atual-ina226-cjmcu226)
- NTC: [TME — NTCLE100E3103JB0](https://www.tme.com/br/pt/katalog/elementos-passivos_112309/)
- Célula: [LiFePO4 Cells — A123 ANR26650M1B](https://www.lifepo4cells.eu/pt/cell/a123-anr26650m1b-2-5ah-lifepo4-cell/)
- Datasheet A123: [ANR26650M1-B Technical Data](https://e2e.ti.com/cfs-file/__key/communityserver-discussions-components-files/196/ANR-A123-26650.pdf)
- Datasheet INA226: [Texas Instruments](https://www.ti.com/lit/ds/symlink/ina226.pdf)
- Datasheet ADS1115: [Texas Instruments](https://www.ti.com/lit/ds/symlink/ads1115.pdf)
- Datasheet NTC: [Vishay NTCLE100E3](https://www.vishay.com/docs/29049/ntcle100e3.pdf)

## 5. Decisão de orçamento

**Não fixar um custo total neste momento.** O valor da célula original é sob consulta, e a maior parte do custo e do risco está nos equipamentos de bancada, instrumentação de referência e proteção. O orçamento total só deve ser fechado depois de:
- confirmar se a POLI/laboratório dispõe de fonte CC/CV, carga eletrônica e instrumentos;
- obter cotação rastreável da célula;
- definir o circuito de proteção e o shunt definitivo;
- cotar os componentes restantes no mesmo fornecedor para reduzir frete.

O subtotal de R$ 101,77 é apenas um indicador inicial dos três módulos eletrônicos listados, não um orçamento de aquisição completo.
