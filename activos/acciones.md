# Activo: Acciones

Vista por activo del catálogo (2026-12-28). Las fichas completas viven en
`../estrategias/`; aquí se mapea qué aplica, qué es específico, datos,
costes/venue en España, fiscalidad si difiere y riesgos propios.
Material educativo para simulador, sin recomendaciones.

- **Estrategias cross-asset aplicables (ids):** T01–T16, M01–M13, R01–R15, B01–B13, P01–P13, Q01–Q09, OF01–OF09, WY01–WY04, EL01–EL03, EV01–EV07, L03–L05, O01–O17 (sobre acciones).
- **Específicas de este activo:** AC01–AC06, AC09, AC13–AC17.
- **Datos necesarios para simular:** OHLCV con deslistadas, fundamentales point-in-time (SEC EDGAR/CNMV), short interest/borrow, calendarios corporativos con timestamp.
- **Costes / venue en España / viabilidad:** Bróker UE; Kraken EE. UU. solo largo manual sin API/cortos/opciones. Spread/comisión/FX; ilíquidos 50–200 pb ida/vuelta.
- **Fiscalidad España:** Base del ahorro 19–30 %; dividendos tributan cada año; pérdidas recompra homogéneos 2 meses UE / 1 año no admitidos. Detalle general en `../fiscalidad-espana.md`.
- **Riesgos propios:** Gap resultados, dilución, sesgo supervivencia en datos, crowding.
- **Coste de rotación:** declarar operaciones/año y arrastre antes de
  optimizar (`../costes-rotacion.md`); validar walk-forward
  (`../validacion.md`) y riesgo (`../riesgo.md`).
