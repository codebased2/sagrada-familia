"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "bancs": [
    [
      "       ('tablet',(8.128,5.103,.006),1.631,1.574,None,.804,238.2),\n       ('kana',(12.268,9.158,.006),-1.161,1.687,'326456',.828,4.1),\n       ('leisure',(10.906,10.246,.006),-1.178,1.743,None,.767,18.207)]\n",
      "    ]\n    from silenci import gathering\n    gathering()\n"
    ],
    [
      "(8.994,4.778",
      "(8.994,4.278"
    ],
    [
      "'talk',(8.994",
      "'talk',(8.984"
    ],
    [
      ".006),-1.934,1.649,'364056'",
      ".006),2.938,1.649,'364056'"
    ]
  ],
  "public": [
    [
      ".919*unit,unit*1.146",
      ".841*unit,unit*1.137"
    ],
    [
      "offset=bottom-(.454/unit)",
      "offset=bottom-(.458/unit)"
    ]
  ],
  "dedicacio": [
    [
      "    paving()",
      "    from marbre import marble\n    marble()"
    ],
    [
      "        pews();people()",
      "        people();pews()"
    ],
    [
      "-13.34,1.633,-1.491,15.811",
      "-13.34,2.049,-1.491,15.381"
    ],
    [
      "-13.27,1.708,-.417,13.844",
      "-13.27,2.162,-.417,13.011"
    ],
    [
      "-12.994,1.764,-.153,13.26",
      "-12.994,2.235,-.153,12.218"
    ],
    [
      "844,1.604",
      "844,1.773"
    ],
    [
      "(882,2,-109,31,5.916,'ffd89e',.982,.195)",
      "(882,2,-99.11,27,8.592,'fff1c8',.617,.192)"
    ],
    [
      "(905,2,-138,29,5.761,'ffcd86',1.26,.167)",
      "(905,2,-122,21,16.41,'ffecb8',.582,.151)"
    ],
    [
      "(932,2,-159,17.32,5.305,'ffb769',.984,.199)",
      "(932,2,-139.55,16.3,19.916,'ffdfb8',.591,.167)"
    ]
  ],
  "capelles": [
    [
      "        g.frame((15.*s,15.,0))\n        g.lathe(.0,.0,[(-.03,1.061),(.137,1.044),(.326,.941),(.846,.874),(.923,.944),(.964,.863),(1.088,.799),(2.82,.751),(3.061,.639)],'Basalt',16)\n",
      "        g.frame((.072+15.061*s,15.175,0))\n        g.lathe(.0,.0,[(-.032,1.021),(.129,1.008),(.165,.929),(.346,.907),(.811,.823),(.851,.847),(.91,.887),(.977,.853),(1.131,.792)],'Basalt',16)\n        from bosc import exact_section\n        rings=[]\n        for j in range(86):\n            t=j/85.\n            ring=exact_section(8,round(t,7))\n            rings.append([(a,b,1.086+t*13.971) for a,b in ring])\n        g.strip(rings,'Basalt')\n        for j in range(7):\n            g.hoop(0,0,1.196+1.94*j,.704,.009,'Basalt',48,5)\n        for u in circle(8):\n            start=polar(0.,0.,12.134,.55,u)\n            end=polar(0.,0.,14.712,1.392,u)\n            g.rod(start,end,.174,ivori(),9,.4)\n        g.lathe(0,0,[(11.813,.691),(12.143,.701),(13.376,1.039),(14.447,1.389),(15.028,1.312)],ivori(),16)\n"
    ]
  ],
  "claraboia": [
    [
      "    sides=(~gt)&accepted",
      "    transept&=~((np.hypot(x-.072-15.061*ss,y-15.175)<1.136)&(z<13.163))\n    sides=(~gt)&accepted"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".prelg09")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
