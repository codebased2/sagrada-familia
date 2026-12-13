"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "tetramorf": [
    [
      "(1122,1124,1125,1126,1127,1132),'K':(1123,1128,1130,1132,1141,1148)",
      "(1121,1123,1125,1126,1127,1133),'K':(1128,1129,1131,1132,1141,1148)"
    ],
    [
      "(1146,1148,1149,1151,1153,1158),'J':(1147,1150,1152,1154,1157,1161)",
      "(1146,1149,1151,1154,1156,1161),'J':(1147,1152,1153,1155,1158,1162)"
    ],
    [
      "(1142,.0,.0,.0,.0),\n        (1143,.0,.0,1.569,.0),(1144,.019,-.091,3.497,.161)",
      "(1142,.0,.0,-.362,.0),\n        (1143,.0,.0,.739,.0),(1144,.0,.0,2.994,.0)"
    ],
    [
      "    g=Geo((0.,0.,-DROP))\n    for s in [-1,1]:\n        for d in [-1.,1.]:\n            # From a forged shackle to the armour on the back of the shoulder.\n            u=V((s*1.087,d*.771,3.251))\n            p=V((s*1.383,.822*d,4.011));q=V((1.018*s,.462*d,6.623))\n            g.beam(u,p,.141,.029,belt)\n            g.beam(p,q,.104,.026,belt)\n            g.rod(q,q+V((0.,0.,.277)),.059,'Steel',9)\n            g.beam(q+V((0.,0.,.261)),(.0,.0,DROP-.798),.089,.022,sling)\n            g.rod(p,p+V((0.,.107,.216)),.118,rubber,9)\n            g.rod((s*1.373,-.81,3.851),(s*1.406,.793,3.86),.059,belt,7)\n            g.beam((.193*s,.963*d,2.726),(1.513*s,.506*d,3.137),.136,.036,belt)\n            g.beam((s*1.52,.506*d,3.136),(s*1.437,.816*d,4.422),.142,.038,belt)\n            g.rod((s*1.437,.816*d,4.422),q,.037,'Cable',8)\n    g.rod((0.,.0,DROP-.977),(.0,.0,DROP-.61),.133,'Steel',9,.061)\n    g.make('Marc • quatre eslingues',DECK,1133,1143,parent=hook)\n",
      "    def rig(level,fall,slip):\n        # All four belts stay on the protected marble. Canvas tails fall\n        # after the upper steel thimbles have been released. Advance the\n        # shutter through a slack stage before withdrawing the four links.\n        g=Geo((.0,.0,-DROP-level))\n        for s in [-1.,1.]:\n            for d in [-1.,1.]:\n                u=V((s*1.087,d*.771,3.251))\n                p=V((s*1.383,.822*d,4.011))\n                f=V((s*1.437,.816*d,4.422))\n                a=V((1.018*s,.462*d,6.623))\n                r=a+V((-.513*slip*s,-.362*slip*d,level-.121*slip))\n                q=a+V((.176*s*fall,.223*d*fall,-.362*fall))\n                q=q.lerp(V((s*1.552,d*1.242,3.31-.218*d)),slip)\n                g.beam(u,p,.141,.029,belt)\n                g.rod(p,p+V((0.,.107,.216)),.118,rubber,9)\n                g.rod((s*1.373,-.81,3.851),(s*1.406,.793,3.86),.059,belt,7)\n                g.beam((.193*s,.963*d,2.726),(1.513*s,.506*d,3.137),.136,.036,belt)\n                g.beam((s*1.52,.506*d,3.136),f,.142,.038,belt)\n                end=V((0.,0.,DROP-.798+level))\n                for j in range(9):\n                    def bowed(w,t,b,shift):\n                        return w.lerp(t,b)+sin(pi*b)*shift\n                    def web(b):\n                        start=p.lerp(f,slip)\n                        mid=V((.351*fall*s,.471*fall*d,.016*fall))\n                        mid=mid.lerp(V((.274*s,.591*d,.931)),slip)\n                        return bowed(start,q,b,mid)\n                    def link(b):\n                        return bowed(f,q,b,V((.291*fall*s,-.257*fall*d,.318*slip)))\n                    def upper(b):\n                        return bowed(r+V((0.,0.,.261)),end,b,V((.091*s*fall,.066*d*fall,-.011)))\n                    l=j/9.;h=(j+1)/9.\n                    g.beam(web(l),web(h),.104,.026,belt)\n                    g.rod(link(l),link(h),.037,'Cable',8)\n                    g.beam(upper(l),upper(h),.089,.022,sling)\n                g.rod(r,r+V((0.,0.,.277)),.059,'Steel',9)\n                g.sphere(q,(.078,.072,.067),'Steel',8,5)\n        g.rod((0.,.0,DROP-.977+level),(.0,.0,DROP-.61+level),.133,'Steel',9,.061)\n        return g\n    g=rig(.0,.0,.0)\n    straps=g.make('Marc • quatre eslingues',DECK,1133,1145,parent=hook)\n    straps.shape_key_add(name='Tensió',from_mix=False)\n    for t,level,fall,slip in [(1142,-.362,1.,.0),(1143,.739,.861,.721),(1144,2.994,.021,1.)]:\n        other=rig(level,fall,slip)\n        assert len(g.v)==len(other.v)\n        shape=straps.shape_key_add(name='Desenganxament %d'%t,from_mix=False)\n        shape.data.foreach_set('co',np.ascontiguousarray(other.v,dtype='f').ravel())\n        anim(shape,'value',[(t-1,.0),(t,1.),(t+1,.0)])\n"
    ],
    [
      "def petites():",
      "STEPS=(-2.284,-2.,-1.772,-1.234,-1.,-.764,-.223,.0)\ndef span(at):\n    return 2 if at in [1123,1125,1131,1149,1151,1158] else 1\ndef tween(at,t,h):\n    length=span(at)\n    a=t-at\n    off=prop(a,[(-2.284,.318),(-2.,.179),(-1.772,.083),(-1.234,.02),(-1.,.006),(-.764,.0),(.0,.0)])\n    y=prop(a,[(-2.284,1.798),(-2.,1.384),(-1.772,1.091),(-1.234,.529),(-1.,.291),(-.764,.149),(-.223,.011),(.0,.0)])\n    return V((off*(1. if at%2 else -1.),off*.731,h*y*(1.771 if length==2 else 2.781)))\ndef petites():"
    ],
    [
      "            for dt in (-.127,.0,.131):\n                v=Quaternion((0.,0.,1.),a)@mid\n                u=clamp((.223-dt)/.676)\n                v+=V((x+.04*u,y+.05*u,BASE_EV+.767+h*(1.+1.11*u)))\n                rows.append((t-1+dt,*v,a))\n",
      "            for tick in range(-span(t),0):\n                for dt in (-.127,.0,.131):\n                    v=Quaternion((0.,0.,1.),a)@mid\n                    v+=V((x,y,BASE_EV+.767))+tween(t,t+tick+dt,h)\n                    rows.append((t+tick+dt,*v,a))\n"
    ],
    [
      "o=g.make(PARTS[k]+' • '+tag,cat,None if at<=first else at-1)",
      "life=span(at) if tag!='Al·leluia' else 1\n    o=g.make(PARTS[k]+' • '+tag,cat,None if at<=first else at-life)"
    ],
    [
      "anim(o,'location',[(at-1.453,(x+.04,y+.05,BASE_EV+rise*2.11)),(at-.777,(x,y,BASE_EV+rise)),(at,(x,y,BASE_EV))])",
      "offset=V((x,y,BASE_EV))\n        anim(o,'location',[(at+dt,offset+tween(at,at+dt,rise)) for dt in STEPS if dt>=-life-.3])"
    ],
    [
      "DECK,at-1,at,parent=o",
      "DECK,at-life,at,parent=o"
    ]
  ],
  "estel": [
    [
      "(1145,0,-19.56,14.41,5.071,'ffcc86',.843,.314)",
      "(1145,1,-55.52,26.41,6.451,'ffdc97',.911,.374)"
    ],
    [
      "(1145,-.19)",
      "(1145,-.051)"
    ]
  ],
  "cimboris": [
    [
      "129.87,134.70,139.50",
      "129.87,135.,139.50"
    ],
    [
      "1118.,1129.,1142.,1155.,1166.,1177.,1198.",
      "1118.,1127.,1130.,1145.,1161.,1177.,1198."
    ],
    [
      "1116.,1118.,1120.]",
      "1116.,1117.,1119.]"
    ]
  ],
  "viatge": [
    [
      "(1158,11.336,-11.271,140.86,6.321),(1162,16.883,-8.712,141.804,6.717)",
      "(1158,10.916,-11.41,141.226,6.314),(1159,5.793,-4.693,141.448,6.412),(1160,1.892,-5.548,139.28,6.511),(1161,-4.448,-3.522,138.87,6.605),(1162,-6.225,-1.292,141.804,6.717)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preSling11")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
