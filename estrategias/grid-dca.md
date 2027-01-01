# Grid y DCA

Idea común: en vez de predecir dirección, repartir compras en niveles de
precio o de tiempo y monetizar la oscilación/acumulación. Riesgo central:
tendencia sostenida en contra (acumular cayendo) y comisiones por muchas
operaciones pequeñas: el espaciado entre niveles debe superar comisión +
spread con margen.

| ID | Estrategia | Entrada / salida | Parámetros | Timeframe | Activos | Cuándo falla | Riesgo | Dif. | Kraken |
|---|---|---|---|---|---|---|---|---|---|
| G01 | Grid trading spot | Rejilla de compras bajo el precio y ventas sobre él dentro de un rango; cada nivel vende un escalón arriba; stop si rompe el rango | Rango por volatilidad/S-R, N=10–50 niveles geométricos | 15m–diario | C FX | Tendencia fuerte: acumula en caída o queda fuera en subida | Alto | 2 | sí |
| G02 | Grid infinito / trailing grid | Rejilla que se desplaza con el precio (compra caídas, vende subidas sin rango fijo); sin stop de rango, exige capital amplio | Espaciado % fijo, tamaño por nivel | 1h–diario | C | Caída larga: inventario creciente sin suelo | Alto | 3 | sí |
| G03 | DCA periódico | Compra cantidad fija cada semana/mes pase lo que pase; sin venta por señal (salida por objetivo/rebalanceo) | Importe y frecuencia fijos | Semanal–mensual | C ETF A | Activo en declive estructural: acumula pérdidas | Medio | 1 | sí |
| G04 | DCA táctico en caídas | Compras parciales cada −x % desde máximo o por z-score; venta al recuperar media/objetivo. Ficha R13 | Tramos −5/−10/−15 % | Diario | C ETF A | Se agota capital antes del suelo | Alto | 2 | sí |
| G05 | Martingala | Doblar tamaño tras cada pérdida buscando recuperar con una ganancia; salida al primer acierto | Factor ×2, máximo de pasos | Intradía–diario | C FX (casino) | **Racha de pérdidas: ruina exponencial.** Incluir solo para demostrarlo en simulador | Extremo | 1 | sí |
| G06 | Anti-martingala / piramidación | Aumentar tamaño solo en posiciones ganadoras (pirámide en tendencia); reducir tras pérdidas | Añadir cada +1×ATR o nuevo máximo | Diario | C A FU | Giro tras piramidar: devuelve beneficios | Medio-alto | 2 | sí |
| G07 | Value averaging | Aportar lo necesario para que el valor de la posición crezca una senda fija: compra más si cae, vende si sube demasiado | Senda de valor objetivo mensual | Mensual | ETF A C | Exige ventas/compras grandes en extremos | Medio | 2 | sí |
| G08 | Rebalanceo por bandas | Cartera objetivo por pesos; rebalancear cuando un activo se desvía > banda (p. ej. ±5 pp): vende lo que subió, compra lo que bajó | Pesos objetivo, banda 5 pp | Mensual–trimestral | ETF C A | Tendencia larga de un activo: vende al ganador pronto | Medio-bajo | 2 | sí |
| G09 | Grid con futuros/perpetuos | Grid largo/corto o neutral con apalancamiento y funding; beneficios en rango, liquidación si rompe | Apalancamiento, rango, niveles | 15m–diario | C FU | Ruptura de rango con apalancamiento = liquidación | Extremo | 3 | no |
