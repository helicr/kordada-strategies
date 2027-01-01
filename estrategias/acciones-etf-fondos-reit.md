# Acciones, ETF, fondos y REIT/SOCIMI específico (AC)

Lo específico de estos mercados más allá de T/M/R/B/P/EV/L/CP/Q ya
catalogados. Acceso España: ETF de EE. UU. bloqueados a minoristas sin KID
PRIIPs (CNMV, FAQ 2022: http://cnmv.es/docportal/Legislacion/FAQ/FAQ_PRIIPS.pdf);
usar UCITS. Kraken acciones EE. UU.: solo largo manual si el ticker está en
catálogo EEE, sin API, sin cortos/opciones. Datos: point-in-time y universo
con deslistadas o el backtest miente (sesgo de supervivencia).

| ID | Estrategia | Reglas | Parámetros | TF / activos | Cuándo falla | Dif. | Kraken |
|---|---|---|---|---|---|---|---|
| AC01 | Squeeze en valores muy vendidos en corto | Largo solo tras catalizador + ruptura/volumen, nunca por short interest solo; salida stop temporal 5–10 sesiones o trailing | SI/float >20 %, days-to-cover >5, float bajo, tamaño reducido | Días–semanas; small/mid EE. UU. | El corto tenía razón; dilución | 4 | parcial |
| AC02 | Calidad de beneficios / accruals | Accruals=(beneficio−flujo operativo)/activos; long decil bajo, short alto o long-only excluyendo quintil alto; rebalanceo tras filing | Excluir financieras/REIT; neutralizar sector/tamaño | 6–12 meses; acciones | Anomalía decayada (2021–26 spread no significativo); borrow | 4 | parcial |
| AC03 | Captura de dividendo ex-date (falsación) | Comprar víspera ex-dividendo, vender ex/+1/+5; comparar vs no operar. Ficha para demostrar que no hay alfa | Yield pago >1 %, sin eventos | 1–6 sesiones; acciones/ETF distribución | Precio cae ≈dividendo y este tributa; dos comisiones | 2 | parcial |
| AC04 | Merger arbitrage en efectivo | Tras OPA/fusión definitiva en efectivo, comprar objetivo si spread anualizado compensa; salir cierre/ruptura | Spread oferta/precio−1; límites por deal; excluir financiación dudosa | Semanas–meses; objetivos UE/EE. UU. | Deal break: ganancia pequeña, pérdida grande | 3 | parcial |
| AC05 | Merger arbitrage en acciones/collar | Largo objetivo, corto comprador según ratio canje; reajustar collar/dividendo | Ratio fijo/flotante, bandas collar, borrow | Meses; pares cotizados | Ruptura, squeeze comprador, recall | 5 | no |
| AC06 | Arbitraje convertibles delta-neutral | Largo convertible barato vs modelo, corto delta×ratio; rehedgear por bandas | Delta 0,3–0,7, IV vs RV, spread crédito | Semanas–meses; convertibles OTC | Crédito, iliquidez, recall; institucional | 5 | no |
| AC07 | ETF UCITS prima/descuento vs iNAV | Comprar solo precio ≤iNAV−umbral con límite, vender al normalizar; no es arbitraje AP (solo autorizados crean/reembolsan) | Descuento > spread+comisiones+error iNAV; subyacente abierto | Intradía–días; ETF UCITS | iNAV obsoleto (subyacente cerrado) | 4 | no |
| AC08 | ETF apalancado/inverso UCITS táctico | Solo con tendencia/vol compatibles; salida por tiempo máximo/stop/subida vol realizada | Objetivo diario, vol 10/20d, máx. 1–10 sesiones base | Días; ETF UCITS apalancados | Volatility decay en lateral zigzag | 3 | no |
| AC09 | Tax-loss harvesting España | Vender lotes FIFO en pérdida si beneficio fiscal > costes; sustituto no homogéneo o esperar plazo legal (2 meses mercados oficiales UE, 1 año no admitidos, AEAT) | Pérdida utilizable, tipo marginal, ganancias año, arrastre 4 años | Mensual/cierre anual; acciones/ETF/fondos | Recompra homogéneos aplaza pérdida; sustituto diverge | 3 | parcial |
| AC10 | REIT/SOCIMI descuento NAV + cobertura AFFO | Largo descuento amplio vs NAV/EPRA NTA con payout AFFO sostenible; salir si descuento cierra o LTV empeora | Descuento >15–25 %, payout <90–100 %, LTV, WAULT | Meses–años; SOCIMI/REIT | NAV tasado obsoleto, cap rates suben | 3 | parcial |
| AC11 | REIT rotación por sensibilidad a tipos | Clasificar por beta a tipos largos, deuda fija/variable y vencimientos; rotar por régimen de tipos con regla previa | Δ10 años, cap rate−rf, % deuda fija | Meses; REIT/SOCIMI | NOI compensa tipos; tipos bajan por recesión | 4 | parcial |
| AC12 | Momentum de fondos con traspasos | Top N fondos RV por momentum ajustado vol, saltando correlacionados; stop a monetario; ejecutar por traspasos (diferimiento; ETF fuera desde 2022) | Lookback 3/6/12m, N=3–8, correlación máx. | Mensual; fondos España | Momentum crash, VL con retraso, supervivencia | 3 | no |
| AC13 | Closed-end funds descuento NAV | Largo CEF con descuento extremo vs su historia/categoría; salir z neutro o catalizador | Z 1–3 años, liquidez, apalancamiento fondo | Semanas–meses; CEF/investment trusts | Descuento persiste (fees, iliquidez); acceso PRIIPs a verificar | 4 | no |
| AC14 | Expiración lockup IPO | Reducir/corto antes en IPOs grandes con gran fracción liberada, o comprar caída post si no hay ventas insider | % float liberado, VC-backed, borrow | −10/+10 sesiones; IPO | Efecto anticipado; evidencia tras costes débil | 4 | parcial |
| AC15 | SPAC descuento a trust y redención | Comprar común bajo trust value, redimir en voto/extensión/liquidación; no mantener tras de-SPAC por defecto | Descuento a trust, días a deadline | Meses; SPAC EE. UU. | Extensión, deal malo sin redimir, acceso UE | 4 | no |
| AC16 | Paridad dual-class / ADR-local | Largo clase/listing barato, corto caro si prima > costes; o long-only wrapper barato | Z 60–120d, liquidez ambas, borrow | Días–semanas | Prima estructural voto/liquidez/controles | 5 | parcial |
| AC17 | Clon 13F paciente / crowding | Copiar gestores baja rotación, top holdings repetidas 2 trimestres, rebalancear tras filing (retraso 45d); o evitar crowding extremo | Turnover gestor, concentración, peso máx. | Trimestral; acciones EE. UU. | Retraso, pata corta invisible, ya salió | 3 | parcial |

Descartes: arbitraje creación/reembolso ETF retail (solo AP); dark-pool
prints como señal (ATS con semanas de retraso, sin lado iniciador); corto de
ETF apalancado para cosechar decay (borrow/recall/squeeze dominan).
