# Cuantitativas y cross-asset

Estrategias que necesitan universo de activos, datos especiales o
infraestructura. Nota Kraken spot: sin cortos ni apalancamiento y con
0,40 %/0,80 % inicial, scalping/market making/arbitraje quedan
penalizados o inviables en real; en el simulador hay que modelar
comisiones, spread, deslizamiento y fills parciales o mienten.

| ID | Estrategia | Idea / reglas | Requisitos | Activos | Cuándo falla | Riesgo | Dif. | Kraken |
|---|---|---|---|---|---|---|---|---|---|
| Q01 | Pairs trading (cointegración) | Dos activos relacionados: z del spread >2, largo rezagado/corto líder; cierre z≈0, stop 3,5. Ficha R10 | Cointegración Engle-Granger/Johansen, cortos o versión solo-largo | A ETF C FX | Ruptura estructural de la relación | Medio-alto | 3 | parcial |
| Q02 | Arbitraje estadístico en cesta (PCA/residuos) | Modelar cada activo por factores comunes y operar el residuo idiosincrásico; cartera neutral a mercado | 20–100 activos, cortos, costes mínimos, capital alto | A C FX | Crisis: correlaciones a 1, residuo = información | Alto | 5 | no |
| Q03 | Market making | Cotizar bid/ask alrededor del mid capturando spread; quotes ajustadas por inventario/volatilidad; kill-switch | Libro en tiempo real, latencia baja, comisiones maker mínimas/rebates | C FX FU A | Selección adversa: te ejecutan antes del movimiento en contra | Alto | 5 | no |
| Q04 | Scalping / HFT básico | Micro-movimientos: desequilibrio del libro, momentum de ticks; objetivos de pocos ticks, stop inmediato | Datos tick/libro, latencia muy baja, comisiones mínimas | C FU FX | Con 0,80 % taker, matemáticamente inviable en spot | Alto | 5 | no |
| Q05 | Carry genérico | Cobrar diferencial por mantener: tipos, dividendos, funding, roll yield; largo alto carry financiado en bajo carry, filtro de volatilidad | Datos de tipos/curvas, apalancamiento moderado | FX FU C bonos | «Escaleras arriba, ascensor abajo»: unwind en crisis | Alto | 3 | no |
| Q06 | Momentum cross-sectional | Ranking por retorno 3–12 m, top decil largo, rebalanceo mensual, peso por vol inversa. Ficha M06 | Universo sin sesgo de supervivencia | A ETF C FU | Momentum crash tras suelos; lateral | Medio-alto | 3 | parcial |
| Q07 | Factor investing | Carteras por value/quality/low vol/size/dividendo; scoring por ratios, top cuartil, rebalanceo trimestral/anual | Fundamentales point-in-time, horizonte años | A ETF | Prima que tarda una década; crowding | Medio | 4 | parcial |
| Q08 | Rotación sectorial / TAA | Ranking ETF sectoriales por momentum 3–6 m, top 3–5; filtro absoluto SMA200 → efectivo si todo cae | Datos mensuales, sin apalancamiento | ETF A C | Rotaciones falsas (whipsaw), llegar tarde | Medio | 2 | parcial |
| Q09 | Volatility targeting / risk parity | Overlay de tamaño: posición = vol objetivo / vol realizada; igualar contribución al riesgo | Estimación vol/correlaciones | Todos | Gaps; correlaciones suben en crisis | Medio-bajo | 2 | sí |
| Q10 | Carry FX | Largo divisa tipos altos, corto tipos bajos, cobrando swap; filtro tendencia y vol | Tipos/swaps, apalancamiento 2–5x | FX | Unwinds risk-off; devaluaciones emergentes | Alto | 3 | no |
| Q11 | Momentum/reversión cruces FX | Tendencia en majors (medias/ruptura diario); reversión z-score en cruces estables (AUD/NZD) | Datos diarios, apalancamiento habitual | FX | Intervenciones bancos centrales | Medio-alto | 2 | no |
| Q12 | Tendencia CTA (managed futures) | Tendencias largas largo/corto en decenas de mercados, tamaño por volatilidad, diversificado | Futuros continuos con roll ajustado, márgenes, capital alto | FU | Años laterales; reversiones en V | Medio | 4 | no |
| Q13 | Carry / roll yield futuros | Largo mercados en backwardation (roll positivo), corto contango fuerte; señal prima curva anualizada | Curva completa de vencimientos, roll mensual | FU | Inversión de curva; spikes (VIX) liquidan cortos | Alto | 4 | no |
| Q14 | Spreads calendario / relative value | Largo un vencimiento corto otro, o sustitutos (crack, oro-plata, 2s10s); z-score del spread | Varios vencimientos, márgenes de spread | FU | Cambios estructurales oferta/demanda | Medio-alto | 4 | no |
