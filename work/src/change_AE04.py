"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "guests/empeny.py": [
    [
      "('hips',.041,.022),('chest',.164,.046),('throat',.234,.066),('neck',.26,.058),('head',.309,.079)",
      "('hips',.061,.042),('chest',.218,.087),('throat',.297,.116),('neck',.318,.118),('head',.379,.132)"
    ],
    [
      "[:,1]-=.041/H",
      "[:,1]-=.061/H"
    ],
    [
      "[:,2]-=.022/H",
      "[:,2]-=.042/H"
    ],
    [
      "[:,1]-=.072/H",
      "[:,1]-=.107/H"
    ],
    [
      ".239+.018",
      ".307+.021"
    ],
    [
      ".061-.009",
      ".109-.014"
    ],
    [
      "q0=np.array([side*.634,.254,-.86])",
      "q0=np.array([side*.669,.377,-.739])"
    ],
    [
      ".097+k*.056",
      ".091+k*.048"
    ],
    [
      "(.123,.059,.024,.022),(.093,.055,.033,.025),(.072,.051,.04,.024),(.048,.051,.048,.022),(.021,.054,.05,.022),(.006,.053,.047,.018),(-.009,.051,.044,.015),(-.018,.049,.037,.008)",
      "(.123,.052,.024,.022),(.093,.048,.033,.025),(.072,.045,.04,.024),(.048,.046,.048,.022),(.021,.053,.049,.021),(.006,.055,.047,.018),(-.009,.052,.044,.015),(-.023,.048,.037,.008)"
    ],
    [
      "2.626,2.739,2.643,2.29",
      "2.892,2.991,2.88,2.632"
    ],
    [
      "(.047+.0032*(1.-f))",
      "(.0446+.0124*(1.-f)**4+.003*np.exp(-((f-.43)/.09)**2))"
    ],
    [
      "-.049,.024,-.039",
      "-.047,.012,-.043"
    ]
  ],
  "rostres": [
    [
      "pit=.223+.037*sin(T*t*2)",
      "pit=.131+.038*sin(T*t*2)"
    ],
    [
      "yaw=.032*sin(T*t)-.08",
      "yaw=.053*sin(T*t)-.158"
    ]
  ],
  "performance": [
    [
      "rostres.boina(g,cap,scarf)",
      "rostres.boina(g,cap,scarf)\n        if label=='cpush':\n            # Folded cotton kerchief fills the recess behind the portrait.\n            dark=rostres.wool('724733')\n            for i in range(4):\n                g.sphere((0,.022+.009*i,-.076-.008*i),(.058+.0025*i,.059+.005*i,.016),dark,27,11,.073*i)\n            g.sphere((.054,.009,-.086),(.021,.022,.011),dark,17,8)\n            g.pipe([(.056,.01,-.085),(.063,.017,-.091),(.066,.009,-.102)],.011,dark,9)"
    ]
  ],
  "machina": [
    [
      "return -24.814+.079*(f-268)+.00625*(f-268)**2 if f<302 else -14.903+.5528*(f-302)",
      "# First acceleration under load, a steady walk through the close view, then accelerated time.\n    q=clamp((f-272.)/6.)\n    # integral of a speed easing over 6 frames\n    slow=(6*q**3-3*q**4)+max(0.,f-278.)\n    h=clamp((f-290.)/27.)\n    fast=27*(h**3-.5*h**4)+max(0.,f-317.)\n    return -24.814+.096*(f-268)-.0275*slow+.641*fast"
    ],
    [
      "49.111,-24.81",
      "49.111,-25.394"
    ],
    [
      "50.596,-24.573,1.439,46.451,bogie_y(283)-.152,1.152,35.016",
      "50.139,-25.915,1.422,46.558,bogie_y(283)-.781,1.082,36.417"
    ],
    [
      "[290,52.116,-23.776,2.983,45.069,-18.269,1.771,31.787]",
      "[287,51.019,-25.888,1.925,46.223,bogie_y(287)-.435,1.257,34.714],\n     [292,52.336,-24.981,3.879,44.918,-19.713,2.952,31.787]"
    ],
    [
      "40.092,-10.341,5.875",
      "40.741,-13.946,5.418"
    ]
  ],
  "llevant": [
    [
      "cat,394,427,bevel=.005",
      "cat,389,427,bevel=.005"
    ],
    [
      "range(393,429)",
      "range(387,429)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preAE04")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
