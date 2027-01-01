# Fiscalidad en España para el simulador de trading

Documento transversal del catálogo de estrategias, preparado el 27 de diciembre de 2026.
Información general, no asesoramiento fiscal personal. Tipos y reglas del ejercicio 2026
(la Renta que se presenta en primavera de 2027), territorio común.

## Por qué importa en el simulador

Una estrategia que rota mucho realiza ganancias cada año y paga impuesto cada año;
una de buy & hold difiere el impuesto hasta vender. Compararlas en bruto las pone
en igualdad falsa: el simulador debe mostrar también la curva **después de impuestos**,
o las estrategias de alta rotación (grid, scalping, reversión frecuente) parecerán
mejores de lo que son en España.

Ejemplo de magnitud: 1.000 € de ganancia realizada tributan 190 € al 19 % si es tu
única renta del ahorro del año. Si una estrategia realiza ese beneficio cada año,
compite contra otra que lo difiere partiendo cada enero con un 19 % menos de capital
reinvertido sobre la parte ganada.

## La escala del ahorro 2026

Ganancias por vender acciones, ETF, fondos o criptomonedas, y dividendos e intereses,
van a la base imponible del ahorro, por tramos progresivos sobre el conjunto del año:

| Base del ahorro del año | Tipo |
| --- | --- |
| Hasta 6.000 € | 19 % |
| De 6.000 a 50.000 € | 21 % |
| De 50.000 a 200.000 € | 23 % |
| De 200.000 a 300.000 € | 27 % |
| Más de 300.000 € | 30 % |

Con carteras pequeñas como la actual, el tipo relevante es el 19 % (y el 21 % en
cuanto la ganancia anual pase de 6.000 €): ese es el peaje que el simulador debe
aplicar por defecto, configurable por tramo.

## Reglas que el simulador debe modelar

1. **FIFO global por activo.** Al vender parte de una posición comprada en varias
   veces, Hacienda entiende vendidos primero los lotes más antiguos, sumando todos
   los exchanges/wallets. El simulador necesita un libro de lotes con coste por lote,
   no un precio medio. Ojo: vender "en pérdidas" según la app puede salir ganancia
   si el lote antiguo era barato.
2. **Permuta cripto-cripto = venta.** Cambiar BTC por ETH realiza ganancia o pérdida
   aunque no toquen euros. Cada swap de una estrategia cripto es un hecho imponible
   con su conversión a euros en esa fecha.
3. **Comisiones en el coste.** La ganancia es valor de transmisión menos valor de
   adquisición, con comisiones de compra sumadas al coste y de venta restadas al
   precio. Las comisiones ya están en el modelo de costes; hay que llevarlas también
   al libro fiscal.
4. **Compensación de pérdidas, en orden.** Las pérdidas por transmisiones compensan
   sin límite las ganancias por transmisiones del mismo año (cripto contra acciones,
   por ejemplo). Si el saldo queda negativo, resta hasta el 25 % de los rendimientos
   del capital mobiliario del año (dividendos, intereses, staking). Lo que sobre se
   arrastra a los 4 años siguientes, en la cuantía máxima que permita cada año.
   El simulador debe llevar ese saldo arrastrado entre ejercicios: una estrategia
   con un mal año genera un activo fiscal que vale hasta un 19-21 % de la pérdida.
5. **Regla antiaplicación.** En acciones y ETF cotizados, si vendes con pérdidas y
   recompras valores homogéneos en los 2 meses anteriores o posteriores, la pérdida
   no cuenta hasta vender lo recomprado. En cripto la regla de los dos meses no
   aplica tal cual (no son valores cotizados), pero existe otra regla general de
   un año para cualquier bien cuya aplicación a cripto la DGT no ha aclarado:
   prudencia, no dar por hecho que vender y recomprar el mismo token al día
   siguiente conserva la pérdida. Cambiar a otra cripto distinta sí realiza la
   pérdida sin esa duda.
6. **Staking y lending** tributan como rendimiento del capital mobiliario (base del
   ahorro, cajón de dividendos/intereses), no como ganancia por transmisión: importa
   para el límite del 25 % al compensar.
7. **Fondos frente a ETF.** El traspaso entre fondos de inversión españoles no
   tributa hasta el reembolso final; vender un ETF sí realiza la ganancia. Para las
   familias L (largo plazo) y CP (cartera) eso cambia el vehículo óptimo en España
   aunque el TER sea algo mayor.
8. **Modelo 721.** Cripto custodiada por un proveedor extranjero por encima de
   50.000 € conjuntos a 31 de diciembre obliga a declaración informativa
   (1 de enero a 31 de marzo). Lejos de la cartera actual, pero el simulador/bot
   debe avisar si el saldo se acerca. Con DAC8, los operadores europeos reportan
   las operaciones a Hacienda desde el ejercicio 2026: lo que opere el bot en
   Kraken será visible, así que el registro fiscal debe cuadrar con el del exchange.

## Requisitos concretos para el motor del simulador

- Libro de lotes FIFO por activo, con fecha, cantidad, coste en euros y comisiones.
- Conversión a euros de cada operación en su fecha (activos en USD como EGG/RLAY
  generan ganancia/pérdida también por divisa).
- Cierre de ejercicio a 31 de diciembre: neto de ganancias/pérdidas, compensación
  con el cajón de rendimientos hasta el 25 %, arrastre de pérdidas con caducidad
  a 4 años, impuesto por tramos sobre la base del ahorro total simulada.
- Métricas en bruto y en neto de impuestos, y "impuesto diferido latente" de las
  posiciones abiertas, para comparar rotación contra buy & hold en igualdad.
- Marca de operaciones que caen en la ventana antiaplicación (2 meses en cotizados;
  aviso de prudencia de 1 año en cripto) en vez de contar la pérdida sin más.
- Exportación del libro fiscal en CSV compatible con lo que pide la Renta, para que
  el mismo registro sirva si el bot pasa a dinero real.

## Cierre de 2026: qué mirar antes del 31 de diciembre

Solo cuenta lo realizado hasta el 31 de diciembre. Si en 2026 realizaste ganancias
(ventas o permutas) y tienes posiciones en pérdida latente, venderlas antes de fin
de año rebaja el impuesto; si solo tienes ganancias latentes, vender en enero difiere
el pago un año. Con lo conocido de tu cartera (EGG y RLAY en verde el 22 de diciembre
y solo céntimos en cripto) no parece que haya nada que cosechar, y no hay motivo
fiscal para tocar esas posiciones. Si realizaste operaciones este año fuera de eso,
conviene sumarlas antes del 31.

## Fuentes

- Escala del ahorro 2026 y FIFO: https://www.criptohacienda.es/guia/calcular-impuestos-criptomonedas-paso-a-paso/
- Compensación de pérdidas, regla antiaplicación y cierre a 31 de diciembre: https://www.rankia.com/blog/blockchain-criptomonedas-bitcoin-ethereum/7588783-vender-criptomonedas-perdidas-antes-31-diciembre-hacienda
- Orden de compensación y arrastre de 4 años: https://cryptoimpuestos.es/blog/perdidas-bitcoin-renta/
- Modelo 721, umbral de 50.000 € y plazo: https://www.criptero.com/blog/modelo-721-quien-tiene-que-presentarlo-y-cuando
