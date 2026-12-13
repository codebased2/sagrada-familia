"""Execute the smoke simulation for every projection time of the long shot."""
from brillant import ROOT,generate
from pathlib import Path
import json
plan=json.loads((ROOT/'farm'/'DE13.json').read_text())
folder=ROOT/'geometry'/'llum4'
folder.mkdir(exist_ok=True,parents=True)
for j,(v,shutter) in plan.items():
    if v<1292.31:continue
    final=folder/('guia_%04d.vdb'%int(j))
    if final.is_file(): continue
    generate(v,folder,dx=.302)
    src=folder/('fum_%04d.vdb'%v)
    src.replace(final)

