"""Comparar el esquema actual con el mapa de conexiones de la Rev F."""
import json
from pathlib import Path
import subprocess
from xml.etree import ElementTree

folder = Path(__file__).resolve().parent
subprocess.run(
    ["kicad-cli", "sch", "export", "netlist", "--format", "kicadxml",
     "-o", "revE.xml", "spindle_control_revE.kicad_sch"],
    cwd=folder, check=True,
)
expected = json.loads((folder / "expected.json").read_text())
actual = {}
unused = []
for net in ElementTree.parse(folder / "revE.xml").findall("./nets/net"):
    name = net.attrib["name"].lstrip("/")
    pins = sorted(f"{p.attrib['ref']}.{p.attrib['pin']}" for p in net.findall("node"))
    if name.startswith("unconnected-"):
        unused.append(pins)
    else:
        actual[name] = pins

if sorted(unused) != [["K1.3"], ["K1.4"]]:
    raise SystemExit(f"Terminales libres inesperados {unused}")
for name in sorted(actual.keys() | expected.keys()):
    if actual.get(name) != sorted(expected.get(name, [])):
        raise SystemExit(f"{name} esperaba {expected.get(name)}, encontré {actual.get(name)}")
    print(name, *actual[name])
print("Conectividad conforme. K1.3 y K1.4 libres.")
