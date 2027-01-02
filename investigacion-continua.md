# Investigación continua del catálogo

Guía para la revisión semanal programada (lunes por la mañana, primera
2027-01-04 según lo acordado con Helí el 2026-12-28; avisar solo si hay
cambios materiales, sin mensajes de «sin cambios»). Esto cambia:
comisiones, regulación, productos y datos caducan; una ficha sin fecha de
verificación es una ficha sospechosa.

## Qué revisar cada semana

1. **Acceso/regulación España-EEE:** CNMV (CASP, CFD, PSFP), ESMA (MiCA,
   intervención CFD/perpetuos), DGOJ (predicción), AEAT/DGT (fiscalidad,
   en especial xStocks sin criterio a 2026-12), BME/MEFF (contratos nuevos).
2. **Kraken:** fees spot/futuros/derivados EEA, xStocks disponibilidad y
   lista, staking por activo, changelog API, listings/delistings.
3. **Productos nuevos:** ETF/ETC UCITS, xStocks, perpetuos sobre
   acciones/índices, opciones MEFF/Eurex, RWA/ERIR, roboadvisors (costes
   suelen revisarse en enero).
4. **Datos:** límites API (Kraken 720 velas), proveedores opciones/acciones,
   calendarios COT/EIA/WASDE/subastas EUA, OMIE formato/resolución.
5. **Evidencia:** estudios que refuten o decaen una estrategia catalogada
   (como accruals AC02 o lockup AC14): rebajar estado, no borrar historia.

## Fuentes a vigilar (URL exacta, qué cambia)

| Fuente | URL | Qué vigilar |
|---|---|---|
| Kraken xStocks disponibilidad | https://support.kraken.com/dk/articles/xstocks-availability | EEE Convert vs libro/API, lista |
| Kraken xStocks FAQ | https://support.kraken.com/articles/xstocks-faq | Horarios, multiplier, coste Convert |
| Kraken fees | https://www.kraken.com/pro/fees | Tiers spot/futuros |
| Kraken derivados EEA fees | https://eu.kraken.com/payward-europe-digital-solutions/support/articles/fees-for-derivatives-trading-eea | Perps EEA, ventanas promocionales |
| Kraken API changelog | https://docs.kraken.com/exchange/changelog | Deprecaciones, endpoints |
| CNMV | https://www.cnmv.es/ | CASP, CFD, PSFP, advertencias |
| ESMA | https://www.esma.europa.eu/ | MiCA registro CASP, CFD/perpetuos, carbono |
| DGOJ / Consumo | https://www.dsca.gob.es/es/comunicacion/notas-prensa/cono-abre-expediente-sancionador-plataformas-polymarket-kalshi-ordena | Predicción España |
| AEAT | https://sede.agenciatributaria.gob.es/ | IRPF, pérdidas, traspasos, tokenizados |
| BME/MEFF | https://www.bolsasymercados.es/ | Opciones/futuros nuevos, electricidad |
| SEC EDGAR | https://www.sec.gov/edgar | Filings, Form 4, 13F |
| FRED | https://fred.stlouisfed.org/releases/calendar | CPI/empleo/PCE, vintages |
| CFTC COT | https://www.cftc.gov/MarketReports/CommitmentsofTraders/index.htm | Calendario publicación |
| EIA / USDA | https://www.eia.gov/ · https://www.usda.gov/ | Inventarios, WASDE |
| EEX subastas EUA | https://www.eex.com/ | Calendario/volumen subastas, MSR |
| OMIE | https://www.omie.es/ | Precios cuartohorarios, formato ficheros |
| Tesoro | https://www.tesoro.es/ | Subastas letras/bonos |
| justETF | https://www.justetf.com/ | ETF/ETC UCITS altas, TER |

## Criterios añadir / actualizar / retirar

- **Añadir:** técnica con reglas mecánicas definibles, régimen de fallo,
  costes modelables y datos obtenibles; id único con prefijo de familia,
  nunca reutilizar retirados; entrada en `indice.yaml`; si es específica de
  un activo, actualizar también `activos/<activo>.md`.
- **Actualizar:** dato cambiante verificado en fuente primaria con fecha
  (comisión, límite apalancamiento, acceso, lista de productos): editar
  ficha + vista por activo y anotar en el registro de cambios.
- **Rebajar/descartar:** evidencia tras costes débil, acceso cerrado en
  España o datos imposibles: cambiar estado a `descartada` o marcar «solo
  simulación» con motivo; no borrar la ficha (la historia enseña).
- **No añadir:** duplicado cross-asset con otro nombre, señal sin reglas,
  producto sin acceso ni datos, promesa de ganancia, elusión de bloqueos
  regulatorios.
- Toda revisión termina validando `indice.yaml` (parsea, ids únicos, total
  coincide), actualizando README si cambia el total, commit git y ZIP
  regenerado sin `.git`.

## Registro de cambios

| Fecha | Cambio | Fuente |
|---|---|---|
| 2026-12-26 | Catálogo inicial 107 → 124 (L/CP) → 173 (OF/WY/EL/IM/SE/OC/DF/EV) + riesgo/validación/datos | Investigación propia |
| 2026-12-27 | `fiscalidad-espana.md` | AEAT/escala ahorro 2026 |
| 2026-12-28 | `costes-rotacion.md` (Kraken Tier 1 0,40/0,80 %) | Kraken fees |
| 2026-12-28 | Ampliación por activo: +112 estrategias (285 total, 26 familias), carpeta `activos/` (13 vistas), este documento. xStocks EEE solo Convert; perpetuos tensión 2x/10x; predicción solo simulación España | Kraken, CNMV, ESMA, DGOJ, BME, fuentes por ficha |
| 2027-01-01 | Repo en GitHub helicr/kordada-rt-strategies; indice.yaml esquema v2 con venues Kraken/eToro, venues.md, validador, .gitignore | Helí; eToro builders |
| 2027-01-02 | M14 impulso+volumen+sesión TP/SL fijos (286 total), a petición de Helí tras reel F-INVEST PLUS; reclamo 96 % sin verificar | Capturas de Helí |
| 2027-01-02 | WY05 SMC barrido+CHOCH+FVG/OB (287 total), a petición de Helí tras publicación BOS+CHOCH+FVG | Captura de Helí |
| 2027-01-02 | WY06 SMC + cruce EMA 9/15 (288 total), imagen enviada por Helí | Captura de Helí |
| 2027-01-02 | Variante larga de WY06 documentada (sin id nuevo; total 288) | Captura de Helí |
| 2027-01-02 | OF10 footprint intravela nivel+absorción+delta+subasta incompleta (289 total), prompt/vídeo traído por Helí | Vídeo Boring Traders; glosarios order flow; Kraken WS v2 |
