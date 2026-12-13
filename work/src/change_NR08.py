"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "ametlla": [
    [
      "b=751+(1,2,0,2)[j]",
      "b=757+(1,2,0,3)[j]"
    ],
    [
      "at+(24 if hi",
      "at+(32 if hi"
    ],
    [
      "743,755,742,13.",
      "742,761,742,16."
    ],
    [
      "742,754,742,12.",
      "742,760,742,15."
    ]
  ],
  "naus": [
    [
      "(778,3,-77,47,3.211,'fff9eb',4.348,.361)",
      "(778,1,-77,47,4.774,'ffefd5',2.345,.32)"
    ],
    [
      "(789,1,-126,36,6.852",
      "(789,1,-126,36,5.913"
    ]
  ],
  "llevadores": [
    [
      "(790,18.671,-12.568,61.437,.126)",
      "(788,-11.162,-20.447,57.772,.624),(790,-22.173,-19.225,61.437,.126)"
    ]
  ],
  "forques": [
    [
      "    g.strip(layers,m,True,True,True)\n    for a in circle(4):\n        escut(g,a,r,r*1.102,center,m)",
      "    if construction and n==12:\n        from collarets import falsework\n        falsework(c,x,y,z,r,f,height)\n        for tier in range(4):\n            g=c(f-1.519+tier*.711,(x,y,z),drop=.041)\n            g.strip(layers[tier*6:tier*6+7],m,True,True,True)\n    else:g.strip(layers,m,True,True,True)\n    for j,a in enumerate(circle(4)):\n        if construction and n>=8:g=c(f+.552+.281*((j+(sign<0))%4),(x,y,z),drop=.041)\n        escut(g,a,r,r*1.102,center,m)\n    g=c(f+.378,(x,y,z),drop=.033)"
    ],
    [
      "    for k in range(3):\n        g.hoop(0,0,.054+k",
      "    # Thin lead dressings at the stone interfaces. \n    for zz in [-.745,.727]:\n        g.pipe([p for p in layers[4 if zz<0 else 20]],.0087,'8d8172',5,True)\n    for k in range(3):\n        g.hoop(0,0,.054+k"
    ]
  ],
  "apse": [
    [
      "if j%2==0:vine(g,V(p),V(p)+V((.069*cos(a0),.069*sin(a0),.384)),.095,REL,a0)",
      "if j%2==0:vine(g,V(p),V(p)+V((.069*cos(a0),.069*sin(a0),.384)),.095,REL,a0)\n                # Deep returns and curled crockets on the inside too, where the\n                # cornices read against sky prior to closure of the crossing.\n                if j and j<6:\n                    for side in [-1.,1.]:\n                        b=a0+.117*side\n                        p0=polar(.0,.0,z+.27,r-.037,b)\n                        end=polar(.0,.0,z+.698+.141*sin(j+k),r+.189,b+.107*side)\n                        vine(g,p0,end,.138,REL,j+a0)\n                        g.sphere(end,(.071,.077,.087),CUT,7,5,.087)\n                g.rod(polar(0.,0.,z+.941,r-.078,a0),polar(0.,0.,z+.975,r-.112,a0),.117,CUT,6,.109)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preNR08")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
