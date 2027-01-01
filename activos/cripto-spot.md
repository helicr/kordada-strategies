# Activo: Cripto spot (y perpetuos como pata)

Vista por activo del catálogo (2026-12-28). Las fichas completas viven en
`../estrategias/`; aquí se mapea qué aplica, qué es específico, datos,
costes/venue en España, fiscalidad si difiere y riesgos propios.
Material educativo para simulador, sin recomendaciones.

- **Estrategias cross-asset aplicables (ids):** T/M/R/B/G01–G09/P12, Q01–Q04, OF, OC01–OC07, DF01–DF07, SE01/SE06.
- **Específicas de este activo:** C01–C18 (C05–C18 nuevas 2026-12-28).
- **Datos necesarios para simular:** Kraken REST 720 velas/intervalo + CSV trimestrales OHLCVT; funding/OI/liquidaciones, unlocks, flujos ETF.
- **Costes / venue en España / viabilidad:** Kraken API spot sí (Tier 1 0,40/0,80 %); perpetuos EEE MiFID con tensión 2x CNMV vs 10x tabla Kraken: parametrizar ambos.
- **Fiscalidad España:** FIFO, cada permuta cripto-cripto es venta; base ahorro; staking/airdrop ingreso según caso. Detalle general en `../fiscalidad-espana.md`.
- **Riesgos propios:** Liquidaciones, depeg, riesgo exchange/custodia, unlocks, MEV on-chain.
- **Coste de rotación:** declarar operaciones/año y arrastre antes de
  optimizar (`../costes-rotacion.md`); validar walk-forward
  (`../validacion.md`) y riesgo (`../riesgo.md`).
