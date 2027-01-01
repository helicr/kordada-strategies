# Activo: REIT / SOCIMI e inmobiliario cotizado

Vista por activo del catálogo (2026-12-28). Las fichas completas viven en
`../estrategias/`; aquí se mapea qué aplica, qué es específico, datos,
costes/venue en España, fiscalidad si difiere y riesgos propios.
Material educativo para simulador, sin recomendaciones.

- **Estrategias cross-asset aplicables (ids):** L05 dividendos, Q07 factores, IM01 tipos como régimen.
- **Específicas de este activo:** AC10, AC11, RW04 (fraccionado).
- **Datos necesarios para simular:** NAV/EPRA NTA con fecha tasación, FFO/AFFO, deuda vencimientos/tipo, ocupación/WAULT.
- **Costes / venue en España / viabilidad:** SOCIMI bróker UE (spread alto en pequeñas); REIT EE. UU. Kraken manual si en catálogo.
- **Fiscalidad España:** Dividendos base ahorro cada año; retenciones origen según país. Detalle general en `../fiscalidad-espana.md`.
- **Riesgos propios:** NAV obsoleto, cap rates, refinanciación, iliquidez fraccionado.
- **Coste de rotación:** declarar operaciones/año y arrastre antes de
  optimizar (`../costes-rotacion.md`); validar walk-forward
  (`../validacion.md`) y riesgo (`../riesgo.md`).
