"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "barris": [
    [
      "def gardenwest(era):\n",
      "def gardenwest(era):\n    from rubio import jardiners,gespa\n"
    ],
    [
      "    gg.make('Plaça • vorera i fanals',OEST,flag-1)",
      "    from rubio import install,front\n    install(OEST,gg,'Plaça • vorera i fanals',flag-3,flag+3,front)"
    ],
    [
      "day=flag+round(1.886+j*.118+.064*i+1.203*sin(i*.238+j*.367))",
      "day=flag+round(2.36+clamp(gespa(x,y))*8.043+sin(.73*i+.581*j)*.514)"
    ],
    [
      "        g.make('Plaça • traçat i sauló',OEST,flag-1+i)",
      "        jardiners(OEST,g,flag+int(i>2))"
    ],
    [
      "    g.make('Plaça • longitudinal and diagonal walks',OEST,flag+6)",
      "    install(OEST,g,'Plaça • mobiliari',flag+4,flag+11,front)"
    ],
    [
      "    g.make(label,cat,when,gone)\ndef chimney",
      "    g.make(label,cat,when,gone)\n    if cat==ROIG and 705<=gone<=708 and x>83.:\n        from rubio import demolicio\n        demolicio(cat,label,p,q,w,h,gone)\ndef chimney"
    ],
    [
      "    g=Geo();mar=fr(1981);rng=Random(1981)",
      "    from rubio import vivers,xarxa,llaguna,era_park\n    mar=fr(1981.716);rng=Random(1981)\n    era_park(EST,mar-6,mar)\n    g=Geo()"
    ],
    [
      "    perimeter(g,85.881,-54.27,178.36",
      "    vivers(EST,g,mar-1)\n    g=Geo()\n    perimeter(g,85.881,-54.27,178.36"
    ],
    [
      "    paths=[path(g,q,bank,.222+.008*i,True if i==0 else False) for i,q in enumerate(walks)]",
      "    paths=[path(g,q,bank,.222+.008*i,True if i==0 else False) for i,q in enumerate(walks)]\n    xarxa(EST,g,mar-1)\n    g=Geo()"
    ],
    [
      "    g.panel(ring,mirall())\n    g.pipe",
      "    llaguna(EST,ring,mar)\n    l=Geo();l.panel(ring,mirall());l.make('Estany • aigua',EST,mar+1)\n    g.pipe"
    ],
    [
      "    g.make('Llac • 1981',EST,mar)",
      "    xarxa(EST,g,mar-1)"
    ]
  ],
  "rubio": [
    [
      "    edge=Geo();cover=Geo()",
      "    edge=Geo()"
    ]
  ],
  "forques": [
    [
      "    corolla(c,x,y,z,n,m,f+11.114,sign,construction)",
      "    corolla(c,x,y,z,n,m,f+11.114,sign,construction)\n    if construction and n==8 and x<0 and abs(y+45.)<.001:f+=4.2"
    ]
  ],
  "esperes": [
    [
      "(6.7 if j==0 and n==8 and x<0 else 0.)",
      "(10.9 if j==0 and n==8 and x<0 else 0.)"
    ]
  ],
  "llevadores": [
    [
      "(751,-7.549,-44.381,28.552,-.031),(753,-6.774,-42.167,34.317,.263)",
      "(751,-7.787,-44.184,28.552,-.031),(753,-7.315,-41.712,34.317,.263)"
    ]
  ],
  "naus": [
    [
      "(745,-9.563,-86.611,34.903,-2.148,-28.74,10.66,29.632),\n(751,-2.116,-61.149,14.447,-3.197,-32.717,13.447,25.183),\n(756,-.486,-51.387,7.687,-4.167,-33.619,14.57,23.352)",
      "(745,-10.253,-81.943,29.883,-4.732,-32.266,13.114,31.82),\n(748,-6.232,-70.318,21.168,-5.241,-35.735,14.308,33.467),\n(751,-3.03,-62.661,14.969,-4.913,-34.873,14.148,31.065),\n(756,-.673,-52.222,8.738,-4.743,-33.128,13.862,24.193)"
    ],
    [
      "(740,.126),(749,.145),(758,.172)",
      "(740,.114),(749,.097),(758,.159)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preRU08")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
