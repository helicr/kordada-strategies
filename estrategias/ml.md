# Machine learning

Riesgo central: **overfitting**. Con miles de features y pocos datos el
modelo memoriza ruido: backtest espectacular, real mediocre. Defensas
obligatorias en el simulador: walk-forward, purged cross-validation,
pocos features con lógica económica, test final en datos nunca vistos,
comparar contra benchmark simple (medias móviles T02/T03) y desconfiar
de Sharpe > 2 en backtest.

| ID | Estrategia | Idea / reglas | Requisitos | Activos | Cuándo falla | Riesgo | Dif. | Kraken |
|---|---|---|---|---|---|---|---|---|---|
| ML01 | Clasificación/regresión de señales | Modelo (gradient boosting, random forest, red neuronal) predice probabilidad de subida/retorno desde features: momentum, volatilidad, volumen, funding, sentimiento; umbral para operar, reentreno walk-forward | Histórico amplio limpio, sin fuga de información | C A ETF | Overfitting; cambio de régimen | Alto | 5 | parcial |
| ML02 | Ranking cross-sectional ML | Modelo ordena universo por retorno relativo esperado; cartera top-k, rebalanceo semanal/mensual | Universo histórico sin sesgo de supervivencia (incluir deslistados) | C A | Rotación excesiva (costes); sobreajuste al régimen | Alto | 5 | parcial |
| ML03 | Aprendizaje por refuerzo (RL) | Agente aprende acciones (comprar/vender/esperar, tamaño) maximizando PnL ajustado por riesgo en entorno simulado con costes realistas | Simulador rápido y fiel, mucha computación | C FU | Explota fallos del simulador (fills imposibles); inestabilidad entre semillas | Alto | 5 | parcial |
| ML04 | NLP / sentimiento y eventos | Score de noticias/redes/filings/on-chain (flujos a exchanges, ballenas) con modelo de lenguaje; operar solo extremos con confirmación de precio/volumen | Datos con timestamps fiables, filtrado de manipulación | A C | Sentimiento ya descontado; campañas coordinadas; latencia | Alto | 4 | parcial |
