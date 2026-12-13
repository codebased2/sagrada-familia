"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "machina": [
    [
      "     [277,49.111,-25.394,.656,46.761,bogie_y(277)-.121,.629,38.342],\n     [283,50.139,-26.113,1.507,46.558,bogie_y(283)-.844,1.081,36.719],\n     [287,51.019,-26.045,2.036,46.223,bogie_y(287)-.511,1.266,34.972],\n     [292,52.491,-24.992,3.646,45.116,-20.078,2.475,32.74],\n     [299,54.26,-23.617,5.448,42.271,-14.491,3.175,32.79],\n     [305,55.337,-22.228,6.293,41.57,-12.471,3.296,33.261],\n     [312,59.771,-21.514,7.981,40.664,-10.612,4.785,33.171],\n",
      "     [276,48.96,-25.458,.546,46.819,bogie_y(276)-.154,.513,40.193],\n     [281,49.387,-25.646,.878,46.672,bogie_y(281)-.621,.829,41.706],\n     [286,49.867,-26.948,1.534,46.614,bogie_y(286)-1.209,1.129,42.887],\n     [290,50.381,-27.964,2.163,46.195,bogie_y(290)-1.016,1.357,40.644],\n     [294,51.661,-28.198,3.184,45.471,-21.337,1.676,37.568],\n     [300,53.792,-25.861,4.774,44.066,-17.754,2.371,34.218],\n     [305,55.811,-23.528,5.916,42.943,-14.512,2.621,33.407],\n     [311,59.462,-22.397,7.53,41.181,-11.527,4.263,32.961],\n"
    ],
    [
      "target=(47.126,bogie_y(270+t*126)-.402,.485)",
      "u=ease((t*126-6.)/9.)\n    target=(47.126-.402*u,bogie_y(270+t*126)-.402-1.062*u,.485+.582*u)"
    ],
    [
      "ease((t-.058)*7)",
      "ease((t-.143)*9.3)"
    ]
  ],
  "polir": [
    [
      "            for cu in channels(sc):",
      "            ob4=next(o.camera for o in sc.timeline_markers if o.camera and o.camera.name.startswith('04 '))\n            for cu in channels(ob4.data):\n                if cu.data_path!='dof.aperture_fstop':continue\n                for k in cu.keyframe_points:\n                    k.co.y=prop(k.co.x,[(270,3.854),(279,2.421),(299,3.15),(325,5.572),(396,7.188)])\n                cu.update()\n            for cu in channels(sc):"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preAI04")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
