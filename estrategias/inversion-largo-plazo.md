# Inversión a largo plazo, fundamentales y rentas

Idea común: no se opera la señal de precio de corto plazo, se captura la
rentabilidad del activo (mercado, beneficios, dividendos, intereses) durante
años. El riesgo central no es la comisión por operación, sino el coste
recurrente (TER), la fiscalidad al vender/traspasar y abandonar la estrategia
en la caída. En España, el vehículo importa tanto como la estrategia:
los **fondos de inversión** permiten traspasos entre fondos sin tributar
(diferimiento fiscal hasta el reembolso), mientras que vender un **ETF**
tributa como ganancia patrimonial en ese momento. Intermediarios y asesores
deben estar registrados en la **CNMV**.

| ID | Estrategia | Reglas | Parámetros | Horizonte | Activos/vehículos | Cuándo falla | Riesgo | Dif. | Kraken |
|---|---|---|---|---|---|---|---|---|---|
| L01 | Indexación buy & hold | Replicar un índice amplio (MSCI World, S&P 500, ACWI) con fondo indexado o ETF de bajo TER; mantener y rebalancear solo por aportaciones | TER objetivo <0,30 %; réplica física preferente; acumulación vs distribución | 10+ años | Fondos indexados, ETF | Arrastra la caída completa del índice (−50 % histórico en crisis); concentración en pocas megacaps | Medio | 1 | no |
| L02 | DCA a largo plazo | Aportación fija mensual al índice/cartera pase lo que pase; promedia el precio de entrada y elimina el market timing. Mecánica en G03 | Importe y día fijos; revisar 1 vez/año | 5+ años | Fondos, ETF, cripto (G03) | Mercado alcista continuo: el lump sum suele ganar; activo en declive estructural | Medio-bajo | 1 | parcial |
| L03 | Value investing | Comprar empresas por debajo de su valor intrínseco estimado (PER, EV/EBITDA, FCF yield bajos vs historia/sector) con margen de seguridad; vender al acercarse al valor justo o si la tesis se rompe | Margen de seguridad 25–40 %; cartera 15–30 valores; revisión trimestral | 3–10 años | Acciones, fondos value | Trampa de valor: barato porque el negocio se deteriora; la prima value puede tardar una década (ver Q07) | Medio-alto | 4 | no |
| L04 | Growth | Priorizar compañías con crecimiento acelerado y sostenible de ingresos/beneficios (y reinversión rentable, ROIC alto); pagar múltiplos exigentes solo si el crecimiento los compensa | Crecimiento ventas >15 %; PEG, ROIC; stop por tesis, no por precio | 3–10 años | Acciones, fondos growth/temáticos | Múltiplos que se comprimen al subir tipos; crecimiento que no llega: caída doble (beneficios + múltiplo) | Alto | 4 | no |
| L05 | Dividendos y rentas | Cartera de empresas con dividendo recurrente y creciente (aristócratas del dividendo) o fondos de distribución; reinvertir o cobrar como flujo de caja | Rentabilidad por dividendo 2–5 %; payout sostenible <70 %; crecimiento del dividendo | 5+ años | Acciones, ETF/fondos de dividendos | Recorte del dividendo en crisis; sesgo a sectores maduros; en España el dividendo tributa cada año (base del ahorro) aunque se reinvierta vía compra | Medio | 3 | no |
| L06 | Escalera de bonos/letras | Comprar bonos/letras del Tesoro con vencimientos escalonados (p. ej. 1, 2, 3, 5 años) y mantener a vencimiento; al vencer, reinvertir en el tramo largo. Flujo de caja predecible | Tramos y duración media objetivo; calidad crediticia mínima | 1–10 años | Letras/bonos Tesoro, fondos monetarios/renta fija | Inflación por encima del cupón (pérdida real); subida de tipos si hay que vender antes; riesgo de crédito del emisor | Bajo-medio | 2 | no |
| L07 | Inversión por factores | Primas sistemáticas value/quality/low-vol/momentum con selección por ratios y rebalanceo periódico. Ficha completa en Q07 | Scoring por factor; rebalanceo trimestral/anual | 5+ años | Acciones, ETF factoriales | Primas que desaparecen una década; crowding; costes de rotación | Medio | 4 | no |
| L08 | Elección de vehículo en España: fondo vs ETF | Misma estrategia, distinto envoltorio: fondo indexado (traspaso sin tributar, TER a veces mayor, sin comisión de compra en muchas plataformas) vs ETF (TER menor, tributa al vender, comisión de corretaje y spread, custodia según bróker) | Comparar coste total: TER + corretaje + custodia + impacto fiscal del diferimiento | — | Fondos vs ETF | Elegir solo por TER ignorando fiscalidad, o solo por fiscalidad pagando TER alto durante décadas | — | 2 | no |

Notas para el simulador:

- Modelar **TER como drag anual** sobre el capital, no como comisión por
  operación; y dividendos/cupones con su retención fiscal.
- El diferimiento por traspasos (L08) solo se ve si el simulador modela
  impuestos al vender: sin eso, fondo y ETF parecen idénticos salvo TER.
- Métricas propias: rentabilidad anualizada neta de costes e impuestos,
  máxima caída, y «riesgo de abandono» (qué caída haría vender al inversor).
- Datos: índices con dividendos reinvertidos (total return), sin sesgo de
  supervivencia en value/growth/dividendos.
