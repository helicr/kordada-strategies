# Activo: Futuros (índices, tipos, FX, materias primas)

Vista por activo del catálogo (2026-12-28). Las fichas completas viven en
`../estrategias/`; aquí se mapea qué aplica, qué es específico, datos,
costes/venue en España, fiscalidad si difiere y riesgos propios.
Material educativo para simulador, sin recomendaciones.

- **Estrategias cross-asset aplicables (ids):** T06, M05 TSMOM, Q12 CTA, Q13–Q14, B04/B08.
- **Específicas de este activo:** CM01–CM10, RF02, FX vía futuros, VO01–VO04.
- **Datos necesarios para simular:** Contratos individuales + roll declarado, margen inicial/mantenimiento, variación diaria, OI/volumen.
- **Costes / venue en España / viabilidad:** MEFF nacional; Eurex/CME/CBOT/NYMEX/COMEX vía bróker según contrato.
- **Fiscalidad España:** Ganancia/pérdida patrimonial al liquidar; liquidación diaria afecta caja. Detalle general en `../fiscalidad-espana.md`.
- **Riesgos propios:** Llamada margen/cierre forzoso, gap, roll, tamaño contrato.
- **Coste de rotación:** declarar operaciones/año y arrastre antes de
  optimizar (`../costes-rotacion.md`); validar walk-forward
  (`../validacion.md`) y riesgo (`../riesgo.md`).
