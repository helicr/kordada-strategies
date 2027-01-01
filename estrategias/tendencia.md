# Tendencia (trend following)

Idea común: entrar cuando el precio confirma dirección y salir cuando la
dirección se rompe. Ganan en movimientos largos; pagan muchas pequeñas
pérdidas en mercados laterales (*whipsaw*). «Entrada larga» puede ser
«salida a liquidez» en long-only; la versión corta solo donde el bróker
lo permita.

Códigos de activo: C = cripto spot · A = acciones · FX = forex ·
FU = futuros · ETF. Dificultad 1 = trivial, 5 = estadística/multi-activo.
Kraken spot: sí/parcial/no (sin cortos ni apalancamiento en spot;
comisiones iniciales 0,40 % maker / 0,80 % taker).

| ID | Estrategia | Entrada / salida | Parámetros | Timeframe | Activos | Cuándo falla | Riesgo | Dif. | Kraken |
|---|---|---|---|---|---|---|---|---|---|
| T01 | Cruce SMA rápida/lenta | Larga si SMA rápida cruza sobre la lenta; salida en cruce inverso | 20/50, 50/200 (golden/death cross) | 4h–semanal | C A FX FU ETF | Lateral: cruces repetidos | Medio | 1 | sí |
| T02 | Cruce EMA rápida/lenta | Igual que T01 con EMA, reacciona antes | 9/21, 12/26, 20/50 | 15m–diario | C A FX FU ETF | Ruido intradía, falsas rupturas | Medio | 1 | sí |
| T03 | Precio sobre media larga + cruce (**elegida por Helí**) | Compra solo si cierre > SMA200 y EMA20 cruza sobre EMA50; vende en cruce inverso, cierre < SMA200 o stop −8 % | SMA200, EMA20/50, stop 8 % | Diario | C A ETF FU | Tendencias cortas que no activan el filtro | Medio-bajo | 1 | sí |
| T04 | Triple alineación EMA | Larga si EMA corta > media > larga y precio sobre las tres; salida si se pierde la alineación | 8/21/55, 20/50/200 | 1h–diario | C A FX FU ETF | Entrada tardía tras gran parte del movimiento | Medio | 1 | sí |
| T05 | Retroceso a la EMA (pullback) | Con EMA rápida > lenta, compra retroceso a la EMA rápida con cierre de nuevo sobre ella; salida bajo EMA lenta o trailing | EMA20/50, stop 1–2×ATR | 15m–diario | C A FX FU | El «retroceso» es inicio de caída real | Medio | 2 | sí |
| T06 | Donchian / Turtle | Larga al cerrar sobre máximo de N velas; salida al cerrar bajo mínimo de M; stop 2×ATR. Ver también B01 | S1: 20/10; S2: 55/20 | Diario–semanal | FU C FX A ETF | Falsas rupturas en rango; drawdowns largos | Alto | 2 | sí |
| T07 | Ruptura máximo/mínimo N días | Compra nuevo máximo 52 semanas; vende nuevo mínimo 26 o trailing. Ver B12 | 252/126 días | Diario | A ETF C | Compra en euforia antes de corrección | Medio | 1 | sí |
| T08 | ADX/DMI | Larga si ADX > umbral y +DI > −DI; salida si −DI supera a +DI o ADX cae bajo umbral | ADX(14), umbral 20–25 | 1h–diario | C A FX FU ETF | ADX llega tarde; lateral débil | Medio | 2 | sí |
| T09 | Supertrend | Larga al cerrar sobre banda ATR con giro alcista; salida al girar bajista | ATR(10), factor 3 | 15m–diario | C A FX FU | Lateral volátil: giros constantes | Medio-alto | 2 | sí |
| T10 | Ichimoku | Larga si precio sobre la nube, Tenkan > Kijun y Chikou libre; salida si precio entra en la nube o Tenkan < Kijun | 9/26/52, despl. 26 | 4h–semanal | FX A C FU ETF | Sin tendencia; pensado para diario | Medio | 3 | sí |
| T11 | Parabolic SAR | Larga si precio sobre puntos SAR; salida/giro si cierra bajo el SAR | Paso 0,02, máx. 0,20 | 15m–diario | C FX FU A | Lateral: salta de lado a lado | Alto | 2 | sí |
| T12 | Canal de Keltner (ruptura) | Larga al cerrar sobre banda superior EMA + k×ATR; salida al volver a la EMA central. Ver B10 | EMA20, ATR(10–14), k=2 | 1h–diario | C A FX FU | Ruptura falsa tras noticia; slippage | Medio-alto | 2 | sí |
| T13 | Chandelier Exit / trailing ATR | Entrada por otra señal (p. ej. T02); salida si precio cae k×ATR desde el máximo desde la entrada. Ver B11 | ATR(22), k=3 | Diario | A ETF C FU | Gaps saltan el stop | Medio | 2 | sí |
| T14 | Medias adaptativas KAMA/HMA/DEMA | Cruce precio/KAMA o HMA rápida/lenta; salida en cruce inverso | KAMA(10,2,30), HMA(9/21) | 15m–diario | C FX A FU | Menos retraso = más ruido; sobreajuste | Medio | 3 | sí |
| T15 | Regresión lineal / pendiente OLS | Larga si pendiente de N velas > 0 y precio sobre la línea; salida si pendiente < 0 | N=20–50, filtro R² | 1h–diario | C A FX ETF | Cambios de régimen; pendiente inestable | Medio | 3 | sí |
| T16 | Alligator (Williams) | Larga si mandíbulas/dientes/labios se abren al alza tras entrelazarse; salida al entrelazarse | SMMA 13/8/5, despl. 8/5/3 | 1h–diario | FX C FU | Señal tardía; lateral prolongado | Medio | 3 | sí |
