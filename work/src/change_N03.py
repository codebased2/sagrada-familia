"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "apse": [
    [
      "                    g.box((.01*j",
      "                    g.box((.01*j",
      1
    ],
    [
      "from crypt import *",
      "from crypt import *\nfrom absidioles import fieldside,tracery,works"
    ],
    [
      "    w=L*.785;r=w*.5;rise=w*.787;h=11.89",
      "    w=L*.785;r=w*.5;rise=w*.787;h=11.89\n    tracery(c,center,theta,L,k,t)"
    ],
    [
      "        apse_engine()",
      "        works(A3)\n        fieldside(A3)"
    ],
    [
      "struck=round(251.9+(i%3)*2.071+.73*(10-k))",
      "struck=round(251.9+(i%3)*2.071+.73*(10-k))\n                if i==4:struck=270\n                if i==1:struck+=3"
    ],
    [
      "g.cyl(0,0,z,z+1.462,r,EARLY,4,r-.157,pi/4)",
      "g.cyl(0,0,z,z+1.462,r,EARLY,4,r-.157,pi/4)\n            g.cyl(0,0,z+.017,z+.147,r+.062,CUT,4,r+.02,pi/4)\n            g.cyl(0,0,z+.745,z+.815,r-.056,EARLY,4,r-.09,pi/4)\n            for s in (-1,1):\n                if j in (1,3,4,5):\n                    vine(g,(s*r*.61,-r*.644,z+.162),(s*r*.841,-r*.917,z+.585),.195,REL,j)\n                    g.rod((s*r*.636,-r*.69,z+.163),(s*r*.786,-r*.801,z+.331),.064,CUT,7,.041)"
    ],
    [
      "            if j==5:\n                g.roughblock",
      "            if j==5 and k in [1,6]:\n                g.roughblock"
    ],
    [
      "r=1.491-j*.1499",
      "r=1.491-j*.1499"
    ],
    [
      "g.cyl(0,0,47.344,47.676,.554,CUT,8,.493)",
      "g.cyl(0,0,47.344,47.676,.588,CUT,8,.49)"
    ],
    [
      "    if high:\n        g=c(t+47",
      "    for row in range(4):\n        g=c(t+37+2*row,center,angle,drop=.071)\n        for s in (-1,1):\n            z0=28.342+2.022*row\n            y0=-1.338+.108*row\n            # Slender engaged members that separate the rising lances.\n            g.cyl(s*.497,y0,z0,z0+2.073,.095,CUT,7,.088)\n            g.cyl(s*.493,y0,z0+1.96,z0+2.036,.147,EARLY,7,.169)\n            g.pipe([(s*.478,y0,z0+.489),(s*.48,y0+.161,z0+1.22),(s*.55,y0+.581,z0+1.611)],.067,CUT,6)\n            if row>=2:\n                g.cyl(s*.563,y0+.29,z0-.884,z0+2.01,.287,EARLY,6,.171)\n                g.cyl(s*.534,y0+.402,z0+1.81,z0+2.347,.233,CUT,6,.094)\n    if high:\n        g=c(t+47"
    ],
    [
      " (206,1,3,41,7.69,",
      " (206,1,7,35,6.97,"
    ],
    [
      " (220,1,-27.33,38,4.264,",
      " (220,1,-28.331,38,4.264,"
    ],
    [
      "(269,2,-194.4,12.814,6.314,'ffd39b',.984,.263)",
      "(260,2,-191.4,15.762,6.394,'ffdbac',.922,.282),\n (269,0,-196.5,10.319,5.68,'ffce8c',1.036,.263)"
    ],
    [
      "        return ((r*cos(a),Y0+r*sin(a),z),(9.027*(1-k),32.583+4.16*k,h),32.86-3.424*k-3.141*sin(pi*k)-1.437*sin(pi*k)**2)",
      "        # The bell-shaped apse becomes a landmark in the agricultural outskirts.\n        # Pivot on the crossing, then rise high enough to show the construction on the east front.\n        a-=.213*ease((t-.36)/.781)\n        j=ease((t-.541)/.611)\n        r+=47.382*j\n        z+=59.536*j\n        x=9.026*(1.-k)+7.229*j\n        y=32.583+4.16*k-12.475*j\n        h-=9.364*j\n        focal=32.86-3.424*k-3.141*sin(pi*k)-1.437*sin(pi*k)**2-1.321*j\n        return ((r*cos(a),Y0+r*sin(a),z),(x,y,h),focal)"
    ]
  ],
  "early": [
    [
      "CriptaN",
      "AbsisN"
    ],
    [
      "    apse(True)",
      "    apse(True)"
    ],
    [
      "(186,.249),(269,.249)",
      "(186,.226),(206,.17),(218,.139),(237,.161),(260,.223),(269,.249)"
    ],
    [
      "sc.cycles.diffuse_bounces=2",
      "sc.cycles.diffuse_bounces=2"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preN03")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
