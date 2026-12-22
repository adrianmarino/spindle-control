from pathlib import Path
from xml.etree import ElementTree as ET
root=ET.parse(Path(__file__).with_name('revE.xml')).getroot()
expect={
 '+12V_CNC':{('J1','1'),('F1','1')},
 'PWM_CNC':{('J1','2'),('R1','1')},
 'GND_CNC':{('J1','3'),('Q1','3'),('R2','2')},
 'GATE':{('R1','2'),('Q1','1'),('R2','1')},
 'COIL_P':{('F1','2'),('D1','1'),('K1','1')},
 'COIL_N':{('Q1','2'),('D1','2'),('K1','2')},
}
actual={}
for net in root.findall('./nets/net'):
 name=net.get('name').lstrip('/')
 pins={(n.get('ref'),n.get('pin')) for n in net.findall('node')}
 # KiCad emits individual unconnected nets for the two intentional no-connect contacts.
 if name.startswith('unconnected-'):
  assert pins in ({('K1','3')},{('K1','4')}), (name,pins)
  continue
 actual[name]=pins
assert actual==expect, (actual,expect)
for n,pins in sorted(actual.items()):print(f'{n}: '+', '.join(f'{r}.{p}' for r,p in sorted(pins)))
components={c.get('ref'):c for c in root.findall('./components/comp')}
assert set(components)=={'J1','F1','R1','R2','Q1','D1','K1'}, set(components)
assert components['K1'].findtext('footprint') == 'Relay_G4A:G4A-1A-E_DC12'
assert components['D1'].findtext('footprint') == 'Diode_THT:D_DO-41_SOD81_P10.16mm_Horizontal'
print('OK: 6 redes funcionales exactas; contactos de potencia fuera de la red de control.')
