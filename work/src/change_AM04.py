"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "gir": [
    [
      "2.684+.071",
      "3.041+.009"
    ],
    [
      "    anim(axis,",
      "    # The top of ledger one measures 3.04 m at the gate. Raise the\n    # touchdown to that plane. Clear the lip with 44 cm to spare, then\n    # ease into the last forty centimetres before the strops are slack.\n    h=[(f,t+.295*clamp((t-.875)/2.632)) for f,t in h if f<=303]\n    h.extend([(304,.953),(305,1.181),(306,1.551),(307,2.041),\n        (308,2.546),(309,3.036),(310,3.481),(311,3.883),(312,4.162),\n        (313,4.314),(314,4.359),(315,4.351),(316,4.288),(317,4.134),\n        (318,3.998),(319,3.903),(320,3.853),(321,3.818),(322,3.802),\n        (323,3.776),(324,3.733),(325,4.113),(327,4.87),(329,5.037),(332,3.441)])\n    anim(axis,"
    ],
    [
      "(j*.394,t*.345,-.707),.016,'Rope',7)",
      "(j*.394,t*.345,-.707),.023,'593926',8)"
    ],
    [
      "stop=332 if s>0 else 340",
      "stop=b"
    ],
    [
      "(42.913,u,-2.408)",
      "(42.913,u,-2.716)"
    ],
    [
      "(42.974,u,-2.738",
      "(42.974,u,-3.026"
    ]
  ],
  "machina": [
    [
      "    chisel(cat,44.226,-18.193,.066",
      "    # Level timber sills bed the block and mason on the compacted ramp.\n    # Heights below include the 21 cm grade found by onset.py.\n    g=Geo()\n    for x0,y0,a0 in [(44.157,-18.074,.025),(44.112,-8.281,.008)]:\n        g.frame((x0,y0,.0),a0)\n        for j in range(9):\n            m=oak(0,(-1)**j) if j%2==0 else oak(1,-1)\n            yy=(j-4)*.218\n            g.box((-.218,yy,.298),(1.561,.214,.079),m)\n            for s in (-1.,1.):\n                g.rod((-.218+s*.541,yy,.333),(-.218+s*.541,yy,.339),.011,iron,7)\n        for s in [-1.,1.]:\n            g.box((-.218+s*.541,.0,.202),(.105,2.007,.171),wood)\n        g.box((.377,.001,.134),(.211,2.036,.261),wood)\n    g.frame()\n    for k in range(37):\n        yy=-16.333+.302*k\n        wp=.947+.073*cos(1.337*k)\n        g.box((45.202,yy,-.021),(wp,.296,.122),oak(0,-1 if k%2 else 1),.007*sin(k))\n        for s in [-1.,1.]:\n            g.cyl(45.202+.369*s,yy,-.022,.041,.013,iron,7)\n    g.make('Pas pla dels picapedrers',cat,270,379)\n    chisel(cat,44.226,-18.193,.339"
    ],
    [
      "44.129,-8.364,.071",
      "44.129,-8.364,.34"
    ],
    [
      "(45.16,-6.317,.051),(45.296,-15.623,.027)",
      "(45.16,-5.674,.042),(45.252,-12.404,.042)"
    ],
    [
      "1.732,283,319,cap",
      "1.732,288,324,cap"
    ]
  ],
  "parvis": [
    [
      "        a=rng.randint(291,471)\n        transit(COURT",
      "        a=rng.randint(291,471)\n        if x>44.5 and y<0 and a<322:a+=41\n        transit(COURT"
    ]
  ],
  "pescant": [
    [
      "(-17.714,-12.58,381,445),(12.519,17.688,382,448)",
      "(-17.714,-12.58,380,445),(12.519,17.688,380,448)"
    ]
  ],
  "nadal": [
    [
      "NaixementAJ",
      "NaixementAK"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preAM04")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
