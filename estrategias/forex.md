# Forex específico (FX)

Más allá de Q10 carry y Q11 momentum/reversión FX. CFD minorista UE: límites
ESMA 30:1 pares principales, 20:1 otros pares/oro, 10:1 otras materias
primas, 5:1 acciones, 2:1 cripto; cierre al 50 % de garantía y saldo
negativo protegido; 74–89 % de minoristas pierden con CFD. El swap real del
bróker (con markup y triple swap) manda sobre el diferencial teórico de
tipos: puede eliminar el carry G10.

| ID | Estrategia | Reglas | Parámetros | TF / activos | Cuándo falla | Dif. | Kraken |
|---|---|---|---|---|---|---|---|
| FX01 | Ruptura rango asiático apertura Londres | Rango 00:00–07:00 Londres; ruptura con cierre M15 + retesteo, o fade de barrida que recupera rango | Rango en ATR diario, stop 0,5×ATR, salida 1–2R/cierre Londres | M5–M15; EURUSD GBPUSD USDJPY | Festivos, rango ya expandido por noticias | 3 | no |
| FX02 | Solape Londres–Nueva York | Continuación si retroceso no invalida y recupera nivel; reversión si impulso se agota tras dato macro | Impulso ≥0,4×ATR, ventana 30–60 min | M5–M30; majors | Dato macro dominante, fixing fin de mes | 3 | no |
| FX03 | Fixing WMR fin de mes | Estimar flujo cobertura por retorno mensual RV extranjera; posicionar antes fixing 16:00 Londres, cerrar en fixing | Último día hábil, \|retorno\|>2–3 %, entrada 1–6 h antes | Mensual; EURUSD GBPUSD AUDUSD USDJPY | Flujos compensados, señal anticipada | 4 | no |
| FX04 | Sorpresa macro CPI/NFP/FOMC diferida | Sorpresa=(dato−consenso)/σ histórica; entrar tras 5–15 min solo si dirección coherente con tipos esperados | \|sorpresa\|>1σ, salida 1–4 h | M1–M15 evento; majors+oro | Componentes contradictorios, spread de evento | 5 | no |
| FX05 | Overlay defensivo de eventos | Reducir/cerrar antes CPI/NFP/FOMC/BCE; reabrir si spread/vol normalizan | Ventana −30/+15 min, tamaño 25–50 % | Overlay; majors, oro, petróleo | Coste oportunidad en tendencia | 2 | no |
| FX06 | Intervención bancos centrales | Tras intervención efectiva confirmada seguir ruptura; fade a días si vuelve nivel previo sin cambio política. Verbal = alerta | Movimiento >1×ATR, ventana 1–5 días | H1–D1 episódico; USDJPY, EURCHF | Intervención repetida/coordinada | 4 | no |
| FX07 | Desalineación PPP/BEER largo plazo | Contrario a desalineación amplia solo con carry no muy negativo (PPP predice a largo plazo, BCE) | Desalineación >10–15 %, revisión mensual, 6–24 meses | Mensual; majors | Desalineación persiste años; swap domina | 4 | no |
| FX08 | Risk reversal como filtro skew | No abrir carry/momentum contra skew 25Δ extremo en deterioro; contrario solo percentil extremo + spot sin nuevos extremos | Percentil 90–95, RR 1m | Diario/semanal; majors | Skew = cobertura estructural; datos OTC caros | 5 | no |
| FX09 | Carry con vol targeting y filtro crash | Cesta carry escalada inversa a vol realizada; reducir si vol FX/VIX supera umbral o pérdida rápida (difiere de Q10) | Vol objetivo 5–10 %, rebalanceo mensual | Semanal/mensual; G10 | Unwind correlacionado, markup swap | 4 | no |
| FX10 | Repricing senda tipos (diferencial 2 años) | Convergencia spot vs diferencial OIS/rendimiento 2 años, o continuación post-reunión si ambos confirman | Ventana 5–20d, z residuo | D1; EURUSD USDJPY GBPUSD AUDUSD | Prima riesgo, refugio, intervención | 4 | no |

Descartes: scalping primeros segundos de dato (spread/latencia), opciones
binarias (prohibidas minoristas UE), PPP intradía, carry sin swap real.
