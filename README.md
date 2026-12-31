# Control ON/OFF para spindle · Genmitsu 3030 PROVer Ultra

## Rev F · Prototipo para banco

[Abrir KiCad](spindle_control_revE.kicad_pro) · [Esquema PDF](esquematico.pdf) · [Vista 3D](docs/kicad/pcb-3d.png) · [Cobre PDF](cobre.pdf) · [Serigrafía PDF](serigrafia.pdf) · [Lista de materiales](BOM.csv) · [Compras](LISTA_DE_COMPRAS.md)

El PWM alimenta el LED del SFH615A-4 por R1 de 330 Ω. Se presuponen 5 V bajo una carga de unos 11,5 mA. La capacidad del puerto sigue pendiente de confirmación. La salida del opto carga la compuerta de Q1, que activa el Sanyou SFK-112DM. Con la señal abierta, R4 descarga la compuerta. D1 limita el pico de la bobina. La placa de 66 × 34 mm con esquinas de radio 4 mm y cuatro agujeros M3 usa pistas inferiores y masa común. Pendientes la verificación mecánica y las pruebas eléctricas. [Cálculos](REVISION_TECNICA.md) · [Ensayos](VALIDACION.md)

![Relé, bornera y fusible](docs/kicad/pcb-3d.png)

El [modelo STEP del Sanyou](Modelos_3D/SFK-112DM.step) se reconstruyó según el [plano de la serie SFK, página 2](https://www.makerhero.com/wp-content/uploads/2025/12/SFK-112DM-Datasheet.pdf#page=2). El acabado, chaflanes y perforaciones de los Faston son aproximados. Los STL se pueden consultar por separado para el [relé](Modelos_3D/SFK-112DM.stl), la [bornera J1 de paso 5 mm](Modelos_3D/Bornera_J1.stl) y el [cartucho de fusible](Modelos_3D/Fusible_5x20.stl).

Abrí el proyecto KiCad desde el archivo enlazado arriba. El nombre del archivo conserva la designación anterior. Los archivos del video y la biblioteca Omron son material histórico.

## Interfaz de baja tensión

[J1](Modelos_3D/Bornera_J1.step) usa paso de 5 mm, taladros de 1,6 mm y pads de 3,6 mm. El cuerpo mide 15,5 × 7,6 × 10 mm y los pines cuadrados de 0,9 mm sobresalen 3,76 mm. La fila se modeló centrada. El paso es una decisión de diseño y el detalle de los tornillos y entradas es ilustrativo.

J1 es la bornera definida por este diseño. **Su numeración no describe el pinout físico del puerto de la Genmitsu.** Identifica el conector y verifica las señales en la revisión real de la máquina antes de conectar nada.

| Pin J1 | Señal |
|---:|---|
| 1 | `+12V_CNC` |
| 2 | `PWM_CNC` |
| 3 | `GND_CNC` |

No intercambies `+12V_CNC` y `PWM_CNC`. No conectes ningún conductor de red a `GND_CNC`. La capacidad del puerto de 12 V y los niveles y estados del PWM deben medirse y confirmarse antes de usar la placa.

En Rev F, F1 alimenta directamente `COIL_P`; no hay J2. Q1 conmuta el retorno de la bobina. D1 va en paralelo con la bobina, con el cátodo (lado de la raya) en `COIL_P` y el ánodo en `COIL_N`. Los Faston de K1 son contactos de potencia y quedan fuera de las pistas de control de la PCB. Esto no valida su aislamiento ni el montaje de la etapa de potencia.

## Uso previsto y comandos

Antes de cambiar parámetros, registra `$I`, `$$` y `$N`, y confirma el firmware y la revisión de la CNC. El manual del accesorio Genmitsu indica `$32=0`; verifica que ese ajuste corresponda a tu equipo. Consulta también `$30` y usa el valor real configurado.

- `M5` debe dejar el PWM bajo, Q1 apagado y K1 liberado; hay que comprobarlo en la CNC real.
- `M3 S<valor de $30>` es un ejemplo de orden de marcha a plena escala, solo si las mediciones confirman que produce PWM alto estable y el modo de spindle es el correcto.
- No uses valores S intermedios, `M4`, override de velocidad ni cambios de `$30`/`$31` para operar el prototipo: esos casos no están validados.

El circuito no detecta por sí solo un PWM pequeño o una salida atascada en alto. Un PWM intermedio puede activar el relé, hacerlo vibrar o mantenerlo activado. La parada de emergencia debe retirar energía mediante una función independiente, y el restablecimiento no debe causar un rearranque automático. El relé no frena el spindle; la herramienta puede seguir girando después de quitar la orden.


Mantén la zona de potencia separada del control. Los terminales Faston de K1 necesitan soporte mecánico, aislamiento, protección contra contacto y alivio de tensión adecuados; no se deben adaptar como pistas de red sobre esta PCB. Un transformador/autotransformador de 110 V puede no aislar de la red. Las protecciones, el conductor de protección cuando corresponda, el cerramiento y la desconexión de emergencia deben diseñarse para la instalación real.


## Esquema

![Esquema Rev F con optoacoplador, MOSFET y relé Sanyou](docs/kicad/esquema.png)

## Placa y cobre

![Vista 3D de la PCB Rev F con relé, bornera y fusible](docs/kicad/pcb-3d.png)

![Ruteo de cobre inferior de la PCB Rev F](docs/kicad/pcb.png)

![Serigrafía superior con nombres, referencias y orientación de componentes](docs/kicad/serigrafia.png)

Las pistas de alimentación y retorno miden 1,5 mm y las de señal 1 mm. [Cálculos de caída y distribución](REVISION_TECNICA.md#cobre-y-distribución-de-la-rev-f).
