# Estado de validación

KiCad 10.0.9 · [ERC](ERC.txt), [DRC con paridad](DRC.txt) y [mapa de redes](VERIFICACION_REDES.txt). Para regenerar desde la raíz ejecutar

```sh
kicad-cli sch erc -o ERC.txt spindle_control_revE.kicad_sch
kicad-cli pcb drc --schematic-parity -o DRC.txt spindle_control_revE.kicad_pcb
python3 verificar_redes.py > VERIFICACION_REDES.txt
```

## Pendiente de ensayo

Registrar fecha, temperatura, revisión de placa y controladora, instrumentos y lecturas en cada paso.

1. Desconectar CNC, husillo y red. Con la placa sin alimentación comprobar J1 y orientación de U1, Q1 y D1. Antes del montaje verificar 144–176 Ω en K1 a 20 °C. Patrón provisional con taladros de 1,8 mm y separaciones 22 y 27,6 mm entre pares, 12 mm entre filas. Confirmar orientación, posición y diámetro en la pieza. El STEP incluye los Faston. Cotejar sus posiciones y altura con el relé físico. Se conservaron los ocho segmentos y arcos del contorno y las coordenadas y diámetros de H1–H4, J1, F1, K1 y D1.
2. Usar fuente de banco de 12 V limitada a 120 mA. Dejar J1.2 abierto. Medir su tensión respecto de J1.3, VGS de Q1 y estado de K1. Esperar cerca de cero y relé abierto. Cortar ante retorno inesperado o limitación de corriente.
3. Simular con fuente de banco separada del puerto PWM señales de 0 y 5 V continuos con masa común. Medir caída en R1 y dividir por la resistencia medida de R1 (nominal 330 Ω) para obtener la corriente sostenida. Registrar VGS de Q1, tensión de bobina y consumo. Esperar unos 10–12 V de compuerta en Q1 al activar y liberación al quitar la orden.
4. Observar con osciloscopio PWM, compuerta y drenador al conectar, apagar, abrir la señal y recuperar 12 V. Una orden alta retenida puede rearrancar el relé. Resolver rearme y parada independiente antes de conectar potencia.
5. Comparar carga y retorno con límites documentados del puerto antes de usar la CNC. Con el motor desconectado verificar arranque, M3 al máximo configurado y M5. Evitar PWM intermedio. Validar por separado corriente de arranque, aislamiento, protecciones y corte del motor. Los pads 3 y 4 podrían quedar a tensión de red por los Faston aunque no tengan pistas.
