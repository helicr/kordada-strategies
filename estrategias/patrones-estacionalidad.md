# Patrones y estacionalidad

Idea común: formas repetidas de precio/velas y efectos de calendario.
Son las estrategias con más riesgo de subjetividad y de *data mining*:
en el simulador deben definirse con reglas mecánicas exactas y validarse
fuera de muestra, o el patrón «funciona» solo en el histórico elegido.

| ID | Estrategia | Entrada / salida | Parámetros | Timeframe | Activos | Cuándo falla | Riesgo | Dif. | Kraken |
|---|---|---|---|---|---|---|---|---|---|
| P01 | Velas de giro (envolvente, martillo) | En soporte/tendencia previa: vela envolvente alcista o martillo con volumen; stop bajo mínimo de la vela; objetivo resistencia/R múltiplo | Definición mecánica de la vela, contexto S/R | 1h–diario | C A FX | Sin contexto es ruido; en tendencia fuerte el giro no llega | Alto | 3 | sí |
| P02 | Doji / indecisión en extremo | Doji tras movimiento extendido + confirmación vela siguiente en dirección contraria; stop extremo del doji | Cuerpo < 10 % rango, confirmación | 1h–diario | C A FX | Indecisión que resuelve a favor de la tendencia | Alto | 3 | sí |
| P03 | Hombro-cabeza-hombro | Ruptura de la línea de cuello tras tres máximos; objetivo altura cabeza-cuello; stop sobre hombro derecho | Pivotes mecánicos, volumen decreciente | Diario–semanal | A C FX ETF | Patrón incompleto que se convierte en continuación | Alto | 4 | sí |
| P04 | Doble suelo/techo | Dos mínimos/máximos similares con ruptura del máximo intermedio; objetivo altura del patrón | Tolerancia entre extremos 1–2 % | 4h–diario | C A FX | Ruptura falsa; tercer toque que rompe | Alto | 3 | sí |
| P05 | Triángulos, banderas, cuñas | Continuación: ruptura en dirección de la tendencia previa. Ficha B07 | Figura ≥15–20 velas, mástil previo | 1h–diario | C A FX | Detección automática frágil | Alto | 4 | sí |
| P06 | Retrocesos Fibonacci | En tendencia, compra retroceso a 38,2/50/61,8 % del impulso con confirmación (vela/RSI); stop bajo 78,6 % | Niveles Fib, confirmación obligatoria | 1h–diario | C FX A | Nivel arbitrario sin confirmación; impulso mal elegido | Alto | 3 | sí |
| P07 | Pivotes y niveles S/R | Pivotes clásicos diarios/semanales como S/R: rebote o ruptura con confirmación; stop al otro lado del nivel. Ver B06 | Pivotes floor/Camarilla | Intradía–diario | FX FU C A | Niveles muy conocidos: barridos de stops | Medio-alto | 2 | sí |
| P08 | Estacionalidad mensual | Sobreponderar meses históricamente fuertes (efecto enero, rally de Navidad, «sell in May»); fuera o infraponderar meses débiles | Calendario por activo, ventana años | Mensual | A ETF C | Efectos que desaparecen al publicarse; muestra pequeña | Medio | 2 | sí |
| P09 | Efectos de calendario corto | Turn-of-month (flujos de nóminas/pensiones), día de semana, pre-festivo: exposición solo en ventanas favorables | Ventanas de días fijas | Diario | A ETF | Efecto débil frente a costes si se opera mucho | Medio | 2 | parcial |
| P10 | Earnings drift (PEAD) | Tras sorpresa positiva de resultados, compra y mantiene semanas: el precio sigue derivando en dirección de la sorpresa | Sorpresa > umbral, mantener 20–60 días | Diario | A | Sorpresa ya descontada; guidance contrario | Medio-alto | 4 | no |
| P11 | Pre/post resultados y eventos | Posicionarse antes de resultados/FDA/lanzamiento por volatilidad esperada (con opciones ver O05) o seguir el movimiento post-evento con volumen | Calendario de eventos, IV | Diario | A C | Evento binario en contra; IV crush | Alto | 4 | parcial |
| P12 | Ciclo halving cripto | Acumulación en fases del ciclo de 4 años de Bitcoin (post-halving alcista histórico); reducción en euforia | Meses desde halving, métricas on-chain | Mensual | C | Muestra de 3 ciclos; puede no repetirse | Alto | 2 | sí |
| P13 | Vencimientos y pinning de opciones | Cerca del vencimiento mensual, el precio tiende a fijarse a strikes con gran interés abierto; operar reversión hacia el strike | OI por strike, días a vencimiento | Diario | A ETF C | Movimiento macro que arrastra el precio | Alto | 5 | no |
