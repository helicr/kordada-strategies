# Activo: Materias primas

Vista por activo del catálogo (2026-12-28). Las fichas completas viven en
`../estrategias/`; aquí se mapea qué aplica, qué es específico, datos,
costes/venue en España, fiscalidad si difiere y riesgos propios.
Material educativo para simulador, sin recomendaciones.

- **Estrategias cross-asset aplicables (ids):** T06 Donchian, Q12–Q14, IM04 cobre/oro, SE03 COT.
- **Específicas de este activo:** CM01–CM10, EU01–EU04 (carbono).
- **Datos necesarios para simular:** Curva completa por vencimiento, inventarios EIA/USDA/LME con fecha publicación, meteo HDD/CDD.
- **Costes / venue en España / viabilidad:** Futuros CME/ICE/Eurex vía bróker; microfuturos reducen tamaño; ETC para carbono/oro según producto.
- **Fiscalidad España:** Base ahorro; ETC/futuro/CFD difieren en documentación e imputación. Detalle general en `../fiscalidad-espana.md`.
- **Riesgos propios:** Roll/contango, entrega física, límites precio, shock político ETS.
- **Coste de rotación:** declarar operaciones/año y arrastre antes de
  optimizar (`../costes-rotacion.md`); validar walk-forward
  (`../validacion.md`) y riesgo (`../riesgo.md`).
