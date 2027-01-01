# On-chain y DeFi/staking (OC / DF)

On-chain: contexto de ciclo, no botones de compra; una lectura es ruido,
la dirección sostenida es la señal. DeFi: carry con riesgos nuevos
(contrato, IL, depeg); fuera de Kraken spot salvo staking en el exchange.

| ID | Técnica | Reglas | Parámetros | TF / activos | Datos | Cuándo falla | Dif. / Kraken spot |
|---|---|---|---|---|---|---|---|
| OC01 | MVRV | <1 mercado en pérdida, acumulación; >3–3,5 euforia, recortar; exposición por tramos | Tramos <1/1–2/2–3/>3 | Semanal–mensual; BTC | Glassnode/CryptoQuant | Extremo meses, sin timing | 3 / overlay |
| OC02 | SOPR/aSOPR | <1 sostenido capitulación; reset a 1 en alcista compra retroceso; >1,2 toma de beneficios | aSOPR media 7d | Diario–semanal; BTC, ETH | Glassnode | Movimientos internos de exchanges | 3 / filtro |
| OC03 | Flujos a exchanges | Entradas netas 3–7d presión vendedora; salidas netas suelo estructural | Netflow media 7d; z 30d | Diario; BTC, ETH, stablecoins | CryptoQuant/Glassnode | Depósito puede ser colateral, no venta | 3 / filtro |
| OC04 | Ballenas y CDD | Monedas dormidas que se mueven = distribución potencial; ballenas a autocustodia = acumulación | CDD percentil | Diario–semanal; BTC | Glassnode/Nansen | Etiquetas imperfectas | 4 / parcial |
| OC05 | Hashrate / hash ribbons | Capitulación minera cerca de suelos; cruce medias hashrate = recuperación | Medias 30/60d | Semanal; BTC | Red (gratis) | Eficiencia hardware/energía | 2 / contexto |
| OC06 | NUPL y LTH/STH | NUPL <0 capitulación, >0,75 euforia; LTH acumulando en caídas, distribuyendo en subidas | NUPL tramos; LTH % | Semanal; BTC | Glassnode | Cohortes arbitrarias, rezago | 3 / overlay |
| OC07 | Reservas exchanges/stablecoins | Reservas BTC cayendo = float escaso; stablecoins en exchanges subiendo = pólvora seca | Tendencia 30–90d | Semanal; cripto | CryptoQuant | Cambios de custodia alteran serie | 3 / contexto |
| DF01 | Staking nativo | Bloquear PoS y cobrar recompensa; salida según desbloqueo | APY 3–8 % típico | Mensual–anual; ETH, SOL… | APY, slashing | Precio cae más que el yield | 2 / parcial |
| DF02 | Lending stablecoins | Prestar USDC/USDT en Aave/Compound o exchange | APY 3–10 %; utilización | Semanal–mensual; stablecoins | APY, TVL, auditorías | Exploit, depeg | 3 / no |
| DF03 | LP stable/stable | Pool Curve stablecoins, IL casi cero si mantiene peg | APY 3–7 % | Mensual; USDC/USDT/DAI | Composición pool | Depeg: te quedas la moneda rota | 3 / no |
| DF04 | LP par volátil | ETH/USDC cobra comisiones con IL = 2√r/(1+r) − 1 (precio ×2 → −5,7 %) | Rango v3 vs pasivo | Semanal–mensual; ETH/USDC | Volumen pool, gas | Tendencia fuerte: IL + fuera de rango | 4 / no |
| DF05 | Yield farming | Rotar por APY con token de recompensa; vender recompensas | APY real vs anunciado | Semanal; tokens DeFi | APY, emisiones, TVL | Dilución, rug pull; APY >30–50 % alarma | 4 / no |
| DF06 | Liquid staking/restaking | stETH/rETH como colateral; restaking añade capas de riesgo | Descuento stETH/ETH | Mensual; ETH | Peg LST | Depeg en estrés, riesgo apilado | 4 / no |
| DF07 | Delta-neutral DeFi | Largo spot/LST + corto perpetuo cobrando funding/yield | Funding umbral; colateral | Diario–semanal; BTC/ETH | Funding, APY, margen | Liquidación, funding se gira, exploit | 4 / no |
