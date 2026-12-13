"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "interlude": [
    [
      "'Guix':('e7ddc6','grey_plaster_02',.651,.485,.0041,.862,.711,.0009)",
      "'Guix':('f1e9db','grey_plaster_02',.396,.372,.00104,.804,.463,.00031)"
    ],
    [
      "'Guix Fosc':('afa79b','sandstone_cracks',.361,.419,.0057,.897,.84,.0007)",
      "'Guix Fosc':('ad9d88','sandstone_cracks',.216,.343,.00257,.877,.69,.00037)"
    ],
    [
      "if i%12==1 or (i%5==3 and x>.27):d*=3.47",
      "if i%12==1 or (i%5==3 and x>.27):d*=1.927 if not white else 2.886"
    ],
    [
      "r.randint(5,7),4,.364",
      "r.randint(6,9),5,.324"
    ],
    [
      "x>.27",
      "x>.26"
    ],
    [
      "if (x/.157)**2+(y/.161)**2<1. and r.random()<.896:continue",
      "if (x/.139)**2+(y/.149)**2<1. and r.random()<.849:continue\n        if -.3<x<.107 and .095<y<.225:continue"
    ],
    [
      "r.uniform(.34,.741),r.uniform(-.213,.291),.018,r.uniform(.041,.374),.023,.027,.003",
      "r.uniform(.411,.741),r.uniform(.007,.317),.018,r.uniform(.041,.212),.014,.014,.002"
    ],
    [
      ".000247,.001277",
      ".000216,.000854"
    ],
    [
      "cam=camera(",
      "cam=camera("
    ],
    [
      "[527,-.131,-.781,.253,-.088,.123,.154,59.72]",
      "[527,-.228,-.851,.304,-.099,.121,.163,54.28]"
    ],
    [
      "[541,-.041,-.748,.310,-.067,.097,.103,60.23]",
      "[541,-.091,-.796,.327,-.073,.073,.091,56.35]"
    ],
    [
      "[556,.111,-.713,.392,-.018,.041,.045,62.37]",
      "[556,.087,-.731,.429,-.018,.011,.044,62.37]"
    ],
    [
      "[575,.244,-.678,.491,.039,-.051,.021,66.93]",
      "[575,.249,-.648,.526,.068,-.083,.016,70.76]"
    ],
    [
      "blend(-.089,.103,a),blend(.139,-.11,a),blend(.124,.02,a)",
      "blend(-.115,.091,a),blend(.142,-.134,a),blend(.145,.018,a)"
    ],
    [
      "(527,5.091),(544,4.686),(560,4.391),(575,3.872)",
      "(527,6.372),(544,5.668),(560,5.114),(575,4.661)"
    ],
    [
      ".09,'f48d52',8.062,.057",
      ".31,'f89e59',7.962,.071"
    ],
    [
      "sc.cycles.samples=47",
      "# A broad, warm bounce from the left wall and a travelling stripe of light\n# across the drafting tools. Keep daylight inside the through-openings.\nbounce=lamp('Reflex a la paret','AREA',(-.864,-.294,.375),(-.036,.01,.12),7.77,'ffdda9',.433)\nanim(bounce.data,'energy',[(526,8.3),(540,10.9),(551,6.3),(561,3.18),(573,.94),(576,.419)],'BEZIER')\nrim=lamp('Porticó','AREA',(.347,-.338,.421),(.087,-.114,.03),1.71,'ffcc8d',.252)\nrim.data.shape='RECTANGLE';rim.data.size_y=.066\nanim(rim.data,'energy',[(526,.111),(548,.349),(555,1.62),(565,2.197),(570,1.172),(576,.051)],'BEZIER')\nanim(rim,'location',[(526,(.513,-.386,.491)),(552,(.376,-.344,.434)),(576,(.191,-.315,.405))])\nsc.cycles.samples=47"
    ],
    [
      "finish('TallerB'",
      "finish('TallerC'"
    ]
  ],
  "pols": [
    [
      "if k%2:\n            for j in range(6):",
      "if k%2:\n            for j in range(6):"
    ],
    [
      "v=a['v'];f=a['f']",
      "v=a['v'];f=a['f']\n        # Plaster skin at the fractured edges. Score several hundred irregular\n        # ridges in the gypsum without changing the historical relief at the front.\n        x,y,z=v.T.copy()\n        wear=np.clip((y+.015)/.047,0.,1.)*np.clip((z-.036)/.053,.0,1.)\n        v[:,2]+=(.000541*np.sin(503*x+326*y)+.00084*np.sin(234*y+53*x)+.000416*np.cos(981*x+413*y)+.000343*np.cos(2204*y+73*z))*wear\n        v[:,0]+=(.000696*np.sin(251*y+142*z)+.000573*np.cos(291*x+726*z)+.000322*np.cos(1017*y+73*z))*wear\n        v[:,1]+=(.000272*np.sin(1261*x+1046*z)+.000471*np.cos(351*x+345*z))*wear"
    ],
    [
      "g.box((.177*i,.036,.048),(.012,.023,.083)",
      "g.roughblock(.16*i,.036,.025,.014,.021,.043,.001"
    ],
    [
      ",'Guix Fosc')\n        g.beam((.161*i,.038,.009),(.158*i,.049,.058)",
      ",'Guix Fosc',.0009)\n        g.beam((.161*i,.038,.009),(.158*i,.049,.043)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preAB06")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
