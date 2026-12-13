"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "guests/cota.py": [
    [
      "from refit import *",
      "from refit import *\nfrom corda import ropehand,seam"
    ],
    [
      "            for j,f in enumerate(frames):",
      "            # The shorter worker hauls the line instead of mirroring the\n            # palm contact. The other hand stays inboard during the lift.\n            if sign<0 and inner:\n                hx=table((1179,-.262),(1183,-.349),(1186,-.433),(1189,-.405),(1191,-.361),(1194,-.431),(1197,-.394),(1200,-.345),(1202,-.312))\n                hy=table((1179,.426),(1182,.459),(1186,.387),(1189,.338),(1192,.476),(1194,.441),(1197,.363),(1200,.432),(1202,.511))\n                hz=table((1179,1.12),(1182,1.284),(1186,1.413),(1188,1.386),(1192,1.203),(1194,1.187),(1197,1.079),(1200,1.017),(1202,1.031))\n                u[:]=1.\n            if not inner:\n                u=bias(frames,1182.,1187.)\n                reach=.88*u\n            for j,f in enumerate(frames):"
    ],
    [
      "                if f>=1192 and f<=1199:",
      "                if sign<0 and inner:\n                    w=np.array([hx[j],hy[j]-Y,hz[j]])\n                if not inner:\n                    # Elbow bent beside the torso, on the standing rail.\n                    wt=np.array([x*1.336,.373-.032*sign-Y,1.073+.023*np.cos(.517*f+sign)])\n                    w=(1.-u[j])*old+u[j]*wt\n                if f>=1192 and f<=1199:"
    ],
    [
      "                outer=unit(np.array([side*(.435 if inner and sign>0 else .987),.06,-.83]))",
      "                outer=unit(np.array([side*(.511 if inner and sign>0 else .286 if inner else .616),.06,-1.117]))"
    ],
    [
      "    straps,ff,mm,points=harness(v,arms,seq)",
      "    seam(seq,v,arms,F,ma,mark,sign)\n    straps,ff,mm,points=harness(v,arms,seq)"
    ],
    [
      "    hands=[]",
      "    hands=[];guide=[]"
    ],
    [
      "            surf.geom(f,side,a[j+'hand'][i],a[j+'wrist'][i],a[j+'elbow'][i],edge,relax,a[j+'wrist'][i,1]*H,ang)",
      "            if sign<0 and inner:\n                guide.append(ropehand(surf,f,a[j+'wrist'][i],a[j+'elbow'][i],edge))\n            else:\n                if inner:\n                    ang+=np.interp(f,[1180,1189,1192,1194,1197,1200],[.04,.121,.287,.213,.107,-.021])\n                else:relax=max(.712,relax)\n                surf.geom(f,side,a[j+'hand'][i],a[j+'wrist'][i],a[j+'elbow'][i],edge,relax,a[j+'wrist'][i,1]*H,ang,tailored=True)"
    ],
    [
      "co=seq,f=F,m=ma,t=mark,ring=points",
      "co=seq,f=F,m=ma,t=mark,ring=points,guide=np.asarray(guide)"
    ]
  ],
  "guests/sastre.py": [
    [
      "wall=-.479,ang=None):",
      "wall=-.479,ang=None,tailored=False):"
    ],
    [
      "    palm=unit(np.cross(direction,up))*float(-side)",
      "    if tailored:up=-up\n    palm=unit(np.cross(direction,up))*float(-side)"
    ],
    [
      "    self.ring(np.array(loops),5,side>0)\n    def at(x,y,z):",
      "    self.ring(np.array(loops),5,side>0)\n    if tailored:\n        rim=[]\n        for u,r in [(-.322,.046),(-.301,.047),(-.244,.048),(-.197,.047),(-.162,.0478),(-.141,.0467),(.031,.0466),(.085,.043),(.093,.041)]:\n            rim.append(E+(W-E)*u+(co*span+.986*si*b)*(r+.0011*np.cos(ph*9)[:,None]))\n        self.ring(np.array(rim),6,side>0)\n    def at(x,y,z):"
    ],
    [
      "            y=y0+y0*(.31*t)+(.0018+.0051*relax)*np.sin((t+j*.12)*pi)",
      "            y=y0+y0*(.31*t)+(.0018+.0051*relax)*np.sin((t+j*.12)*pi)\n            if tailored:\n                y+=.0017*np.sin(j*1.617+t**2)+.013*t*np.cos(j*.941+1.937)*relax\n                x-=.0081*t**1.74*(j%3*.41+relax)"
    ],
    [
      "            return at(x,y,d)",
      "            if tailored:d+=.0032*np.sin(j*1.287-.7)*np.sin(t*pi)+.0116*t*t*relax\n            return at(x,y,d)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preCorda12")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
