# Cola de validación — primera tanda (2027-01-02)

Estado del catálogo al preparar esta ficha: **288 estrategias, las 288 en
estado `idea`**. Hoy entraron M14, WY05 y WY06 desde publicaciones. El riesgo
ya no es que falten ideas: es que se acumulen sin pasar ninguna por el
simulador. Esta es la primera tanda, corta a propósito.

## Orden propuesto

### 0. Control: T02 Cruce EMA rápida/lenta (tendencia)
- Para qué: es la estrategia que Helí eligió para el bot (medias móviles) y
  sirve de vara de medir. Si una estrategia compleja no supera a esto tras
  costes, no merece seguir.
- Dónde: Kraken, cripto spot, solo largos, BTC/EUR diario.
  SMA200 como filtro de tendencia, EMA20/EMA50 cruce, stop de emergencia 8 %.
- Costes: Kraken Pro taker ida y vuelta 1,6 % en el nivel inicial; estrés
  ×1,5 y ×2 según `validacion.md`.

### 1. WY06 SMC + cruce EMA 9/15
- Por qué primero de las nuevas: el cruce EMA es mecánico y backtesteable.
- Definiciones cerradas antes de mirar resultados: pivote fractal N=2,
  barrido = mecha que supera el mínimo previo y cierre de vuelta dentro,
  FVG de 3 velas con tamaño mínimo 0,25×ATR(14), entrada en retesteo de
  EMA9/15 o del 50 % del FVG (una sola variante por prueba), SL tras el
  extremo del barrido, TP en 2R y 4R como dos variantes registradas.
- Dónde: Kraken cripto spot solo largos (el lado corto no es ejecutable en
  spot) en 15m–1h; el lado corto solo en simulador/eToro CFD.
- Descarte rápido: expectancy OOS ≤0 tras costes, o solo funciona sin
  parciales llegando siempre a 4R.

### 2. M14 Impulso + volumen + sesión con TP/SL fijos
- Por qué en la tanda: es la que trae el reclamo del 96 %; conviene matarla
  o confirmarla pronto y con datos, no pagar el premium.
- Prueba tal cual se anuncia: oro 2m, TP1/TP2/TP3 y SL fijos en las
  distancias de las capturas, contando «win» solo si el resultado neto de
  la operación completa es positivo (no por tocar TP1).
- Costes obligatorios: spread de oro en eToro CFD + deslizamiento; estrés
  ×1,5/×2. Sin costes, el resultado no vale.
- Descarte rápido: si con costes el winrate necesario (>60 % solo para
  empatar con TP1<SL) no se alcanza en OOS, se archiva como idea muerta
  con la cifra escrita.

### 3. WY05 SMC barrido + CHOCH + FVG/OB — en espera
- No entra en la primera tanda: sin definiciones mecánicas cerradas
  (qué pivote, qué CHOCH, tamaño mínimo de FVG) cualquier backtest dibuja
  las etiquetas a posteriori. Entra cuando WY06 demuestre si el marco SMC
  aporta algo sobre el cruce EMA solo; si no aporta, WY05 sobra.

## Reglas de la tanda (de `validacion.md`)
- Parámetros fijados a priori, sin optimizar en la primera pasada.
- Señal con vela cerrada, ejecución a la siguiente apertura; sin repaint.
- Partición 60/20/20 con holdout sellado; contador de trials honesto,
  incluidas las variantes descartadas.
- Benchmark siempre: buy-and-hold y T02. Métricas por régimen
  (tendencia/lateral), no solo el total.
- Criterio de descarte escrito antes de correr: expectancy OOS ≤0 tras
  costes o con costes ×1,5, WFE <0,5, o <30 operaciones OOS
  (= desconocida, no prometedora).
- Lo que sobreviva pasa a paper con parámetros congelados; tocar un
  parámetro reinicia el reloj.

## Qué cambia en el repo si se aprueba
- Nuevo `cola-validacion.md` con esta tanda y su estado.
- Las estrategias de la tanda pasan de `idea` a un estado de «en cola»
  cuando el simulador las tome, y a «descartada» con cifra y fecha si
  caen. El resto del catálogo no se toca.
