# Intermarket/macro y sentimiento (IM / SE)

Filtros de régimen y capas de tamaño, no señales autónomas. Las
correlaciones clásicas (dólar, bonos, materias primas, acciones) cambian
de signo por régimen; el sentimiento extremo es condición, no gatillo.

| ID | Técnica | Reglas | Parámetros | TF / activos | Datos | Cuándo falla | Dif. / Kraken spot |
|---|---|---|---|---|---|---|---|
| IM01 | Curva 2s10s | Inversión = cautela; steepening tras inversión = alerta histórica (recesiones con rezago 6–18 meses) | Spread diario; umbrales 0/−0,5 | Semanal–mensual; acciones, ETF, cripto | Treasury 2Y/10Y | Rezago largo y variable | 2 / filtro |
| IM02 | Dólar DXY | DXY bajista favorece oro/materias primas/emergentes; DXY alcista fuerte, viento en contra cripto/growth | DXY vs SMA200; correlación 60d | Diario–semanal; oro, FX, cripto | DXY, oro, petróleo | Relación depende de régimen | 2 / filtro |
| IM03 | Tipos reales y oro/BTC | TIPS 10Y cayendo favorece oro y activos escasos; subiendo presiona | Nivel y pendiente 3m | Semanal; oro, BTC, growth | FRED TIPS | BTC a menudo es activo de riesgo | 2 / filtro |
| IM04 | Ratio cobre/oro | Subiendo = optimismo cíclico; tilt cíclico vs defensivo | Ratio vs media 200d | Semanal; ETF sectoriales, FX | Cobre, oro | Shocks de oferta en cobre | 2 / parcial |
| IM05 | Correlaciones móviles | Operar solo con la relación en su régimen habitual; ruptura = reducir tamaño | Ventana 30–90d; z-score | Diario; multi-activo | Series varias | En crisis todo correlaciona | 3 / overlay |
| IM06 | Spreads high yield | OAS ensanchándose rápido = recortar riesgo; estrechándose = risk-on | Cambio 1–3 meses; percentil | Semanal; acciones, ETF, cripto | FRED HY OAS | Llega tras la caída | 2 / filtro |
| SE01 | Fear & Greed | Miedo extremo <20 acumulación escalonada si tendencia mayor intacta; codicia >80 recortar | Umbrales 20/80; media 7d | Diario; índices, cripto | CNN / alternative.me | Miedo extremo dura meses en bajista | 1 / sí |
| SE02 | Put/call ratio | Alto = miedo, lectura contraria alcista; bajo = complacencia; usar percentil | Media 5–10d; percentil 90/10 | Diario; índices, ETF | CBOE | Cobertura institucional contamina | 2 / parcial |
| SE03 | COT posicionamiento | Especuladores en percentil >90 = multitud cargada, riesgo de unwind | Percentil 3 años; índice COT | Semanal; FX, materias primas, BTC CME | CFTC COT | Retraso 3 días | 3 / parcial |
| SE04 | VIX y estructura temporal | VIX >30–40 pánico cerca de suelos; <12–15 complacencia; backwardation = estrés | VIX/VIX3M >1 | Diario; índices, ETF | CBOE VIX | Alto semanas en crisis, sin timing | 2 / parcial |
| SE05 | Encuestas AAII/II | Alcistas extremos = vulnerabilidad; bajistas extremos = suelo potencial; confirmar con precio | Percentil 2–5 años | Semanal; acciones EE. UU. | AAII, II | Muestra sesgada | 2 / parcial |
| SE06 | Funding y open interest cripto | Funding muy positivo + OI en máximos = largos hacinados, riesgo de cascada; funding negativo extremo = posible squeeze | Funding anualizado; OI vs media 30d | 8h–diario; BTC/ETH, altcoins | Perpetuos | Hacinamiento puede durar | 2 / filtro |
