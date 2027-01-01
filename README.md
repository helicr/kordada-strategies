# Catálogo de estrategias de trading

Catálogo completo y ampliable de estrategias para un simulador de trading,
agrupadas por familia y cruzadas por tipo de activo. Material educativo y
técnico: ninguna estrategia garantiza ganancias; cada ficha declara cuándo
falla y qué costes hay que modelar para que la simulación no mienta.

## Propósito: alimentar RoboTrader

Este catálogo alimenta el trading de **RoboTrader**, el producto que está
creando Helí: las estrategias catalogadas aquí son las que el robot podrá
ejecutar tras validarlas en el simulador. Por ahora los venues son
**Kraken y eToro**, y se añadirán más brokers; por eso cada estrategia debe
declararse de forma **agnóstica de broker y válida para cualquier tipo de
activo de trading** (acciones, ETF, cripto, xStocks/tokenizadas, forex,
materias primas, futuros, bonos, opciones y demás clases catalogadas),
con los costes, horarios, apalancamiento permitido y restricciones de cada
venue y activo modelados aparte en su ficha de `activos/`. Una estrategia
que solo funcione en un broker o un activo concreto debe decirlo
explícitamente en su ficha.

## `robotrader/`: lo que ejecuta la app

Todo lo demás de este repo es para leer. Lo que RoboTrader descarga y ejecuta está en `robotrader/`, que la app lee
por defecto desde `https://raw.githubusercontent.com/helicr/kordada-rt-strategies/main/robotrader`, sin claves:

- `repositorio.json`: versión, fecha y la huella SHA-256 de cada fichero. La app no usa nada cuya huella no coincida.
- `catalogo.json`: las 285 fichas y, en las que todavía no se pueden ejecutar, el motivo.
- `estrategias/<id>.json`: una estrategia por fichero. Solo reglas y textos en JSON, nunca código. Cada una pasa
  la comprobación de la app (`custom.check_definition`) antes de publicarse y otra vez al descargarse.
- `validaciones.json`: nuestra validación de cada estrategia en Kraken (5 criptos) y eToro (19 ETF), con el motor
  de la app, los activos y el periodo por defecto, y los costes restados. Se publica tal como sale, pase o no pase:
  fecha, versión de la app, activos, periodo, veredicto, neto con datos no vistos, caída máxima, operaciones y
  robustez. Es informativa: en la app sale como «Validación oficial» y no sustituye a la validación de cada persona
  ni rebaja ningún mínimo.

Se genera desde el proyecto RoboTrader, nunca a mano:

```powershell
.venv\Scripts\python.exe herramientas\publicar_repos.py estrategias --repo <este repo> --version 1.2 --validar
```

Solo mantenemos y validamos lo que está aquí. Las estrategias que cada persona crea o sube desde su PC se quedan en
su RoboTrader (etiqueta «Tuya») y no se suben a este repo.

## Estructura

- `estrategias/` — una ficha por familia (tendencia, momentum, reversión,
  ruptura/volatilidad, grid/DCA, patrones/estacionalidad, cuantitativas,
  opciones, cripto, ML, inversión a largo plazo/fundamentales/rentas y
  construcción de cartera).
- `indice.yaml` — índice máquina-legible de todas las estrategias: id,
  familia, activos, timeframe, dificultad y viabilidad en Kraken spot.
  Es la fuente que el simulador puede leer para listar y filtrar.
- `plantillas/ficha-estrategia.md` — plantilla para añadir una estrategia
  nueva sin romper el formato.

## Resumen por familia (124 estrategias)

| Familia | Ficha | Nº | Prioridad de implementación |
|---|---|---|---|
| Tendencia | `estrategias/tendencia.md` | 16 | **1** — T03 ya elegida; luego T06, T09 |
| Momentum | `estrategias/momentum.md` | 13 | **2** — M01 MACD, M05 TSMOM |
| Reversión | `estrategias/reversion.md` | 15 | **2** — R02 RSI-2, R03 Bollinger, R05 z-score |
| Ruptura/volatilidad | `estrategias/ruptura-volatilidad.md` | 13 | **3** — B02 squeeze, B08 NR7 |
| Grid/DCA | `estrategias/grid-dca.md` | 9 | **3** — G01 grid, G03 DCA, G08 rebalanceo |
| Patrones/estacionalidad | `estrategias/patrones-estacionalidad.md` | 13 | 4 — P08 estacionalidad (mecánica); patrones con cautela |
| Cuantitativas | `estrategias/cuantitativas.md` | 14 | 4 — Q08 rotación, Q09 vol targeting, Q01 pairs |
| Opciones | `estrategias/opciones.md` | 6 | 5 — requiere cadena histórica; otro venue |
| Cripto específico | `estrategias/cripto.md` | 4 | 5 — requiere perpetuos/varios exchanges |
| ML | `estrategias/ml.md` | 4 | 5 — experimental, walk-forward obligatorio |
| Inversión largo plazo | `estrategias/inversion-largo-plazo.md` | 8 | **2** — L01 indexación, L02 DCA; benchmark contra el que medir todo lo demás |
| Construcción de cartera | `estrategias/construccion-cartera.md` | 9 | **2** — CP08 60/40, CP01 permanente, CP06 rebalanceo |

Orden sugerido para el simulador: T03 → T06 → M01 → R02 → R03 → T09 →
M05 → R05 → G01/G03 → B02 → Q08/Q09 → R10/Q01. Con eso se cubren las
familias principales y los cinco tipos de activo antes de tocar opciones,
derivados cripto o ML.

## Cómo ampliarlo

1. Copia la plantilla a la ficha de su familia (o crea familia nueva).
2. Asigna un id único con prefijo de familia (T, M, R, B, G, P, Q, O, C, ML,
   L = largo plazo/fundamentales, CP = construcción de cartera)
   y número correlativo; nunca reutilices un id retirado.
3. Añade su entrada a `indice.yaml`.
4. Declara siempre: reglas entrada/salida, parámetros, timeframe, activos,
   régimen donde falla, costes a modelar y dificultad (1–5).

## Reglas de comparabilidad en el simulador

- Misma plantilla por estrategia: señal, filtro de régimen, stop, salida,
  tamaño de posición y costes.
- Costes siempre: comisión + spread + deslizamiento (en Kraken Pro,
  0,40 % maker / 0,80 % taker al nivel inicial).
- Sin mirada al futuro: señal con vela cerrada, ejecución en la siguiente.
- Pocos parámetros (2–4); validar fuera de muestra (walk-forward).
- Métricas mínimas: retorno neto, máxima caída, Sharpe, % aciertos,
  operaciones/año y tiempo en mercado.

## Comparativa rápida de enfoques

| Enfoque | Horizonte habitual | Ventaja principal | Riesgo o fricción clave |
|---|---|---|---|
| Indexación + DCA (L01/L02) | Largo plazo | Simplicidad, bajo coste y disciplina | Arrastra caídas completas del índice |
| Value / Growth (L03/L04) | Medio-largo plazo | Potencial de alfa por selección | Riesgo de tesis o trampa de valor |
| Core-satellite / Permanente (CP02/CP01) | Largo plazo | Equilibrio entre estabilidad y convicción | Complejidad de rebalanceo y costes |
| Trading técnico / Cuantitativo (T/M/R/Q) | Intradía a semanas | Reglas claras y cobertura bidireccional | Sobreajuste, comisiones y drawdowns |

## Criterios para elegir (España)

- **Horizonte y liquidez:** alinea el plazo con la volatilidad del activo y
  evita forzar ventas en caídas; dinero que puedas necesitar pronto no va a
  renta variable ni a cripto.
- **Costes totales:** compara TER del fondo/ETF, comisión de corretaje,
  custodia y spread. En largo plazo, 1 % anual de TER extra se come una
  parte grande del capital final.
- **Fiscalidad:** los traspasos entre fondos de inversión no tributan hasta
  el reembolso (diferimiento), mientras que vender un ETF tributa como
  ganancia patrimonial en ese momento; dividendos e intereses tributan cada
  año en la base del ahorro. El vehículo (L08) forma parte de la estrategia.
- **Supervisión:** verifica que el intermediario o asesor esté registrado
  ante la CNMV antes de operar, y que la entidad esté adherida al FOGAIN
  cuando aplique.

## Contexto

Nace para el robo-trader de Helí (Kraken spot, Windows, Muse Code) con
la estrategia T03 ya elegida, pero el catálogo es cross-asset: cripto,
acciones, ETF, forex, futuros y opciones.

## Ampliación 2026-12-26: 173 estrategias y documentos transversales

Familias nuevas: order flow/volumen (OF01–OF09), Wyckoff/Elliott
(WY01–WY04, EL01–EL03), intermarket/sentimiento (IM01–IM06, SE01–SE06,
filtros de régimen), on-chain/DeFi (OC01–OC07, DF01–DF07) y eventos
corporativos (EV01–EV07). Total del catálogo: **173 estrategias**.

Documentos transversales en la raíz:
- `riesgo.md` — gestión de riesgo y tamaño de posición (RSK01–RSK17).
- `validacion.md` — backtest sin autoengaño: walk-forward, deflated
  Sharpe, sesgos, costes, criterios de descarte y checklist.
- `datos-ejecucion.md` — fuentes de histórico, calidad de datos,
  modelado de ejecución y arquitectura del simulador.

- `fiscalidad-espana.md` — fiscalidad española para el simulador: base del ahorro, FIFO, permutas cripto, compensación de pérdidas y curva después de impuestos.

## Ampliación 2026-12-28 por activo: 285 estrategias, 26 familias

Investigación por clase de activo (acciones/ETF/fondos/REIT, cripto,
xStocks, forex, materias primas/futuros, bonos/crédito, opciones/vol,
predicción, RWA/crowdlending, carbono/electricidad, roboadvisors/modelo
nulo): **+112 estrategias nuevas, total 285** en `indice.yaml` validado.

Familias nuevas o ampliadas: AC01–AC17 acciones/ETF/fondos/REIT
(`estrategias/acciones-etf-fondos-reit.md`), XS01–XS06 xStocks, FX01–FX10
forex, CM01–CM10 materias primas/futuros, RF01–RF10 renta fija/crédito,
O07–O17 opciones (ampliación), C05–C18 cripto (ampliación), PM01–PM07
predicción (solo simulación en España), RW01–RW04/CL01–CL04 RWA y
crowdlending, EU01–EU04 carbono, EN01–EN04 electricidad, VO01–VO04
volatilidad, RA01–RA05 roboadvisors, SI01–SI02 modelo nulo/ruina
(`estrategias/otras-clases.md`).

Vista **por activo** en `activos/` (13 fichas: acciones, ETF, fondos,
REIT/inmobiliario, cripto spot, xStocks/tokenizadas, forex, materias
primas, futuros, bonos/renta fija, opciones/volatilidad, predicción,
RWA/crowdlending/electricidad): estrategias aplicables por id, específicas,
datos para simular, costes/venue en España, viabilidad Kraken/manual,
fiscalidad si difiere y riesgos propios.

Hallazgos verificados 2026-12-28: xStocks en EEE solo Convert fiat sin
libro/API (~1 %/conversión, sin voto ni dividendo en efectivo, multiplier
neto 30 %); perpetuos cripto MiFID con tensión apalancamiento 2x CNMV vs
10x tabla Kraken EEE (parametrizar ambos); mercados de predicción tratados
como juego en España y bloqueados por DGOJ (solo simulación); ETF EE. UU.
sin KID PRIIPs no vendibles a minoristas UE.

- `investigacion-continua.md` — fuentes a vigilar por activo, cadencia
  semanal, criterios añadir/actualizar/retirar y registro de cambios.
  Guía de la revisión semanal programada.
- `costes-rotacion.md` — arrastre anual por rotación a comisiones Kraken.
