"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "nascut": [
    [
      "from registre import Survey",
      "from registre import Survey\nfrom orient import gate,backways,mortar,periods"
    ],
    [
      "    faith=(y>8.083)&(y<14.64)&(z>9.384)&(z<16.323)&(x>37.1)&(np.abs(w-11.372)<1.451-.09*(z-11.))\n    f=np.where(faith,514.447+(z-6.611)*.699,f)",
      "    f=periods(c,base,ang,f,x,y,z)"
    ],
    [
      "    tone(mm,frame)",
      "    tone(mm,frame)\n    mortar(mm,frame)"
    ],
    [
      "a+2 if a>1 else None,.187",
      "a+1 if a>1 else None,.079"
    ],
    [
      "    rng=Random(2781)",
      "    rng=Random(2781)\n    backways(c,base,ang)"
    ],
    [
      "        g.box((x,-d+.641,h*.626)",
      "        gate(c,x,w,d,h,j,base,ang)\n        g=c(572,base,ang)\n        g.box((x,-d+.641,h*.626)"
    ],
    [
      "g=c(282+j,base,ang,struck=983+j*4)",
      "g=c(572,base,ang,struck=983+j*4)"
    ],
    [
      "3.025,7.34",
      "3.273,7.34"
    ],
    [
      "7.34,9.94",
      "7.34,9.812"
    ],
    [
      "    g=c(517,base,ang)",
      "    g=c(524,base,ang)"
    ]
  ],
  "montjuic": [
    [
      "(.195,.126,.083,1),'ADD',.231",
      "(.182,.148,.12,1),'ADD',.131"
    ],
    [
      "(1.264,.862,.66,1)",
      "(1.174,.967,.746,1)"
    ],
    [
      "(.433,.271,.184,1),'MIX',.071",
      "(.423,.323,.224,1),'MIX',.035"
    ],
    [
      "1].default_value=.836",
      "1].default_value=.903"
    ]
  ],
  "portal": [
    [
      "            g.box((side*12.925,5.05,z+.474),(7.883,2.407,.989),m)",
      "            if code=='N' and i<6:\n                for lo,hi in ((8.983,9.718),(12.998,16.877)):\n                    g.box((side*.5*(lo+hi),5.05,z+.474),(hi-lo,2.407,.989),m)\n            else:g.box((side*12.925,5.05,z+.474),(7.883,2.407,.989),m)"
    ],
    [
      "            if i in [3,11]:",
      "            if i in ([11] if code=='N' else [3,11]):"
    ],
    [
      "    when=516 if code",
      "    when=524 if code"
    ],
    [
      "    g=c(516,base,ang)",
      "    g=c(522,base,ang)"
    ],
    [
      "518.56+j*.226",
      "522.08+j*.132"
    ],
    [
      "g=c(523,base,ang)",
      "g=c(526,base,ang)"
    ]
  ],
  "bell": [
    [
      "is_door=code=='N' and (j in (13,14) if k in (0,2) else j in (9,10)) and za<7.2",
      "is_door=False\n            if code=='N' and za<6.394:\n                u=foo(a+pi/16,zb,0)[0]+y\n                is_door=abs(abs(u)-11.314)<1.984 or abs(u)<3.179\n                if za>=5.171 and abs(u)>6:is_door=False"
    ],
    [
      "if code=='N' and za<7.1 and (i==3 if k in (0,2) else i==2):continue",
      "if code=='N' and za<6.281 and ((i in (0,3)) if k in (0,2) else (i in (1,2))):continue"
    ]
  ],
  "portview": [
    [
      "basic_sky(1,-28,29,5.474,'ffdbb6',1.063,.379)",
      "basic_sky(1,-48,22,6.228,'ffdfa6',.91,.291)"
    ],
    [
      "finish('PortView'",
      "sc.render.motion_blur_shutter=.138\nsc.cycles.filter_width=1.058\nfinish('PortN'"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preN04")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
