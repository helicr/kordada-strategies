# Ruptura y volatilidad

Idea común: los periodos de baja volatilidad/rango preceden a movimientos
grandes; se entra cuando el precio rompe el rango o la volatilidad se
expande, con stop al otro lado del rango. Pagan falsas rupturas
(*fakeouts*) en rangos que no rompen de verdad; el volumen y el cierre
de vela (no solo mecha) filtran parte del ruido.

| ID | Estrategia | Entrada / salida | Parámetros | Timeframe | Activos | Cuándo falla | Riesgo | Dif. | Kraken |
|---|---|---|---|---|---|---|---|---|---|
| B01 | Ruptura de rango / Donchian | Larga al cerrar sobre máximo de N velas; salida bajo mínimo de M o stop 2×ATR. Ficha principal T06 | 20/10 o 55/20 | 4h–diario | C A FX FU ETF | Falsas rupturas en lateral amplio | Alto | 2 | sí |
| B02 | Squeeze Bollinger/Keltner (TTM) | Bandas Bollinger dentro de Keltner = compresión; entra en la dirección de la ruptura al salir del squeeze, momentum (histograma) como confirmación; salida trailing o vuelta a la media | BB(20,2σ), KC(20,1,5×ATR) | 15m–diario | C A FX FU | Ruptura en dirección contraria al momentum inicial | Medio-alto | 3 | sí |
| B03 | Expansión de volatilidad ATR | Entra si rango de vela > k×ATR y cierra en extremo en dirección del movimiento; salida trailing ATR | k=1,5–2, ATR(14) | 15m–diario | C FU FX A | Vela de noticia que revierte (clímax) | Alto | 2 | sí |
| B04 | Opening Range Breakout (ORB) | Rango de los primeros X minutos de sesión; compra ruptura del máximo, vende/cierra ruptura del mínimo; stop extremo opuesto, objetivo múltiplo del rango | X=5/15/30 min, objetivo 1–2R | Intradía | A ETF FU | Días sin dirección: doble ruptura y stop | Alto | 3 | no |
| B05 | Gap and go / gap fade | Gap alcista con volumen: seguirlo (go); gap sin catalizador que se rellena: fade. Ver R12 para fade | Gap > 2×ATR o > % umbral | Diario/intradía | A ETF | Gap por noticia real contra la posición fade | Alto | 3 | no |
| B06 | Ruptura soporte/resistencia horizontal | Compra cierre sobre resistencia probada ≥2 veces con volumen; stop bajo nivel roto (retesteo como entrada alternativa) | Niveles por pivotes, buffer 0,2–0,5×ATR | 1h–diario | C A FX ETF | Nivel subjetivo; barrido de stops (*liquidity grab*) | Medio-alto | 3 | sí |
| B07 | Ruptura de figura chartista | Triángulo, bandera, cuña: entra en ruptura del borde en dirección de la tendencia previa; objetivo altura de la figura. Ver P05 | Figura ≥ 15–20 velas | 1h–diario | C A FX | Figuras ambiguas; detección automática frágil | Alto | 4 | sí |
| B08 | NR7 / inside bar | Vela de rango mínimo de 7 (NR7) o inside bar: orden a la ruptura del extremo en la dirección que rompa; stop extremo opuesto | NR7, inside bar + filtro tendencia | 15m–diario | FU A C FX | Ruptura sin continuación en lateral | Medio-alto | 2 | sí |
| B09 | Ruptura de VWAP / bandas VWAP | Compra cruce y aceptación sobre VWAP con volumen creciente; salida pérdida de VWAP | VWAP sesión, bandas 1–2σ | 1m–15m | A ETF FU | Día lateral: cruces constantes; en cripto VWAP 24h difuso | Alto | 3 | parcial |
| B10 | Ruptura canal Keltner | Cierre sobre EMA + k×ATR; salida vuelta a EMA. Ficha principal T12 | EMA20, k=2 | 1h–diario | C A FX FU | Ruptura falsa tras noticia | Medio-alto | 2 | sí |
| B11 | Trailing por volatilidad (Chandelier) | No es entrada: salida a k×ATR del máximo desde entrada; combinable con cualquier ruptura. Ficha T13 | ATR(22), k=3 | Diario | A ETF C FU | Gaps saltan el stop | Medio | 2 | sí |
| B12 | Ruptura máximos históricos/52 sem. | Compra nuevo máximo de 52 semanas con volumen; trailing o mínimo 26 sem. Ficha T07 | 252/126 días | Diario | A ETF C | Euforia previa a corrección | Medio | 1 | sí |
| B13 | Bollinger band walk | En tendencia, precio camina pegado a banda superior: compra retrocesos a la media 20 mientras %B se mantiene alto; salida cierre bajo media | BB(20,2σ) | 1h–diario | C A ETF | Fin de tendencia: la vuelta a la media es caída mayor | Medio-alto | 2 | sí |
