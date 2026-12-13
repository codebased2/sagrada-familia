"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "audio/mesura.py": [
    [
      "    if a=='Upright_Piano':",
      "    if a=='Organ':\n        if 'Blower' in b:return 'air',None,1\n        idx=int(re.search('_(\\\\d{1,3})(?:_|$)',b)[1])\n        ped='Pedal' in b;quiet='Quiet' in b\n        group='pedal' if ped else 'pipe'\n        midi=36+idx-((64 if ped else 122) if quiet else 1)\n        level=1 if quiet else 2\n    elif a=='Upright_Piano':"
    ]
  ],
  "audio/orfeu.py": [
    [
      "wind=ins in ('cello','bass','alto','vln')",
      "wind=ins in ('cello','bass','alto','vln','pipe','pedal')"
    ],
    [
      ".309*(vel!=q['vel'])",
      "(17. if ins in ('pipe','pedal') else .309)*(vel!=q['vel'])"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preTubs00")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
