# Revisión técnica de Rev E
Fecha 21/12/2026 — análisis estático y documental, no ensayo físico.

## Cambio de Rev D a Rev E
Se elimina el conector J2; F1.2 pasa a COIL_P, que llega directamente a a la bobina. La decisión presupone parada funcional por PWM bajo (informada por el usuario, aún sin ensayo nuestro) y recuperación sin rearranque. Se pierde el corte independiente de la bobina que permitía J2; la retirada de energía peligrosa debe resolverse mediante un sistema de seguridad independiente, fuera de la PCB. El interruptor manual del spindle se conserva.

## 1. Fuente y señal
La ficha del láser oficial CFL55-33 declara 12 V / 2,5 A, conexión con 12 V, GND y PWM, sin fuente adicional, y la tabla incluye la 3030-PROVer Ultra. El manual Genmitsu del kit de spindle V2 incluye la Ultra, cable A y las tres señales para accesorios, con PWM nominal de 5 V. Esto apoya alimentar una bobina de 75 mA desde el puerto. No establece la capacidad máxima continua para toda revisión de la placa ni la capacidad de fuente del pin PWM; tampoco certifica la secuencia durante el boot. La CNC debe ser la única fuente de este control en uso normal. No inyectar 12 V externos simultáneamente.

## 2. Bobina y driver
Omron G4A-1A-E DC12: R=160 Ω ±10 % a 23 °C, corriente nominal 75 mA, consumo 0,9 W, operación garantizada para el ensayo de fabricante a 70 % de tensión nominal (8,4 V), liberación según condiciones de ficha. A 12 V / 144 Ω, extremo frío por tolerancia a 23 °C, I ≈83,3 mA; a 13,2 V y R mínima, I≈91,7 mA (estimación de sensibilidad, no rango aprobado del puerto ni autorización para aplicar 13,2 V continuamente). El fusible preliminar deja margen de funcionamiento normal; no protege necesariamente a la salida CNC ante cualquier corto: verificar coordinación real. El driver no necesita disipador para esta carga nominal, si se respetan tensión de gate y temperatura admisible.
- R1=1 kΩ, R2=47 kΩ. Vgate = PWM × 47/(47+1). Con salida de 5 V: 4,896 V; a 4,75 V: 4,651 V. Con ambas resistencias al 1 %, peor divisor a 4,75 V ≈4,649 V. Medir directamente G-S, exigir >=4,5 V durante ON.
- Corriente de salida PWM estática 5/48000≈0,104 mA; máximo instantáneo teórico de carga de compuerta 5/1000≈5 mA, verificar capacidad de salida (no especificada). Gate threshold 1–2 V no prueba buen encendido; Infineon especifica 35 mΩ máx. a VGS=4,5 V (condiciones de ficha). A 75 mA, VDS≈2,6 mV y pérdidas I²R≈0,197 mW en condiciones nominales. Medir VDS y temperatura en el prototipo. Si PWM real es 3,3 V o salida colector abierto sin nivel adecuado, **no se aprueba este Q1 en este diseño**; revisar driver.
- R2 descarga la compuerta y evita estado indefinido si se retira la señal (si masa permanece conectada). No detecta cortos internos o PWM alto permanente. R1/R2 1/4 W holgadas a 5 V.
- Q1 VDS máx. 55 V, VGS máx. ±16 V; tab drenador. D1 limita transitorio inductivo. Si se invierte el diode, la conducción al activar puede cortocircuitar la rama; comprobar polaridad y fusible. 
- 1N4007, corriente media de ficha 1 A, tensión inversa repetitiva 1000 V. Inicia recirculación a la corriente de bobina (<0,1 A estimada nominal) y mantiene la tensión de drenador próxima a la alimentación + VF si el cableado es adecuado. El diodo simple demora liberación respecto de otros supresores. Medir el tiempo real, no extrapolar sin prueba (incluyendo inercia del spindle). D1 debe quedar cerca de la bobina, cables cortos. Comprobar transitorios en driver.
- No se instala capacitancia de retención ni filtro intencional: evita una cola adicional de señal. Tampoco protege contra pulsos de arranque o interferencia; mitigar por cableado, medir y revisar si se detectan. No se añade detector PWM porque el requisito acordado es 0/100 %. No usar señal intermedia.

## 3. Relé y potencia
G4A-1A-E DC12: SPST-NO, terminales de carga faston #250, bobina con terminales PCB. Ficha Omron da 20 A/250 VAC resistivos y ensayo de motor a 250 VAC con pico 80 A durante 0,3 s, corte 20 A, cos φ y frecuencia definidos por el ensayo. Esto **no es una garantía universal de 80 A a cualquier duración ni de compatibilidad exacta** con el spindle de 710 W. La estimación 710 W / 110 V = 6,45 A solo es referencia a factor de potencia unidad y 710 W como entrada; no equivale a corriente de placa, arranque o corriente de eje. Confirmar ambas, la frecuencia 50 Hz, los arranques/hora y las condiciones de temperatura. Verificar supresión de arco/EMI apropiada para motor universal y protección de sobrecorriente según medición y recomendación del fabricante. No instalar un snubber arbitrario que permita corriente de fuga o comprometa parada. El relé está discontinuado; verificar genuinidad, estado y exactitud de la variante.
Rigidez dieléctrica bobina-contactos 4500 VAC por 1 min y distancias de ficha 3,2 mm clearance / 6,4 mm creepage internas indicadas. Son datos de ensayo del componente y no distancias universales del montaje; no garantizan el aislamiento de todo el sistema. No usar la PCB fresada para transportar tensión de red. Los contactos NO se muestran gráficamente y se omiten de la red de baja tensión.

## 4. FMEA (modos de fallo y mitigación)
| Situación | Efecto previsto / peligro | Medida |
|---|---|---|
| M5, señal baja, 12 V presentes | Q1 bloquea, K1 libera nominalmente | Medir nivel bajo, caída y tiempo |
| Cable PWM abierto, GND intacto o 12 V ausente | R2 baja gate o no hay energía de bobina | Probar por separado sin motor |
| R1 abierto | No llega señal; R2 baja gate | Revisar continuidad |
| R2 abierto o GND abierto | Gate puede flotar o retornar por caminos imprevistos | No garantía OFF; prueba de fallas en banco |
| PWM alto permanente o glitch de reinicio | K1 puede activar aunque el software esté en paro | Desconexión de seguridad independiente y rearme deliberado; no operar si aparece pulso |
| PWM intermedio / override | Marcha, zumbido, vibración, calentamiento o arco | Prohibir duty distinto de 0/100 y verificar firmware |
| Q1 drenador-source en corto | Bobina sigue energizada mientras estén los 12 V | Se requiere desconexión independiente de potencia |
| D1 abierto | Sobretensión en Q1, posible corto posterior | Verificar continuidad/polaridad; observar flanco |
| D1 en corto o invertido, cable 12 V en corto | Corriente limitada por fuente/fusible; posible daño | F1 coordinado, prueba fuente limitada, prohibir invertir |
| Contactos K1 soldados | Motor puede seguir alimentado aun con bobina desenergizada | Desconexión independiente apropiada, no confiar solo en K1 |
| Pérdida USB/Wi-Fi / sender | GRBL puede conservar marcha o completar buffer | No asumir parada por pérdida de comunicación; definir política y vigilancia |
| Caída de 12 V / recuperación | Posible relé vibrante o rearranque al volver alto | Medir brownout, rearmar deliberadamente sin M3 retenido |
| Cruce accidental 12 V/PWM/GND | Daño a placa o estado inesperado | Verificar pinout real; conectores polarizados/identificados; F1 no cubre todos los errores |
| Viruta metálica, humedad o conexión suelta | Corto, arco, riesgo de choque | Cajas separadas, montaje y protecciones apropiadas; revisión por técnico |

Ni R2, ni diodo, ni fusible, ni un relé NO son una función de seguridad certificada. El botón original puede ser solo entrada de firmware. Debe verificarse cómo extenderlo a un sistema de parada que retire energía peligrosa independientemente de un fallo de firmware/control; el rearme no debe iniciar movimiento. La Rev E no incorpora una entrada de parada independiente: no confiar solamente en PWM, MOSFET o K1. La liberación de contactos no equivale a detención inmediata de la herramienta.

## 5. Fuentes verificadas
- Genmitsu CNC laser CFL55-33: https://www.sainsmart.com/products/cfl55-33 (compatibilidad explícita en tabla; 12 V/2,5 A, sin fuente externa).
- Genmitsu kit spindle V2, manual, páginas PDF 15–16 y 24: https://genmitsu.s3.dualstack.us-east-1.amazonaws.com/GA-SP15V2_SP22V2/Genmitsu_Water_Spindle_Motor_Kit_V2_User_Guide_202602.pdf (modelo, cable y PWM 5 V nominal en especificaciones; $32).
- Guía GRBL SainSmart: https://docs.sainsmart.com/article/9m0rbnw6k1-introduction-to-cnc-for-a-total-novice-tuning-gbrl-settings ($30 y comportamiento PWM).
- Infineon IRLZ44N: https://www.infineon.com/part/IRLZ44N
- Omron G4A: https://components.omron.com/us-en/datasheet_pdf/J056-E1.pdf ; https://components.omron.com/us-en/products/relays/G4A
- Vishay 1N4007: https://www.vishay.com/docs/88503/1n4001.pdf
- Precauciones generales de relés Omron: https://components.omron.com/eu-en/ds_related_pdf/K337-E1.pdf
