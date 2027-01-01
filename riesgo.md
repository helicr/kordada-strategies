# Gestión de riesgo y tamaño de posición

> Documento transversal para el catálogo y el simulador de trading. Material
> educativo y técnico: no es una recomendación de inversión. Ninguna técnica
> de esta ficha crea ventaja donde la estrategia no la tiene; su función es
> decidir cuánto se pierde cuando la estrategia falla, evitar la ruina y hacer
> comparables los resultados entre estrategias.

## Principio rector

La señal decide **si** se opera; la gestión de riesgo decide **cuánto**,
**cuándo se deja de operar** y **qué pérdida máxima se acepta**. En el
simulador debe ser una capa independiente, aplicada igual a todas las
estrategias, con esta jerarquía de decisión:

1. **Kill switch y circuit breakers**: si están activos, no hay órdenes nuevas.
2. **Límites de cartera**: exposición, correlación, calor total y drawdown.
3. **Tamaño de posición**: riesgo por operación, volatilidad y topes.
4. **Gestión de la posición abierta**: stops, objetivos, salidas temporales.
5. **Señal de la estrategia**: solo actúa si las capas anteriores lo permiten.

Toda orden simulada debería pasar por una función de autorización que devuelva
`permitida / reducida / rechazada` y el motivo. Ese motivo forma parte del log:
sin él no se puede saber si una estrategia ganó por su señal o porque el módulo
de riesgo le impidió operar en el peor momento.

---

## 1. Tamaño de posición

### RSK01 — Riesgo fijo por operación (*fixed fractional*)

- **Regla:** arriesgar siempre el mismo porcentaje `r` del capital actual si
salta el stop.

```text
importe_en_riesgo = capital × r
unidades = importe_en_riesgo / (|precio_entrada − precio_stop| × valor_por_punto)
```

En cripto spot y acciones, `valor_por_punto = 1` por unidad; en futuros y
CFD depende del multiplicador del contrato. El riesgo de la posición es
`unidades × distancia_al_stop`, no `unidades × precio`: confundir riesgo con
nominal es el error básico que esta fórmula evita.
- **Parámetros típicos:** `r = 0,25–1 %` para sistemas nuevos o con muchas
operaciones simultáneas; `1–2 %` solo con ventaja demostrada y pocas
posiciones. El clásico «1–2 %» es un techo, no un objetivo.
- **Ejemplo:** capital 10.000 €, `r = 0,5 %` → 50 € en riesgo. BTC/EUR a
90.000 € con stop a 85.500 € (distancia 4.500 €): tamaño = 50 / 4.500 =
0,0111 BTC, nominal ≈ 1.000 €. Si el stop estuviera a 81.000 €, el tamaño
bajaría a 0,0056 BTC para mantener los mismos 50 € de riesgo.
- **Cuándo falla:** si el stop no se ejecuta al precio previsto (gap, falta de
liquidez, deslizamiento), la pérdida real supera `r`. También falla si hay
muchas posiciones correlacionadas: diez operaciones al 1 % pueden ser una
sola apuesta del 10 % (ver RSK08).
- **Simulador:** recalcular con el capital **en el momento de la señal**,
redondear unidades hacia abajo al lote mínimo, y registrar riesgo teórico y
pérdida real por separado. Incluir comisiones en el riesgo: la distancia
efectiva es `distancia_al_stop + comisiones_estimadas_por_unidad`.

### RSK02 — Criterio de Kelly y Kelly fraccionado

- **Regla:** fracción del capital a arriesgar que maximiza el crecimiento
geométrico a largo plazo si se conocen la probabilidad de acierto `p` y el
ratio ganancia/pérdida `b = ganancia_media / pérdida_media`:

```text
f* = p − (1 − p) / b (f* = fracción arriesgada, no nominal)
f_usado = λ × f*, con λ = 0,1–0,5 (Kelly fraccionado)
```

En versión continua, para retornos con media `μ` y varianza `σ²` por periodo,
la exposición óptima aproximada es `f* ≈ μ / σ²`.
- **Parámetros típicos:** λ = 0,25 como punto de partida; λ = 0,5 solo con
muestra grande y ventaja estable. Medio Kelly conserva ≈75 % de la tasa de
crecimiento del Kelly completo con mucha menos varianza.
- **Crítica (imprescindible en la ficha):**
- Kelly supone conocer `p` y `b`; en trading se **estiman** con error. Con
100 operaciones, el error estándar del % de aciertos ronda ±5 puntos, y
sobreestimar la ventaja lleva a sobreapostar: apostar el doble de Kelly
reduce el crecimiento a cero, mientras que apostar la mitad conserva
≈75 %. La asimetría castiga el exceso, no el defecto.
- Kelly completo implica drawdowns del 50–80 % incluso con ventaja real
: matemáticamente «óptimo», psicológicamente y
operativamente inviable para casi cualquiera.
- Supone operaciones independientes y distribución estable; las rachas por
cambio de régimen violan ambas cosas.
- Si `f* ≤ 0`, la conclusión correcta es **no operar**, no buscar otro tamaño.
- **Uso recomendado en el catálogo:** Kelly fraccionado como **techo teórico**
que nunca se supera, combinado con RSK01:
`r = min(r_fijo, λ × f*, tope_absoluto)`.
- **Simulador:** estimar `p` y `b` solo con datos anteriores a cada operación
(ventana móvil o walk-forward), nunca con la muestra completa: usar el
backtest entero para fijar Kelly es mirada al futuro. Mostrar la curva de
crecimiento `g(f)` y el drawdown esperado para λ = 0,1 / 0,25 / 0,5 / 1.

### RSK03 — Tamaño por ATR (*volatility-adjusted sizing*)

- **Regla:** el stop se coloca a `k × ATR` de la entrada y el tamaño se deriva
de esa distancia, de modo que cada operación arriesga lo mismo en euros
aunque la volatilidad cambie:

```text
distancia_stop = k × ATR(n)
unidades = (capital × r) / (k × ATR(n) × valor_por_punto)
```

- **Parámetros típicos:** ATR de 14 o 20 velas del timeframe de la estrategia;
`k = 1,5–2,5` para stops de entrada, `k = 2–4` para trailing (RSK12).
- **Cuándo falla:** el ATR es retrospectivo: tras un shock, el tamaño ya era
grande con el ATR tranquilo previo. En activos muy tranquilos produce
posiciones nominales enormes, por lo que exige tope de nominal (RSK07).
ATR en euros no es comparable entre activos; para carteras usar ATR% =
ATR/precio.
- **Simulador:** ATR calculado solo con velas cerradas anteriores a la señal;
suavizar (EMA del true range) para evitar saltos por una sola vela; registrar
ATR y `k` en cada operación para poder auditar el tamaño.

### RSK04 — *Volatility targeting* (objetivo de volatilidad)

- **Regla:** escalar la exposición para que la volatilidad realizada de la
posición/cartera se acerque a un objetivo `σ_obj`:

```text
exposición = σ_obj / σ_realizada_reciente (con topes mínimo y máximo)
```

Si la volatilidad se duplica, la exposición se reduce a la mitad; si se
calma, aumenta hasta el tope.
- **Parámetros típicos:** `σ_obj` anualizada 5–15 % para carteras; ventana de
estimación 20–60 días (o EWMA con λ≈0,94); rebalanceo cuando la exposición
objetivo difiere >20 % de la actual, para no operar por ruido; topes de
exposición 0,25×–1,5× (sin apalancamiento: máximo 1×).
- **Cuándo falla:** la volatilidad salta antes de poder reducir (gaps,
noticias); en mercados que suben con volatilidad creciente reduce exposición
justo en la tendencia; estima el pasado, no el riesgo de cola.
- **Simulador:** capa *overlay* sobre cualquier estrategia o cartera; medir si
mejora el drawdown y el Sharpe neto tras costes, no solo la volatilidad.
Comparar siempre contra la misma estrategia sin overlay.

### RSK05 — Paridad de riesgo (*risk parity*)

- **Regla:** repartir el riesgo, no el capital: cada activo/estrategia aporta
la misma contribución a la varianza total. Versión simple (paridad de
volatilidad, ignora correlaciones):

```text
w_i ∝ 1 / σ_i (normalizado para que Σw_i = exposición_total)
```

Versión completa: resolver pesos tales que la contribución marginal al
riesgo `RC_i = w_i × (Σw)_i / σ_cartera` sea igual para todos, con `Σ` la
matriz de covarianzas.
- **Parámetros típicos:** volatilidad EWMA 60–120 días; rebalanceo mensual o
por bandas; topes por activo (p. ej. máx. 40 %) para que un activo tranquilo
no domine el nominal.
- **Cuándo falla:** sin apalancamiento, una cartera de paridad de riesgo entre
acciones y bonos queda dominada en nominal por los bonos y rinde poco; la
versión clásica apalanca los activos tranquilos, lo que introduce riesgo de
financiación y de gap. Las correlaciones suben en crisis y la paridad
calculada en calma deja de ser paridad.
- **Simulador:** empezar por paridad de volatilidad entre estrategias del
catálogo (RSK09); la versión con covarianzas exige estimar `Σ` con shrinkage
(Ledoit-Wolf) para no optimizar ruido.

### RSK06 — Tamaño por drawdown de la curva de capital (*equity-curve throttling*)

- **Regla:** reducir el riesgo por operación según la distancia al máximo
histórico de la cuenta:

| Drawdown desde máximo | Multiplicador de `r` |
|---|---|
| 0–5 % | 1,0 |
| 5–10 % | 0,7 |
| 10–15 % | 0,5 |
| >15 % | 0,25 o pausa y revisión |

- **Fundamento:** en drawdown, o el régimen cambió contra la estrategia o hay
errores de ejecución; en ambos casos reducir tamaño es racional y actúa como
circuit breaker psicológico.
- **Cuándo falla:** puede dejar la cuenta demasiado pequeña para recuperar
(recuperar un −20 % exige +25 %; un −50 % exige +100 %). Si la estrategia es
sólida y el drawdown es ruido normal, frena la recuperación.
- **Simulador:** multiplicador automático y predefinido, nunca discrecional;
probar con y sin throttling sobre las mismas señales.

### RSK07 — Topes duros de posición y nominal

- **Regla:** el tamaño final es el mínimo de todos los límites aplicables:

```text
unidades = min(unidades_por_riesgo, unidades_por_tope_nominal,
unidades_por_liquidez, unidades_por_exposición_total)
```

- **Parámetros típicos:** nominal por posición ≤10–25 % del capital (spot sin
apalancamiento); exposición bruta total ≤100 %; posición ≤1–5 % del volumen
medio diario del activo; importe máximo por orden en euros (en el bot de
Helí, `MAX_ORDER_EUR`).
- **Cuándo falla:** topes demasiado bajos convierten la estrategia en otra
distinta de la testeada; hay que declararlos como parte de la estrategia.
- **Simulador:** registrar qué tope limitó cada orden; si un tope limita casi
siempre, el parámetro de riesgo es decorativo y hay que recalibrar.

---

## 2. Riesgo de cartera

### RSK08 — Correlación, calor de cartera y exposición agregada

- **Regla:** el riesgo total no es la suma de riesgos si las posiciones se
mueven juntas. Varianza de cartera:

```text
σ²_cartera = wᵀ Σ w
calor (portfolio heat) = Σ riesgo_abierto_i / capital
```

El calor suma el riesgo hasta el stop de todas las posiciones abiertas; es
la pérdida si todos los stops saltan a la vez.
- **Parámetros típicos:** calor total ≤3–6 % del capital; exposición neta por
clase de activo y por divisa con topes propios; tratar activos con
correlación >0,7 como una sola posición a efectos de tope (BTC/ETH/altcoins
en caída suelen correlacionar ≈1).
- **Cuándo falla:** la correlación histórica subestima la de crisis; el calor
supone que los stops se ejecutan a su precio, falso en gaps y en activos
ilíquidos. Diversificar entre activos que caen juntos es falsa diversificación.
- **Simulador:** matriz de correlación móvil (60–120 velas) calculada sin
futuro; antes de abrir, simular el calor resultante y rechazar/reducir si
supera el límite. Reportar «número efectivo de apuestas independientes».

### RSK09 — Diversificación entre estrategias

- **Regla:** combinar estrategias con fuentes de retorno distintas (tendencia +
reversión + carry + rotación) y asignar capital por riesgo, no a partes
iguales en nominal:

```text
peso_estrategia ∝ 1 / σ_estrategia o por paridad de riesgo (RSK05)
con tope por estrategia y revisión periódica
```

- **Parámetros típicos:** 3–6 estrategias no solapadas; correlación de retornos
diarios entre estrategias <0,5 como objetivo; rebalanceo mensual/trimestral;
una estrategia que supera su drawdown histórico máximo ×1,5 se pausa y se
revisa, no se le da más capital «porque está barata».
- **Cuándo falla:** estrategias distintas sobre el mismo activo y timeframe
suelen ser la misma apuesta disfrazada; en crisis, tendencia y reversión
pueden perder a la vez si el régimen es lateral violento.
- **Simulador:** cada estrategia con subcuenta virtual y su propio límite de
drawdown; la cartera es la suma. Medir correlación de las curvas de capital,
no solo de los activos.

### RSK10 — Límites de drawdown y circuit breakers

- **Regla:** máquina de estados sobre la curva de capital, con niveles
graduados y acciones automáticas:

| Nivel | Disparador típico | Acción |
|---|---|---|
| Aviso | −1 % en el día o −5 % desde máximo | Alerta; tamaño nuevo ×0,5 |
| Freno | −2 % en el día o −10 % desde máximo | No abrir posiciones nuevas; cancelar órdenes pendientes |
| Parada | −3,5 % en el día o −15–20 % desde máximo | Cerrar todo (o dejar solo stops), bloquear hasta revisión manual |

Un diseño de referencia usa exactamente esta escalera aviso/freno/emergencia
con bloqueo hasta intervención humana o nuevo día.
- **Parámetros:** límites diarios, semanales y desde máximo histórico;
pérdida máxima diaria en euros y en % (en el bot de Helí,
`MAX_DAILY_LOSS_EUR`); nº máximo de operaciones/día como freno anti-bucle.
- **Cuándo falla:** un circuit breaker que cierra en el peor momento convierte
una caída temporal en pérdida realizada; por eso el nivel «parada» debe
decidir de antemano si liquida o solo bloquea aperturas. Límites demasiado
estrechos se activan por ruido y la estrategia nunca opera.
- **Simulador:** estados `NORMAL / REDUCIDO / BLOQUEADO / LIQUIDADO` con
transiciones registradas; el reset tras parada es manual o por calendario,
nunca automático al recuperar un poco.

### RSK11 — Riesgo de ruina y probabilidad de drawdown

- **Definición operativa:** probabilidad de perder una fracción `D` del capital
(p. ej. 30 % o 50 %) antes de alcanzar el objetivo, o de caer bajo el capital
mínimo operable. No hace falta llegar a cero para estar «arruinado»: basta no
poder seguir operando el sistema.
- **Estimación:** la vía fiable en el simulador es Monte Carlo sobre la
distribución de retornos por operación (bootstrap de operaciones reales del
backtest, con bloques para respetar rachas):

```text
para cada trayectoria: aplicar operaciones remuestreadas con el tamaño elegido
RoR(D) = trayectorias que tocan −D / trayectorias totales
```

Como intuición: el riesgo de ruina crece de forma aproximadamente exponencial
con el tamaño; duplicar el riesgo por operación mucho más que duplica la
probabilidad de un drawdown irrecuperable.
Y la recuperación es asimétrica: −10 % exige +11 %, −25 % exige +33 %,
−50 % exige +100 %, −75 % exige +300 %.
- **Parámetros típicos:** exigir RoR(30 %) < 5 % y RoR(50 %) < 1 % antes de
pasar una estrategia a dinero real; racha perdedora esperada: con % de
aciertos `p`, en `N` operaciones la peor racha típica es ≈
`ln(N) / ln(1/(1−p))` pérdidas seguidas.
- **Cuándo falla:** el bootstrap hereda los sesgos del backtest (si la ventaja
está sobreestimada, la RoR real es mayor); supone independencia entre
operaciones salvo que se remuestree por bloques.
- **Simulador:** módulo Monte Carlo obligatorio en la ficha de resultados de
cada estrategia: distribución de capital final, drawdown máximo mediano y
percentil 95, RoR a varios umbrales, para 2–3 tamaños de posición.

---

## 3. Stops y gestión de la salida

### RSK12 — Tipos de stop

| Stop | Regla | Parámetros | Cuándo falla |
|---|---|---|---|
| Fijo % | Salir si pierde `x %` desde la entrada | 2–8 % según activo/timeframe | Ignora la volatilidad: estrecho en cripto, ancho en ETF |
| ATR | `entrada − k×ATR` | k=1,5–2,5 | ATR retrospectivo; gaps lo saltan |
| Estructural | Bajo el último mínimo/soporte relevante | Swing de 5–20 velas + margen 0,25 ATR | Stop muy lejano → tamaño diminuto o riesgo excesivo |
| Trailing % | Sigue al máximo alcanzado a distancia fija | 5–15 % en diario | En lateral expulsa en cada oscilación |
| Trailing ATR / Chandelier | `máximo_desde_entrada − k×ATR`, solo sube | ATR(22), k=3 | Devuelve parte del beneficio; gap a la baja lo salta |
| Temporal | Cerrar si en `N` velas no se ha movido a favor | N=5–20 velas | Cierra operaciones lentas pero válidas (tendencia) |
| Por volatilidad | Cerrar/reducir si la vol realizada supera `m×` la de entrada | m=1,5–2 | Vende justo tras el shock, a veces en el suelo |
| Por señal contraria | Salir cuando la estrategia da señal inversa | Según estrategia | Sin stop de emergencia, una caída brusca entre señales no tiene freno |

- **Regla de combinación recomendada:** stop de emergencia (ATR o % amplio) +
salida por señal + stop temporal opcional. El stop de emergencia existe para
el caso que la señal no ve.
- **Simulador:** modelar ejecución realista del stop: si la vela abre más allá
del stop (gap), el precio de salida es la apertura, no el stop; añadir
deslizamiento proporcional a volatilidad/liquidez. Un backtest que ejecuta
todos los stops al precio exacto miente a favor.

### RSK13 — Take profit y salidas parciales

- **Reglas típicas:** objetivo fijo en múltiplos de riesgo (`+1,5R`, `+2R`,
`+3R`, donde R = riesgo inicial); salida parcial (vender 1/3–1/2 en +1R y
mover el stop a breakeven); escalera de objetivos; objetivo por ATR o por
nivel estructural (resistencia).
- **Efecto real:** las parciales suben el % de aciertos y suavizan la curva,
pero recortan las operaciones grandes que pagan a las estrategias de
tendencia. No mejoran la esperanza por sí solas: cambian la distribución.
- **Cuándo falla:** objetivo fijo en estrategia de tendencia (corta la cola
derecha); breakeven demasiado pronto (expulsa por ruido operaciones buenas).
- **Simulador:** comparar la misma estrategia con/sin parciales midiendo
esperanza en R, drawdown y tiempo en mercado; declarar la política de salida
como parte de la estrategia, no como ajuste posterior.

### RSK14 — Piramidación frente a promediar a la baja

- **Piramidación (añadir ganando):** añadir unidades solo si la posición va a
favor, típicamente cada `+0,5–1 ATR` o cada `+1R`, subiendo el stop conjunto
para que el riesgo total no crezca. Es el esquema Turtle: unidades iguales
con stop común. Riesgo: reversión tras añadir en máximos golpea todas las
unidades a la vez.
- **Promediar a la baja (añadir perdiendo):** comprar más cuando cae para bajar
el precio medio. Sin límite predefinido de capital y de niveles, convierte
una pérdida acotada en una posición creciente contra la tendencia; con
multiplicador (martingala) el capital necesario crece geométricamente:
`capital_total = inicial × (m^n − 1)/(m − 1)`.
- **Regla del catálogo:** piramidación permitida con riesgo total constante;
promediar a la baja solo dentro de grid/DCA con niveles, capital total y
stop global fijados **antes** de la primera compra (RSK15). Fuera de eso,
prohibido en el simulador por defecto.
- **Simulador:** registrar riesgo total tras cada añadido; la métrica clave es
el calor máximo alcanzado, no el precio medio conseguido.

---

## 4. Apalancamiento, grid/DCA y operativa

### RSK15 — Gestión de riesgo en grid y DCA

- **Grid:** el riesgo no es cada nivel, es el inventario acumulado si el precio
sale del rango. Antes de arrancar: rango, nº de niveles, capital total
comprometido, pérdida si el precio cae al suelo del rango y más allá, y
regla de salida del rango (parar, vender todo o mantener con stop global).
El paso entre niveles debe superar comisiones ida y vuelta con margen; si no,
el grid trabaja para el exchange.
- **DCA temporal:** riesgo = concentración en un activo que puede no recuperar;
fijar importe, horizonte y criterio de revisión. En simulador, las
aportaciones externas no cuentan como rentabilidad.
- **DCA por caídas / safety orders:** niveles y capital total cerrados de
antemano; objetivo sobre precio medio pequeño frente a drawdown grande crea
asimetría negativa (muchas ganancias pequeñas, una pérdida enorme): medir
siempre el peor drawdown flotante, no solo operaciones cerradas.
- **Simulador:** equity flotante (mark-to-market) en cada vela, capital
inmovilizado, y escenario de estrés: «¿qué pasa si cae otro 30 % desde el
último nivel?».

### RSK16 — Apalancamiento «seguro»

- **Regla:** el apalancamiento no cambia el riesgo si el tamaño se calcula por
RSK01; lo cambia si se usa para aumentar nominal sin ajustar stop:

```text
riesgo_%_capital = apalancamiento × distancia_stop_%
apalancamiento_máx = r / distancia_stop_%
```

Con `r = 1 %` y stop al 5 %, el apalancamiento máximo coherente es 0,2×: es
decir, ni siquiera hace falta apalancamiento. Con stop al 0,5 % (intradía),
2× ya arriesga el 1 %.
- **Parámetros prudentes:** en spot, 1× (sin margen) como defecto del catálogo;
si se simula margen, exigir distancia a liquidación ≥3× la distancia al stop
y modelar funding/intereses y liquidación con gap.
- **Cuándo falla:** la liquidación no espera al stop: un gap o una mecha puede
liquidar antes; el apalancamiento convierte errores de tamaño en ruina rápida
y añade riesgo de contraparte/venue.
- **Simulador:** apalancamiento como parámetro explícito con valor 1 por
defecto; cualquier estrategia que necesite >2× para «funcionar» debe
declararlo en su ficha como requisito y riesgo.

### RSK17 — Kill switch y salvaguardas operativas

- **Regla:** mecanismo único, probado y con prioridad sobre todo lo demás, que
detiene el sistema: en el bot de Helí, archivo `STOP` que cancela órdenes
abiertas y termina; en el simulador, equivalente programático.
- **Disparadores:** manual; pérdida diaria/semanal superada (RSK10); nº de
operaciones anómalo (bucle); errores repetidos de API/datos; precio fuera de
rango plausible (protección *fat-finger*: rechazar órdenes a >x % del último
precio); divergencia entre posición simulada y real.
- **Acciones al disparar:** cancelar pendientes, decidir de antemano si cierra
posiciones o las deja con stop, bloquear reapertura hasta revisión, dejar
log completo del motivo.
- **Cuándo falla:** un kill switch nunca probado suele fallar cuando se
necesita; uno que liquida a mercado en pánico puede realizar el peor precio.
- **Simulador:** tests específicos: inyectar pérdida límite, error de datos y
orden absurda, y verificar que el sistema se detiene y no reabre solo.

---

## 5. Implementación en el simulador

### Configuración mínima (ejemplo)

```yaml
riesgo:
riesgo_por_operacion_pct: 0.5 # RSK01
kelly_lambda_max: 0.25 # RSK02, techo teórico
atr_periodo: 14
atr_multiplicador_stop: 2.0 # RSK03
vol_objetivo_anual_pct: null # RSK04, null = desactivado
tope_nominal_posicion_pct: 25 # RSK07
exposicion_bruta_max_pct: 100 # sin apalancamiento
calor_cartera_max_pct: 4 # RSK08
correlacion_misma_apuesta: 0.7
perdida_diaria_max_pct: 2 # RSK10
drawdown_pausa_pct: 15
max_operaciones_dia: 10
apalancamiento_max: 1 # RSK16
kill_switch: true # RSK17
```

### Orden de comprobación por señal

```text
1. ¿Kill switch o circuit breaker activo? → rechazar
2. ¿Calor/exposición resultantes dentro de límite? → reducir o rechazar
3. Tamaño por riesgo (RSK01/03), techo Kelly (RSK02)
4. Aplicar topes de nominal, liquidez y lote mínimo (RSK07)
5. Registrar: tamaño, riesgo teórico, topes aplicados, motivo
```

### Métricas de riesgo obligatorias en resultados

- Drawdown máximo y duración; drawdown mediano y p95 en Monte Carlo (RSK11).
- Riesgo de ruina a −30 % y −50 %; peor racha perdedora y su probabilidad.
- Calor máximo alcanzado; exposición bruta media y máxima.
- Pérdida real vs riesgo teórico por operación (deslizamiento de stops).
- Nº de veces que actuó cada límite (topes, circuit breakers, kill switch).
- Retorno neto tras costes por unidad de drawdown (Calmar) y Sharpe.

### Errores que el simulador debe impedir por diseño

1. Dimensionar con capital o ATR futuros (mirada al futuro).
2. Ejecutar stops siempre al precio exacto ignorando gaps.
3. Contar operaciones correlacionadas como diversificación.
4. Optimizar `r`, `k` o λ sobre la misma muestra que se evalúa.
5. Reportar solo operaciones cerradas en grid/DCA ocultando el flotante.
6. Permitir promediar a la baja sin capital total y stop global previos.

## Prioridad de implementación

1. **RSK01 + RSK03 + RSK07** — tamaño por riesgo con stop ATR y topes.
2. **RSK10 + RSK17** — circuit breakers y kill switch probados.
3. **RSK12** — stops con ejecución realista (gaps y deslizamiento).
4. **RSK08** — calor de cartera y correlación.
5. **RSK11** — Monte Carlo y riesgo de ruina en cada resultado.
6. **RSK02, RSK04, RSK05, RSK06, RSK09** — techos y overlays avanzados.
