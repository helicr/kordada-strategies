# Activo: Forex

Vista por activo del catálogo (2026-12-28). Las fichas completas viven en
`../estrategias/`; aquí se mapea qué aplica, qué es específico, datos,
costes/venue en España, fiscalidad si difiere y riesgos propios.
Material educativo para simulador, sin recomendaciones.

- **Estrategias cross-asset aplicables (ids):** T10 Ichimoku, T16, Q10–Q11, IM02 DXY, SE03 COT.
- **Específicas de este activo:** FX01–FX10.
- **Datos necesarios para simular:** Bid/ask intradía con DST, calendario macro con consenso, swap histórico bróker, tipos OIS.
- **Costes / venue en España / viabilidad:** CFD/forex UE (30:1 majors) o futuros FX CME/Eurex; Kraken no es venue FX. Swap real manda.
- **Fiscalidad España:** Ganancias/pérdidas patrimoniales base ahorro. Detalle general en `../fiscalidad-espana.md`.
- **Riesgos propios:** Intervención BC, unwind carry, spread de evento, swap markup.
- **Coste de rotación:** declarar operaciones/año y arrastre antes de
  optimizar (`../costes-rotacion.md`); validar walk-forward
  (`../validacion.md`) y riesgo (`../riesgo.md`).
