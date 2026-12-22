# Relé Omron G4A-1A-E DC12 · biblioteca KiCad

Huella y modelo 3D personalizados para el relé con dos terminales Faston superiores. **No corresponde a la variante G4A-1A-PE** (sin los Faston). La biblioteca se entrega separada del proyecto de control anterior, que no fue modificado.

## Contenido
- `Relay_G4A.pretty/G4A-1A-E_DC12.kicad_mod`: huella de cuatro pads THT.
- `Relay_G4A.3dshapes/G4A-1A-E_DC12.step`: modelo 3D con colores, asociado a la huella.
- `Relay_G4A.3dshapes/G4A-1A-E_DC12.stl`: la misma geometría triangulada en milímetros, sin color. STL destinado a consulta visual/mecánica; STEP es el formato que se utiliza dentro de KiCad.
- `Relay_G4A.kicad_sym`: símbolo opcional cuyos números coinciden con los pads físicos.
- `VISTA_3D.png` y `VISTA_INFERIOR.png`: render real de KiCad sobre una placa de prueba sin circuito.

## Instalar en un proyecto
1. Copiar las carpetas `Relay_G4A.pretty` y `Relay_G4A.3dshapes` y el archivo `Relay_G4A.kicad_sym` junto al archivo `.kicad_pro` del proyecto.
2. Desde KiCad, Preferencias → Administrar bibliotecas de huellas → pestaña de bibliotecas específicas del proyecto. Añadir la carpeta `Relay_G4A.pretty` con el alias `Relay_G4A`.
3. En Preferencias → Administrar bibliotecas de símbolos, agregar `Relay_G4A.kicad_sym` con el alias `Relay_G4A` (si se utilizará el símbolo nuevo).
4. Asignar `Relay_G4A:G4A-1A-E_DC12`. En Propiedades de huella → Modelos 3D, el archivo apunta a `${KIPRJMOD}/Relay_G4A.3dshapes/G4A-1A-E_DC12.step`. No cambiar offset, escala ni rotación. Si se instala en otro directorio, ajustar la ruta del modelo.
5. Abrir el visor 3D. El cuerpo y los Faston deben aparecer alineados; los cuatro pines inferiores deben coincidir con los taladros.

## Geometría y numeración

Origen: centro de referencia de la carcasa según el plano del fabricante. Vista superior, X positiva a la derecha, Y positiva hacia abajo (KiCad). Se ha reflejado horizontalmente la vista inferior del datasheet. No se ha supuesto simetría para los pines de bobina.

| Pad | Función | X (mm) | Y (mm) | Taladro (mm) |
|---|---|---:|---:|---:|
| 1 | Bobina | +12,00 | +5,75 | Ø1,8 |
| 2 | Bobina | −10,00 | +5,75 | Ø1,8 |
| 3 | Contacto NA / Faston 3 | −13,80 | −6,25 | Ø1,8 |
| 4 | Contacto NA / Faston 4 | +13,80 | −6,25 | Ø1,8 |

Distancia horizontal 1–2: 22 mm; 3–4: 27,6 mm; separación vertical entre las filas: 12 mm. El pad 1 es cuadrado únicamente como referencia de orientación; la bobina no tiene polaridad intrínseca. El diámetro de cobre 3 mm es una decisión de diseño de esta biblioteca y no una recomendación de corriente de la ficha. El anillo anular nominal es 0,6 mm; la tolerancia y fabricación reales deben verificarse. El fabricante especifica agujeros Ø1,8 +0,1/0 mm.

Cuerpo máximo según ficha: 30,5 × 16 × 23,5 mm. Modelo 3D nominal: 30,1 × 15,7 × 23,3 mm, desde el plano de montaje hasta la parte superior de la carcasa; lengüetas superiores de aproximadamente 10 mm sobre la carcasa, pines inferiores 3,5 mm debajo del plano de montaje. Envolvente nominal con terminales: 30,1 × 15,7 × 36,8 mm. Los pequeños rasgos plásticos, orificios de las lengüetas y posiciones X/Y de las lengüetas son aproximaciones visuales basadas en el plano; no constituyen medición de una pieza física ni modelo CAD oficial. Usar el máximo dimensional y medidas físicas para cerramientos.

## Compatibilidad con la Rev E del proyecto spindle
La Rev E empleaba K1 externo y numeración lógica A1, A2, 13, 14. Para utilizar este footprint en un diseño nuevo hay que usar el símbolo incluido, o modificar los números de pin del símbolo anterior: A1→1, A2→2, 13→3, 14→4. No asignar directamente esta huella al símbolo antiguo sin actualizar esa correspondencia. El circuito original no está modificado.
Los pads 3 y 4 inferiores están unidos internamente a los respectivos Faston superiores y pueden adquirir tensión de red incluso si no se conectan pistas de potencia. Esta huella describe la geometría del componente; no valida un montaje sobre una PCB casera, el aislamiento ni la seguridad del spindle. Se mantiene la recomendación de montar el relé externo a la PCB de baja tensión, con contactos y terminales inferiores de potencia protegidos. No energizar un prototipo hasta validar distancias, protecciones, montaje y parada independiente con personal calificado.

## Referencias
- Omron, G4A, J056-E1, página 2: https://components.omron.com/us-en/datasheet_pdf/J056-E1.pdf
- Omron, CSM_G4A_DS_J_1_11, página 2 (copia de la ficha en japonés): https://akizukidenshi.com/goodsaffix/G4A.pdf
- KiCad 10, formatos de modelos 3D: https://docs.kicad.org/10.0/en/getting_started_in_kicad/getting_started_in_kicad.html

## Verificación realizada
KiCad 10.0.8 cargó la huella y el símbolo; se contrastaron programáticamente los 4 pads y los taladros contra las coordenadas anteriores. El visor 3D generó las dos vistas incluidas y todos los terminales se ven centrados en sus agujeros. La exportación STEP desde KiCad funcionó; se reimportó el STEP generado del componente y se verificaron dimensiones. STL binario de 3196 triángulos, escala en mm. DRC de placa de prueba vacía: 0 violaciones; esto no valida el diseño eléctrico de una placa de potencia. No se ha probado con un relé real ni otras versiones de KiCad. Antes de fabricar, contrastar el patrón 1:1 con el componente físico.
