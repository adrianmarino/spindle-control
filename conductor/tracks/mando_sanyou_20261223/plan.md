# Plan

## 1. Dimensionamiento

- [~] Entrada directa con R1 de 330 Ω calculada. Confirmar que el PWM admite la carga y entrega el nivel alto previsto.
- [~] Dimensionar resistencias del LED y de compuerta con tolerancias, CTR mínimo y temperatura. Comprobar tensión de compuerta y margen de actuación de la bobina.
- [~] Seleccionar F1 por curva tiempo-corriente y capacidad de corte en CC. Documentar los datos que falten del puerto.

## 2. KiCad y archivos del proyecto

- [~] Crear el esquema completo con cables visibles. Verificar J1 contra el cable real, los cuatro pines del opto, el orden de patas del 2N7000 y los terminales del Sanyou.
- [~] Actualizar PCB, huellas, modelos y rutas. Mantener la red de potencia fuera de las pistas de control y revisar distancias a terminales de potencia.
- [x] Actualizar BOM, compras, verificador de redes y redes esperadas. Ejecutar ERC, DRC y comparación esquema–PCB; revisar cada excepción.
- [x] Regenerar PDF, vistas y reportes. Actualizar README, revisión técnica y validación. Identificar como históricos los materiales Rev E que se conserven.

## 3. Verificación física

- [ ] En banco, sin CNC ni motor, verificar polaridades, bobina y corriente total con fuente de 12 V limitada. Simular PWM con 0 y 5 V; medir corriente de entrada, VGS, caída del MOSFET y tensión de bobina.
- [ ] Ensayar entrada abierta, pérdida y retorno de 12 V, secuencias de alimentación y apagado. Registrar tensión de retorno al pin, liberación del relé y transitorios.
- [ ] Antes de conectar la CNC, revisar resultados y compatibilidad de su puerto. Con el motor desconectado comprobar arranque, M3 al máximo y M5, y prevenir órdenes PWM intermedias.
- [ ] Registrar por separado la aptitud de contactos, cableado, parada y protección del motor. Mantener pendientes los ensayos sin evidencia física.

[Rev F](../../../spindle_control_revE.kicad_pro) · [Resultados y pruebas pendientes](../../../VALIDACION.md) · [Cálculos](../../../REVISION_TECNICA.md)
