# Rev F · Hipótesis para el prototipo de banco

- J1 en orden +12 V, PWM y retorno común. R1 de 330 Ω ±1 %, ¼ W, conecta PWM al ánodo de U1. Con 5 V y VF de 1,2 V se estiman 11,5 mA. Para VF supuesto de 1 a 1,65 V a 5 V se obtienen 10,05–12,25 mA y menos de 50 mW. Si el LED se cortocircuita, hasta 15,31 mA a 5 V. Verificar tensión bajo carga y corriente permitida antes de conectar la CNC. La entrada puede seguir consumiendo con 12 V ausentes. El retorno es común.
- Q1 [2N7000 onsemi](https://www.onsemi.com/pdf/datasheet/nds7002a-d.pdf), pines 1 S, 2 G, 3 D. Se toman 5 Ω a 10 V y 25 °C como referencia.
- U1 [SFH615A-4](https://www.vishay.com/docs/83433/sfh615a.pdf) pines A, K, E, C. A 10 mA y VCE de 5 V el CTR mínimo de 160 % corresponde a 16 mA. Para conducir en saturación comprobar VCE por separado. R4 de 10 kΩ demanda hasta 1,22 mA. Con VCE de 0,4 V quedan 11,1–11,6 V de mando. A 30 µA de fuga total en apagado la compuerta alcanza unos 0,3 V. Verificar en caliente, al arranque y con PWM abierto.
- [Sanyou SFK-112DM](https://www.sigmaelectronica.net/manuals/SFK-112DM.pdf) bobina 1–2, contactos 3–4 libres. A 20 °C, 160 Ω ±10 %, 12 V y menos de 84 mA. Con 5 Ω y alimentación mínima quedan más de 11 V frente a 9 V de actuación. Disipación estimada de Q1 inferior a 36 mW. D1 recircula corriente y puede demorar la liberación.
- Consumo estimado inferior a 100 mA en régimen a temperatura ambiente. F1 rápido de 250 mA provisional. Faltan corriente de falla disponible, curva y capacidad de corte CC, límites del puerto y ensayos térmicos. El marcado de contactos requiere contraste con el arranque del husillo.

## Cobre y distribución de la Rev F

Se mantuvieron contorno, montaje, bornera, fusible, relé, diodo y Q1. R1 y U1 quedan junto a J1, con R4 junto a la compuerta. La ruta PWM hasta el ánodo del LED pasa de 29,23 a 14,68 mm. La red de compuerta pasa de 58,64 a 41,09 mm. La longitud total de segmentos baja de 234,56 a 171,00 mm, incluyendo la eliminación de un solapamiento. Toda la placa usa B.Cu sin vías.

| Redes | Ancho | Corriente de cálculo en régimen | Longitud sumada |
|---|---:|---:|---:|
| +12V_CNC, COIL_P, COIL_N y GND_CNC | 1,5 mm | 100 mA incluyendo retorno del LED | 115,23 mm |
| PWM_CNC y LED_A | 1 mm | 15,4 mA con LED en corto a 5 V | 14,68 mm |
| GATE | 1 mm | 1,22 mA en régimen, con pulsos de carga al conmutar | 41,09 mm |

Estimación conservadora de caída por pistas, suponiendo cobre de 35 µm y resistividad de cálculo 0,020 Ω·mm²/m. Con R = ρ L / (ancho × espesor), sumar incluso las ramas en paralelo de alimentación y retorno da 0,0439 Ω. A 100 mA son 4,39 mV y 0,439 mW. A 250 mA serían 10,97 mV y 2,74 mW. Con cobre de 18 µm, a 100 mA serían 8,54 mV y 0,854 mW. Para las dos pistas de entrada a 35 µm se estiman 0,129 mV a 15,4 mA. Estas cifras excluyen contactos, fusible, cables y semiconductores. Confirmar espesor y ancho efectivo después del fresado.

La separación configurada de 0,4 mm aplica a baja tensión. Los contactos de K1 quedan sin pistas. Antes de usar tensión de red faltan la evaluación de aislamiento y la coordinación de F1 ante cortocircuito. El dimensionamiento corresponde al mando de la bobina.

Los pads de J1 miden 3,6 mm, los de F1 y K1 4 mm, los de R1, R4 y D1 2,4 mm y los de Q1 y U1 2 mm. Se mantienen los taladros. En los pines de paso 2,54 mm quedan 0,54 mm entre pads. Verificar con la herramienta y el material reales.
