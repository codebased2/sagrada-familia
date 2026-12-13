"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "barcelona": [
    [
      "P=BASE/'city'",
      "from eixos import site_xy,offset,point_xy,grade\n_chart=False\nP=BASE/'city'"
    ],
    [
      "if r<79:return 0.",
      "if r<79 and (not _chart or abs(x)<54 and abs(y)<51):return 0."
    ],
    [
      "return float(v)*ease((r-79)/355)",
      "if _chart:return grade(x,y,float(v),r)\n    return float(v)*ease((r-79)/355)"
    ],
    [
      "era='all'):\n    note('Building the terrain')",
      "era='all',charted=False):\n    global _chart\n    _chart=charted\n    note('Building the terrain')"
    ],
    [
      "g=Geo(); div=round((outside-inside)/step)",
      "g=Geo()\n        if charted and inside==61:inside=51.6;step=min(step,7.8)\n        div=round((outside-inside)/step)"
    ],
    [
      "xy=[(a,b-8) for k",
      "xy=[(a,b-(0 if charted and inside<68 else 8)) for k"
    ],
    [
      "if era!='late':infill(cat)",
      "if era!='late' and not modernise:infill(cat)\n    if era!='late' and modernise:\n        from environs import scattered\n        scattered(cat,level,fr)"
    ],
    [
      "def avenues(era='all',dense=True):",
      "def avenues(era='all',dense=True,charted=False):"
    ],
    [
      "    # The two parks replace",
      "    if charted:\n        transport(era,True)\n        return\n    # The two parks replace"
    ],
    [
      "def transport(era):",
      "def transport(era,charted=False):"
    ],
    [
      "offset=(-66.55 if k%2==0 else 66.55)+(-3.1 if lane else 2)",
      "shift=(offset(k) if charted else (-66.55 if k%2==0 else 66.55))+(-3.1 if lane else 2)\n                if charted and k==2 and a<676:shift=offset(k)+(-3.71 if lane else 3.51)"
    ],
    [
      "x,y=(offset,v-8) if k<2 else (v,offset-8)",
      "x,y=point_xy(k,v,shift) if charted else ((shift,v-8) if k<2 else (v,shift-8))"
    ],
    [
      "travel(cat,rng.choice(names),pos(start),pos(end),f,min(f+rng.randint(47,89),b+24),rng.uniform(3.45,4.75))",
      "a1=min(f+rng.randint(47,89),b+24)\n                    car=travel(cat,rng.choice(names),pos(start),pos(end),f,a1,rng.uniform(3.45,4.75))\n                    if charted:\n                        anim(car,'location',[(blend(f,a1,t/32),pos(blend(start,end,t/32))) for t in range(33)])"
    ],
    [
      "put(rng.choice(names),cat,(x,y,z),k//2*pi*.5+(0 if sign>0 else pi)",
      "put(rng.choice(names),cat,(x,y,level(x,y)+.104),k//2*pi*.5+(0 if sign>0 else pi)+(.0159 if charted else 0)"
    ],
    [
      "    if era!='late':\n        # Timber",
      "    if era!='late' and not charted:\n        # Timber"
    ],
    [
      "xy=[(a,b-(0 if charted and inside<68 else 8))",
      "xy=[(a,b-(8*ease((r-120)/189.) if charted and inside<68 else 8))"
    ]
  ],
  "parvis": [
    [
      "y=-69.53+123.11*j/n",
      "y=-57.32+110.15*j/n"
    ],
    [
      "x=-61.574+123.16*i/n",
      "x=-60.75+122.667*i/n"
    ],
    [
      "row.append((x,y,h))",
      "row.append((x,y,h+level(x,y)))"
    ],
    [
      "land(era=era)",
      "land(era=era,charted=True)"
    ],
    [
      "avenues(era,year>1934)",
      "avenues(era,year>1934,True)"
    ],
    [
      "streets(era);pedestrians(era)",
      "streets(era);pedestrians(era)\n        from barris import places\n        places(era)"
    ],
    [
      "escola(-7.95,-57.91,-.18,362,806)",
      "escola(-30.1,-46.21,.013,fr(1909),fr(2002))"
    ],
    [
      "pi/2,806,1441",
      "pi/2+.011,fr(2002),1441"
    ],
    [
      "((0,-64.83,0),0,91.343,-24.117)",
      "((0,-53.845,-.143),0,91.343,-14.117)"
    ],
    [
      "(14.338,-54.88,17.89,10.049,pi),(-29.311,-34.75,21.89,7.333,pi/2)",
      "(14.338,-47.94,17.89,9.643,pi),(-37.711,-22.31,13.513,7.333,pi/2)"
    ]
  ],
  "teixit": [
    [
      "from groves import grow,cluster",
      "from groves import grow,cluster\nfrom eixos import site_xy,survey_axis,point_xy,offset,street_segment"
    ],
    [
      "axis=66.55*(1 if k%2 else -1)",
      "axis=offset(k)"
    ],
    [
      "x,y=(off,q-8) if k<2 else (q,off-8)",
      "x,y=point_xy(k,q,off)"
    ],
    [
      "x,y=(off,q0-8) if k<2 else (q0,off-8)\n            if i%4==1:x+=(3.84*direction)\n            else:y+=3.84*direction",
      "x,y=point_xy(k,q0,off+3.538*direction)"
    ],
    [
      "x,y=(axis,q-8) if k<2 else (q,axis-8)",
      "x,y=point_xy(k,q,axis)"
    ],
    [
      "[(-42.,-48.,14.,28.),",
      "[(-48.,-39.,6.,14.),"
    ],
    [
      "if abs(x)>51 or y>46 or y<-59:continue",
      "if abs(x)>51 or y>46 or y<-51 or (-42<x<-19 and y<-38):continue"
    ],
    [
      "        if old:\n            for j in range(24):\n                x=-103+rng.uniform(-24,24);y=-8+rng.uniform(-38,38)\n                grow(TREE,x,y,level(x,y)-.287,rng.uniform(3.16,7.581),rng.choice([2,4,1,3]),262,fr(1928),True,rng.random()*T)\n",
      ""
    ],
    [
      "if b<=origin or a>last:continue",
      "if b<=origin or a>last:continue\n        if 82<x<179 and -58<y<54 or -188<x<-84 and -58<y<54:continue"
    ]
  ],
  "machina": [
    [
      "     [485,99.432,7.224,93.998,33.489,-2.573,85.161,30.237],\n     [496,119.556,20.157,82.357,31.753,-.934,74.881,26.472],\n     [511,151.175,42.72,59.468,27.421,1.783,57.742,22.054],\n     [526,163.126,55.138,51.266,25.304,2.579,52.61,21.771",
      "     [485,101.115,7.085,97.469,32.915,-2.905,84.058,29.912],\n     [496,128.947,23.494,102.368,28.514,-1.535,70.081,26.092],\n     [511,184.293,61.415,116.13,18.613,1.723,48.861,24.173],\n     [526,224.283,97.135,127.18,11.119,4.887,35.402,24.572"
    ]
  ],
  "nadal": [
    [
      "veil(sc,1.432",
      "veil(sc,.894"
    ],
    [
      ".652,1),.142",
      ".652,1),.217"
    ],
    [
      "NaixementX",
      "NaixementZ"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preZ10")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
