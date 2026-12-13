"""Build the last 32 advected grids and then expose them on the remote machines."""
from brillant import ROOT,generate
from pathlib import Path
import json
plan={str(i):[round(1309+i*.29216+.00472*i*i,5),.112] for i in range(1,33)}
(ROOT/'farm'/'EF13.json').write_text(json.dumps(plan))
folder=ROOT/'geometry'/'llum5'
folder.mkdir(exist_ok=True,parents=True)
for j,(v,shutter) in plan.items():
    final=folder/('guia_%04d.vdb'%int(j))
    if final.is_file(): continue
    generate(v,folder,dx=.302)
    src=folder/('fum_%04d.vdb'%v)
    src.replace(final)
