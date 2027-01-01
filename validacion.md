# Validación y backtest sin autoengaño

Un backtest no demuestra que una estrategia gana; estima cómo habría
rendido con datos que, sin proteger el proceso, ya influyeron en su diseño.

## In-sample vs out-of-sample
- IS = datos de diseño: techo optimista. OOS = datos que no intervinieron
  en ninguna decisión; solo estima el futuro una vez: si miras el OOS,
  cambias algo y vuelves a mirar, ya es IS.
- Partición ~60 % desarrollo / 20 % validación / 20 % test final intocable.
- Registra cuántas configuraciones has probado en total (N), incluidas
  las descartadas. El simulador debe contar trials automáticamente.

## Walk-forward
Optimizar en ventana IS, aplicar sin cambios a la OOS siguiente, desplazar
y encadenar segmentos OOS. Rolling (ventana fija) o anchored (creciente).
Proporción IS:OOS 4:1 a 6:1. Walk-forward efficiency = OOS/IS anualizado:
≥0,8 conserva casi todo; 0,5–0,7 sobreajuste parcial; <0,5 la ventaja era
ruido. Vigila estabilidad de parámetros entre folds.

## Purged CV y embargo (ML)
Etiquetas con horizonte se solapan y filtran el test: purging elimina del
entrenamiento lo que se solapa con el test; embargo elimina además una
banda posterior (~1 %). CPCV prueba combinaciones de bloques y da una
distribución de resultados OOS, no un único camino.

## Sesgos que invalidan un backtest
Lookahead (señal con vela cerrada, ejecución siguiente apertura),
survivorship (universo con deslistados), repaint (señales confirmadas con
su retraso real), selección/data snooping (registrar N, deflated Sharpe,
holdout), multiple testing, sesgo de periodo (varios regímenes y activos),
sesgo de ejecución (costes reales), overfitting de reglas (2–4 parámetros).

## Deflated Sharpe y PBO
DSR (Bailey & López de Prado 2014): probabilidad de Sharpe verdadero >0
corrigiendo por N trials, muestra y no-normalidad. Con σ=0,5 entre trials,
el Sharpe máximo por puro ruido es ~0,66 con N=10, ~1,22 con N=100 y
~1,59 con N=1.000: un Sharpe 1,5 tras 1.000 variantes no prueba nada.
PBO: frecuencia con que el mejor IS queda bajo la mediana OOS.

## Costes realistas
Comisión maker/taker (Kraken Pro inicial 0,40 %/0,80 %; ida y vuelta taker
1,6 %), spread, slippage (fracción del ATR, estresar ×2), impacto,
funding/swap/borrow, mínimos y fills parciales. Estrés obligado: costes
×1,5 y ×2; si la ventaja desaparece, no había ventaja.

## Métricas
Retorno neto, max drawdown y duración, Sharpe (usar DSR), Sortino, Calmar,
expectancy por operación tras costes, profit factor, % aciertos (engaña
solo: grid/martingala), tiempo en mercado, operaciones/año, peor racha.
Benchmark siempre: buy-and-hold y no hacer nada.

## Monte Carlo
Bootstrap de operaciones y permutación del orden: distribución de retorno,
max DD y probabilidad de ruina. Sirve para dimensionar capital y límites,
no para demostrar que gana; sobre un backtest sobreajustado solo reparte
el autoengaño.

## Sensibilidad y regímenes
Buscar meseta amplia de parámetros, no pico; elegir el centro. Etiquetar
regímenes (tendencia/lateral, volatilidad) y reportar métricas por régimen;
el OOS debe contener un régimen adverso para la familia.

## Paper trading
Único OOS verdadero: semanas en diario o ≥30–50 operaciones, mismo código
que en real, parámetros congelados (tocar algo reinicia el reloj),
comparación paper vs backtest. Después real mínimo con límites duros.

## Criterios para descartar
Expectancy OOS ≤0 tras costes o con costes ×1,5; WFE <0,5; DSR ≤0,5;
solo funciona en un pico/activo/régimen; max DD incompatible; <30
operaciones OOS (desconocida, no prometedora); peor que buy-and-hold
ajustado por exposición; fills imposibles; divergencia paper/backtest sin
explicación; no sabes explicar en una frase qué ineficiencia captura.

## Checklist por estrategia
- [ ] Hipótesis en una frase y rangos de parámetros fijados a priori
- [ ] Datos sin survivorship, ajustados, point-in-time; costes configurados
- [ ] Holdout sellado; contador de trials a cero
- [ ] Señal vela cerrada, ejecución siguiente apertura; sin repaint
- [ ] Sensibilidad meseta; walk-forward y estabilidad revisados
- [ ] Métricas por régimen y contra buy-and-hold; DSR con N honesto
- [ ] Estrés de costes ×1,5/×2; Monte Carlo DD p95 y ruina aceptables
- [ ] Test final en holdout una sola vez; paper con parámetros congelados
- [ ] Decisión escrita con fecha y cifras

Referencias: Bailey & López de Prado, *The Deflated Sharpe Ratio* (2014);
López de Prado, *Advances in Financial Machine Learning* (2018); Pardo,
*The Evaluation and Optimization of Trading Strategies*.
