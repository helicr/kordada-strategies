# Momentum

Idea común: lo que ha subido tiende a seguir subiendo un tiempo; se mide
velocidad, no solo dirección. Riesgo típico: comprar agotamiento y sufrir
giros violentos (*momentum crash*).

| ID | Estrategia | Entrada / salida | Parámetros | Timeframe | Activos | Cuándo falla | Riesgo | Dif. | Kraken |
|---|---|---|---|---|---|---|---|---|---|
| M01 | MACD cruce de señal | Larga si MACD cruza sobre su señal; salida en cruce inverso | EMA12/26, señal 9 | 1h–diario | C A FX FU ETF | Lateral: cruces sin recorrido | Medio | 1 | sí |
| M02 | MACD cruce de cero | Larga si MACD cruza sobre 0; salida bajo 0 | 12/26/9 | 4h–semanal | A ETF C FU | Equivale a cruce EMA lento: tardío | Medio-bajo | 1 | sí |
| M03 | MACD histograma: giro | Compra cuando el histograma deja de caer bajo cero y gira al alza 2–3 velas; salida si gira a la baja sobre cero | 12/26/9 | 1h–diario | C A FX | Anticipa demasiado: giros falsos | Alto | 2 | sí |
| M04 | ROC / momentum porcentual | Larga si retorno de N velas > 0 (o > umbral); salida si pasa a negativo | ROC(10–20); 3–12 meses en diario | 1h–mensual | C A ETF FU FX | Giros en V; comprar tras subida extrema | Medio-alto | 1 | sí |
| M05 | Momentum serie temporal (TSMOM) | Larga si retorno acumulado 12 meses > 0; fuera/corta si < 0; rebalanceo mensual | Lookback 12 m, a veces salta último mes | Mensual | FU ETF A C FX | Rebotes bruscos tras caídas | Medio | 2 | sí |
| M06 | Momentum transversal / ranking | Cada mes comprar decil con mejor retorno 6–12 m; vender los que salen. Ver Q06 | Universo ≥20, top 10 % | Mensual | A ETF C | Rotación violenta de liderazgo; costes | Medio-alto | 4 | parcial |
| M07 | RSI como momentum | Larga si RSI cruza sobre 50–60 con precio sobre SMA200; salida si RSI < 50 | RSI(14), umbral 50/60 | 4h–diario | A C ETF FX | Lateral cruza 50 constantemente | Medio | 1 | sí |
| M08 | Estocástico en tendencia | Con precio > SMA200, compra %K cruza sobre %D saliendo de <20; salida %K bajo %D sobre 80 | (14,3,3), 20/80 | 1h–diario | A FX C ETF | Sin filtro se convierte en reversión mala | Medio | 2 | sí |
| M09 | CCI ruptura | Larga si CCI cruza sobre +100; salida si cae bajo 0 | CCI(20), ±100 | 1h–diario | FU C A FX | Picos por noticia que revierten | Alto | 2 | sí |
| M10 | Awesome/Accelerator Oscillator | Larga si AO cruza sobre 0 o platillo alcista; salida si AO < 0 | SMA5/34 precio medio | 1h–diario | FX C FU | MACD sin exponenciales: mismas limitaciones | Medio | 2 | sí |
| M11 | Divergencias RSI/MACD | Compra mínimo de precio más bajo con RSI/MACD más alto + confirmación; salida en divergencia contraria | RSI(14)/MACD, pivotes | 1h–diario | C A FX FU | Subjetiva; en tendencia dura semanas | Alto | 4 | sí |
| M12 | Ruptura con volumen | Ruptura Donchian/resistencia con volumen > k× media; salida bajo nivel roto o trailing ATR | Volumen > 1,5–2× SMA(20) | 15m–diario | A C ETF | Volumen cripto poco fiable entre exchanges | Alto | 3 | sí |
| M13 | Fuerza relativa vs índice | Comprar activos con ratio precio/índice en máximos y sobre su media; rotar mensual | RS 3–6 meses vs SPX/BTC | Semanal–mensual | A ETF C | El líder cae con el mercado; correlación en crisis | Medio | 3 | parcial |
| M14 | Impulso + volumen + sesión con TP/SL fijos (tipo F-INVEST PLUS) | Señal buy/sell por vela de impulso (medias RMA rápida/lenta) filtrada por volumen y sesión horaria; salida por TP1/TP2/TP3 y SL a distancias fijas | Impulso 50/112 RMA, volumen lookback 10, sesiones configurables, TP/SL fijos (p. ej. oro 2m: TP 5/10/15, SL 10) | 1m–15m | MP FX C A | TP1 < SL exige winrate >60 % antes de costes; spread/deslizamiento en TF bajo; posible repaint en indicadores comerciales; muestra pequeña en reclamos de winrate | Alto | 3 | parcial |

Nota M14 (2027-01-02): añadida a petición de Helí tras ver un reel del
indicador premium F-INVEST PLUS EN (oro XAUUSD 2m, winrate anunciado 96 %
sobre 50 operaciones, TP1 a ~6 USD y SL a ~9 USD). No se ha verificado
backtest público ni ausencia de repaint; estado idea, a validar en el
simulador con spread, comisiones y deslizamiento antes de cualquier uso.
Venues: Kraken manual (oro no es cripto spot; xStock/Convert no aplica a
oro), eToro por_confirmar (oro como CFD, instrumento y costes por cruzar).
