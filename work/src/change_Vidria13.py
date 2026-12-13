"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "porpra": [
    [
      "    sc.frame_set(1281)",
      "    if 'ombra' in args:\n        # Rough, weathered jib steel. Reduce reflectivity of the upperworks\n        # so the jib separates from the luminous diagonal trails behind it.\n        con={}\n        for ob in sc.objects:\n            if ob.type!='MESH' or not ob.name.startswith(('Ploma de gelosia','Capsal i limitador','Torreta, cabina','Fust • 24 HC')):continue\n            hot=ob.name.startswith(('Ploma','Capsal'))\n            for slot in ob.material_slots:\n                p=slot.material\n                if not p or not p.name.startswith('710 •'):continue\n                k=(p,hot)\n                if k not in con:\n                    m=con[k]=p.copy();m.name=p.name+' • ombra'\n                    bs=m.node_tree.nodes.get('Principled BSDF')\n                    if not bs:continue\n                    c=bs.inputs['Base Color'].default_value\n                    fact=(.137,.163,.269) if hot else (.362,.436,.511)\n                    bs.inputs['Base Color'].default_value=tuple(v*t for v,t in zip(c,fact))+(1.,)\n                    bs.inputs['Roughness'].default_value=.653\n                    bs.inputs['Specular IOR Level'].default_value=.141 if hot else .276\n                    bs.inputs['Metallic'].default_value=.43\n                slot.material=con[k]\n        note('Jib materials',[(p.name,h) for p,h in con])\n    sc.frame_set(1281)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preVidria13")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
