# Plan de validación antes de conexión al spindle

## Verificación ya ejecutada
- KiCad CLI 10.0.8: ERC 0 errores y 0 advertencias (reglas predeterminadas).
- Exportación PDF y netlist XML completada.
- Comparación independiente de cada conjunto de pines por red, comprobando que la potencia del relé quede fuera de la PCB. Consultar resultado VERIFICACION_REDES.txt.
- Revisión de cálculos estáticos y datasheets. No es una simulación SPICE de un relé ni una prueba de hardware.
- No hay ensayo de la unidad física ni validación del circuito de seguridad, motor o transistor real.

## A — Identificación de la CNC (motor desconectado de la red)
[ ] Fotografiar placa/revisión, identificar conector y cable exacto. Confirmar +12 V, GND, PWM con medición de baja tensión, sin cortocircuitar pines.
[ ] Comprobar capacidad continua del +12 V y límites de PWM con fabricante. Confirmar estabilidad de 12 V con carga de bobina nominal y movimiento de ejes. No usar carga si no se confirma el límite del puerto.
[ ] Registrar $I, $$, $N, firmware y versión. Confirmar $30 y modo $32 según manual. Verificar sin alterar parámetros desconocidos.
[ ] Con osciloscopio de baja tensión y masa correcta medir PWM en M5 y M3 S<valor $30>, niveles y duty: M5 bajo estable (objetivo <=0,3 V), M3 alto estable, 100 % sin pulsos ni modulación; no inferir duty por multímetro.
[ ] Observar arranque, reset, S0, cancelación, alarma y retorno de alimentación. Si en algún estado no previsto se genera pulso alto, no se acepta Rev E tal como está.

## B — Circuito en banco aislado del motor
[ ] Usar fuente regulada 12 V limitada a corriente apropiada (comenzar cerca de 100 mA para la rama de bobina), generador/salida lógica 0/5 V compatible, sin conectarla simultáneamente a CNC. Nada de red en el banco de control.
[ ] Verificar continuidad y no cortos antes de energizar: Q1 G-D-S y tab drain, R1/R2, D1 raya al +, relé genuino DC12 (bobina 160 Ω nominal ±10 % a 23 °C), F1.
[ ] Verificar continuidad desde F1.2 a K1.1; no existe J2. Con PWM bajo, la bobina no debe energizarse aunque estén presentes los 12 V.
[ ] Usar carga/medición de continuidad de muy baja tensión para observar contactos NO. Medir corriente de rama (~75 mA nominal), voltaje de bobina, VGS alto >=4,5 V y bajo <=0,3 V; verificar relé estable y liberación completa. VDS bajo, medir temperatura.
[ ] Medir con osciloscopio VDS al liberar; mantener amplio margen respecto del límite absoluto de 55 V. Objetivo conservador de banco <30 V, no debe haber oscilaciones peligrosas. Verificar tiempo de liberación real con el diodo; registrar máximos.
[ ] Simular sólo en baja tensión pérdida de PWM, pérdida de alimentación/recuperación y ciclo repetido. No provocar cortos en puerto CNC. F1 debe coordinarse con la fuente/cableado según ficha y medición segura.
[ ] Confirmar, con motor desconectado, que valores S intermedios y override no se usen en producción. Probar en banco qué ocurre con ellos (sin motor, carga ficticia), no aceptarlos como estados de marcha.

## C — Pruebas de la CNC + control de bobina, sin motor
[ ] Repetir A/B alimentando desde CNC, sin red en K1.
[ ] Series de M3 S=$30 / M5, reset, encendido, desconexión de control, alarmas y parada original, registrar todos. Algunas pausas o pérdida de comunicación pueden mantener la marcha por diseño: no las considerar función de seguridad.
[ ] Confirmar que la parada de emergencia original interrumpe funcionalmente el PWM, con medida real; además, validar una retirada de energía independiente que no dependa sólo de PWM/firmware. La eliminación de J2 no constituye validación de esa función.
[ ] Resetear E-stop, volver alimentación, restaurar USB/Wi-Fi: no debe acoplarse automáticamente el motor. Requiere rearme deliberado y nueva orden de marcha. Si PWM queda alto, el diseño de seguridad debe bloquear el rearranque.

## D — Etapa de potencia y seguridad (personal calificado)
[ ] Confirmar etiqueta completa spindle: tensión, corriente nominal, frecuencia 50 Hz, clase de aislamiento y fabricante. Seleccionar protecciones y transformador sobre datos reales; transformador no cambia Hz.
[ ] Medir/confirmar corriente de arranque, duración, régimen de uso y temperatura; comparar con límites de relé y protección de circuito. Confirmar que el relé estándar no se utiliza fuera de sus límites de conmutación.
[ ] Dimensionar desconexión de energía, E-stop, inhibición de rearranque, protección contra fallo de contactos, toma de tierra/chasis y protección contra sobrecorriente; evaluar tiempos de parada real e inercia.
[ ] Revisar montaje fuera de PCB, terminales Faston aislados, cableado, envolvente, distancias, fijación, ausencia de acceso a partes energizadas y coexistencia de viruta metálica.
[ ] Probar funcionalmente primero con equipo y carga de ensayo apropiados, y sólo después con spindle, bajo procedimientos seguros del profesional.

**Resultado:** no liberar este proyecto para servicio de 110 V con casillas pendientes que afecten seguridad o compatibilidad.
