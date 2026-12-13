"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "vivian": [
    [
      "    cloth(ms)\n",
      "    cloth(ms)\n    for me in ms:\n        if me.name.startswith('Teeth'):\n            me.hide_render=True;me.hide_viewport=True\n        elif me.name.startswith('Vivian_geo'):\n            sub=me.modifiers.new('Detall de les mans','SUBSURF');sub.levels=1;sub.render_levels=1\n"
    ],
    [
      "1.281+.411*w",
      "1.263+.494*w"
    ],
    [
      "-.343-.009*sin(f*.338)+.263*(1.-w)",
      "-.547-.009*sin(f*.338)+.474*(1.-w)"
    ],
    [
      ".378-.577*w+.014*sin(f*.411)",
      ".452-.797*w+.014*sin(f*.411)"
    ],
    [
      "source=BASE",
      "source=BASE"
    ]
  ],
  "vespra": [
    [
      "guest('kana',(-13.471,-32.491,.003),-1.996,1.638,969,None,310,.924,7.628)",
      "guest('kana',(-16.984,-30.528,.003),-2.976,1.639,969,'6d5f49',310,.853,7.628)"
    ],
    [
      "guest('tablet',(-18.197,-31.446,.002),-1.128,1.706,943,'413442',312,.853,314.619)",
      "from vivian import visitor\n    visitor((-12.371,-35.133,.005),-1.735,1.688)"
    ]
  ],
  "colors": [
    [
      "def scout(t):",
      "if 'llamp' in args:\n    ANGLES=[\n        (-9.689,-38.117,.639, -14.992,-32.334,2.144,39.192),\n        (-9.936,-37.148,.98, -14.417,-33.661,2.065,42.731),\n        (-10.011,-36.222,1.119,-14.929,-33.832,2.011,47.431),\n        (-9.865,-35.011,1.151,-15.11,-33.964,2.23,54.641),\n        (-10.287,-34.27,1.354,-16.471,-35.07,2.695,41.075),\n        (-10.681,-33.641,1.197,-14.766,-35.117,2.166,35.411),\n        (-10.432,-33.496,.66,-14.94,-35.242,2.331,31.119),\n        (-10.284,-34.092,1.561,-13.648,-34.896,1.831,58.838),\n        (-11.146,-35.983,1.422,-14.539,-34.431,1.802,48.923),\n        (-10.788,-36.379,1.356,-15.611,-34.062,2.124,48.962),\n        (-10.861,-36.007,1.579,-14.164,-34.716,2.128,52.583),\n        (-9.312,-36.283,1.193,-15.562,-34.417,3.27,36.488),\n        (-10.411,-35.47,1.161,-18.628,-34.221,4.229,30.265),\n        (-11.416,-34.616,1.493,-17.629,-34.217,3.285,31.362),\n        (-12.137,-36.583,1.441,-15.112,-33.613,2.206,32.074),\n        (-12.734,-37.065,1.15,-16.611,-32.637,2.742,29.711)]\ndef scout(t):"
    ],
    [
      "stop=3.64",
      "stop=2.83 if 'llamp' in args else 3.64,focus=(lambda t:(V(scout(t)[0])-V((-12.571,-35.097,1.551))).length) if 'llamp' in args and 'scout' in args else None"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preVI10")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
