# OF10 — Footprint intravela: nivel + absorción + delta + subasta incompleta

Origen (2027-01-02): prompt que trajo Helí a partir del vídeo de Boring
Traders «Candle ke andar kya hota hai | Footprint chart zero se»
(https://youtu.be/5RVU45I5Ra8). Conceptos: niveles previos del día primero,
absorción y delta en el nivel, subastas incompletas (unfinished auction)
como imán/reacción, footprint como contexto y no señal aislada.

Definiciones verificadas (2027-01-02): absorción = volumen agresivo fuerte
que no mueve el precio porque órdenes límite pasivas lo toman todo; delta
de vela = volumen agresivo comprador − vendedor; subasta incompleta =
extremo de vela con volumen en ambos lados (bid y ask), que tiende a ser
revisitado. Fuentes: barsandticks.com/glossary, tradeology.app order flow
glossary, wayofthetrader.com order flow explained.

## Regla mecánica propuesta (a validar, no a operar)

Contexto (antes de mirar velas):
- Niveles del día/sesión previa: máximo/mínimo previo, POC/VAH/VAL del
  volume profile (OF03), VWAP de sesión ±2σ (OF01), naked POC (OF04) y
  subastas incompletas de velas previas relevantes.
- Solo se opera en esos niveles. Fuera de nivel, el footprint no manda.

Señal intravela (ejemplo largo en soporte; corto espejo solo donde el
venue lo permita):
1. Precio llega al nivel y aparece absorción vendedora: delta de la vela
   muy negativo (percentil ≥90 de las últimas N velas del mismo TF) con
   avance a la baja ≤0,25×ATR(14) y volumen ≥2× media — venden agresivo
   y el precio no cae: hay comprador pasivo defendiendo.
2. Confirmación: la vela cierra recuperando el nivel (cierre sobre el
   nivel o mecha de rechazo ≥50 % del rango) y el delta de la vela
   siguiente gira a positivo o el CVD deja de hacer mínimos.
3. Entrada a la apertura siguiente al cierre de confirmación. Nunca
   dentro de la vela de absorción sin confirmación: la absorción puede
   ser solo una pausa antes de romper.
4. Stop tras el extremo del barrido/absorción −0,1×ATR. Objetivo: primera
   subasta incompleta o POC en contra; parcial 50 % en 1R, resto a 2R o
   trailing por VWAP.
5. Invalidación: cierre de vela al otro lado del nivel con delta en la
   dirección de la ruptura = la absorción falló; fuera sin discutir.

Gestión: riesgo por operación ≤1 % del capital (con 3.500 €, ≤35 €);
máximo 3 operaciones/día y parada diaria −2 %; sin operar en los 5 min
de datos macro; tamaño = riesgo / distancia al stop, y si el stop exige
un nocional cuyo coste ida/vuelta supera el 20 % del riesgo, no hay trade.

## Datos y venues (el punto crítico)

- Kraken: el canal público WebSocket v2 `trade` da cada ejecución con el
  lado del taker (agresor), precio y cantidad, sin clave; con eso se
  construye footprint/delta propios en cripto spot. REST
  `/0/public/Trades` da histórico paginado para backtest corto. Solo
  largos en spot; el lado corto de la regla no es ejecutable ahí.
- eToro: sin feed tick a tick con agresor conocido; footprint no es
  construible con sus datos. Modo por_confirmar/manual.
- Costes: en Kraken Tier 1, taker ida y vuelta 1,6 %; una estrategia
  intravela de recorridos cortos muere por costes salvo recorridos
  ≥2–3 % o ejecución maker demostrada. Esto hay que probarlo, no asumirlo.
- Latencia/cola: a TF de 1–5 min el backtest con velas OHLCV no vale;
  hace falta replay de trades con orden temporal y modelo de spread.

## Validación antes de cualquier uso
- Definiciones cerradas a priori (percentil de delta, ATR, volumen, qué
  nivel cuenta) y variantes contadas como trials.
- Replay tick a tick, señal solo con información disponible en ese
  instante, ejecución con spread y comisiones ×1/×1,5/×2.
- Descarte: expectancy OOS ≤0 tras costes, <30 operaciones OOS, o que
  solo funcione sin costes. Benchmark: OF01 y buy-and-hold.
- Estado: idea. Fines educativos; no es asesoría financiera.
