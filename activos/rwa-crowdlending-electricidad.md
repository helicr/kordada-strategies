# Activo: RWA, crowdlending, electricidad y otros

Vista por activo del catálogo (2026-12-28). Las fichas completas viven en
`../estrategias/`; aquí se mapea qué aplica, qué es específico, datos,
costes/venue en España, fiscalidad si difiere y riesgos propios.
Material educativo para simulador, sin recomendaciones.

- **Estrategias cross-asset aplicables (ids):** RA01–RA05 roboadvisors, SI01–SI02 nulo/ruina.
- **Específicas de este activo:** RW01–RW04, CL01–CL04, EN01–EN04, EU01–EU04.
- **Datos necesarios para simular:** NAV/yield emisor, loan-level mora/recuperación, OMIE cuartohorario + ESIOS, EEX subastas EUA.
- **Costes / venue en España / viabilidad:** PSFP CNMV crowdlending; RWA según ERIR/elegibilidad; electricidad mayorista no minorista (batería simulación); carbono ETC sí.
- **Fiscalidad España:** Según instrumento: fondo/bono/cripto difieren; verificar caso. Detalle general en `../fiscalidad-espana.md`.
- **Riesgos propios:** Iliquidez, plataforma/originador, valoración opaca, peajes electricidad.
- **Coste de rotación:** declarar operaciones/año y arrastre antes de
  optimizar (`../costes-rotacion.md`); validar walk-forward
  (`../validacion.md`) y riesgo (`../riesgo.md`).
