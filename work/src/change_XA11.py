"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "tetramorf": [
    [
      "        g=Geo()\n        for s in [-1.,1.]:\n            w=.855*s\n            g.rod((w,-.311,rise),(.0,.0,10.823),.017,'Cable',6)\n        g.rod((.0,.0,10.821),(.0,.0,32.971),.019,'Cable',7)\n        rig=g.make('Útil de col·locació • '+tag,DECK,at-1,at+1,parent=o)\n",
      "        if tag!='Al·leluia':\n            # Pickup lugs follow the interfaces of each load instead of running\n            # through the marble. Loose hook and fall momentarily visible.\n            g=Geo()\n            if tag=='Ala':\n                sign0=1 if at==CAL[k][2] else -1\n                exits=[(sign0*2.59,.897,8.296),(sign0*3.437,.147,5.357),(sign0*1.311,-.251,3.246)]\n                mid=(sign0*2.668,.15,12.006)\n            elif tag=='Evangeli':\n                exits=[(s*1.49,-1.268,1.792) for s in [-1,1]]\n                mid=(.0,-1.702,9.927)\n            elif tag=='Icosaedre':\n                exits=[polar(.0,.0,-1.191,1.187,r) for r in circle(3)]\n                mid=(.0,.0,6.437)\n            else:\n                exits=[(s*.823,.041,3.414) for s in [-1.,1.]]\n                mid=(.0,.0,9.571)\n            line=mat('Ganxo • cinta de niló','c97034',.473)\n            for p0 in exits:\n                v=V(p0).lerp(V(mid),.561)\n                g.rod(p0,v,.029,'Cable',7)\n                g.beam(v,mid,.076,.032,line)\n                g.sphere(v,(.052,.051,.068),'Steel',7,5)\n            p1=V(mid)\n            g.rod(p1,p1+V((.0,.0,.373)),.112,'Steel',7)\n            g.box(p1+V((.0,.0,.574)),(.368,.186,.481),line)\n            g.rod(p1+V((.0,.0,.719)),p1+V((.0,.0,49.3)),.024,'Cable',7)\n            g.make('Útil de col·locació • '+tag,DECK,at-1,at+1,parent=o)\n"
    ],
    [
      "            if j==4 and i in (0,5,6,11):continue\n            if j==4 and k=='K' and i in (8,9):continue",
      "            if j==4 and i in (0,5,6,7,8,9,10,11):continue"
    ],
    [
      "            if i%3==0 and j in [2,3]:",
      "            if j<=3:gauze(g,b,c,z,j,outer)\n            if i%3==0 and j in [2,3]:"
    ],
    [
      "    q=pt(8,.19,1.,.5)",
      "    lightrod(g,sign,[pt(i,.0,.0,.0,.016) for i in range(9)]+[pt(8,.0,1.,.0,.016)])\n    q=pt(8,.19,1.,.5)"
    ],
    [
      "(127.084,.989,2,'wduck'",
      "(127.084,1.384,2,'wduck'"
    ],
    [
      "    for h,t,min0,role,off in",
      "    for h,t,min0,role,off in"
    ],
    [
      "(1131,-6.319,-8.731,9.438,.348),(1133,-3.167,-5.114,7.813,.216)",
      "(1131,-11.314,-12.731,9.993,.381),(1133,-4.483,-5.716,8.691,.216)"
    ],
    [
      "show(fly,1131,1142)",
      "show(fly,1133,1142)"
    ],
    [
      "DECK,1131,1143,parent=hook",
      "DECK,1133,1143,parent=hook"
    ],
    [
      "            g.rod((s*1.373,-.81,3.851),(s*1.406,.793,3.86),.059,belt,7)",
      "            g.rod((s*1.373,-.81,3.851),(s*1.406,.793,3.86),.059,belt,7)\n            g.beam((.193*s,.963*d,2.726),(1.513*s,.506*d,3.137),.136,.036,belt)\n            g.beam((s*1.52,.506*d,3.136),(s*1.437,.816*d,4.422),.142,.038,belt)\n            g.rod((s*1.437,.816*d,4.422),q,.037,'Cable',8)"
    ],
    [
      "    staged(g,'Al·leluia'",
      "    staged(g,'Al·leluia'"
    ]
  ],
  "estel": [
    [
      "-29.362,32.345,136.133,-11.123,11.273,127.351,36.188",
      "-30.233,33.645,135.833,-11.123,11.273,127.916,34.164"
    ],
    [
      "-28.197,29.371,135.437,-11.531,11.621,130.23,32.387",
      "-28.941,30.114,135.437,-11.963,11.937,131.312,31.449"
    ],
    [
      "-27.043,27.345,133.911,-11.312,11.368,130.635,33.148",
      "-27.644,27.866,133.911,-11.312,11.368,130.717,31.429"
    ],
    [
      "-25.791,24.863,130.545,-11.123,11.273,129.918,34.714",
      "-26.394,25.561,130.545,-11.123,11.273,129.643,32.411"
    ],
    [
      "-25.587,22.131,128.62,-11.123,11.273,129.644,34.711",
      "-26.041,23.216,128.62,-11.123,11.273,129.277,33.079"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preXA11")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
