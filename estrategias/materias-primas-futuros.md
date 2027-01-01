# Materias primas y futuros específico (CM)

Más allá de Q12 CTA, Q13 carry/roll, Q14 spreads y SE03 COT. Acceso España:
MEFF nacional; Eurex/CME/CBOT/NYMEX/COMEX/ICE vía bróker según contrato.
Microfuturos (Micro WTI 100 barriles, Micro Gold 10 oz, microgranos 500 bu)
reducen tamaño absoluto, no apalancamiento porcentual. Simular margen
inicial/mantenimiento, variación diaria y cierre forzoso; curva completa por
vencimiento, nunca serie continua empalmada sin declarar ajuste. COT: desde
2026-12-16 dos publicaciones semanales según fuentes; en backtests anteriores
respetar calendario histórico martes→viernes (anti look-ahead).

| ID | Estrategia | Reglas | Parámetros | TF / activos | Cuándo falla | Dif. | Kraken |
|---|---|---|---|---|---|---|---|
| CM01 | Basis cross-section backwardation/contango | Largo tercio mayor backwardation, corto mayor contango, peso vol inversa (ranking explícito vs Q13) | Pendiente M1–M6 anualizada, rebalanceo mensual | Mensual; energía/metales/granos | Escasez temporal se resuelve de golpe | 4 | no |
| CM02 | Roll óptimo / enhanced roll | Exposición larga ya decidida: elegir vencimiento mejor roll implícito con liquidez, roll repartido en días | Horizonte 3–12m, suelo volumen/OI, evitar entrega | Mensual; WTI, gas, granos | Menor beta spot, tracking error | 4 | no |
| CM03 | Escasez por inventarios | Largo stocks-to-use bajos vs historia estacional + backwardation; corto/infraponderar inventarios altos + contango | Percentil inventarios estacional, confirmación curva | Semanal/mensual; petróleo, gas, granos | Stocks fuera perímetro, reservas estratégicas | 4 | no |
| CM04 | Sorpresa EIA petróleo | Inventarios/Cushing/productos vs consenso y media estacional; entrada diferida solo sorpresa conjunta coherente | Sorpresa >1σ, ventana 15 min–1 día | Semanal; WTI, Brent, RBOB, ULSD | API ya descontado, ajuste estadístico | 5 | no |
| CM05 | Gas natural almacenamiento + HDD/CDD | Modelar inyección/retirada por HDD/CDD y desviación stocks vs media 5 años; spreads invierno/verano | Revisión semanal EIA gas, 2–8 semanas | Semanal; Henry Hub, TTF separado | Meteo errónea, LNG, límites almacenamiento | 5 | no |
| CM06 | Estacionalidad agrícola old/new crop | Largo old-crop vs new-crop en polinización con riesgo meteo; reversión post-cosecha | Maíz jul–dic, soja jul/ago–nov, percentil spread | Semanal estacional; granos CBOT | Año meteo extremo, hemisferio sur | 4 | no |
| CM07 | Sorpresa WASDE stocks finales | Sorpresa normalizada por uso; contrario solo con confirmación precio y sin contradicción mundial | Mensual, ventana 15 min–5 días | Maíz, soja, trigo | Cambios simultáneos producción/exportación | 5 | no |
| CM08 | Crack spread 3-2-1 estacional | (2·RBOB·42+ULSD·42−3·WTI)/3; reversión/tendencia margen refino por estación | Z 60–250d estacional | D1 semanas; CL/RB/HO | Paradas refinería, huracanes | 4 | no |
| CM09 | Crush soja y Brent–WTI físico | Crush=harina+aceite−soja; Brent–WTI por Cushing/exportación; z extremo + confirmación fundamental | Z 60–252d, 1–6 semanas | D1; CBOT, ICE/NYMEX | Cambio logístico desplaza media | 4 | no |
| CM10 | Ratio oro/plata ventana rodante | Z ratio/spread cointegrado; corto oro/largo plata ratio extremo alto y viceversa, peso por vol | Entrada \|z\|>1,5–2, salida <0,5, ventana 2–10 años | D1 semanas–meses; GC/MGC vs SI/SIL | Plata industrial vs oro monetario; extremo años | 3 | no |

Descartes: front-month en contango fuerte sin modelar roll; estacionalidad
por calendario sin inventarios/curva/meteo; spark eléctrico europeo y
derivados meteo OTC como producto minorista (solo variables explicativas).
