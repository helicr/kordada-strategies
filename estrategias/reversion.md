# Reversión a la media

Idea común: una desviación extrema respecto a una media tiende a
corregirse. Funciona en rangos; peligrosa contra tendencias fuertes:
casi todas necesitan filtro de régimen (ADX bajo, Hurst < 0,5, SMA200)
y stop duro. Sin filtro, la reversión falla catastróficamente en
mercados en tendencia.

| ID | Estrategia | Entrada / salida | Parámetros | Timeframe | Activos | Cuándo falla | Riesgo | Dif. | Kraken |
|---|---|---|---|---|---|---|---|---|---|
| R01 | RSI clásico sobreventa | Compra RSI < 30 y recruza sobre 30; vende RSI > 70 o cruza 50 | RSI(14), 30/70 | 1h–diario | A C FX ETF | Tendencia bajista: RSI <30 semanas | Alto | 1 | sí |
| R02 | RSI-2 Connors con filtro | Compra RSI(2) < 10 y precio > SMA200; vende RSI(2) > 65 o cierre > EMA5 | RSI(2), SMA200 | Diario | A ETF C | Caída estructural que rompe SMA200 tras entrar | Medio | 2 | sí |
| R03 | Bollinger toque y reentrada | Compra perforación banda inferior con cierre de nuevo dentro; vende en banda media/superior | SMA20, 2σ (2,5σ estricta) | 1h–diario | C A FX ETF FU | Precio «camina» pegado a la banda | Alto | 2 | sí |
| R04 | Bollinger %B extremo | Compra %B < 0 girando al alza; vende %B > 1 o vuelta a 0,5 | (20,2), %B 0/1 | 1h–diario | A C FX | Como R03 con más señales | Alto | 2 | sí |
| R05 | Z-score de precio | Compra z=(precio−media N)/σ < −2; vende z→0; stop z < −3 | N=20–60, ±2, stop ±3 | 1h–diario | C A FX ETF | Cambio de régimen: la media deja de existir | Alto | 2 | sí |
| R06 | Desviación vs VWAP | Compra kσ bajo VWAP de sesión y recuperación; vende al volver a VWAP | σ sesión, k=2–3 | 1m–15m | A ETF FU C | Día de tendencia: nunca vuelve | Alto | 3 | parcial |
| R07 | Estocástico en rango | Solo ADX < 20: compra %K sobre %D bajo 20; vende sobre 80 | (14,3,3), ADX(14)<20 | 15m–4h | FX A C | El rango rompe y empieza tendencia | Alto | 2 | sí |
| R08 | CCI extremo en rango | Compra CCI < −100 girando al alza; vende CCI > +100 o vuelta a 0 | CCI(20), ±100 | 1h–diario | FU FX A | Tendencia mantiene CCI extremo | Alto | 2 | sí |
| R09 | Williams %R | Compra salida de <−80 al alza; vende salida de >−20 a la baja | %R(14), −80/−20 | 1h–diario | A FX C | Equivalente al estocástico | Alto | 1 | sí |
| R10 | Pares cointegrados (pairs) | Spread z > +2: corto caro/largo barato; cierre z≈0; stop z>3,5. Ver Q01 | ADF p<0,05, ventana 90–252, z ±2 | 1h–diario | A ETF FX C | Cointegración se rompe (noticia, fork) | Medio-alto | 5 | parcial |
| R11 | Ratio entre dos activos | Como R10 con ratio A/B y su z-score, sin test formal | Ratio, N=30–60, z ±2 | Diario | ETF A C | Correlación ≠ cointegración: deriva | Alto | 3 | parcial |
| R12 | Reversión tras gap | Compra gap bajista > k×ATR si recupera parte; vende al cerrar gap o 1–3 días. Ver B05 | Gap > 2×ATR(14) | Diario | A ETF | Gap por noticia real: sigue cayendo | Alto | 3 | no |
| R13 | Comprar la caída escalonada | Compras parciales cada −x % o −1σ; venta al recuperar media. Ver G04 | Tramos −5/−10/−15 % o z −1/−2/−3 | Diario | C ETF A | Caída larga agota capital antes del suelo | Alto | 2 | sí |
| R14 | Filtro de régimen Hurst/ADX | No es señal: permitir R01–R09 solo si Hurst < 0,5 o ADX < 20 | Hurst ventana 100+, ADX(14) | Diario | Todos | Hurst ruidoso; cambia tarde | — | 4 | sí |
| R15 | Kalman / media dinámica | Media con filtro de Kalman; compra desviación < −2σ innovación; vende a 0 | Ruido proceso/observación | 1h–diario | FX C pares | Sobreajuste de parámetros del filtro | Alto | 5 | parcial |
