# Wyckoff y Elliott (WY / EL)

Wyckoff lee rangos: acumulación antes del markup, distribución antes del
markdown. Es discrecional con sesgo retrospectivo; automatizables solo los
eventos con regla (spring, upthrust). Elliott (5 ondas + 3 correctivas)
tiene varios conteos válidos para el mismo gráfico y sin evidencia
independiente sólida de poder predictivo: valor como mapa de escenarios
con invalidaciones precisas, no como señal.

| ID | Técnica | Reglas | Parámetros | TF / activos | Cuándo falla | Dif. / Kraken spot |
|---|---|---|---|---|---|---|
| WY01 | Spring | Rango tras caída; perfora el mínimo y cierra dentro en 1–3 velas; entrada en cierre o test con menos volumen; stop bajo el spring | Rango ≥20 velas; perforación <1×ATR | 4h–semanal; cripto, acciones, ETF | Era ruptura real (distribución) | 3 / sí |
| WY02 | Upthrust/UTAD | Espejo del spring en techo de rango; en spot salir/no comprar | Igual invertido | 4h–semanal; todos | Ruptura alcista real | 3 / parcial |
| WY03 | SOS/LPS, SOW/LPSY | Tras spring, empuje con volumen (SOS); comprar retroceso con volumen decreciente (LPS) | Volumen SOS >1,5× media | Diario; cripto, acciones | Etiquetado subjetivo; tarde si markup vertical | 4 / sí |
| WY04 | Esfuerzo vs resultado (filtro) | Volumen alto con poco avance = absorción en contra; volumen decreciente en retroceso = corrección sana | Ratio volumen/rango vs media | 1h–diario; todos | Volumen de un venue en cripto | 2 / sí |
| EL01 | Comprar onda 3 | Tras onda 1 y corrección 2 (50–61,8 %), entrar al superar máximo de onda 1; stop bajo mínimo de onda 2; objetivo 1,618× onda 1 | ZigZag; reglas estrictas | Diario–semanal; índices, cripto, FX | Conteo alternativo: era ABC | 5 / manual |
| EL02 | Comprar fin de C | Tras impulso 5, esperar A-B-C; comprar retroceso 38,2–61,8 % con confirmación; stop bajo C | Fibonacci del impulso | Diario; todos | Corrección se complica y C se extiende | 5 / manual |
| EL03 | Escenarios e invalidación | Conteo principal + alternativo; tamaño según probabilidad; salir si se viola una regla; registrar conteos fechados sin reetiquetar | Dos conteos mínimo | Diario+; todos | Reetiquetar a posteriori = ficción | 5 / no automatizable |
| WY05 | SMC: barrido de liquidez + CHOCH + entrada en FVG/OB | Tras tendencia con BOS sucesivos, barrido de liquidez (liquidity sweep) sobre mínimo/máximo previo y CHOCH (ruptura de estructura contra tendencia); entrada en retesteo del FVG (fair value gap) u order block (OB) dejado por el impulso, stop tras el extremo del barrido, objetivo liquidez opuesta/zona de demanda-oferta | Pivotes fractales N=2–5, FVG de 3 velas, retesteo sin cierre más allá del 50 % del gap | 5m–4h; FX, cripto, acciones, MP | Etiquetado subjetivo y a posteriori; en lateral CHOCH constantes; FVG se rellena sin girar; sin definición mecánica no es backtesteable | 4 / parcial |

Nota WY05 (2027-01-02): añadida a petición de Helí tras una publicación de
Facebook («BOS + CHOCH + FVG», contenido de IA según la propia plataforma,
con venta de ebook). Es la familia Smart Money Concepts/ICT, derivada de
Wyckoff (spring/upthrust = barrido de liquidez). Para RoboTrader solo vale
con definiciones mecánicas cerradas (pivotes, tamaño mínimo de FVG en ATR,
qué cuenta como CHOCH) y validación en simulador con costes; el gráfico
de ejemplo está etiquetado a posteriori y no prueba nada. Venues: Kraken
api solo en cripto spot sin cortos; eToro por_confirmar según instrumento.
| WY06 | SMC + cruce EMA 9/15 (ICT 9 & 15 EMA) | Tras tendencia y barrido de liquidez en OB, cruce EMA9 bajo EMA15 (o inverso) con MSS/BOS que deja FVG; entrada en retesteo de las EMA/FVG, SL sobre el retesteo (1R), TP 4R | EMA 9/15, FVG de 3 velas, TP 1:4 fijo | 5m–1h; FX, cripto, acciones, MP | Cruce EMA en lateral = latigazos; 1:4 exige recorrido que rara vez llega sin parciales; ejemplo etiquetado a posteriori | 3 / parcial |

Nota WY06 (2027-01-02): variante de WY05 con confirmación mecánica por
cruce EMA 9/15, de una imagen que envió Helí («ICT 9 & 15 EMA Strategy»,
TP 1:4 alcanzado en el ejemplo). El cruce EMA hace la señal más
backtesteable que el SMC puro; el 1:4 fijo hay que validarlo con
parciales y costes, no darlo por hecho. Venues: Kraken api solo cripto
spot sin cortos (el ejemplo es corto); eToro por_confirmar.

Variante WY06 lado largo (imagen de Helí, 2027-01-02 noche): «9 & 15 EMA
Reversal Trend / SMC» — tendencia bajista previa, barrido de liquidez en
swing low, CHOCH, OB alcista como zona de interés, cruce EMA9 sobre EMA15
con BOS como entrada confirmada, EMA como soporte dinámico en el retesteo
y objetivo en el pool de liquidez (BSL) superior. Es la misma WY06 en
largo, ejecutable en Kraken cripto spot; no se crea id nuevo.
