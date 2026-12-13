"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "guests/cota.json": [
    [
      "2.913,",
      "2.431,"
    ],
    [
      "1.914,",
      "1.454,"
    ],
    [
      "1.237,",
      "0.861,"
    ],
    [
      "0.791,",
      "0.437,"
    ],
    [
      "0.369,",
      "0.172,"
    ],
    [
      "0.21,\n   -0.001",
      "0.084,\n   -0.001"
    ],
    [
      "0.089,",
      "0.032,"
    ],
    [
      "0.018,\n   0\n  ],\n  [\n   1198,",
      "0.008,\n   0\n  ],\n  [\n   1198,"
    ]
  ],
  "guests/cota.py": [
    [
      "times*.842+58+np.sin(frames*.633)*5.",
      "times*.713+118+np.sin(frames*.411)*6."
    ],
    [
      "toe=table((1179,.0),(1183,.016),(1189,.043),(1194,.07),(1198,.089),(1202,.048))",
      "toe=table((1179,.0),(1183,.016),(1189,.043),(1194,.07),(1198,.089),(1202,.048))\n        if sign<0:toe+=table((1179,.0),(1183,.006),(1188,.041),(1193,.081),(1199,.019),(1202,-.039))"
    ],
    [
      "dr=table((1179,.02),(1185,.01),(1190,.034),(1194,.079),(1198,.131),(1202,.081))",
      "dr=table((1179,.02),(1185,.01),(1190,.034),(1194,.079),(1198,.131),(1202,.081))\n        if sign<0:dr+=table((1179,-.035),(1186,-.019),(1190,.032),(1194,.046),(1198,-.006),(1202,-.066))"
    ],
    [
      "age=(frames-(1182.1+int(sign>0)*1.17+(.0 if inner else 3.195)))/8.937",
      "age=(frames-(1181.4+int(sign>0)*2.894+(.0 if inner else 2.732)))/7.611"
    ],
    [
      "free=bias(frames,1198.417+(not inner)*1.289,1201.817)",
      "free=bias(frames,1197.055+(not inner)*1.441+1.241*(sign>0),1199.783+.971*(sign>0)+1.11*(not inner))"
    ],
    [
      "            z+=sign*.038",
      "            z+=sign*.038\n            # From contact until release the palm follows one particular\n            # point on the descending stone. The second hand finds it later.\n            tContact=(1192. if sign<0 else 1193.)+float(not inner)*.93\n            track=np.interp(np.minimum(frames,1198.),path[:,0],path[:,3])\n            grip=(1.212 if sign<0 else 1.342)-(.108 if not inner else .0)\n            z=(track+grip-z)*bias(frames,tContact-2.87,tContact)+z\n            z+=(.126 if sign<0 else .018)*free"
    ],
    [
      "if not inner:dy+=table((1179,.111),(1193,.083),(1195,.0),(1202,.16))",
      "if not inner:dy+=table((1179,.111),(1193,.083),(1195,.0),(1202,.16))\n            dy=dy*(1.-bias(frames,tContact-2.8,tContact))+.107*free"
    ],
    [
      "x=side*(.198 if inner else .144)",
      "x=side*((.224 if sign<0 else .144) if inner else .157)"
    ],
    [
      "wall=behind(X+x,z[j],max(f,1193)) if f>=1191 else .069",
      "wall=behind(X+x,z[j],max(f,1190)) if f>=1190 else .069"
    ],
    [
      "w=np.array([x,wall-Y+.061+dy[j],z[j]-.067])",
      "w=np.array([x,wall-Y+.056+dy[j],z[j]-.067])"
    ],
    [
      "if f>=1193 and f<=1199:",
      "if f>=1192 and f<=1199:"
    ],
    [
      "w[2]+.103,f)-Y+.062",
      "w[2]+.103,f)-Y+.056"
    ],
    [
      ".68 if inner else .975",
      ".435 if inner and sign>0 else .987"
    ],
    [
      "ang=1.19+.177*np.cos(f*.389+side*.718)",
      "ang=(1.368 if sign<0 else 1.039)+(.14 if inner else -.08)+.127*np.cos(f*.389+side*.718)"
    ],
    [
      "relax=max(1.-bias(f,1185.84+(not inner)*1.58,1193.11),bias(f,1198.4+(not inner)*.87,1202.34))",
      "relax=max(1.-bias(f,1185.43+(not inner)*1.58,1191.711+(sign>0)*1.68),bias(f,1197.14+(not inner)*.87+1.143*(sign>0),1200.19+(sign>0)))"
    ],
    [
      ".027,.0062+sgn*.0017",
      ".028,.0071+sgn*.0017"
    ],
    [
      ".032,.0076,True",
      ".035,.0084,True"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preTempsC12")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
