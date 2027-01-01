# Opciones

Estrategias sobre volatilidad implícita, tiempo (theta) y griegas, no
solo dirección. En el simulador exigen cadena de opciones histórica,
vencimientos, asignación y superficie de IV; con precio del subyacente
solo, el resultado es ficticio. Kraken spot no ofrece opciones: viabilidad
«no» en todas (venue distinto: bróker de opciones, Deribit para BTC/ETH).

| ID | Estrategia | Idea / reglas | Requisitos | Activos | Cuándo falla | Riesgo | Dif. | Kraken |
|---|---|---|---|---|---|---|---|---|---|
| O01 | Covered call | Tener activo y vender calls OTM mensuales delta 0,20–0,30; rolar si se acerca al strike | 100 acciones/contrato o ETF; cadena | A ETF C | Subida fuerte (techo) y caída (prima no amortigua) | Medio | 3 | no |
| O02 | Cash-secured put / wheel | Vender puts con efectivo reservado; si asignan, covered calls; repetir | Capital para 100 acciones/contrato | A ETF | Caída sostenida acumula activo cayendo; aciertos pequeños, pérdida grande | Medio-alto | 3 | no |
| O03 | Vertical spreads | Comprar/vender mismo vencimiento distinto strike: riesgo definido. Credit con IV alta, debit dirección con IV baja; gestión 50 % beneficio | Cadena, capital bajo-medio | Índices ETF A | Movimiento rápido contra el spread; pin risk | Medio | 3 | no |
| O04 | Iron condor / short strangle | Vender put spread + call spread delta ~0,15, 30–45 días, cerrar 50 % o a 21 días: gana en rango con IV cayendo | Cadena, márgenes, tamaño pequeño | Índices | Gaps/explosiones de vol: pérdida grande vs prima | Alto | 4 | no |
| O05 | Long straddle/strangle | Comprar call+put: gana si movimiento real > IV descontada (eventos); o delta-neutral con gamma scalping | IV histórica, cadena, prima cara | A índices C | IV crush post-evento y theta: lo habitual | Alto | 4 | no |
| O06 | Calendar/diagonal spreads | Vender opción cercana, comprar lejana mismo strike: cobrar theta y diferencia de IV entre vencimientos | Cadena completa por vencimientos | Índices A | Movimiento fuerte fuera de zona rentable | Medio-alto | 4 | no |

## Ampliación 2026-12-28 (O07–O17)

Acceso España: MEFF (IBEX 35 estilo europeo 1 €/punto, acciones 100
títulos; en 2026-11 BME extendió opciones europeas liquidadas por
diferencias a 46 cotizadas europeas), Eurex y Cboe vía bróker. Cadenas
históricas con bid/ask y griegas son de pago (ORATS/Cboe DataShop/ThetaData);
EOD no valida 0DTE ni gamma scalping. Fiscalidad: ganancia/pérdida
patrimonial al liquidar/extinguir, no al cobrar la prima (AEAT art. 37.1.m).

| ID | Estrategia | Idea / reglas | Requisitos | Activos | Cuándo falla | Riesgo | Dif. | Kraken |
|---|---|---|---|---|---|---|---|---|
| O07 | Variance risk premium delta-hedged | Vender vol ATM 30–45d si IV>RV esperada, cubrir delta, alas riesgo definido | Cadena, cobertura futuro/ETF | Índices | Salto/gap, RV>>IV | Alto | 4 | no |
| O08 | Skew trade risk reversal 25Δ | Vender put 25Δ/comprar call 25Δ skew extremo vs historia; delta neutra inicial | Superficie vol por delta | Índices/acciones | Crash, skew más extremo | Alto | 4 | no |
| O09 | Gamma scalping delta-hedged | Comprar straddle IV baja, cubrir delta vendiendo subidas/comprando caídas | Datos intradía, griegas | Índices/acciones evento | Lateral, IV crush, costes cobertura | Alto | 5 | no |
| O10 | Curva futuros VIX contango/decay ETP | Corto M1/largo M2 o corto vol solo contango con filtros; ETP largo = cesta rodante con decay | Curva futuros VIX completa | VIX/VSTOXX | Spike, inversión curva | Alto | 4 | no |
| O11 | 0DTE riesgo definido intradía | Iron fly/condor/verticales día vencimiento, ventana fija, cierre objetivo/stop/hora | Cadena intradía minuto/tick | SPXW, Europa semanal | Gamma extrema, noticias | Alto | 5 | no |
| O12 | Dispersion índice vs componentes | Corto straddles índice, largo cesta componentes vega/varianza, delta neutra | Cadenas índice+componentes | SPX/EURO STOXX 50 | Crisis correlación realizada > implícita | Alto | 5 | no |
| O13 | Tail hedging / collar presupuesto | Puts OTM 3–12m presupuesto fijo, put spread o collar vendiendo call; monetizar por regla | Cadena OTM histórica | Índices/cartera RV | Años sin crash, caída gradual | Medio | 3 | no |
| O14 | LEAPS sustituto acciones / PMCC | Call LEAPS delta 0,70–0,90, vender calls cortas OTM contra ella | Cadena larga, dividendos | Acciones/ETF | Caída prolongada, IV cae, sin dividendos | Medio-alto | 3 | no |
| O15 | Ratio spreads / backspreads | 1×2 monetizar IV/skew o backspread movimiento explosivo; ala si riesgo definido | Cadena, skew, margen | Índices/acciones | Movimiento contra cortas desnudas | Alto | 4 | no |
| O16 | Butterfly / broken-wing nivel objetivo | 1-2-1 centrado en nivel/OI objetivo; broken-wing sesga dirección | Cadena, OI, IV strike | Índices/acciones | Precio final lejos del cuerpo | Medio | 3 | no |
| O17 | Opciones cripto Deribit IV-RV/skew | Vender/comprar vol IV vs RV, skew, calendarios, delta hedge perp; límites liquidación/colateral | API Deribit, DVOL, funding | BTC/ETH | Gaps 24/7, plataforma, sin licencia MiCA según fuentes 2026: simulación | Alto | 5 | no |
