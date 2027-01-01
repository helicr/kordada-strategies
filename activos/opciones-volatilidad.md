# Activo: Opciones y volatilidad

Vista por activo del catálogo (2026-12-28). Las fichas completas viven en
`../estrategias/`; aquí se mapea qué aplica, qué es específico, datos,
costes/venue en España, fiscalidad si difiere y riesgos propios.
Material educativo para simulador, sin recomendaciones.

- **Estrategias cross-asset aplicables (ids):** P13 pinning, SE02 put/call, SE04 VIX.
- **Específicas de este activo:** O01–O17, VO01–VO04, FX08 skew.
- **Datos necesarios para simular:** Cadena histórica bid/ask+IV+griegas (de pago); intradía para 0DTE/gamma; curva futuros VIX.
- **Costes / venue en España / viabilidad:** MEFF/Eurex/Cboe vía bróker; Deribit solo simulación (sin licencia MiCA según fuentes 2026).
- **Fiscalidad España:** Patrimonial al liquidar/extinguir, no al cobrar prima. Detalle general en `../fiscalidad-espana.md`.
- **Riesgos propios:** Gamma/theta, asignación, garantías, IV crush, cola corta vol.
- **Coste de rotación:** declarar operaciones/año y arrastre antes de
  optimizar (`../costes-rotacion.md`); validar walk-forward
  (`../validacion.md`) y riesgo (`../riesgo.md`).
