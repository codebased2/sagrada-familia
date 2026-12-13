"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "bell": [
    [
      "def lift(code,k,z):",
      "def raft(y):\n    # f604...613. Each 5 m band has to be closed under the first bed.\n    return 604.+1.483*min(6,max(0,round((y+15.)/5.)))\ndef shore(y,z):\n    # Hold the low courses until the pour and four chamfer blocks have set.\n    return raft(y)+1.611+max(-.33,min(5.798,z*1.314))\ndef lift(code,k,z):"
    ],
    [
      "return prop(z,rise+seq)+[.781,-.869,1.012,-.634][k]+.344*sin(.317*z+.769*k)",
      "t=prop(z,rise+seq)+[.781,-.869,1.012,-.634][k]+.344*sin(.317*z+.769*k)\n        if z<8:\n            t=max(t,shore(CASES[code][2][k][2]+2.669,z))\n        return t"
    ],
    [
      "return c(lift(code,k,z)+.706*sin(j*1.79+.317*z),base,ang,drop=delta)",
      "shift=.076 if code=='P' and z<5. else .706\n        return c(lift(code,k,z)+shift*sin(j*1.79+.317*z),base,ang,drop=delta)"
    ]
  ],
  "portal": [
    [
      "        for side in [-1,1]:\n            g.box((side*6.161,5.312,z+.476),(5.176,2.213,.98),m)",
      "        for side in [-1,1]:\n            if code=='P' and z<9.:\n                # The inside wall lies across three successive pour bands.\n                from bell import shore\n                for idx,(a,b) in enumerate([(3.573,5.213),(5.211,7.54),(7.539,8.746),(8.984,10.132),(10.132,12.532),(12.532,14.72),(14.72,16.869)]):\n                    y0=-side*.5*(a+b)\n                    first=max(607.477+1.627*z,shore(y0+1.,z))+.411*abs(sin(a*1.565+z))\n                    g=c(first,base,angle,drop=.042)\n                    g.box((side*.5*(a+b),5.312 if idx<3 else 5.05,z+.477),(b-a-.005,2.213 if idx<3 else 2.407,.985),m)\n                    if idx==0:g.cyl(side*4.051,6.421,z-.02,z+1,.679,n,9)\n                    if i==3 and idx<5:g.box((side*.5*(a+b),6.416,z+.163),(b-a-.003,1.007,.473),n)\n                continue\n            g.box((side*6.161,5.312,z+.476),(5.176,2.213,.98),m)"
    ],
    [
      "if i>7 and not reverse:g.box((0,5.147,z+.514),(7.66,1.863,.983),m)",
      "if i>7 and not reverse:g0(z).box((0,5.147,z+.514),(7.66,1.863,.983),m)"
    ]
  ],
  "paret": [
    [
      "k=1 if s<0 else 2",
      "k=2 if s<0 else 1"
    ],
    [
      "g=c(f,base,rot,drop=.073)\n                    a,b=depth",
      "if z<7.:\n                        from bell import shore\n                        f=max(f,shore(-s*(u+v)*.5+1.,z)+.278*sin(7.14*u))\n                    g=c(f,base,rot,drop=.073)\n                    a,b=depth"
    ],
    [
      "tube=mat('Galvanitzat mat','8c8574',.543,.682)",
      "tube=mat('Galvanitzat mat','786e5e',.733,.447)"
    ],
    [
      "g.rod(p(j,y+.063,z+.109),p(j+1,y+.047,z1-.089),.037,tube,6)",
      "diag=[tube,rust,tube,'Timber',tube,bright][(7*j+k*3+e+int(s>0))%6]\n                        if (j//2+e+k)%3==1:g.rod(p(j+1,y+.063,z+.109),p(j,y+.047,z1-.089),.037,diag,7)\n                        else:g.rod(p(j,y+.063,z+.109),p(j+1,y+.047,z1-.089),.037,diag,7)"
    ],
    [
      "role='chammercycle' if j%3 or (j==3 and s<0) else 'cduckcycle'",
      "role=['chammercycle','cduckcycle','clift','chammercycle','cduckcycle'][(j+3*k+int(s>0)*2)%5]"
    ],
    [
      "pi*.581+.22*s,role",
      "pi*.581+.22*s+.438*sin(4.961*j+k),role"
    ],
    [
      "cap=rng.choice(['635646','626964','806451']),costume=(k+j)%6",
      "cap=rng.choice(['736656','838477','b6a585']),costume=(k+j+int(s>0)*3)%6"
    ]
  ],
  "rasants": [
    [
      "g=c(start+3.849+i*.67,at,0,done+2,0)",
      "g=c(start+3.849+i*.67,at,0,done+4,0)"
    ],
    [
      "7.533+.073*(j%4)",
      "7.68+.046*(j%4)"
    ],
    [
      "for j in range(9):\n                z=.717+.762*j",
      "# Lap iron visibly crosses the construction joint under the next pour.\n            # Locations in a future opening receive a flush bed.\n            if (abs(y)>=13 or 4.5<=abs(y)<8.5) and i in (0,1,2):\n                from bell import shore\n                lap=c(start+11+i*.397,at,0,round(shore(y+1.7,2.664))+4,0.)\n                for ix in range(5):\n                    for sy in (-1,1):\n                        head=8.928+.133*sin(4.772*ix+k*1.582+i)\n                        xx=ix*.212-.424\n                        lap.rod((xx,sy*.343,6.813),(xx,sy*.349,head),.025,steel,6)\n                for ih in range(4):\n                    z=7.996+ih*.217\n                    lap.pipe([(xx,yy,z)for xx,yy in [(-.459,-.373),(-.459,.373),(.459,.373),(.459,-.373)]],.014,steel,5,True)\n            for j in range(9):\n                z=.717+.762*j"
    ],
    [
      "g=c(f-1,at,0,round(f)+5,0)",
      "g=c(f-1,at,0,round(f)+5,0)\n                if k<6 and j>=3:\n                    for t0 in range(4):g.box((0,2.468,z+.091+t0*.192),(4.995,.063,.187),timber)\n                    for t0 in range(4):g.box((-2.12+1.386*t0,2.507,z+.358),(.112,.125,.811),'Timber')"
    ]
  ],
  "traceria": [
    [
      "g=at(647.51+j+.4*s,0,661+j)\n            g.beam((s*4.915,y,26.387),(0,y,33.916),.243,.248,'Timber')",
      "g=at(643.82+.291*j+.442*s,0,663+j)\n            g.beam((s*6.128,y,18.961),(s*4.92,y,26.387),.285,.291,oak(j))\n            g.beam((s*4.92,y,26.387),(s*4.922,y,32.944),.253,.221,oak(j))\n            g.beam((s*4.914,y,26.391),(s*4.014,y,32.91),.158,.16,oak(1))\n            g.beam((s*6.51,y,19.37),(s*4.836,y,23.63),.186,.16,oak(2))\n            if j==0:\n                for z in (22.561,26.348,32.831):\n                    xx=s*(5.514 if z<24. else 4.922)\n                    g.beam((xx,y,z),(xx,y+5.536,z),.178,.161,oak(0))\n                    g.beam((xx,y,z),(s*4.92,y+5.36,z+2.12 if z<30. else z-3.984),.144,.128,oak(1))\n            g=at(646.51+.413*j+.4*s,0,662+j)\n            g.beam((s*4.915,y,26.387),(0,y,33.916),.243,.248,'Timber')\n            g.beam((s*4.915,y,26.387),(s*1.981,y,32.976),.161,.175,oak(2))\n            for zz in (27.31,29.76,31.111,32.891):\n                xx=4.915*(33.916-zz)/(33.916-26.387)\n                g.beam((s*4.915,y,zz),(s*xx,y,zz),.156,.121,oak(j))"
    ],
    [
      "g=at(649.071+.738*k+.487*j,0,661+j)",
      "g=at(648.561+.664*k+.344*j,0,661+j)"
    ],
    [
      "if not j:\n                    for l in range(4):",
      "if not j:\n                    g=at(650.413+.66*k,0,660)\n                    for l in range(4):"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preFO07")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
