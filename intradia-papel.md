# Intradía en simulador, sin depositar en Hyperliquid

Preparado para Helí el 31-12-2026, tras preguntar por una acción en tendencia,
por intradía y por Hyperliquid. Objetivo: aprender intradía con costes y
reglas reales sin meter dinero en una plataforma no autorizada en la UE.

## Corrección importante sobre la testnet

La testnet de Hyperliquid no es práctica gratuita desde cero: su faucet de
1.000 USDC simulados solo sirve a direcciones que ya han depositado en la
red principal con la misma dirección. Además, su libro es mucho más fino que
el real, así que los precios de ejecución de la testnet no representan bien
el coste real. Conclusión: no depositar solo para desbloquear la práctica.
La vía limpia es papel en el propio simulador de RoboTrader con datos
públicos del mercado real.

## Por qué el venue lo cambia todo: coste por ida y vuelta

Con las comisiones de nivel inicial ya comentadas (Hyperliquid 0,045 %
taker / 0,015 % maker; Kraken Pro 0,80 % taker):

| Nocional | Hyperliquid taker | Hyperliquid maker | Kraken Pro taker |
|---:|---:|---:|---:|
| 1.000 € | 0,90 € | 0,30 € | 16,00 € |
| 3.500 € | 3,15 € | 1,05 € | 56,00 € |
| 7.000 € | 6,30 € | 2,10 € | 112,00 € |

Solo comisiones, sin spread, slippage ni funding. En Kraken, una ida y
vuelta taker cuesta 1,6 % del nocional: el intradía normal no sobrevive a
eso. En Hyperliquid el coste es viable, pero el riesgo ya no es la comisión:
es apalancamiento, liquidación, custodia y falta de protección regulatoria.

## Tamaño con tu capital: el stop manda

Capital de movimiento declarado: no más de 3.500 €. Riesgo por operación de
práctica: 1 % = 35 €. El nocional sale de dividir el riesgo entre la
distancia al stop:

| Stop | Nocional para arriesgar 35 € | Lectura |
|---:|---:|---|
| 0,5 % | 7.000 € | Exige 2x sobre todo el capital; comisiones taker 6,30 € = 18 % del presupuesto de riesgo |
| 1,0 % | 3.500 € | Todo el capital en una posición; comisiones 3,15 € |
| 2,0 % | 1.750 € | Mitad del capital; el tamaño más sano para practicar |

Regla práctica: si el stop «necesita» un nocional mayor que el capital,
la operación no cabe con ese riesgo. Se descarta, no se sube el apalancamiento.

## Protocolo de práctica para enero (papel, 4 semanas)

1. Una sola estrategia del catálogo, elegida antes de empezar: ORB (B04) o
   VWAP de sesión (OF01). Nada de cambiar de estrategia tras dos pérdidas.
2. Máximo 2 operaciones al día, en ventana fija, con stop y objetivo
   escritos antes de entrar. Sin stop previo, no hay operación.
3. Riesgo fijo 35 € por operación simulada; parada diaria a −70 € (2 %);
   parada semanal a −175 € (5 %). Al tocarla, se cierra la semana.
4. Apalancamiento simulado máximo 2x y margen aislado en el modelo, aunque
   la plataforma ofrezca 10x–50x. El simulador debe registrar precio de
   liquidación teórico en cada operación.
5. Costes completos en cada operación: comisión maker/taker según tipo de
   orden, spread estimado, slippage y funding por hora si la posición
   cruza el pago. Curva después de costes y después de impuestos.
6. Diario obligatorio por operación: activo, hora, señal, entrada, stop,
   objetivo, tamaño, costes, resultado en R (múltiplos del riesgo) y si se
   siguió el plan. Una operación fuera de plan cuenta como fallo aunque gane.
7. Criterio de promoción, decidido ahora: mínimo 100 operaciones en papel,
   esperanza positiva después de costes, drawdown máximo menor del 10 % y
   cero operaciones sin stop. Si no se cumple, no hay dinero real; se
   revisa la estrategia, no se sube el tamaño.

## Qué debe modelar el simulador para esto

- Comisiones por venue y por tipo de orden (maker/taker), parametrizables.
- Funding horario de perpetuos y precio de liquidación con margen aislado.
- Spread y slippage como coste separado, no escondidos en la comisión.
- Límites duros: riesgo por operación, pérdida diaria/semanal, máximo de
  operaciones y kill switch. El agente de riesgo los impone con veto.
- Registro en R y adherencia al plan, no solo euros ganados o perdidos.

## Lo que no se hace

- No depositar en Hyperliquid para desbloquear la testnet.
- No operar intradía real en Kraken vía Convert: el coste se come el
  movimiento.
- No perseguir gappers sin catalizador ni subir apalancamiento para
  «recuperar» un día rojo.
