"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "indians": [
    [
      "('sastre.npz' if label=='cseat' else 'peo.npz')",
      "({'cpush':'empeny','cseat':'sastre','creceive':'peo'}[label]+'.npz')"
    ]
  ],
  "performance": [
    [
      "('cseat','creceive')",
      "('cseat','creceive','cpush')"
    ]
  ],
  "rostres": [
    [
      "('cseat','cguide'",
      "('cpush','cseat','cguide'"
    ],
    [
      " if label=='ccrank':",
      " if label=='cpush':\n    pit=.223+.037*sin(T*t*2)\n    yaw=.032*sin(T*t)-.08\n if label=='ccrank':"
    ]
  ],
  "machina": [
    [
      "    actor=player(cat,(46.576,-26.772,.033),pi,'push',VEST,1.784,268,353,10,cap='3e372e')\n    anim(actor,'location',[(f,(46.574,bogie_y(f)-1.852,-.012)) for f in range(266,356)])",
      "    from empeny import push\n    actor=push(cat,bogie_y)"
    ],
    [
      "    g.rod((-1.54,.531,.996),(-1.54,-.531,.996),.036,'Timber',14)",
      "    g.rod((-1.54,.531,.996),(-1.54,-.531,.996),.034,oak(1,-1),24)\n    for s in [-1,1]:\n        g.rod((-1.54,.483*s,.996),(-1.54,.539*s,.996),.046,iron,16)\n        for d in [-.078,-.064,.065,.079]:\n            t=(.266+d)*s\n            g.rod((-1.54,t,.996),(-1.54,t+.012*s,.996),.0347,umber,16)"
    ]
  ],
  "roser": [
    [
      "            vdisc(g,xx,y-.096,zz,r*.288",
      "            g.rod((xx,y+.471,zz),(xx,y-.127,zz),r*.307,'Recess',22)\n            for a in [-pi/2.,.517,pi-.517]:\n                p=(xx+.338*r*cos(a),y-.112,zz+.338*r*sin(a))\n                g.rod(p,(p[0],y+.426,p[2]),.054*r,NAT,7)\n            vdisc(g,xx,y-.096,zz,r*.288"
    ],
    [
      "            # The lower moulding comes first.",
      "            # Dressed spandrels lock the three window heads into the adjoining courses.\n            for n0 in range(15):\n                z=5.965+n0*.242\n                rise=(z-h0)/rlight\n                g0=c(a+11.738+n0*.528,base,rot,drop=.069)\n                for sgn in [-1.,1.]:\n                    delta=1.667 if rise<.345 else 1.772-(rise-.345)*1.054 if rise<1.28 else .831-max(0.,rise-1.631)*.688\n                    edge=xx+sgn*max(delta*rlight,.148)\n                    w0=abs(xx-edge)\n                    if w0<1.925:\n                        g0.roughblock(xx+sgn*(w0+.5*(1.93-w0)),front+.22,z+.127,1.93-w0,.487,.237,.006,rng.choice(mc),.005)\n            g0=c(a+14.951,base,rot)\n            for sgn in [-1.,1.]:\n                g0.rod((xx+sgn*.098,front-.157,h0-.034),(xx+sgn*.146,front-.128,5.926),.112,CUT,8)\n                g0.rod((xx+sgn*1.742*rlight,front-.147,h0+.077),(xx+sgn*1.633*rlight,front+.081,h0-.576),.131,REL,8)\n                g0.rod((xx+sgn*.522*rlight,front-.15,h0-.304),(xx+sgn*.419*rlight,front-.068,5.978),.119,NAT,9)\n            # The lower moulding comes first."
    ],
    [
      "[oak(2,0),oak(2,1),'Timber','624b36','544532','67513a']",
      "[oak(2,-1),oak(2,-1),'Timber','5a422c','57452e','635039']"
    ]
  ],
  "mitra": [
    [
      "    g.strip(rings,m)\n    dark=smalt('64594d',.058)",
      "    g.strip(rings,m)\n    back=smalt('50463e',.059)\n    g.prism([(w*.46*u,-.322-.025*v,h*.522*v) for u,v in loop(6,pi/2)],(0,.123,0),back)\n    dark=smalt('594e41',.058)"
    ],
    [
      "h*.693,dark,.145",
      "h*.693,dark,.174"
    ],
    [
      "ivory,gold,red,ink,honey,pearl,cream,clay=glass()\n    palette",
      "ivory,gold,red,ink,honey,pearl,cream,clay=glass()\n    palette"
    ],
    [
      ".03)/4;v=(d+.947",
      ".03)/4;v=(d+.947"
    ],
    [
      "            row=[(red,ivory,red,ivory)",
      "            row=[(ivory,red,ivory,red)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preAD11")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
