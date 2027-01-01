# Renta fija, crédito e inflación (RF)

Más allá de L06 escalera, IM01 curva e IM06 spreads HY. Retorno = cupón +
roll-down + duración + convexidad + spreads: simular los cinco o ninguno.
Proxy UCITS no replica instrumento institucional; declararlo.

| ID | Estrategia | Reglas | Parámetros | TF / activos | Cuándo falla | Dif. | Kraken |
|---|---|---|---|---|---|---|---|
| RF01 | Duración táctica + convexidad | Desviar duración vs benchmark por momentum bonos/tipos reales/macro; barbell vs bullet misma duración distinta convexidad | Desviación ±0,5–2 años, rebalanceo mensual | Semanas–meses; ETF deuda euro, Bund/Bobl/Schatz | Giro política monetaria, correlación bonos-bolsa + | 3 | no |
| RF02 | Steepener/flattener y butterfly DV01 | Largo/corto vencimientos igual DV01 (pendiente) o 2-5-10/5-10-30 (curvatura); z spread curva | Ventana 60–252, entrada \|z\|>1,5–2 | Días–meses; futuros Eurex/Treasury | Intervención BC, emisiones, flight-to-quality | 4 | no |
| RF03 | Carry y roll-down (riding the curve) | Comprar vencimiento > horizonte en curva creciente con máximo cupón+roll-down; rotar al mejor rolling yield | Horizonte 3–12m, filtro pendiente | Meses; soberanos euro, Tesoro español | Curva sube/aplana más que carry | 2 | no |
| RF04 | Relative value crédito BBB/BB e IG/HY | Rotar calidad según compensación por spread-duration; calidad si BBB-BB estrecho vs historia | OAS por rating, percentiles 3–5 años, mensual | Meses–años; ETF UCITS crédito | Recesión, defaults correlacionados | 3 | no |
| RF05 | Fallen angels venta forzada | Entrada escalonada tras downgrade IG→HY/exclusión índice IG filtrando balance; salir compresión o deterioro | Ventana 0–90d, OAS relativo, máx. 12–24m | Meses–2 años; ETF fallen angels/bonos | Downgrade anticipa insolvencia | 4 | no |
| RF06 | Convertibles carry baja delta | Convertibles delta baja, vencimiento corto, rendimiento atractivo (arbitraje delta-hedged = AC06) | Delta 0–0,2, prima conversión, límites crédito | Semanas–meses; convertibles/ETF UCITS | Crédito, iliquidez | 4 | no |
| RF07 | Breakeven inflación linkers vs nominales | Largo linkers/corto nominales DV01 igualado si se simula ampliación breakeven; inversa estrechamiento | 5/10/30 años, z breakeven, estacionalidad IPC | Meses; linkers euro, ETF inflación UCITS | Tipos reales suben, prima liquidez linkers | 4 | no |
| RF08 | Letras Tesoro rotación subasta vs €STR | Peticiones no competitivas 3/6/9/12m escalonadas; elegir plazo por rendimiento neto vs monetario/€STR | Mínimo 1.000 €, Cuenta Directa sin comisión compra/custodia, transferencia 1,5‰ (0,90–200 €) | 3–12m; Letras Tesoro español | Reinversión a tipos menores, inflación | 1 | no |
| RF09 | Bonos emergentes divisa local carry+FX | Cesta por rendimiento real/carry con límites país; reducir si vol FX/inflación/política sube; con/sin cobertura | Carry vs EUR, vol FX 3–12m, límite país | Meses; ETF UCITS EM local | Depreciación > cupón, controles capital | 4 | no |
| RF10 | Callable convexidad negativa remunerada | Comprar callable solo si OAS compensa opción vendida; valorar yield-to-worst vs bullet mismo emisor | Call fecha/precio, OAS, duración/convexidad efectivas | Meses–años; corporativos callable, subordinados | Call al caer tipos trunca subida | 4 | no |

Nota fechada: letras diciembre 2026 ≈2,72 % 3m, 2,89 % 6m, 2,98 % 9m,
3,07 % 12m (fuentes secundarias; verificar Tesoro.es). Descartes
institucionales: CDS-bond basis con repo, repo apalancado on/off-the-run,
variance swaps OTC (proxy O07).
