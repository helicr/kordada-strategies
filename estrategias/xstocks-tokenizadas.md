# xStocks y acciones tokenizadas (XS)

Verificado 2026-12-28. En el EEE Kraken solo permite comprar/vender/convertir
xStocks **con fiat en kraken.com vía Convert** tras cuestionario; sin libro
de órdenes en Kraken Pro ni API (Kraken, actualizado 2026-11-11:
https://support.kraken.com/dk/articles/xstocks-availability). Emisor Backed
Assets (JE) Limited; respaldo 1:1 en custodia regulada, **sin voto, sin
dividendo en efectivo ni reclamación legal sobre la acción**: el dividendo se
reinvierte neto de retención del 30 % subiendo el *multiplier*
(https://support.kraken.com/articles/xstocks-faq). Horarios: 24/5 en EEE;
10 xStocks EE. UU. 24/7 en Kraken Pro fuera del EEE; UK/UE solo horario de
su bolsa. Convert cobra ~1 % por conversión + spread: ida y vuelta ~2 %,
frente a primas típicas de pocos puntos básicos y divergencia de lunes
históricamente <1 % según Kraken. Fiscalidad España: sin criterio AEAT/DGT
publicado a 2026-12; modelar escenarios criptoactivo vs instrumento
financiero y registrar lotes EUR y eventos de multiplier. Conteo de activos
publicado contradictorio (131 en FAQ vs 1.300–1.500+ en notas 2026-11-11):
el universo válido es el de la cuenta, con snapshot fechado.

| ID | Estrategia | Reglas | Parámetros | TF / activos | Cuándo falla | Dif. | Kraken |
|---|---|---|---|---|---|---|---|
| XS01 | Prima/descuento fuera de horario | Comprar descuento vs valor justo (cierre+futuros índice+FX), vender al converger en apertura | Umbral > coste ida/vuelta+0,3 %; salida prima <0,1 % | Nocturno; SPYx/QQQx/NVDAx/TSLAx | La prima es información real; en EEE exige >2,3 %: rarísimo | 4 | no |
| XS02 | Gap de apertura del lunes | Fade gap finde <1 % sin noticia ni confirmación futuros; continuación si >2 % alineado; salida 1ª hora lunes | Gap, futuros ES/NQ, calendario resultados | Semanal; los 10 24/7 u on-chain | Gap por noticia que se amplía; EEE sin Convert finde | 3 | no |
| XS03 | Ex-dividendo y multiplier (datos) | Corregir series/señales por multiplier neto 30 %; medir si mercado descuenta más/menos que dividendo neto | Ventana −5/+5, dividendo×0,7 | Diario; xStocks con dividendo | Confundir ajuste mecánico con alfa | 3 | parcial |
| XS04 | Base xStock vs acción real misma cuenta | Comprar pata barata/vender cara si diferencia > costes (xStock Convert 1 %, acción real sin comisión según Kraken) | Umbral >1 %+spread, horario solapado | Intradía; pares EEE | No fungibles ni canjeables; convergencia no garantizada | 4 | parcial |
| XS05 | IPO Access vía xStocks | Suscribir salidas tokenizadas (spread sobre oferta, asignación no garantizada), simular venta apertura/5 sesiones/mantener | Tamaño, prob. asignación, premio debut | Evento; Kraken Launch | Asignación nula, debut bajo precio+spread | 3 | parcial |
| XS06 | Yield overlay xStocks Vaults | SPYx/QQQx/NVDAx en vaults lending on-chain cobrando en el mismo xStock; salir si yield neto cae o descuento amplía | Retirada con espera 3 días, mínimo 0,001 | Semanas–meses | Riesgo protocolo/contraparte e iliquidez 3 días | 4 | parcial |

Descartes EEE: arbitraje puro xStock-subyacente en Kraken (Convert 1 %/lado
vs primas de pb), captura de dividendo (no hay efectivo), grid 24/7 (sin
libro/API). Todo XS01/XS02 es simulación u on-chain tras retirada a wallet.
