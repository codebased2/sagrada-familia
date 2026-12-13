"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "traceria": [
    [
      "from portal import *",
      "from portal import *\nfrom math import acos"
    ]
  ],
  "portal": [
    [
      "    for side in [-1,1]:\n        g=g0(21)\n        x=side*2.625\n        for j in range(2):\n            u=x+(j-.5)*2.27\n            g.arch(u,5.825,19.9,1.022,2.173,n,.236,1.57,18,.73)\n            for s in [-1,1]:\n                g.cyl(u+s*1.074,5.91,15.4,19.9,.182,n,8)\n            for s in [-1,1]:\n                g.arch(u+.476*s,6.102,19.52,.437,.97,n,.092,.72,12,.56)\n            g.cyl(u,6.102,15.399,19.592,.111,n,7)\n            ringfv(g,u,6.129,20.742,.442,.09,n,16)\n            if modern:\n                g.lancet(u,5.383,15.32,2.051,5.763,'Glass',d,.052,.122)\n        ellipse_rose(g,x,5.825,23.162,1.727,1.728,7,'Glass',n,.175,modern)\n        g.arch(x,5.678,21.52,2.298,3.978,n,.457,1.98,16,.448)\n    g=g0(31.3)\n    ellipse_rose(g,0,5.8,28.84,3.389,3.389,16,'Glass',n,.229,modern)\n    ringfv(g,0,5.668,28.84,3.93,.328,m,32)\n    for j in range(16):\n        q=j*T/16\n        u,v=cos(q),sin(q)\n        ringfv(g,u*2.529,5.926,28.84+v*2.529,.411,.103,n,12)\n    for j in range(6):\n        g=g0(31.97+j*.676)\n        g.arch(0,5.555+j*.338,24.36,5.29+.203*j,9.317+.484*j,n,.353,.674,22,.341)\n    for i in range(22):\n        g=g0(15.653+i*.91)\n        for s in [-1,1]:\n            g.box((s*7.875,4.497,15.7+i*.918),(4.274,2.856,.931),m)\n    for i in range(6):\n        g=g0(34.127+i*.48,2.2)\n        g.box((0,1.723,34.137+i*.466),(11.878-i*.265,6.817,.473),m)\n",
      "    if code=='P':\n        from traceria import tracery\n        tracery(c,base,angle,m,n,d,modern)\n    else:\n        for side in [-1,1]:\n            g=g0(21)\n            x=side*2.625\n            for j in range(2):\n                u=x+(j-.5)*2.27\n                g.arch(u,5.825,19.9,1.022,2.173,n,.236,1.57,18,.73)\n                for s in [-1,1]:\n                    g.cyl(u+s*1.074,5.91,15.4,19.9,.182,n,8)\n                for s in [-1,1]:\n                    g.arch(u+.476*s,6.102,19.52,.437,.97,n,.092,.72,12,.56)\n                g.cyl(u,6.102,15.399,19.592,.111,n,7)\n                ringfv(g,u,6.129,20.742,.442,.09,n,16)\n                if modern:\n                    g.lancet(u,5.383,15.32,2.051,5.763,'Glass',d,.052,.122)\n            ellipse_rose(g,x,5.825,23.162,1.727,1.728,7,'Glass',n,.175,modern)\n            g.arch(x,5.678,21.52,2.298,3.978,n,.457,1.98,16,.448)\n        g=g0(31.3)\n        ellipse_rose(g,0,5.8,28.84,3.389,3.389,16,'Glass',n,.229,modern)\n        ringfv(g,0,5.668,28.84,3.93,.328,m,32)\n        for j in range(16):\n            q=j*T/16\n            u,v=cos(q),sin(q)\n            ringfv(g,u*2.529,5.926,28.84+v*2.529,.411,.103,n,12)\n        for j in range(6):\n            g=g0(31.97+j*.676)\n            g.arch(0,5.555+j*.338,24.36,5.29+.203*j,9.317+.484*j,n,.353,.674,22,.341)\n        for i in range(22):\n            g=g0(15.653+i*.91)\n            for s in [-1,1]:\n                g.box((s*7.875,4.497,15.7+i*.918),(4.274,2.856,.931),m)\n        for i in range(6):\n            g=g0(34.127+i*.48,2.2)\n            g.box((0,1.723,34.137+i*.466),(11.878-i*.265,6.817,.473),m)\n"
    ]
  ],
  "paret": [
    [
      "mortar=mat('Junta · Sardenya','756a5c',.828)",
      "mortar=pbr('Junta · Sardenya','95836d','grey_plaster_02',2.131,.51,.013,.856,.791,.003)\n    rng2=Random(197412)"
    ],
    [
      "(0.,0.,.396),mortar)",
      "(0.,0.,.391),mortar)\n                    # The end of the masonry bed is visible between the lower piers.\n                    # Return dressed blocks around the jamb with staggered bond.\n                    if abs(u-x0)<.004:\n                        distance=1.015+a\n                        length=distance/5.\n                        for ib in range(5):\n                            left=ib*length+.213*(j%2) if ib else .0\n                            right=(ib+1)*length+.213*(j%2) if ib<4 else distance\n                            y0=-a+.5*(left+right)\n                            sideblock=c(f+.271*ib,base,rot,drop=.062)\n                            sideblock.roughblock(s*(u-.046),y0,z+.197,.141,right-left-.011,.382,.013,rng2.choice(stock),.007)\n                        g=c(f,base,rot,drop=.073)\n                    if x1-v<.017:\n                        for ib in range(5):\n                            ww=(1.01+b)/5.\n                            g.roughblock(s*(v+.051),-b+(ib+.5)*ww,z+.197,.156,ww-.014,.379,.009,rng2.choice(stock),.007)\n                    if j<41:\n                        g.roughblock(s*(u+v)*.5,.291-(a+b)*.221,z+.388,v-u-.027,(a+b)*.5+.494,.063,.009,rng2.choice(stock),.004)"
    ],
    [
      "if j%3 else 'cduckcycle'",
      "if j%3 or (j==3 and s<0) else 'cduckcycle'"
    ],
    [
      "min(a+period+1,f0),a,period,True,cap=",
      "min(a+period+2,f0),a-(j*5+int(s>0)*3)%11,period+((k+j)%4)-2,True,cap="
    ],
    [
      ".036,rng.choice(steel),8)",
      ".044,rng.choice(steel),8)"
    ],
    [
      ".028,tube,6)",
      ".037,tube,6)"
    ]
  ],
  "jerusalem": [
    [
      "    for j,(p,q,power,tint,size) in enumerate(setup):",
      "    for j,(p,q,power,tint,size) in enumerate(setup):\n        power*=[.065,.084,.101,.118,.067,.051][j]"
    ],
    [
      "298.,'fff9da'",
      "37.,'fff9da'"
    ],
    [
      "(lamp0,311.,",
      "(lamp0,38.,"
    ]
  ],
  "oest": [
    [
      "PassioC",
      "PassioD"
    ],
    [
      "(662,-84.378,39.171,31.407,-36.814,4.021,26.885,24.285)",
      "(662,-85.183,39.171,32.403,-36.814,4.021,28.774,23.944)"
    ],
    [
      "(673,-88.961,49.552,49.321,-35.894,4.498,42.156,22.566)",
      "(673,-90.761,50.552,50.961,-35.894,4.498,46.951,21.395)"
    ],
    [
      "(684,-112.839,65.422,76.531,-32.31,3.711,49.337,21.363)",
      "(684,-114.316,66.173,77.552,-32.31,3.711,52.337,20.936)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preTr071")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
