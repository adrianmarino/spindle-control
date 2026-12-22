# Control ON/OFF para spindle · Genmitsu 3030 PROVer Ultra

**Revisión E · prototipo de control de baja tensión · 21/12/2026**

Este repositorio contiene el diseño en KiCad de un control que conmuta la bobina de un relé desde la señal PWM de la CNC. Está pensado para ordenar el encendido y apagado del spindle por G-code; **no controla su velocidad**.

### CNC de referencia

El circuito está pensado para la Genmitsu 3030 PROVer Ultra.

[![Genmitsu 3030 PROVer Ultra](https://m.media-amazon.com/images/S/aplus-media-library-service-media/997baeee-8207-4240-9951-cf838b7c8dc9.__CR0%2C0%2C1464%2C600_PT0_SX1464_V1___.jpg)](https://manuals.plus/asin/B0G4DXP9N3)

**Diseño en desarrollo.** El prototipo aún no está terminado y quedan [pruebas de validación pendientes](VALIDACION.md).

## Vistas de KiCad

Cada imagen se puede abrir en tamaño completo.

### Esquema eléctrico

[![Esquema del control PWM, el MOSFET y la bobina del relé](docs/kicad/esquema.png)](docs/kicad/esquema.png)

[Consultar el esquema en PDF](esquematico.pdf)

### PCB y vista 3D

| Pistas de cobre inferior (B.Cu) | Modelo 3D con componentes |
|:---:|:---:|
| [![Pistas y perforaciones de la placa, vistas desde arriba](docs/kicad/pcb.png)](docs/kicad/pcb.png) | [![Vista 3D de la bornera, el fusible, el MOSFET y el relé](docs/kicad/pcb-3d.png)](docs/kicad/pcb-3d.png) |

## Estado del proyecto

- Esquema y PCB de control dibujados en KiCad; la PCB está ruteada.
- ERC de KiCad: 0 errores y 0 advertencias con las reglas predeterminadas. DRC: 0 violaciones y 0 pads sin conectar. Estos resultados verifican el diseño CAD, no la seguridad ni el funcionamiento físico.
- La comparación de conectividad de las seis redes funcionales está documentada en [VERIFICACION_REDES.txt](VERIFICACION_REDES.txt).
- No se han validado en hardware la CNC, el PWM, el relé, la fuente, el motor, la parada de emergencia ni la etapa de potencia.
- F1 de 250 mA es provisional. La selección del fusible, el relé y las protecciones depende de la carga real.
- El Omron G4A-1A-E DC12 figura como discontinuado en marzo de 2026. Se necesita confirmar disponibilidad, autenticidad y compatibilidad del componente antes de continuar.

## Contenido

| Archivo o carpeta | Descripción |
|---|---|
| `spindle_control_revE.kicad_pro` | Proyecto KiCad |
| `spindle_control_revE.kicad_sch` | Esquema eléctrico |
| `spindle_control_revE.kicad_pcb` | Diseño de PCB |
| `esquematico.pdf` | Esquema para consulta sin KiCad |
| `PCB_3D.png`, `PCB_B_Cu.png` | Vistas de la PCB |
| `BOM.csv` | Lista de materiales, con elementos pendientes de validar |
| `REVISION_TECNICA.md` | Cálculos, decisiones y modos de fallo considerados |
| `VALIDACION.md` | Plan y comprobaciones pendientes antes de conectar cargas |
| `ERC.txt`, `DRC.txt` | Informes de KiCad |
| `verificar_redes.py`, `expected.json`, `revE.xml` | Archivos para la comprobación de conectividad |
| `Omron_G4A_KiCad/` | Biblioteca, modelos 3D y documentación del relé |
| `Modelos_3D/` | Modelos 3D de componentes |
| `video/` | Video, guion y capítulos explicativos |

## Abrir en KiCad

1. Descarga o clona el repositorio completo; conserva juntos los archivos del proyecto y las bibliotecas locales.
2. Abre `spindle_control_revE.kicad_pro` en KiCad. También puedes abrir `spindle_control_revE.kicad_sch` para consultar directamente el esquema.
3. El proyecto se verificó con KiCad 10.0.8. Los archivos de esquema se guardaron en formato KiCad 9 (20250114); no se ha comprobado su apertura en otras versiones.

## Interfaz de baja tensión

J1 es la bornera definida por este diseño. **Su numeración no describe el pinout físico del puerto de la Genmitsu.** Identifica el conector y verifica las señales en la revisión real de la máquina antes de conectar nada.

| Pin J1 | Señal |
|---:|---|
| 1 | `+12V_CNC` |
| 2 | `PWM_CNC` |
| 3 | `GND_CNC` |

No intercambies `+12V_CNC` y `PWM_CNC`. No conectes ningún conductor de red a `GND_CNC`. La capacidad del puerto de 12 V y los niveles y estados del PWM deben medirse y confirmarse antes de usar la placa.

En Rev E, F1 alimenta directamente `COIL_P`; no hay J2. Q1 conmuta el retorno de la bobina. D1 va en paralelo con la bobina, con el cátodo (lado de la raya) en `COIL_P` y el ánodo en `COIL_N`. Los Faston de K1 son contactos de potencia y quedan fuera de las pistas de control de la PCB. Esto no valida su aislamiento ni el montaje de la etapa de potencia.

## Uso previsto y comandos

Antes de cambiar parámetros, registra `$I`, `$$` y `$N`, y confirma el firmware y la revisión de la CNC. El manual del accesorio Genmitsu indica `$32=0`; verifica que ese ajuste corresponda a tu equipo. Consulta también `$30` y usa el valor real configurado.

- `M5` debe dejar el PWM bajo, Q1 apagado y K1 liberado; hay que comprobarlo en la CNC real.
- `M3 S<valor de $30>` es un ejemplo de orden de marcha a plena escala, solo si las mediciones confirman que produce PWM alto estable y el modo de spindle es el correcto.
- No uses valores S intermedios, `M4`, override de velocidad ni cambios de `$30`/`$31` para operar el prototipo: esos casos no están validados.

El circuito no detecta por sí solo un PWM pequeño o una salida atascada en alto. Un PWM intermedio puede activar el relé, hacerlo vibrar o mantenerlo activado. La parada de emergencia debe retirar energía mediante una función independiente, y el restablecimiento no debe causar un rearranque automático. El relé no frena el spindle; la herramienta puede seguir girando después de quitar la orden.

## PCB y montaje

La PCB mide 66 × 34 mm, tiene cuatro agujeros M3 sin metalizar y pistas solo en B.Cu. Consulta `DRC.txt` y verifica las dimensiones y el montaje físico antes de fabricar.

La BOM propone Q1 IRLZ44N en TO-220, R1 de 1 kΩ, R2 de 47 kΩ, D1 1N4007, K1 Omron G4A-1A-E DC12 y F1 provisional de 250 mA. Verifica la ficha del componente adquirido, su orientación y su encapsulado. El fusible requiere coordinación con la fuente, el cableado y la capacidad de corte en DC.

Mantén la zona de potencia separada del control. Los terminales Faston de K1 necesitan soporte mecánico, aislamiento, protección contra contacto y alivio de tensión adecuados; no se deben adaptar como pistas de red sobre esta PCB. Un transformador/autotransformador de 110 V puede no aislar de la red. Las protecciones, el conductor de protección cuando corresponda, el cerramiento y la desconexión de emergencia deben diseñarse para la instalación real.

## Documentación

- [Revisión técnica](REVISION_TECNICA.md): fundamentos y decisiones del diseño.
- [Plan de validación](VALIDACION.md): verificaciones de CNC, banco de baja tensión y etapa de potencia.
- [Biblioteca del relé](Omron_G4A_KiCad/LEEME.md): huella, numeración, modelos y límites de uso.
