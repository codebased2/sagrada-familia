"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "creu": [
    [
      "z,1.871,a",
      "z,1.546,a"
    ],
    [
      "z+1.193,1.841,a",
      "z+1.193,1.539,a"
    ],
    [
      ".00663+rng.uniform(-.00091,.00094)",
      ".00447+rng.uniform(-.00069,.00076)"
    ],
    [
      ".159*scale,.00203",
      ".159*scale,.00184"
    ],
    [
      "'f4f3ee',.363,.042",
      "'f1f0ee',.389,.041"
    ],
    [
      ".321+.14*cos(1.74*j)",
      ".294+.127*cos(1.74*j)"
    ],
    [
      ".218+.054*cos(j*1.616)",
      ".239+.041*cos(j*1.616)"
    ]
  ],
  "finestra": [
    [
      "    for B,C,s in [(X,Y,-1.)",
      "    # Sew the cloth across the arris. Both half-covers turn around the\n    # same steel corner and continue just beyond their edge tapes.\n    for side in [-1.,1.]:\n        def piping(t,u):\n            r,l=dimensions(k,t)\n            rip=.004*sin(t*33.6+side)+.008*sin(t*6.)\n            x=l*sqrt(2.)+.095-.047*abs(u)**1.31+rip\n            return A*(HALF+t*H)+side*AXES[k][1]*x+ZZ*(.139*u+.011*sin(14.*t+side))\n        for j in range(52):\n            a=.003+.995*j/52.;b=.003+.995*(j+1)/52.\n            for i in range(8):\n                u=i/4.-1.;v=(i+1)/4.-1.\n                loop=[piping(a,u),piping(b,u),piping(b,v),piping(a,v)]\n                if side>0:loop.reverse()\n                g.panel(loop,cream if abs(i-3.5)<1. else ivory,smooth=True)\n            g.rod(piping(a,.231),piping(b,.231),.011,pale,6)\n    for B,C,s in [(X,Y,-1.)"
    ],
    [
      "                g.rod(q-.117*R,q+.117*R,.071,alert,9)",
      "                # Steel trunnion with a painted washer and castellated pin.\n                g.rod(q-.117*R,q+.117*R,.071,scarlet,13)\n                for r0 in [-1.,1.]:\n                    g.rod(q+R*(.114*r0),q+R*(.126*r0),.054,iron,13)\n                    g.rod(q+R*(.124*r0),q+R*(.146*r0),.041,rail,6)\n                    tip=q+.14*r0*R\n                    g.rod(tip-U*.064,tip+U*.054,.007,rail,6)"
    ],
    [
      "                base=A*(HALF+(.233 if not j else .611)*H)+R*side*(1.89 if not j else 2.374)-U*.117\n                g.beam(base,q,.037,.021,scarlet)\n                g.rod(base,base-U*.261,.041,navy,8)\n                for a in range(4):\n                    low=base-U*.251\n                    pts=[low-U*.711*sin(v*.5)+.067*R*sin(v+a)+bow*.12*A*sin(v*.5+a) for v in circle(16)]\n                    g.pipe(pts+[pts[0]],.009,cord,6)\n",
      "                d=.069 if not j else .489\n                r,l=dimensions('G',d)\n                base=A*(HALF+d*H)+R*side*(l*sqrt(2.)+.145)\n                g.box(tuple(base),(.064,.106,.142),navy)\n                g.rod(base-.061*A,base+.061*A,.029,rail,8)\n                g.rod(base+.018*side*R,base+.018*side*R-U*.147,.019,navy,7)\n                for a in range(3):\n                    low=base+.033*side*R-U*.118\n                    pts=[low-U*(.657+.011*a)*sin(v*.5)+.046*R*sin(v+a*.21)+(.037+.043*bow)*A*sin(v+a*.019) for v in circle(24)]\n                    g.pipe(pts+[pts[0]],.008,cord,6)\n"
    ],
    [
      "g.beam(a,b,.053,.028,tie",
      "g.beam(a,b,.044,.027,tie"
    ]
  ],
  "culminacio": [
    [
      "'fff0d3',.689,.148",
      "'fff1da',.731,.165"
    ],
    [
      "'ffeccf',.671,.152",
      "'ffeed3',.717,.172"
    ],
    [
      "'ffeac9',.664,.156",
      "'ffecd2',.692,.179"
    ],
    [
      "18.716)],6.833",
      "18.716)],7.686"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preTremp13")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
