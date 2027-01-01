# Cripto específico

Estrategias que explotan la estructura del mercado cripto (perpetuos,
funding, fragmentación entre exchanges). Casi todas requieren derivados
o varios venues: fuera de Kraken spot, y en España los derivados cripto
tienen restricciones. Grid spot es G01.

| ID | Estrategia | Idea / reglas | Requisitos | Activos | Cuándo falla | Riesgo | Dif. | Kraken |
|---|---|---|---|---|---|---|---|---|---|
| C01 | Funding rate arbitrage | Largo spot + corto perpetuo igual tamaño (delta-neutral), cobrar funding positivo; entrar funding anualizado >10–15 %, salir si <0 | Perpetuos, capital dos patas + margen, monitorización continua | C | Funding negativo (pasas a pagar); liquidación del corto en rally; riesgo exchange | Medio-alto | 3 | no |
| C02 | Basis trade / cash-and-carry | Comprar spot, vender futuro trimestral con prima; convergencia al vencimiento captura la prima | Derivados, capital bloqueado, colateral | C | Prima se ensancha antes de converger (margen); contraparte | Medio | 3 | no |
| C03 | Arbitraje triangular | Ciclo tres pares en un exchange (EUR→BTC→ETH→EUR) si beneficio neto > 3 comisiones + deslizamiento | Latencia muy baja, comisiones mínimas, libro tiempo real | C | Fills parciales dejan patas abiertas; bots colocados capturan la ventaja | Alto | 5 | no |
| C04 | Arbitraje entre exchanges | Comprar barato en un venue, vender caro en otro, saldos pre-posicionados; diferencial neto > comisiones + rebalanceo | Cuentas/capital en varios exchanges, API rápidas | C | Congelación retiros, quiebra venue; diferencial porque algo va mal allí | Alto | 4 | parcial |

## Ampliación 2026-12-28 (C05–C18)

Contexto España verificado: perpetuos cripto son instrumentos financieros
MiFID, no MiCA. Kraken EEE publica apalancamiento máx. 10x y funding cada
hora, pero CNMV exige garantía inicial mínima 50 % (2:1) en CFD cripto y
ESMA advirtió el 2026-02-24 que los «perpetual futures» probablemente
entran en medidas de intervención CFD. Tensión no resuelta: el simulador
parametriza 2x (minorista España) y 10x (tabla plataforma) sin dar ninguno
por hecho. Spot Tier 1: 0,40 %/0,80 %; futuros Tier 1: 0,02 %/0,05 %.

| ID | Estrategia | Reglas | Parámetros | TF / activos | Cuándo falla | Dif. | Kraken |
|---|---|---|---|---|---|---|---|
| C05 | Depeg stablecoin reversión a par | Comprar USDC/EURC bajo par >umbral con redención operativa, vender a par; cortar si descuento >2 % o noticia emisor | Umbral −0,3 %, salida ±0,05 % | Minutos–días; stablecoins MiCA | Depeg por insolvencia real | 3 | sí |
| C06 | Cascada liquidaciones absorción | Liquidaciones extremas + OI cae + funding normaliza: entrar spot reversión al agotarse flujo forzado | Liquidaciones 1h >p99, OI −10 %/4h | Intradía; BTC/ETH/alts líquidas | Cascada = inicio tendencia | 4 | sí |
| C07 | Unlocks/vesting presión y reentrada | Reducir/corto 30→7 días antes cliff grande; reentrar 7–14 días después si estabiliza | Cliff >2 % circulante, destinatario | Diario/semanal; tokens calendario público | Ya descontado, venta OTC previa | 3 | parcial |
| C08 | Airdrop venta al claim / EV farming | Vender en primeras horas claim/listado; farming solo si EV > gas+slippage+oportunidad, wallet legítima | Prob. × asignación × precio | Evento; tokens airdrop | Criterios opacos, Sybil, sube tras claim | 4 | parcial |
| C09 | Flujos ETF BTC/ETH como régimen | Flujos netos 5–20 sesiones como filtro que escala tamaño, no señal diaria | Flujo 20d/AUM, quintiles | Diario/semanal; BTC/ETH | Flujos basis, siguen al precio | 3 | sí |
| C10 | Staking Kraken flexible vs bonded + tendencia | Staking solo en tendencia (precio>SMA200); flexible recompensa hasta 50 % y comisión 30 %, bonded unbonding 3+ días comisión desde 25 % | APY neto = APY×fracción×(1−comisión) | Semanas–meses; ETH/SOL/etc. | APY pequeño vs volatilidad; plataforma | 2 | parcial |
| C11 | Memecoin bonding curve (simulación) | Entradas curva con filtros y salida pre/post graduación; graduación ~0,2–1,7 % | Capitalización, holders, social | Segundos–minutos; Solana | Rug, snipers/MEV | 5 | no |
| C12 | MEV/sandwich modelo coste y defensa | Simular extracción según tamaño/liquidez/slippage; defensas: slippage, partir orden, TWAP, mempool privado | Tamaño/liquidez 0,1–5 % | Por operación; DEX | Ordenación bloque real | 4 | no |
| C13 | Beta BTC altcoins cobertura | Beta rodante 30–90d; largo alts + corto perp BTC beta×peso, o escalar tamaño a beta objetivo | Rebalanceo semanal o Δbeta>0,3 | Semanal; alts/BTC | Beta inestable, correlación a 0,9 | 4 | parcial |
| C14 | Rotación dominancia BTC + stablecoin | BTC→ETH/SOL→alts solo si BTC.D y dominancia stablecoin caen, BTC estable y amplitud sube | BTC.D < media 50d, altseason >50 | Semanal; top-50 | Índice retardado, altseason ~16 días | 3 | sí |
| C15 | Listing/delisting Kraken evento | Comprar tras anuncio listing con liquidez previa, salida temporal estricta 24h–7d; salir antes delisting | Volumen previo, spread apertura | Evento; tokens Kraken | Descontado, liquidez artificial | 3 | sí |
| C16 | Emisión neta buyback/burn − unlocks | Rotar a oferta neta negativa con ingresos reales que financien recompra | Ventana 90–365d, umbral <−2 % anual | Mensual; tokens listados | Burn bloqueado no cambia circulante | 3 | sí |
| C17 | Régimen fin de semana cripto | Escalar tamaño/stops o pausar intradía finde (vol/volumen menores), reactivar lunes; no apostar efecto lunes | Factor tamaño 0,5, stops ×1,5 | Semanal; BTC/ETH/alts | Finde de noticia con gap | 1 | sí |
| C18 | Oferta stablecoins liquidez régimen | Δ30d capitalización USDT+USDC como filtro risk-on/off con histéresis | Δ30d >+2 % / <−2 % | Semanal; cartera spot | Emisión no especulativa | 2 | sí |
