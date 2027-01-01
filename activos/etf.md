# Activo: ETF

Vista por activo del catálogo (2026-12-28). Las fichas completas viven en
`../estrategias/`; aquí se mapea qué aplica, qué es específico, datos,
costes/venue en España, fiscalidad si difiere y riesgos propios.
Material educativo para simulador, sin recomendaciones.

- **Estrategias cross-asset aplicables (ids):** T/M/R/B/P cross-asset, Q07–Q09, L01–L02/L07–L08, CP01–CP09, RA01–RA05.
- **Específicas de este activo:** AC07, AC08, AC09.
- **Datos necesarios para simular:** Precio bid/ask + iNAV sincronizados, NAV, holdings, TER, réplica física/sintética.
- **Costes / venue en España / viabilidad:** Solo UCITS con KID para minorista UE; ETF EE. UU. bloqueados PRIIPs. TER+spread+corretaje.
- **Fiscalidad España:** Vender tributa ganancia; sin diferimiento por traspaso desde 2022 (a diferencia de fondos). Detalle general en `../fiscalidad-espana.md`.
- **Riesgos propios:** Prima/descuento con subyacente cerrado, decay apalancados, tracking difference.
- **Coste de rotación:** declarar operaciones/año y arrastre antes de
  optimizar (`../costes-rotacion.md`); validar walk-forward
  (`../validacion.md`) y riesgo (`../riesgo.md`).
