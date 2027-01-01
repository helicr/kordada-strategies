# Activo: Bonos y renta fija / crédito

Vista por activo del catálogo (2026-12-28). Las fichas completas viven en
`../estrategias/`; aquí se mapea qué aplica, qué es específico, datos,
costes/venue en España, fiscalidad si difiere y riesgos propios.
Material educativo para simulador, sin recomendaciones.

- **Estrategias cross-asset aplicables (ids):** L06 escalera, CP08 60/40, IM01 curva, IM06 HY.
- **Específicas de este activo:** RF01–RF10, AC06 convertibles.
- **Datos necesarios para simular:** Curvas completas, OAS por rating, ratings PIT, folletos callable/convertible, subastas Tesoro.
- **Costes / venue en España / viabilidad:** Tesoro.es/Cuenta Directa letras; ETF UCITS proxy; futuros Eurex; bonos individuales según denominación.
- **Fiscalidad España:** Cupones base ahorro; venta antes vencimiento ganancia/pérdida. Detalle general en `../fiscalidad-espana.md`.
- **Riesgos propios:** Duración/convexidad, crédito/default, iliquidez, inflación real.
- **Coste de rotación:** declarar operaciones/año y arrastre antes de
  optimizar (`../costes-rotacion.md`); validar walk-forward
  (`../validacion.md`) y riesgo (`../riesgo.md`).
