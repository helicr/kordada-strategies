# Otras clases simulables (PM, RW, CL, EU, EN, VO, RA, SI)

Clases con simulabilidad desigual y acceso España muy distinto: la columna
Kraken/viabilidad y las notas de acceso mandan. Sin recomendaciones.

## Mercados de predicción (PM) — solo simulación en España

En España se tratan como juego, no producto financiero: DGOJ abrió expediente
sancionador contra Polymarket y Kalshi y ordenó bloqueo cautelar
(2026-05-26, https://www.dsca.gob.es/es/comunicacion/notas-prensa/cono-abre-expediente-sancionador-plataformas-polymarket-kalshi-ordena).
Contrato binario paga 1/0, precio≈probabilidad; taker Polymarket paga
`shares × feeRate × p × (1−p)`. Nada de eludir bloqueos: solo snapshots
históricos para simular.

| ID | Estrategia | Reglas | Parámetros | TF | Cuándo falla | Dif. | Viable ES |
|---|---|---|---|---|---|---|---|
| PM01 | Arbitraje set completo YES+NO<1 | Comprar YES+NO si suma asks+fees+slippage <1−umbral; merge/redención | Umbral 0,005–0,03, FOK | Segundos–horas | Fill parcial, resolución disputada | 4 | no, simulación |
| PM02 | Arbitraje multi-outcome | Cesta completa si suma asks <1−costes; vender si suma bids >1+costes | Nº outcomes, excluir «other» | Minutos–días | Outcomes no excluyentes | 4 | no, simulación |
| PM03 | Cross-venue Polymarket/Kalshi | YES barato en una, NO barato en otra, suma+fees<1 | Equivalencia exacta reglas/resolución | Segundos–horas | Definiciones distintas, fees dobles | 4 | no, simulación |
| PM04 | Market making binario | Bid/ask alrededor fair value, spread por vol evento/tiempo, skew inventario, cancelar ante catalizador | Spread 1–5¢, inventario máx. | Intradía–días | Selección adversa noticias | 4 | no, simulación |
| PM05 | Calibración favorito-longshot | Operar si \|p modelo−p mercado\|>margen tras fees; Kelly fraccionado | Margen 3–10 pp, p 0,05–0,95 | Días–meses | Modelo mal calibrado | 3 | no, simulación |
| PM06 | Event-driven macro fair value | Distribución previa CPI/Fed/elecciones vs precio binario por strike/fecha | Ventana pre/post dato | Horas–semanas | Mercado ya lo incorpora | 4 | no, simulación |
| PM07 | Convergencia a vencimiento | Favoritos p>0,90–0,98 cerca resolución si rendimiento anualizado tras fees supera hurdle | Días a resolución, pérdida máx. evento | Horas–días | Cola: una pérdida borra muchas | 2 | no, simulación |

## RWA tokenizado y crowdlending (RW, CL) — Monte Carlo, no OHLC

Token con derecho de acción/bono/participación: fuera de MiCA, bajo
MiFID/Ley 6/2023 y registro ERIR. BUIDL/OUSG institucionales con whitelist.
Crowdlending: Reglamento UE 2020/1503, PSFP supervisadas CNMV; crédito
ilíquido con mora/recuperación, sin serie de precios.

| ID | Estrategia | Reglas | Parámetros | TF | Cuándo falla | Dif. | Viable ES |
|---|---|---|---|---|---|---|---|
| RW01 | Rotación cash T-bill tokenizado vs monetario | Liquidez ociosa al mayor yield neto tras fees/riesgo emisor/fricción | Yield, mínimo, whitelist, FX | Semanal–mensual | Depeg, freeze, elegibilidad | 2 | parcial |
| RW02 | Prima/descuento RWA vs NAV | Comprar descuento >umbral vs NAV/redención, vender convergencia | Descuento 0,5–3 %, liquidez | Días–semanas | Descuento = riesgo real | 3 | parcial |
| RW03 | Bono tokenizado carry+duración | Como bono tradicional: YTM, duración, spread; token solo cambia liquidación | Vencimiento, cupón, garantía | Meses–años | Crédito SPV, sin secundario continuo | 3 | parcial |
| RW04 | Inmobiliario fraccionado alquiler+salida | Monte Carlo proyecto: renta, vacancia, gastos, revalorización, salida con descuento | Ticket 100–500 €, LTV, plazo 12–36m | Años | Retrasos, iliquidez, plataforma | 3 | parcial |
| CL01 | Ladder crowdlending diversificado | N préstamos, límite promotor/plataforma, reinvertir cobros | Ticket, plazo 6–36m, mora esperada | Meses–años | Correlación inmobiliaria, quiebra originador | 3 | sí, PSFP |
| CL02 | Scoring selección préstamos | Filtrar garantía 1er rango, LTV máx., experiencia promotor, tipo mínimo | LTV, loan-to-cost, plazo | Por proyecto | Pocos defaults observados | 4 | sí, PSFP |
| CL03 | Autoinvest control mora/concentración | Topes originador, pausa si mora plataforma supera umbral | Umbral mora, % originador, cash drag | Semanal–mensual | Buyback enmascara riesgo | 3 | sí, PSFP |
| CL04 | Secundario crowdlending con descuento | Comprar descuento si yield implícito compensa mora restante | Descuento, días retraso, garantía | Días–meses | Selección adversa | 3 | parcial |

## Carbono EU ETS (EU), electricidad (EN), volatilidad (VO)

EUA vía ETC pasaportados España (p. ej. WisdomTree Carbon MER 0,35 % + swap
0,45 % según su página) o futuros ICE/EEX. OMIE: precios cuartohorarios
desde 2025-10-01 (96 periodos/día); electricidad mayorista no es trading
minorista, pero batería/desplazamiento se simula con datos públicos.
VIX/VSTOXX no se compran: futuros/ETP con roll; ETP EE. UU. bloqueados
PRIIPs, vía europea futuro VSTOXX Eurex (100 €/punto).

| ID | Estrategia | Reglas | Parámetros | TF | Cuándo falla | Dif. | Viable ES |
|---|---|---|---|---|---|---|---|
| EU01 | Tendencia/momentum EUA vía ETC | SMA/ruptura sobre ETC/futuro dic. ajustado roll | Lookback 50–200d, stop ATR | Diario/semanal | Política ETS/MSR, recesión | 2 | sí, ETC |
| EU02 | Calendar spread EUA y roll | Contango dic/dic+1; modelar roll yield ETC futuros | Spread €/t, días expiración | Mensual | Cambio MSR/subastas | 3 | parcial |
| EU03 | Evento subasta/MSR/emisiones | Posición simulada antes/después emisiones verificadas, ajuste MSR, calendario EEX | Volumen subasta, sorpresa | Días–semanas | Evento descontado | 3 | sí, ETC |
| EU04 | Fuel switching gas-carbón | Señal EUA vs TTF/eficiencia que cambia competitividad gas/carbón | Factor emisión, spread TTF | Semanal | Renovables, demanda | 4 | sí, ETC |
| EN01 | Arbitraje batería intradía OMIE | Cargar cuartos baratos, descargar caros, eficiencia/degradación/SOC | kWh, kW, eficiencia 85–95 %, €/ciclo | 15 min | Peajes no en pool, previsión perfecta | 3 | simulación |
| EN02 | Desplazamiento carga PVPC vs fija | Mover consumo flexible a horas baratas; comparar PVPC/indexada/fija | kWh desplazables, ventana | Cuartohorario | Peajes/impuestos dominan | 2 | sí, consumo |
| EN03 | Precio capturado solar | Ingreso=producción×precio OMIE por cuarto; capture rate vs baseload | Perfil, curtailment, suelo | 15 min–mensual | Canibalización solar mediodía | 3 | simulación |
| EN04 | Spread ES–PT/ES–FR congestión | Long zona barata/short cara cuando interconexión satura (modelo) | Capacidad, horas separación | Horario | Acoplamiento elimina spread | 4 | no, simulación |
| VO01 | Short vol filtro estructura temporal | Vender futuro VSTOXX/VIX front solo contango + spot percentil bajo; salir inversión/salto | Ratio front/next, percentil 1 año | Diario/semanal | Crash: pérdida convexa | 4 | parcial Eurex |
| VO02 | Long vol tail hedge por régimen | Comprar vol carry barato con cartera expuesta; monetizar spike | Presupuesto anual, trigger, take-profit | Semanal/mensual | Decay sin evento | 3 | parcial Eurex |
| VO03 | Calendar spread volatilidad | Long lejano/short cercano o inversa según pendiente | Pendiente, días vencimiento | Semanal | Liquidez lejanos, settlement | 4 | parcial |
| VO04 | Relative value VSTOXX vs VIX | Spread normalizado Europa–EE. UU., reversión desacoplo local | Z spread, divisa/horarios | Diario/semanal | Correlación crisis a 1 | 4 | parcial |

## Roboadvisors y modelo nulo (RA, SI)

Roboadvisor no es alfa: envoltorio fondos indexados/ETF con coste total
aprox. 0,40–0,62 % en comparativas 2026; benchmark honesto de costes,
rebalanceo y fiscalidad de fondos. Índices sintéticos RNG no son mercado:
sirven como modelo nulo.

| ID | Estrategia | Reglas | Parámetros | TF | Cuándo falla | Dif. | Viable ES |
|---|---|---|---|---|---|---|---|
| RA01 | Glidepath perfil/edad con bandas | Asignación por perfil, rebalanceo desviación > banda | Banda 3–5 pp o 20 % relativo | Mensual/anual | Secuencia retornos jubilación | 1 | sí |
| RA02 | Rebalanceo absoluto vs relativo/asimétrico | Comparar reglas en turnover/tracking/coste | Bandas, NAV proxy | Control diario | — | 3 | sí |
| RA03 | Aportación periódica vs lump sum con costes | Monte Carlo/histórico coste 0,4–0,8 % y fiscalidad fondos | Aportación, horizonte | Mensual | Retorno medio sin secuencia | 2 | sí |
| RA04 | Optimización fiscal traspasos fondos | Traspasar para rebalancear sin tributar; pérdidas solo si compensa | Reglas antiaplicación | Anual | Normativa cambia; ETF ≠ fondo | 3 | sí |
| RA05 | Coste drag roboadvisor vs DIY | Misma cartera: coste total, cash drag, rebalanceo, comportamiento | Coste total ambas | Anual | — | 1 | sí |
| SI01 | Modelo nulo RNG validación | Serie sintética vol/saltos conocidos: tendencia/grid/patrones no deben crear edge tras spread | Vol, saltos, spread | Tick–diario | Confundir con mercado real | 2 | simulación |
| SI02 | Ruina martingala/grid proceso con saltos | Doblar tras pérdida en proceso asimétrico; probabilidad ruina/drawdown | Tamaño, saltos, capital | — | — | 1 | simulación |

Descartes: arte fraccionado como trading (fee stack ~11 % entrada + 1,5 %
anual + 20 % beneficio, secundario ilíquido); fletes FFA minorista (OTC,
datos Baltic licenciados); copy trading sin walk-forward (survivorship,
datos no auditables) — solo selección con reglas si se añade en revisión.
