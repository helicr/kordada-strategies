# Activo: Mercados de predicción

Vista por activo del catálogo (2026-12-28). Las fichas completas viven en
`../estrategias/`; aquí se mapea qué aplica, qué es específico, datos,
costes/venue en España, fiscalidad si difiere y riesgos propios.
Material educativo para simulador, sin recomendaciones.

- **Estrategias cross-asset aplicables (ids):** PM06 enlaza eventos macro; SI01 modelo nulo para validar.
- **Específicas de este activo:** PM01–PM07.
- **Datos necesarios para simular:** Snapshots libro Gamma/CLOB, mercados resueltos, reglas resolución.
- **Costes / venue en España / viabilidad:** España: juego sin licencia, DGOJ bloqueó Polymarket/Kalshi 2026: SOLO SIMULACIÓN, sin eludir bloqueo.
- **Fiscalidad España:** Sin acceso legal minorista; no modelar como inversión. Detalle general en `../fiscalidad-espana.md`.
- **Riesgos propios:** Resolución/oráculo, fees taker, fill parcial, cola binaria.
- **Coste de rotación:** declarar operaciones/año y arrastre antes de
  optimizar (`../costes-rotacion.md`); validar walk-forward
  (`../validacion.md`) y riesgo (`../riesgo.md`).
