"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "culminacio": [
    [
      "        start=max(SCHEDULE[k]+1,1247+j%3)",
      "        start=max(SCHEDULE[k]+1,1246+[0,1,3,2][j])"
    ],
    [
      "        for sgn in (-1.,1.):\n            b=ZZ*z+sgn*X*1.219",
      "        rbal=Random(2758+j*117)\n        for sgn in (-1.,1.):\n            b=ZZ*z+sgn*X*1.219"
    ],
    [
      "            g.beam(b+sgn*X*.127+A*2.114,b+sgn*X*.127+A*6.171,.116,.172,iron)",
      "            g.beam(b+sgn*X*.127+A*2.114,b+sgn*X*.127+A*6.171,.116,.172,iron)\n            # Ring sockets, fixings, webs and pin clips on the outside of the step.\n            for dd in (2.273,3.475,4.928,6.109):\n                t=b+sgn*X*.171+A*dd\n                for h in [.041,.512,1.007]:\n                    p=t+h*ZZ\n                    g.rod(p-.061*ZZ,p+.061*ZZ,.053,zinc,8)\n                    g.rod(p+.043*X*sgn,p+.137*X*sgn,.02,rust,7)\n                g.rod(t-ZZ*.206+A*.141,t-ZZ*.844-A*.616,.019,zinc,7)\n                g.beam(t-.229*ZZ,t-.223*ZZ-X*sgn*2.224,.085,.116,rail)\n                g.rod(t-.224*ZZ,t-1.222*ZZ-sgn*X*.133,.028,rail,8)\n                if rbal.random()<.686:\n                    p=t+.539*ZZ\n                    g.rod(p-X*sgn*.451,p+X*sgn*.115,.008,rail,6)\n                    g.rod(p-X*sgn*.396,p-.506*ZZ,.015,zinc,7)\n            if j in (1,2) and sgn==1 or j==0 and sgn==-1:\n                # Soft tools, coiled wire rope and a ratchet box.\n                p=b-X*sgn*.209+A*rbal.uniform(4.674,5.741)\n                g.box(p+ZZ*.151,(.448,.342,.298),cobalt,atan2(A.y,A.x))\n                g.box(p+ZZ*.305,(.482,.347,.048),blue,atan2(A.y,A.x))\n                for u in (-.118,.13):\n                    q=p+A*u+ZZ*.269\n                    g.rod(q-X*.191,q+X*.191,.016,zinc,7)\n                for u in range(6):\n                    p1=p+ZZ*(.049+u*.02)-A*.39\n                    g.hoop(*p1,.138+.011*sin(u*1.196),.013,webbing()[(j*5)%6],17,5)\n                g.rod(p+.177*ZZ,p+.181*ZZ-X*sgn*.473,.026,rust,7)"
    ],
    [
      "        for d in (2.903,3.014,5.916):",
      "        for d in (2.903,3.014,5.916):\n            if rbal.random()>.541:continue"
    ],
    [
      "        g.make('Passera • '+NOMS[k],QUADRILLA,start,off)",
      "        # A pair of low rope stays between the landing poles.\n        for sgn in (-1.,1.):\n            q=A*2.317+X*sgn*1.416+ZZ*(z+.993)\n            p=A*5.906+X*sgn*1.453+ZZ*(z+.812+rbal.random()*.14)\n            g.pipe([q.lerp(p,i/13.)-ZZ*.193*sin(pi*i/13.) for i in range(14)],.012,rail,6)\n        g.make('Passera • '+NOMS[k],QUADRILLA,start,off)"
    ],
    [
      "    if not cut:skyline(first,last)\n    if not cut or",
      "    if not cut:\n        skyline(first,last)\n        from gloria import chapel\n        chapel(first,last,0)\n    if not cut or"
    ],
    [
      "(1219,.129),(1249,.128)",
      "(1219,.101),(1229,.084),(1249,.103)"
    ]
  ],
  "muntadors": [
    [
      "g.beam(pt(d1,.063),pt(d2,.063),.051,.148,rust)",
      "g.beam(pt(d1,.063),pt(d2,.063),.051,.148,rust if A.x<0. or X.x*side>0. else zinc)\n    for i in range(13):\n        p=pt(blend(d1,d2,(i+.113)/13.),.063,.031)\n        g.rod(p,p+X*side*.024,.023,rail,6)"
    ],
    [
      "            g.beam(p(-.772*s,.38*l,h),",
      "            g.beam(p(-.772*s,.38*l,h),"
    ]
  ],
  "gloria": [
    [
      "(sign*34.726,-63.887,.0)",
      "(sign*34.726,-58.311,.0)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preTorn13")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
