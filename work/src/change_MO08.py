"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "ametlla": [
    [
      "ARM=1.303\n",
      ""
    ],
    [
      "fibre=pbr('Motlles • contramotlle verd','406055','metal_plate',2.2,.274,.004,.488,.231) if False else mat(",
      "fibre=mat("
    ],
    [
      "def cintra(g,theta,close,mode):",
      "def cintra(g,theta,mode):"
    ],
    [
      "cintra(g,a,True,j)",
      "cintra(g,a,j)"
    ],
    [
      "cintra(g,k*pi*.5,False,(k+j)%4)",
      "cintra(g,k*pi*.5,(k+j)%4)"
    ],
    [
      "plate(p,t*(1.294+.218*k),0.,-.021,2.339,.209,board((2*k+1)%4),hi,axis=1)",
      "p.box((t*(1.294+.218*k),0.,-.052),(.207,2.333,.062),board((2*k+1)%4))"
    ],
    [
      "s*1.378,role",
      "s*1.378,role"
    ]
  ],
  "llevadores": [
    [
      "    assisted(cat,foot,66.612,42.",
      "    h=assisted(cat,foot,66.612,42."
    ],
    [
      "       (726,-9.82,-42.71,28.69,1.038),(729,-13.9,-41.11,15.54,.82),\n       (731,-14.3,-41.,14.84,.617),(735,-8.6,-38.61,37.94,.79),\n       (741,25.3,-35.67,33.662,.914),(743,28.53,-34.88,11.803,1.164),\n       (746,24.732,-35.281,13.16,1.254),(749,11.92,-42.67,31.04,.827),\n       (753,-.187,-39.448,35.177,.524),(756,-7.41,-37.52,29.619,.171),\n       (758,-7.461,-37.42,28.112,.052),(761,-6.51,-37.017,37.57,-.031),\n",
      "       (726,-9.82,-42.71,28.69,1.038),(729,-4.177,-47.3,9.486,.322),\n       (731,-1.721,-49.201,3.619,.187),(732,-1.697,-49.203,3.623,.186),\n       (733,-.212,-49.,6.962,.166),(734,1.247,-48.731,6.27,.134),\n       (735,1.294,-48.718,5.941,.127),(736,1.294,-48.718,5.941,.127),\n       (739,.698,-48.249,18.873,.231),(741,-1.269,-48.447,30.384,.172),\n       (742,-3.559,-47.338,30.821,.134),(743,-5.736,-46.217,28.446,.073),\n       (745,-7.521,-45.091,23.364,-.012),(746,-7.509,-45.012,21.478,-.005),\n       (747,-7.5,-45.,20.532,.0),(749,-7.5,-45.,20.532,.0),\n       (751,-7.549,-44.381,28.552,-.031),(753,-6.774,-42.167,34.317,.263),\n       (756,-7.41,-37.52,34.619,.171),(758,-7.461,-37.42,31.112,.052),\n       (761,-6.51,-37.017,41.57,-.031),\n"
    ],
    [
      "[(716,768,-1),(769,784,1)])",
      "[(716,733,-1),(769,784,1)])\n    from ametlla import wait,supports\n    wait(cat,h);supports(cat)"
    ]
  ],
  "forques": [
    [
      "    corolla(c,x,y,z,n,m,f+11.114,sign,construction)",
      "    if construction and n==8 and x<0 and abs(y+45.)<.001:f+=6.7\n    corolla(c,x,y,z,n,m,f+11.114,sign,construction)"
    ]
  ],
  "esperes": [
    [
      "                at=fust(j,u,sign)",
      "                at=fust(j,u,sign)+(6.7 if j==0 and n==8 and x<0 else 0.)"
    ]
  ],
  "naus": [
    [
      "    horizon(sc,(.482,.572,.712,1),.211)",
      "    horizon(sc,(.482,.572,.712,1),.211)\n    from together import combined\n    combined(sc)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preMO08")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
