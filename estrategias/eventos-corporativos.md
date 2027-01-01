# Eventos corporativos (EV)

Señales de acciones por decisiones de la empresa e insiders. Requieren
datos point-in-time (fecha/hora de publicación) para no mirar el futuro.
No aplican a Kraken spot; son para el simulador cross-asset.

| ID | Técnica | Reglas | Parámetros | TF / activos | Datos | Cuándo falla | Dif. / Kraken spot |
|---|---|---|---|---|---|---|---|
| EV01 | Anuncio de split | Comprar tras anuncio (retorno anormal ~+3 % histórico), mantener semanas | Split ≥2:1; T+1; 20–60 sesiones | Diario; acciones EE. UU. | Calendario splits point-in-time | Efecto conocido y debilitado | 3 / no |
| EV02 | Buyback | Comprar tras anuncio de recompra (+2,47 % a 30d en muestra SEC); mejor si insiders compraron antes | Programa >5 % capitalización | Diario–mensual; acciones | 8-K, ejecuciones | Anuncio sin ejecutar; compensar dilución | 3 / no |
| EV03 | Compras insiders cluster | ≥3 directivos comprando en 30d = señal; ventas poco informativas | Importe vs salario/patrimonio | Semanal–mensual; acciones | Form 4, CNMV | Retraso; señalización pequeña | 3 / no |
| EV04 | Cambios de dividendo | Inicio/subida fuerte = confianza, comprar; recorte = evitar | Subida >10 %; payout sostenible | Mensual; dividendo | Anuncios, historial | Subidas insostenibles | 2 / no |
| EV05 | Spin-offs | Comprar escindida tras separación: venta forzada de índices crea descuento | Tenencia 6–24 meses | Mensual; acciones | Calendario corporativo | Escindida cargada de deuda | 4 / no |
| EV06 | Inclusión/exclusión índice | Comprar antes de inclusión efectiva (flujos pasivos) o excluida tras venta forzada | Anuncio vs efectiva | Diario; acciones | Proveedor índice | Arbitrado; prima revierte | 3 / no |
| EV07 | Guidance y revisiones | Deriva tras subida de guidance o revisiones al alza en cascada | Revisiones netas 30d | Diario–semanal; acciones | Consenso point-in-time | Consenso sesgado, datos caros | 4 / no |
