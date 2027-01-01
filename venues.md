# Venues para RoboTrader: Kraken y eToro (1 ene 2027)

Objetivo declarado por Helí: las estrategias de `kordada-strategies` alimentan
RoboTrader, válidas para cualquier tipo de activo, ejecutables por ahora en
Kraken y eToro y en más brokers después.

## El hueco que hay hoy en el repo

- `indice.yaml` tiene 285 estrategias y **solo un campo de venue**:
  `kraken_spot`. No hay ningún campo de eToro (0 menciones).
- Ese campo además es inconsistente: 82 `sí`, 64 `parcial`, 86 `'no'`
  (texto) y 53 `false` (booleano). Un parser de RoboTrader trataría `'no'`
  y `false` como cosas distintas; hay que normalizarlo.
- La plantilla de ficha (`plantillas/ficha-estrategia.md`) repite el mismo
  sesgo: pregunta "Viable en Kraken spot real" y nada de otros venues.
- Las 285 están en estado `idea`: ninguna declara aún dónde puede
  ejecutarse de verdad, solo en qué activos tiene sentido teórico
  (acciones 164, cripto 155, ETF 133, forex 114, futuros 109…).

Sin una matriz de venues, RoboTrader no puede filtrar: no sabe qué
estrategia puede lanzar en qué broker, con qué instrumento y en qué modo.

## Qué permite cada venue hoy (verificado 1 ene 2027)

### Kraken (desde España)
- API: **solo cripto al contado** (spot). Es la vía automática real.
- Acciones reales de EE. UU. y xStocks: sin API; xStocks en el EEE es
  Convert manual, sin libro de órdenes. Para RoboTrader: modo manual/alerta.
- Implicación: de las 285, solo las 82 con `kraken_spot: sí` (y parte de
  las 64 `parcial`) son automatizables hoy en Kraken, y solo en cripto.

### eToro (novedad frente a lo que se sabía)
- eToro ya publica una **API oficial para cuentas retail verificadas**:
  claves en Settings → Trading → API Key Management, con entornos
  **Demo y Real separados** (clave distinta por entorno), permisos
  Read/Write, y órdenes market y limit (MIT) por importe o unidades.
  Fuentes: builders.etoro.com/get-started y /products/trading.
- Esto cambia el diseño: eToro deja de ser "solo manual/CopyTrader" y
  puede ser el segundo venue automático, cubriendo justo lo que Kraken
  no automatiza desde España (acciones, ETF, forex, materias primas),
  con la salvedad de qué instrumentos son reales y cuáles CFD según
  activo y apalancamiento, y de los costes (spread, conversión FX,
  overnight en CFD) que el simulador debe modelar aparte.
- **Lo que falta por confirmar en tu cuenta** (solo puedes verlo tú):
  que el menú API Key Management te aparece en Settings → Trading.
  La elegibilidad regional no está publicada; si el menú está, tu
  cuenta española es elegible. No hace falta crear ninguna clave aún,
  y ninguna clave debe pasar por el chat: iría al `.env` local de
  RoboTrader, empezando por una clave Demo de solo lectura.

## Esquema v2 propuesto para `indice.yaml`

Sustituir `kraken_spot` por un bloque `venues` por estrategia, con un
vocabulario cerrado que RoboTrader pueda filtrar sin interpretar texto:

```yaml
venues:
  kraken:
    modo: api | manual | no        # api = ejecutable por API desde España
    instrumento: spot_cripto | xstock_convert | -
    notas: ""                       # p. ej. "sin cortos en spot"
  etoro:
    modo: api_demo | api_real | manual | no | por_confirmar
    instrumento: real | cfd | -
    notas: ""                       # p. ej. "CFD con overnight si apalancado"
requisitos:
  cortos: sí | no
  apalancamiento: sí | no
  datos: ohlcv | ticks | fundamentales | opciones
  latencia: baja | media | alta
```

Reglas de migración (sin tocar el contenido de las estrategias):
1. Normalizar `kraken_spot`: `'no'` y `false` → `venues.kraken.modo: no`;
   `sí` → `api` solo si el activo es cripto spot, si no `manual`;
   `parcial` → `manual` con la nota que ya traiga la ficha.
2. `venues.etoro.modo: por_confirmar` en las 285 hasta confirmar el menú
   en tu cuenta y cruzar cada familia con el catálogo de instrumentos
   de eToro (real vs CFD) en la revisión semanal.
3. Actualizar la plantilla de ficha con el mismo bloque, para que toda
   estrategia nueva nazca ya declarando venues.
4. Validación automática en el repo: un script que rechace valores fuera
   del vocabulario cerrado, para que no vuelva a pasar lo de `'no'`/`false`.

## Orden sugerido

1. Tú confirmas si ves API Key Management en tu eToro (1 minuto, sin
   crear claves).
2. Yo subo esta matriz al repo como `venues.md` y migro `indice.yaml`
   al esquema v2 con el validador; commit revisable y reversible.
3. En la revisión del lunes 4, primera pasada de eToro por familia:
   instrumento real/CFD, costes y modo por estrategia.
