# Datos y ejecución para el simulador

Documento técnico del catálogo: de dónde salen los datos, qué calidad tienen,
cómo modelar la ejecución sin autoengañarse y con qué arquitectura montar el
simulador. Material educativo; límites y precios comprobados en diciembre de
2026 y sujetos a cambio: verificar en la página oficial antes de pagar o de
construir sobre un límite concreto.

Regla que ordena todo lo demás: **el simulador solo es tan honesto como sus
datos y su modelo de ejecución**. Una estrategia mediocre con datos limpios y
costes reales enseña más que una brillante con velas perfectas y fills
imposibles.

---

## 1. Fuentes de histórico por activo

### 1.1 Cripto

| Fuente | Qué da | Límites / coste | Calidad y pegas |
|---|---|---|---|
| **Kraken REST pública** (`/0/public/OHLC`, `/Trades`, `/Depth`) | Velas OHLCV+VWAP+conteo, ticks de trades, foto del libro (500 niveles/lado). Sin clave | OHLC: **solo las 720 velas más recientes** por intervalo (1m=12 h, 1h=30 días, 1d≈2 años); lo anterior no se puede pedir ni con `since`. Trades: 1.000 por llamada, paginable hacia atrás con `last`. Rate limit por IP; Kraken sugiere ~1 s entre llamadas OHLC y 1–2 s en Trades | Es *tu* mercado: precios, pares EUR y liquidez reales de donde operará el bot. La última vela viene siempre incompleta (en formación): hay que descartarla o marcarla |
| **Kraken archivos descargables** (OHLCVT y time-and-sales) | CSV trimestrales desde el primer trade de Kraken: velas de 1m y todos los trades públicos | Gratis; varios GB por archivo (OHLCVT ≈10 GB en 5 partes), con retraso de un trimestre aprox. | La vía para histórico profundo de Kraken. CSV sin cabecera, huecos sin rellenar; hay que coser archivo + REST para llegar a hoy |
| **Binance REST + data.binance.vision** | Klines spot/futuros, trades, aggTrades; ZIP diarios/mensuales con checksum SHA-256 | Klines spot 1.000 por llamada (peso 2, presupuesto 6.000 peso/min por IP); futuros 1.500. Archivos gratis | Histórico profundo y cómodo (BTCUSDT diario desde ago-2017), pero es *otro* mercado: pares USDT, otra liquidez y microestructura. Útil para investigar estrategias; para validar lo que hará el bot en Kraken EUR, sesga. Licencia del dataset: uso no comercial |
| **CoinGecko** | Precios agregados multi-exchange, market cap, volumen, categorías | Demo gratis con clave: ~100 llamadas/min, 10.000/mes, histórico diario/horario de ~1 año; sin clave, límites compartidos bajos | Agregado, no ejecutable: el precio es media entre venues, sin spread ni libro. Sirve para universos/rankings y contexto, no para simular fills |
| **CCXT** (librería) | Interfaz única a 100+ exchanges: OHLCV, trades, libro | Gratis, open source | No es fuente, es adaptador: hereda los límites de cada exchange (en Kraken, las 720 velas). Muy útil para no escribir un cliente por venue |

**Recomendación cripto:** investigar con Binance (profundidad) si hace falta,
pero **validar siempre con datos de Kraken** (archivo OHLCVT + REST para el
tramo reciente), en pares EUR, porque ahí pagará comisiones el bot.

### 1.2 Acciones y ETF

| Fuente | Qué da | Límites / coste | Calidad y pegas |
|---|---|---|---|
| **Yahoo Finance vía yfinance** | OHLCV diario e intradía, dividendos, splits, algo de fundamentales | Gratis, no oficial, solo uso personal; rate limit sin publicar (429 `YFRateLimitError` al descargar muchos tickers). La descarga CSV en la web de Yahoo pasó a ser de pago (Gold) | Ajusta por defecto (`auto_adjust=True`): el `Close` ya viene ajustado por splits/dividendos. **Sin empresas deslistadas** → sesgo de supervivencia. Frágil: si Yahoo cambia la web, se rompe. Bueno para aprender, débil como base seria |
| **Stooq** | CSV diario de acciones/índices/forex, descargas bulk | Gratis | Años fue la alternativa gratuita; en 2026 la descarga directa automatizada devuelve verificación de navegador, poco fiable para scripts. Útil como descarga manual puntual |
| **Tiingo** | EOD ajustado 30+ años, ~111.000 valores, dividendos/splits en la respuesta; IEX en vivo; cripto y noticias | Gratis: 50 req/h, 1.000/día, 500 símbolos/mes, 1 GB/mes. Power 30 $/mes (individual). Uso interno, no redistribución | De lo mejor en calidad/precio para backtests EOD largos. Fundamentales = add-on de pago |
| **Polygon.io → Massive** (renombrado oct-2025) | Acciones/ETF/opciones/forex/cripto/futuros EE. UU.: agregados, trades, quotes, flat files, corporate actions | Gratis: EOD, 2 años, 5 llamadas/min. Starter 29 $/mes (5 años, 15 min delay), Developer 79 $ (10 años + trades), Advanced 199 $ (tiempo real, 20+ años). Precio por clase de activo | El estándar retail-pro para EE. UU. si se necesita intradía/trades. Para EOD largo, Tiingo sale más barato |
| **SEC EDGAR** (data.sec.gov) | Filings y fundamentales XBRL de empresas cotizadas en EE. UU., con fecha/hora de presentación | Gratis, sin clave; máx. **10 req/s** y User-Agent declarado con contacto, o 403 | La fuente primaria para fundamentales *point-in-time*: sabes qué se publicó y cuándo. Imprescindible para value/quality/PEAD sin lookahead. Solo EE. UU. |
| **FRED** (Fed de St. Louis) | Series macro: tipos, inflación, empleo, divisas; con historial de revisiones (vintages) | Gratis con clave; ~120 req/min | Para regímenes macro y carry. Ojo: el dato de hoy incluye revisiones; para simular el pasado hay que usar el vintage conocido en cada fecha, no el valor final |

### 1.3 Forex, futuros, opciones

- **Forex:** históricos gratuitos decentes escasean; Dukascopy ofrece ticks
  históricos descargables gratis (con registro) y es la referencia retail.
  Para diario, FRED/BCE dan tipos de referencia (sin spread: no ejecutables).
- **Futuros:** el problema es construir la serie continua (roll entre
  vencimientos). Datos serios (CME) son de pago; Massive cubre futuros CME
  en planes altos. Alternativa pragmática: simular con ETF proxy y declarar
  la diferencia.
- **Opciones:** cadenas históricas con griegas e IV son de pago (Massive
  opciones, ORATS, CBOE DataShop). Sin cadena histórica no hay backtest de
  opciones honesto: solo simulación teórica con Black-Scholes e IV supuesta,
  que debe etiquetarse como tal.

---

## 2. Calidad de datos: las trampas que falsean un backtest

1. **Splits y dividendos.** Sin ajustar, un split 4:1 parece una caída del
   75 % y dispara stops y señales falsas. Con ajuste total (splits +
   dividendos), el retorno es el real para el accionista, pero el precio
   deja de ser el precio negociado: los niveles de stop/orden deben
   calcularse sobre precio sin ajustar o ajustar también las órdenes.
   Decide una convención, documéntala y pasa el parámetro de ajuste
   explícitamente (los defaults difieren entre librerías y cambian).
   Además, la serie ajustada se reescribe con cada dividendo nuevo: no uses
   el precio ajustado como clave estable en tu base de datos.
2. **Sesgo de supervivencia.** Si el universo son «las empresas que hoy
   cotizan», las quebradas y deslistadas desaparecen y todo backtest de
   selección (value, momentum transversal, dividendos) sale inflado.
   Yahoo/yfinance no tiene deslistadas. Mitigación: universos históricos
   point-in-time o, al menos, declarar el sesgo y desconfiar de resultados
   espectaculares en estrategias de selección.
3. **Huecos (gaps de datos).** Mantenimiento del exchange, festivos,
   activos ilíquidos sin trades: faltan velas o vienen con volumen 0.
   Kraken devuelve intervalos sin trades con count=0. Hay que decidir:
   rellenar con el cierre anterior (crea velas planas que engañan a
   indicadores de volatilidad) o dejar el hueco y que la estrategia lo
   trate como «sin dato». Nunca rellenar hacia atrás con datos futuros.
4. **Velas incompletas.** La vela en formación cambia hasta que cierra.
   Señal calculada con la vela actual = lookahead encubierto. Regla:
   señal con vela cerrada, ejecución en la apertura siguiente (o modelar
   explícitamente la ejecución intravela).
5. **Timezone y sesiones.** Cripto: UTC, 24/7, velas alineadas a UTC.
   Acciones EE. UU.: sesión 9:30–16:00 ET con DST; una vela «diaria»
   mal alineada mezcla dos sesiones. Forex: convención 17:00 ET. Guarda
   todo en UTC con timestamp de apertura de vela y convierte solo al
   mostrar. Cuidado con librerías que cambiaron la zona horaria de salida
   entre versiones: un dataset cosido a través del cambio queda desplazado.
6. **Lookahead en fundamentales y macro.** El beneficio del Q1 se conoce
   semanas después de cerrar el trimestre; el PIB se revisa. Usar el dato
   con fecha de *periodo* en vez de fecha de *publicación* es mirar el
   futuro. EDGAR (fecha de filing) y FRED vintages existen para evitarlo.
7. **Precios imposibles.** Ticks erróneos, mechas por un solo trade en
   pares ilíquidos, precios de exchanges caídos. Filtro mínimo: OHLC
   coherente (low ≤ open/close ≤ high), saltos > X % marcados y revisados,
   volumen cero con movimiento de precio = sospechoso.
8. **Cambios de símbolo y corporate actions cripto.** Renombrados,
   redenominaciones (splits de tokens), forks, deslistados, migraciones de
   contrato: la serie se corta o salta. En Kraken, además, los pares
   cambian de nombre interno (p. ej. XBT vs BTC): normaliza símbolos al
   ingerir y guarda el mapa.

**Checklist de ingesta:** duplicados fuera, orden temporal, OHLC coherente,
huecos contados y reportados, última vela incompleta marcada, timezone UTC,
ajuste declarado, fuente y fecha de descarga guardadas con el dataset.

---

## 3. Qué datos necesita cada familia

| Familia | Mínimo viable | Ideal | Notas |
|---|---|---|---|
| Tendencia / momentum / reversión (diario) | OHLCV diario ajustado | + volumen fiable | Con velas diarias basta; el coste manda más que el dato |
| Ruptura / ORB / gaps | OHLCV intradía (1–15m) con sesión correcta | + premarket, volumen relativo | ORB/gap sin datos de apertura reales = ficción |
| Grid / DCA | OHLCV 5m–1h | Ticks para fills de niveles | Con velas, un nivel «tocado» por la mecha puede no haber ejecutado tu orden límite si había cola |
| Patrones / S/R | OHLCV | + volumen | Detección sin repaint: pivotes confirmados con retraso |
| Pairs / arbitraje estadístico | Series sincronizadas de ambos activos | Ticks de ambos | Relojes desalineados crean spreads falsos |
| Market making / scalping / triangular | Libro de órdenes y ticks grabados | Libro L2/L3 con latencias | Con velas OHLC el resultado es inventado; no simular sin libro |
| Factores / value / quality | Fundamentales point-in-time + precios ajustados + universo histórico | EDGAR XBRL completo | El dato, no la regla, es el cuello de botella |
| Opciones | Cadena histórica con IV/griegas | Trades/quotes de opciones | Sin cadena, solo teoría etiquetada como teoría |
| Carry FX / futuros | Tipos/swap o curva de vencimientos + precio | Curva completa histórica | Hay que simular el devengo diario, no solo el precio |
| Funding/basis cripto | Funding histórico + spot + perpetuo sincronizados | + margen/liquidación modelados | Tres series a la vez o el arbitraje parece gratis |
| ML / sentimiento / on-chain | Features con timestamp de disponibilidad | Datos crudos versionados | Cada feature debe existir *antes* de la señal; si no, es fuga |

---

## 4. Modelado de ejecución

### 4.1 Tipos de orden en el simulador

- **Market:** ejecuta ya, al precio que haya. Modelo mínimo: apertura de la
  vela siguiente ± spread/2 ± slippage. Nunca al cierre de la vela de señal
  (eso es regalarse el precio que generó la señal).
- **Limit:** ejecuta solo si el precio llega a tu nivel *y* hay volumen
  contra ti. Con velas, asumir fill al tocar el nivel es optimista:
  exige que el precio atraviese el nivel (trade-through) o aplica
  probabilidad de fill según volumen de la vela. Las estrategias de
  reversión/grid viven de este detalle.
- **Stop (market al tocar):** se convierte en market en el peor momento.
  Modela slippage mayor que en market normal, y gaps: si la vela abre más
  allá del stop, el fill es la apertura, no el stop.
- **Stop-limit:** puede no ejecutar nunca en una caída rápida; el simulador
  debe poder dejar la posición abierta perdiendo, porque en real pasa.
- **Órdenes con vencimiento (GTC/IOC/FOK) y mínimos:** Kraken tiene tamaño
  mínimo por par y precisión de precio/cantidad; redondea como el exchange
  o el simulador aceptará órdenes que en real serían rechazadas.

### 4.2 Fills parciales y liquidez

Tu orden compite con el libro. Regla práctica: si tu orden supera ~1–5 %
del volumen de la vela, modela fill parcial o impacto. En pares EUR
líquidos (BTC/EUR) con órdenes de decenas de euros, el fill completo es
realista; en altcoins pequeñas, no. El simulador debe registrar qué
fracción se ejecutó y qué pasa con el resto (cancelar, esperar, perseguir).

### 4.3 Latencia

Entre señal, decisión y llegada al exchange pasa tiempo: en un bot casero
en Windows, de decenas de ms a segundos si hay reintentos. En estrategias
diarias es irrelevante; en intradía de minutos, modela al menos «ejecución
en la vela siguiente» y, si se quiere afinar, un retraso fijo en segundos
con precio interpolado de ticks. Lo que no vale: latencia cero con precio
de cierre conocido.

### 4.4 Slippage según volatilidad

El deslizamiento no es una constante: crece con la volatilidad y con el
tamaño relativo, y explota en noticias/gaps. Modelo escalonado razonable:

```
slippage_bps = base + k * ATR%_de_la_vela + impacto_por_tamaño
```

con `base` = medio spread típico del par, `k` calibrado para que en días
normales el coste total (comisión + spread + slippage) sea pesimista, no
optimista. Validación: correr cada estrategia con slippage ×2; si deja de
ganar, no había ventaja, había un modelo amable.

### 4.5 Costes completos por venue

- **Kraken spot:** comisión maker/taker por nivel (inicial 0,40 %/0,80 %),
  spread del par, mínimos de orden. Sin cortos ni apalancamiento en spot:
  el simulador debe prohibirlos para este venue.
- **Acciones/ETF:** comisión (a menudo 0) + spread + posible custodia;
  en España, fiscalidad al vender (ETF) frente a traspaso sin tributar
  (fondos). El simulador de largo plazo debe modelar impuestos o declarar
  que no los incluye.
- **Derivados:** funding/swap diario, margen, liquidación, roll de futuros.
  Si no se modela el devengo, carry y basis parecen dinero gratis.

### 4.6 La ambigüedad intravela

Con una vela OHLC no sabes si primero tocó el máximo o el mínimo: si en la
misma vela caben tu take-profit y tu stop, el orden decide el resultado.
Criterio conservador: **asumir que tocó primero el stop**. Alternativas:
bajar a timeframe menor para resolver, o ticks. Lo inaceptable es elegir el
orden favorable por defecto, que es lo que hacen muchos backtests caseros.

---

## 5. Almacenamiento

| Formato | Para qué | Pros | Contras |
|---|---|---|---|
| **CSV** | Intercambio, inspección, datasets pequeños | Legible, universal, diff en git | Sin tipos, lento, pesado; timestamps y decimales ambiguos |
| **Parquet** | Histórico OHLCV/ticks en serio | Columnar, comprimido (10–50× menos que CSV), tipos, particionado por símbolo/año | No legible a ojo; necesita pyarrow/polars |
| **SQLite** | Metadatos, órdenes simuladas, resultados, estado del bot | Un archivo, SQL, transaccional, cero servidor | Malo para escaneos columnares grandes |
| **DuckDB** | Analítica sobre Parquet/CSV con SQL | Lee Parquet directo, rapidísimo en agregaciones, un archivo o en memoria | Menos conocido; no es para escritura concurrente |

**Recomendación:** Parquet particionado (`datos/cripto/BTC_EUR/1h/2026.parquet`)
para series, SQLite para resultados/órdenes/metadatos, DuckDB para consultar,
CSV solo como formato de entrada/salida. En Windows todo funciona con
`pyarrow`/`duckdb` vía pip. Guarda junto a cada dataset su procedencia:
fuente, fecha de descarga, ajuste aplicado y huecos detectados.

Tamaños orientativos: 1 año de velas 1m de un par = 525.600 filas
(≈50 MB en CSV, pocos MB en Parquet). Ticks de BTC de un año: decenas de
millones de filas; ahí Parquet deja de ser opcional.

---

## 6. Arquitectura mínima del simulador

### 6.1 Vectorizado vs motor de eventos

| | Vectorizado (arrays) | Eventos (vela a vela / tick a tick) |
|---|---|---|
| Cómo | Señales como columnas booleanas sobre toda la serie; equity por operaciones de arrays | Bucle temporal: cada evento actualiza estado, órdenes, cartera |
| Velocidad | Miles de combinaciones de parámetros en segundos | Lento en Python puro; barridos de parámetros caros |
| Realismo | Fills simplificados; lógica con estado (grid, piramidación, stops móviles complejos) cuesta | Órdenes, fills parciales, latencia, cartera multi-activo y reglas con estado, naturales |
| Riesgo típico | Lookahead por desplazamiento de columnas mal hecho | Bugs de estado; lentitud que tienta a recortar la validación |
| Ideal para | Explorar ideas y barrer parámetros (tendencia, momentum, reversión) | Validar la candidata final como operaría el bot (grid, ORB, pairs) |

Patrón sensato: **explorar vectorizado, validar por eventos**. Si ambos
motores no coinciden razonablemente en la misma estrategia, uno de los dos
miente y hay que encontrar cuál antes de creer ninguno.

### 6.2 Librerías Python (estado a diciembre de 2026)

| Librería | Motor | Pros | Contras |
|---|---|---|---|
| **backtesting.py** | Eventos, un instrumento | La más simple para empezar; gráficos y optimización incluidos; ideal para T03 y familia | Un solo activo por backtest; licencia AGPL; sin libro ni multi-activo |
| **vectorbt** | Vectorizado (NumPy/numba) | Velocidad extrema para barridos; multi-activo como columnas; métricas completas | Curva de aprendizaje; fills simplificados; la versión PRO (de pago) concentra walk-forward y modelos de fill mejores; licencia con Commons Clause |
| **backtrader** | Eventos | El clásico: multi-activo, órdenes complejas, miles de ejemplos | **Sin commits desde abril de 2023**: código abandonado, compatibilidad con Python nuevo sin confirmar. Útil para aprender, arriesgado como base nueva |
| **freqtrade** | Bot completo (backtest + dry-run + live) | Pensado para cripto: descarga datos de exchanges (incl. Kraken), hyperopt, paper trading y live con el mismo código de estrategia | Es un bot, no una librería: impone su estructura; su backtest asume fills de órdenes límite amables y sin slippage por defecto — hay que endurecerlo; solo cripto |
| **NautilusTrader** | Eventos, núcleo Rust | El más serio: libro de órdenes, latencia y fills modelados, mismo código backtest/live | Curva de aprendizaje empinada; sobredimensionado para velas diarias |
| **bt** | Asignación/rebalanceo | Perfecto para cartera permanente, core-satellite, rotación | No es para trading de señales intradía |
| **Motor propio** | A medida | Control total; sin dependencias muertas; encaja con el catálogo (índice YAML → estrategia) | Hay que escribir y testear lo que otros ya hicieron; riesgo de bugs sutiles de lookahead |

### 6.3 Arquitectura mínima recomendada para este proyecto

Para el robo-trader (Kraken spot, Windows, Muse Code) y el catálogo:

```
datos/            Parquet por activo/timeframe + procedencia
simulador/
  ingesta.py      descarga Kraken (archivo + REST), limpieza, checklist
  motor.py        eventos vela a vela: reloj, cartera, órdenes, costes
  ejecucion.py    market/limit/stop, fills parciales, slippage por ATR
  estrategias/    una clase por id del catálogo (T03 primero)
  metricas.py     retorno neto, max drawdown, Sharpe, aciertos, ops/año
  validacion.py   walk-forward, slippage x2, fuera de muestra
resultados/       SQLite con cada corrida: parámetros, datos, métricas
```

Decisiones que ahorran disgustos:

1. **Mismo código de estrategia en simulador y en bot** (señal → intención
   de orden), cambiando solo el ejecutor: simulado o Kraken real. Si la
   estrategia se reescribe para live, el backtest validó otra cosa.
2. **Reloj explícito:** la estrategia solo ve datos con timestamp ≤ ahora
   simulado. Test automático que lo verifique (desplazar los datos un día
   no debe cambiar las señales pasadas).
3. **Costes pesimistas por defecto** y corrida de estrés con costes ×2 en
   cada validación.
4. **Resultados reproducibles:** cada corrida guarda hash/versión del
   dataset, parámetros y commit del código. Sin eso, «ayer ganaba» no se
   puede auditar.
5. **Empezar simple:** velas diarias/horarias, un activo, T03, motor de
   eventos propio o backtesting.py para contrastar; vectorbt cuando toque
   barrer parámetros de muchas estrategias del catálogo; freqtrade solo si
   se decide adoptar su estructura de bot entera.

---

## 7. Resumen operativo

- Cripto: validar con datos Kraken EUR (archivo OHLCVT + REST, ojo a las
  720 velas y a la vela en formación); Binance solo para explorar.
- Acciones/ETF: yfinance para aprender; Tiingo EOD si el backtest va en
  serio; EDGAR para fundamentales sin lookahead; declarar el sesgo de
  supervivencia cuando exista.
- Ejecución: señal a vela cerrada, fill en apertura siguiente, stop antes
  que take-profit en la misma vela, slippage creciente con ATR, costes ×2
  como prueba de estrés.
- Almacenamiento: Parquet + SQLite/DuckDB; CSV solo de paso.
- Motor: explorar vectorizado, validar por eventos; librería según fase,
  evitando bases abandonadas (backtrader) para código nuevo.
