# Construcción y asignación de cartera

Prefijo **CP** (construcción de cartera). Idea común: la rentabilidad y el
riesgo los decide sobre todo **cómo se reparte el capital entre clases de
activo**, no la selección de cada título. Cada diseño responde a un régimen
macro distinto (crecimiento, recesión, inflación, deflación) y exige
rebalanceo disciplinado. Costes y fiscalidad de España como en
`inversion-largo-plazo.md`: TER, traspasos entre fondos sin tributar frente
a ETF que tributa al vender, intermediario registrado en la CNMV.

| ID | Estrategia | Reglas | Parámetros | Horizonte | Activos/vehículos | Cuándo falla | Riesgo | Dif. | Kraken |
|---|---|---|---|---|---|---|---|---|---|
| CP01 | Cartera permanente (Harry Browne) | 25 % acciones, 25 % bonos largos, 25 % oro, 25 % efectivo/letras; rebalancear cuando una pata se desvía a 15 % o 35 % (bandas 15/35) | Pesos 25/25/25/25; bandas de rebalanceo | 10+ años | ETF/fondos de cada clase, oro físico o ETC | Años de todo subiendo: rinde mucho menos que 100 % acciones; bonos largos sufren con inflación + subida de tipos | Bajo-medio | 2 | no |
| CP02 | Core-satellite | Núcleo 70–90 % indexado global barato que no se toca; satélites 10–30 % en convicciones (sectores, temáticas, acciones, cripto) con límite por posición | % núcleo/satélite; máximo por satélite | 5+ años | Fondos/ETF núcleo; satélites variados | Los satélites crecen y acaban dominando el riesgo; coste y rotación en la parte táctica | Medio | 2 | parcial |
| CP03 | Rotación sectorial/temática | Mover peso entre sectores/megatendencias (tecnología, salud, defensa…) según ciclo o momentum relativo. Mecánica en Q08 | Ranking momentum 3–6 meses; top 3–5 sectores | Meses–años | ETF sectoriales/temáticos | Rotaciones falsas (whipsaw); llegar tarde a cada tendencia; temáticas compradas en euforia | Medio-alto | 3 | no |
| CP04 | Asignación estratégica (SAA) | Pesos objetivo fijos por clase según perfil y horizonte (p. ej. 70/30 acciones/bonos); solo se cambia si cambia el perfil, no por noticias; rebalanceo periódico | Pesos objetivo; tolerancia por clase | 5+ años | Fondos/ETF multiactivo | Régimen para el que no fue diseñada (inflación con bonos largos); aburrimiento que lleva a tocarla | Medio | 1 | no |
| CP05 | Asignación táctica (TAA) | Desviarse temporalmente de la SAA según valoración, momentum o macro (sobreponderar lo barato/en tendencia, infraponderar lo caro); volver al objetivo al normalizarse | Desviación máxima ±10–20 pp; señales de entrada/salida definidas | Meses–años | ETF/fondos por clase | Señales que fallan años seguidos; costes e impuestos de cada giro (con fondos, traspaso sin tributar lo abarata) | Medio-alto | 3 | no |
| CP06 | Rebalanceo por bandas/calendario | Volver a los pesos objetivo cuando una clase se desvía más de la banda (p. ej. ±5 pp) o en fecha fija (anual); vende lo que subió, compra lo que bajó. Mecánica en G08 | Banda 5 pp o calendario anual | Continuo | Cualquier cartera multiactivo | En tendencia larga vende al ganador pronto; rebalancear demasiado genera costes/impuestos | Bajo-medio | 2 | parcial |
| CP07 | Paridad de riesgo (risk parity) | Ponderar por inversa de volatilidad para que cada clase aporte el mismo riesgo; a menudo apalanca bonos para igualar rentabilidad. Ficha en Q09 | Vol objetivo; apalancamiento si aplica | 5+ años | Acciones, bonos, oro, materias primas | Correlaciones que van a 1 en crisis; subida de tipos golpea la pata apalancada de bonos | Medio | 3 | no |
| CP08 | Cartera 60/40 y variantes | 60 % acciones / 40 % bonos como referencia clásica; variantes 80/20 (acumulación), 40/60 o 30/70 (conservadora), o con oro/materias primas sustituyendo parte de bonos | % acciones según perfil; duración de bonos | 5+ años | Fondos/ETF mixtos o dos fondos | Inflación alta: acciones y bonos caen a la vez (2022); rentabilidad esperada menor con tipos bajos | Medio | 1 | no |
| CP09 | Glidepath por edad/objetivo | Reducir el % en acciones a medida que se acerca la fecha objetivo (jubilación, compra de casa): p. ej. % acciones ≈ 110 − edad, o senda por años restantes; automatizado en fondos de fecha objetivo | Regla de senda; fecha objetivo; suelo de efectivo final | Décadas | Fondos fecha objetivo, cartera propia | Vender acciones tras una caída justo antes del objetivo (riesgo de secuencia); senda demasiado conservadora para longevidad | Medio-bajo | 2 | no |

Notas para el simulador:

- Simular la cartera como **conjunto**: correlaciones entre clases y su
  cambio en crisis deciden el resultado más que cada activo suelto.
- Incluir aportaciones/retiradas: el riesgo de secuencia (CP09) solo aparece
  cuando se retira dinero en caídas.
- Rebalanceo con costes e impuestos: con fondos el traspaso difiere el
  impuesto; con ETF cada rebalanceo puede tributar.
- Métricas propias: rentabilidad anualizada, máxima caída, años en negativo,
  y probabilidad de alcanzar el objetivo (Monte Carlo) en CP09.
