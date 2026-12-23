# Especificación

Control ON/OFF del husillo de la Genmitsu 3030-PROVer Ultra mediante el puerto de accesorios. La CNC suministra 12 V y masa común. El opto separa la señal de la compuerta del MOSFET; la alimentación compartida mantiene una conexión eléctrica entre ambos lados.

| Elemento | Decisión |
|---|---|
| Entrada PWM nominal de 5 V | Hipótesis provisional solicitada. El PWM alimenta directamente el LED mediante 330 Ω. Validar corriente y tensión bajo carga antes de conectar la CNC. |
| Optoacoplador | Vishay SFH615A-4 DIP-4. Dimensionar con los límites de su propia ficha. |
| Transistor | onsemi 2N7000 TO-92 en el retorno de bobina. Prever 10–12 V entre compuerta y fuente en marcha y resistencia de descarga al apagar. |
| Relé | Sanyou SFK-112DM, bobina de 12 V, 75 mA, 160 Ω nominales. Verificar patillaje y perforaciones con plano y pieza. |
| Diodo | 1N4007 junto a la bobina, cátodo hacia +12 V después de F1. |
| Fusible | F1 en la entrada de 12 V. Rápido de 250 mA provisional, pendiente de coordinación con fuente y pistas. T250 mA únicamente para ensayo en banco con fuente limitada y CNC desconectada. |

La aprobación para conectar la motherboard requiere justificar la carga máxima en PWM y comprobar ausencia de retorno peligroso a ese pin, incluso durante encendido y apagado. Registrar por separado los límites desconocidos y las mediciones de una unidad. Para conectar el motor, contrastar su corriente de arranque con la capacidad del relé para carga de motor y verificar parada independiente y ausencia de rearranque.

Fichas: [Sanyou](https://www.sigmaelectronica.net/manuals/SFK-112DM.pdf), [Vishay](https://www.vishay.com/docs/83433/sfh615a.pdf), [onsemi](https://www.onsemi.com/products/discrete-power-modules/mosfets/small-signal-mosfets/2n7000).
