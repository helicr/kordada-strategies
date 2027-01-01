# Activo: xStocks / acciones tokenizadas

Vista por activo del catálogo (2026-12-28). Las fichas completas viven en
`../estrategias/`; aquí se mapea qué aplica, qué es específico, datos,
costes/venue en España, fiscalidad si difiere y riesgos propios.
Material educativo para simulador, sin recomendaciones.

- **Estrategias cross-asset aplicables (ids):** Señales del subyacente T/M/R/B solo como referencia; XS03 corrige series.
- **Específicas de este activo:** XS01–XS06.
- **Datos necesarios para simular:** Precio xStock + subyacente + futuros índice + FX + historial multiplier Backed; snapshot universo cuenta.
- **Costes / venue en España / viabilidad:** EEE: solo Convert fiat kraken.com tras cuestionario, sin libro Pro ni API; ~1 %/conversión + spread. Sin voto/dividendo efectivo (multiplier neto 30 %).
- **Fiscalidad España:** Sin criterio AEAT/DGT publicado a 2026-12: modelar criptoactivo vs instrumento financiero. Detalle general en `../fiscalidad-espana.md`.
- **Riesgos propios:** Riesgo emisor Backed/custodia, prima fuera horario, no fungible con acción real.
- **Coste de rotación:** declarar operaciones/año y arrastre antes de
  optimizar (`../costes-rotacion.md`); validar walk-forward
  (`../validacion.md`) y riesgo (`../riesgo.md`).
