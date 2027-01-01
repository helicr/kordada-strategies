# Costes y rotación: el filtro que mata estrategias antes del backtest

Documento transversal del catálogo (28-12-2026). Complementa `validacion.md`
(costes realistas), `datos-ejecucion.md` (slippage) y `fiscalidad-espana.md`
(curva después de impuestos).

## El dato de partida

Kraken Pro, nivel inicial (volumen spot 30 días < 2.500 $): **0,40 % maker /
0,80 % taker** por operación, tras el cambio de niveles del 9-07-2026 que
duplicó el taker de entrada (antes 0,16 %/0,26 % en la tabla antigua que aún
citan muchas webs). La app sencilla cobra 1 % + spread: el bot debe operar
vía API/Kraken Pro, nunca por compra instantánea.

Ida y vuelta con todo el capital: **1,6 % taker, 0,8 % maker**, antes de
spread y slippage.

## Arrastre anual según rotación (capital completo por operación)

| Ida y vuelta / año | Arrastre taker | Arrastre maker |
|---|---|---|
| 2 | 3,2 % | 1,6 % |
| 4 | 6,2 % | 3,2 % |
| 6 | 9,2 % | 4,7 % |
| 12 | 17,6 % | 9,2 % |
| 26 (quincenal) | 34,3 % | 18,8 % |
| 52 (semanal) | 56,8 % | 34,1 % |
| 104 | 81,3 % | 56,6 % |

Fórmula: `1 − (1 − coste_ida_y_vuelta)^N`. Es el listón mínimo: la ventaja
bruta anual de la estrategia debe superar ese arrastre más spread/slippage,
y después tributar (19–21 % en la base del ahorro, ver `fiscalidad-espana.md`).

## Qué implica por familia del catálogo

- **Tendencia diaria/semanal (T, la elegida para el bot: SMA200 + EMA20/50
  en BTC/EUR diario):** pocas operaciones al año; el arrastre es asumible si
  la tendencia paga. Es la razón de que el timeframe diario sea el correcto
  a este nivel de comisiones.
- **Momentum mensual (M) y largo plazo (L/CP):** rotación baja, costes
  secundarios frente a la selección.
- **Mean reversion intradía (R), scalping, grid estrecho (G):** con 1,6 %
  por ida y vuelta taker, cada operación necesita >1,6 % de ventaja bruta
  solo para empatar; en pares líquidos eso rara vez existe. En el simulador
  deben marcarse como no viables en Kraken nivel inicial salvo órdenes maker
  con ventaja demostrada fuera de muestra.
- **Grid/DCA:** el DCA de compra y tenencia paga una sola comisión por
  aportación; el grid que vende y recompra paga en cada ciclo: el paso entre
  niveles debe superar el 1,6 % con margen (ya anotado en `riesgo.md`).

## Reglas para el simulador

1. Coste por defecto: taker 0,80 % (pesimista); escenario maker 0,40 % solo
   con modelo de fill de orden límite, nunca asumiendo ejecución segura.
2. Toda ficha de estrategia declara operaciones/año estimadas y arrastre
   anual resultante; si el arrastre supera la ventaja bruta histórica, se
   descarta sin optimizar parámetros.
3. Estrés ×1,5 y ×2 sobre costes totales (ya en `validacion.md`) y curva
   después de impuestos siempre visible junto a la bruta.
4. Subir de nivel en Kraken (2.500 $/30 días → 0,30 %/0,60 %) no debe ser un
   objetivo: operar más para pagar menos comisión es rotación inducida.

Fuentes: tabla de comisiones Kraken Pro y cambio de niveles del 9-07-2026,
contrastados el 28-12-2026 en varias guías que citan la página oficial
(datawallet, cryptonizate, monedasinteligentes). Verificar en la cuenta
antes de operar: el nivel depende del volumen y activos de cada usuario.
