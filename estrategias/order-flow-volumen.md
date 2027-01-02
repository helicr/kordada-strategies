# Order flow y volumen (OF)

Leer quién es agresivo (taker) y dónde se negoció el volumen. Evidencia:
gatillos de order flow solos aciertan ~50 % y pierden tras comisiones;
estructura sana = nivel (contexto) + reacción del flujo (gatillo) + stop.

| ID | Técnica | Reglas | Parámetros | TF / activos | Datos | Cuándo falla | Dif. / Kraken spot |
|---|---|---|---|---|---|---|---|
| OF01 | VWAP de sesión | Reversión: comprar rechazo en banda −2σ con delta girando; tendencia: largos sobre VWAP, comprar retrocesos que aguantan | Bandas ±1σ/±2σ, ancla sesión | 1m–1h; futuros, acciones, ETF, cripto | Trades intradía | Día de tendencia: camina la banda | 3 / parcial |
| OF02 | VWAP anclado | Anclar en evento (swing, earnings, halving); actúa de S/R dinámico, comprar retroceso que lo respeta | Ancla por swing; bandas σ | 1h–diario; todos | OHLCV | Ancla a posteriori = sesgo | 2 / sí |
| OF03 | Volume profile POC/VAH/VAL | Reversión en bordes del área de valor (70 % volumen) si reentra; ruptura con aceptación = tendencia al siguiente POC | Área 70 %; aceptación 2 cierres fuera | 15m–diario; futuros, cripto, acciones | Volumen por precio | Niveles inestables con el zoom | 3 / sí en diario |
| OF04 | Naked POC | POC de sesiones pasadas sin tocar = imán/objetivo; operar hacia él o rechazo al tocarlo | POCs de N sesiones | 1h–diario; cripto, futuros | Volume profile histórico | Tendencia fuerte los atraviesa | 3 / sí |
| OF05 | Delta y divergencia | Vela alcista con delta negativo en nivel clave = absorción; entrada solo con confirmación | Delta normalizado; percentil | 1m–1h; futuros, cripto | Trades por agresor | Flujo de un venue ≠ mercado | 4 / parcial |
| OF06 | CVD y divergencia | Precio en máximo sin CVD = máximo sin compras agresivas; operar giro en nivel + confirmación | CVD sesión/ventana | 5m–4h; cripto, futuros | Trades por agresor | Depende de venue y ancla | 4 / parcial |
| OF07 | Footprint imbalances/absorción | Imbalance diagonal ≥3:1, 3+ apilados = agresión; mucha venta sin caída = absorción | Umbral 300 %; ≥3 apilados | 1m–15m; futuros, cripto | Tick a tick | Datos/latencia; recorrido no paga comisiones retail | 5 / no |
| OF08 | OBV / Chaikin Money Flow | Divergencia OBV/precio o ruptura de OBV confirma tendencia; CMF presión compradora | CMF(20), umbral 0 | Diario; acciones, ETF, cripto | OHLCV | Volumen cripto fragmentado | 1 / sí |
| OF09 | Clímax de volumen | Volumen extremo con rango pequeño = absorción; rango amplio con mecha = clímax/giro; confirmar antes de entrar | Volumen >2–3× media 20 | 1h–diario; todos | OHLCV | Clímax puede iniciar tendencia | 2 / sí |
| OF10 | Footprint intravela: nivel + absorción + delta + subasta incompleta | En nivel previo (POC/VWAP/máx-mín/subasta incompleta), absorción (delta extremo sin avance) + confirmación de cierre y giro de delta; entrada siguiente apertura, stop tras extremo, objetivo subasta incompleta/POC contrario. Ficha completa: OF10-footprint-absorcion.md | Delta percentil ≥90, avance ≤0,25×ATR, volumen ≥2× media | 1m–15m; cripto, futuros | Tick a tick con agresor | Costes taker se comen el recorrido; absorción que era pausa pre-ruptura | 5 / parcial |
