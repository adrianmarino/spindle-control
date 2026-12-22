# Control ON/OFF del spindle · Genmitsu 3030 PROVer Ultra
**Revisión E — prototipo de baja tensión, 21/12/2026**

## Objetivo
Encender y apagar por G-code el spindle externo de 710 W, de 100–130 V AC indicado en la etiqueta comunicada por el usuario. La velocidad sigue siendo manual. Esta revisión reemplaza el optoacoplador, filtro, comparador, trimmer y fuente externa de Rev B con un MOSFET, dos resistencias, un diodo y un relé. Rev E elimina J2 de Rev D: F1 alimenta directamente COIL_P. Se conserva la protección de rama. El usuario indica que la parada de emergencia original desactiva el PWM; se requiere comprobarlo en la unidad real junto con el rearme seguro.

**No es una instalación de red lista para fabricar.** El proyecto contiene un esquema y una PCB de control ruteada en KiCad. Queda pendiente el circuito de potencia homologado. La parte AC y el circuito de seguridad requieren diseño y comprobación local por un profesional capacitado. No conectar a 110 V mientras los puntos pendientes de VALIDACION.md no estén cerrados.

## Abrir el proyecto
Extraer toda la carpeta. Abrir `spindle_control_revE.kicad_pro` y luego el Editor de esquemas, o abrir directamente `spindle_control_revE.kicad_sch`. Se ha comprobado con KiCad 10.0.8; los archivos se escribieron en formato de esquemas de KiCad 9 (20250114). No se ha probado con otras versiones. La biblioteca local Spindle_RevE y sym-lib-table deben permanecer al lado del esquema. El PDF permite consultarlo sin KiCad.
- BOM.csv: lista de materiales y alcance.
- REVISION_TECNICA.md: cálculos, modos de fallo, referencias y decisiones.
- VALIDACION.md: pruebas pendientes, criterios de aceptación y límites.
- ERC.txt y revE.xml: informes reales de KiCad.
- verificar_redes.py: comparación automática de las redes del esquema con la topología esperada.
- video/: explicación narrada y guion.

## Conexiones de baja tensión
| Conector propio | Pin | Señal |
|---|---:|---|
| J1 | 1 | +12V_CNC |
| J1 | 2 | PWM_CNC |
| J1 | 3 | GND_CNC |

**Estos números son los de nuestra bornera, NO el pinout físico del puerto de la Genmitsu.** Identificar cables con documentación de la revisión real y medición de baja tensión. No intercambiar el +12 V con PWM. El positivo de la bobina conecta directamente con la salida de F1. El interruptor manual del spindle se conserva. La función de seguridad independiente debe resolverse fuera de este control.

K1 usa Relay_G4A:G4A-1A-E_DC12. El pin 1 comparte COIL_P con el cátodo de D1. El pin 2 comparte COIL_N con el ánodo de D1. Colocar D1 en la PCB junto a la bobina, con la raya hacia COIL_P. Los pads 3 y 4 corresponden a los Faston y quedan sin pistas. La PCB está ruteada y requiere revisión de aislamiento. No conectar a la red.

## Comandos y límites
Consultar `$$` y `$I` antes de cambiar nada. Verificar que el modo spindle sea el requerido por la revisión (el manual del accesorio Genmitsu indica $32=0) y leer $30. Con máquina sin motor:
- `M5`: PWM 0 %, Q1 apagado, K1 liberado.
- `M3 S12000`: ejemplo **solo si $30=12000** y el firmware realmente entrega PWM 100 %. Usar el valor real de $30.
- Impedir comandos S intermedios, M4 no validado, override de velocidad y cambios de configuración que reduzcan el ciclo útil. No modificar $30=$31 para forzar un modo binario sin verificar S0 y M5.
- El control directo no detecta un PWM arbitrariamente pequeño: un PWM intermedio puede accionar, vibrar o dejar activado el relé; el circuito tampoco detecta una salida atrapada alta.
- La parada de emergencia debe actuar independientemente de este control funcional y el desbloqueo no debe provocar rearranque. El relé no frena el spindle: la herramienta puede seguir girando.

## Montaje
Usar componentes genuinos; comprobar Q1 IRLZ44N pin 1 G, 2 D, 3 S (TO-220) y pestaña D con el fabricante del ejemplar. R1/R2 1 %, 1/4 W; resistencias y MOSFET próximos; retorno corto, sin bucle de alta corriente por el pin PWM. F1 250 mA rápido es un **valor inicial**, no una protección coordinada todavía; elegir fusible y portafusible DC según fuente, cable, temperatura y corriente de cortocircuito. La bornera no es el conector OEM.

Separar zona de potencia de la PCB de control. K1 tiene Faston de potencia y terminales de bobina para PCB; requiere soporte adecuado con sujeción mecánica, aislamiento y alivio de tensión, preferiblemente en una sección cerrada separada. No soldar/adaptar los Faston como pistas de 110 V. Utilizar terminales aislados, chasis adecuado, separación según norma y condiciones reales (incluida viruta metálica), fusibles/disyuntor, conductor de protección cuando corresponda y protección de motor apropiada. Una fuente de 110 V a partir de un autotransformador puede NO estar aislada de la red. No unir ningún conductor de red a GND_CNC. No omitir un medio independiente de desconexión. No probar sobre una protoboard ni una placa casera con 110/220 V.

## Estado
Verificación documental y de conectividad completadas. Pruebas físicas de la CNC, relé exacto, fuente, transitorios, compatibilidad 50 Hz, E-stop, motor y protección AC pendientes. El relé G4A-1A-E se discontinuó en marzo de 2026: adquirir solo genuino de stock y comprobar modelo 12 V DC y contactos. La selección definitiva de potencia queda condicionada a la carga real.

## PCB de control

Placa de 66 × 34 mm con cuatro esquinas R4 concéntricas con los agujeros M3, pistas solo en B.Cu, sin vías ni puentes. Cuatro agujeros M3 sin metalizar de 3,2 mm a 4 mm de cada borde, separados 58 × 26 mm entre centros. Las pistas miden de 2 a 3 mm y la separación mínima configurada es 0,5 mm. Los pads pasantes mantienen sus anillos en ambas caras. Consultar DRC.txt para la revisión de conectividad. Verificar las dimensiones del montaje antes de fabricar.
