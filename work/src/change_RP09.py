"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "capelles": [
    [
      "        g.frame((s*16.977,20.784,0),-s*pi/2)\n        arcade(g,6.814,5,s,1-s)\n        g.frame((s*18.867,19.738,0))\n        arcade(g,8.218,6,s,5+s)",
      "        from replans import escales\n        escales(g,s)"
    ],
    [
      "        g.frame((s*19.165,22.027,0))\n        g.cyl(0,0,-.028,30.21,2.745,stone,24)\n        for z in [1.234,4.742,8.25,11.76,15.268,18.778,22.286,25.794,29.302]:\n            g.hoop(0.,0.,z,2.74,.061,ivori(),32,7)",
      ""
    ],
    [
      "        g.box((20.557*s,25.451,18.444),(5.419,10.104,37.354),stone)",
      "        g.box((20.557*s,27.481,18.444),(5.419,6.051,37.354),stone)"
    ]
  ],
  "replans": [
    [
      "        v=((b-a).normalized())\n        for k in range(7):\n            t=k/7.\n            p=a.lerp(b,t)",
      "        v1=(b-V(route[max(0,i-1)])).normalized()\n        v2=(V(route[min(len(route)-1,i+2)])-a).normalized()\n        for k in range(7):\n            t=k/7.\n            v=v1.lerp(v2,t).normalized()\n            p=a.lerp(b,t)"
    ]
  ],
  "claraboia": [
    [
      "    place(around,'Camí",
      "    if late:\n        newdrum=(X>12.086)&(X<24.311)&(y>11.19)&(y<23.216)&(z<26.211)\n        around&=~newdrum;transept&=~newdrum\n    place(around,'Camí"
    ]
  ],
  "encofrats": [
    [
      "    for a in circle(n,pi/n):\n        u=a+T/n\n        ring.rod(post(a,r,-.56)",
      "    for j,a in enumerate(circle(n,pi/n)):\n        u=a+T/n\n        if upper:\n            phase=(j*7)%n\n            ring=c(start-1.186,None,0,release+9+(j%8)//2,.0)\n        ring.rod(post(a,r,-.56)"
    ],
    [
      "        ring.rod(post(a,r,-.56),post(a,rcore,-.166),.058,green,7)",
      "        if upper:ring=c(start-1.186,None,0,release+3+j%8,.0)\n        ring.rod(post(a,r,-.56),post(a,rcore,-.166),.058,green,7)"
    ],
    [
      "        end=round(release-(1.-(i%5)/4)*1.447)",
      "        end=release-1+i%8 if upper else round(release-(1.-(i%5)/4)*1.447)"
    ],
    [
      "None,0,849+j+int(s>0),.114",
      "None,0,861+j+int(s>0),.114"
    ]
  ],
  "altures": [
    [
      "852+i+int(sign>0)",
      "865+i+int(sign>0)"
    ]
  ],
  "dedicacio": [
    [
      "(882,2,-99.11,27,8.592,'fff1c8',.617,.192),\n        (905,2,-122,21,16.41,'ffecb8',.582,.151),\n        (932,2,-139.55,16.3,19.916,'ffdfb8',.591,.167)",
      "(878,2,-100.11,27,8.592,'fff1c8',.617,.192),\n        (890,2,-124.1,20.98,16.41,'ffecb8',.582,.151),\n        (897,2,-135.416,17.811,18.834,'ffe3b9',.591,.162),\n        (902,2,-138.924,16.49,19.86,'ffdfb8',.591,.167),\n        (907,2,-139.491,16.317,19.914,'ffdfb8',.591,.167),\n        (912,2,-139.523,16.306,19.916,'ffdfb8',.591,.167),\n        (932,2,-139.531,16.302,19.916,'ffdfb8',.591,.167)"
    ]
  ],
  "silenci": [
    [
      "    rotatez(turn,.0,.018,pos*rng.choice([-1,1])*rng.uniform(.234,.499))\n    bind('Girar-se',turn,[(875+shift,.082),(902+shift,.192),(919+shift,.71),(945+shift,.939),(976+shift,.648),(1005+shift,.02)])",
      "    track=rng.choice([-1,1])*rng.uniform(.234,.499)\n    if key in (4,5):track=.762 if key==4 else -.534\n    rotatez(turn,.0,.018,pos*track)\n    timelines={4:[(872,.198),(900,.335),(911,.286),(918,.826),(923,.857),(931,.369),(942,.088),(974,.417)],\n       5:[(880,.936),(908,.863),(916,.136),(923,.062),(939,.727),(978,.315)]}\n    bind('Girar-se',turn,timelines.get(key,[(875+shift,.082),(902+shift,.192),(919+shift,.71),(945+shift,.939),(976+shift,.648),(1005+shift,.02)]))\n    if key in (4,5):\n        acknowledge=a.copy()\n        pivot(acknowledge,.0,.831,.245,pos)\n        t=916 if key==4 else 925\n        bind('Assentir',acknowledge,[(905,.07),(t-3,.026),(t,.947),(t+3,.129),(t+5,.662),(t+8,.011)])"
    ],
    [
      "        body[:,0]+=(.016",
      "        body[:,0]+=(.022"
    ]
  ],
  "bancs": [
    [
      "(1,2,0,-.322,'sitb','414047',.106,1.401)",
      "(1,2,0,-.322,'sitn','5a4d3f',-.361,1.343)"
    ],
    [
      "(1,4,1,.083,'sitw','baa66d',.021,1.321)",
      "(1,4,1,.083,'sitn','baa66d',-.214,1.361)"
    ],
    [
      "(-1,3,1,-.371,'sitn','4d3d67',.102,1.337)",
      "(-1,3,1,-.371,'sitw','694863',.42,1.272)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preRP09")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
