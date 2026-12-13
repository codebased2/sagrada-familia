"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "passio": [
    [
      "    def put(z,side=0,extra=0):return c(lift('P',1,z)+.417*side+extra,base,rot,drop=.115)\n",
      "    from paret import paret\n    paret(c,base,rot,frame)\n"
    ],
    [
      "        g=put(6.,x*.091)\n        g.box((x,-4.877,.489*h+1.138),(w+.866,1.091,h+1.046),'Recess')\n        g.box((x,-5.383,.49*h+1.334),(w+.274,.109,h+.168),'Timber')\n        for side in [-1,1]:\n            xx=x+side*(w+.494)*.534\n            g.roughblock(xx,-5.122,h*.5+1.144,.621,.777,h+.224,.034,HNY,.019)\n            g.beam((xx,-5.223,h+1.217),(x,-5.423,h+2.077),.651,.547,PAS)\n        if x==0:g.box((0,-5.491,h*.496+.584),(.58,.768,h+1.673),HNY)\n",
      ""
    ],
    [
      "    for i in range(19):\n        z=6.097+i*.902\n        g=put(z)\n        w=16.677-8.576*ease((i-2)/15)\n        g.box((0,-2.326,z+.453),(w*2,4.829,.904),HNY if i%4==2 else PAS)\n        if i%5==0:g.box((0,-4.829,z+.413),(w*1.94,.452,.431),PAS)\n",
      ""
    ]
  ],
  "entramat": [
    [
      "    for s in (-1,1):\n        scaffold(cat,(-28.",
      "    from paret import muntants\n    muntants(cat)\n    for s in (-1,1):\n        scaffold(cat,(-28."
    ],
    [
      "        scaffold(cat,(-40.691,11.404*s,-.01),-pi/2,18.983,23.211,609+2*s,647+s,667+s,2.12,True,True)\n",
      ""
    ]
  ],
  "oest": [
    [
      "PassioA",
      "PassioB"
    ],
    [
      "-10.941,16.061,23.915",
      "-10.941,28.331,21.894"
    ],
    [
      "-10.221,10.531,24.274",
      "-10.221,16.734,23.419"
    ],
    [
      "-49.997,35.453,-39.835,-5.316,2.867,27.716",
      "-48.997,36.361,-39.835,-5.316,3.837,29.177"
    ],
    [
      "-75.521,-37.946,20.483,-36.617,-4.371,.196,32.64",
      "-73.661,-38.172,23.937,-36.617,-4.371,-.927,34.875"
    ],
    [
      "-61.696,-8.886,8.528,-38.112,-.76,7.891,31.687",
      "-58.213,-10.963,9.472,-40.936,-3.767,7.617,31.611"
    ],
    [
      "-70.199,10.418,13.913,-38.766,2.667,12.716,28.13",
      "-65.823,8.493,15.356,-39.216,3.119,12.247,28.86"
    ],
    [
      "-101,39,3.087",
      "-138,33,4.217"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preAD07")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
