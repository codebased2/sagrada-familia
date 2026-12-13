"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "pols": [
    [
      "guix{i}.npz",
      "guixD{i}.npz"
    ],
    [
      "(.0998-c[0],.016-c[1],.00681+v[:,1].max())",
      "(.0911-c[0],.0196-c[1],.00422+v[:,1].max())"
    ],
    [
      "(-pi/2.,0.,-.431)",
      "(-pi/2.,0.,-.716)"
    ],
    [
      "    v=piece(0);piece(1)",
      "    v=piece(0);piece(1)\n    # Keep the half-round mouldings partly inside the cast. Profiles are in metres.\n    g=Geo(base,angle)\n    for j,x in enumerate([-.1447,-.1354,-.0957,-.0366,-.0309,0.,.0309,.0366,.0957,.1354,.1447]):\n        central=abs(x)<.061\n        r=[.00451,.00393,.00318,.00449,.00313,.00399,.00313,.00449,.00318,.00393,.00451][j]\n        y=-.0078 if central and abs(x)>.031 else -.0056 if central else -.0037 if abs(x)>.101 else .0036\n        h=.0589 if central else .0543\n        mat0='Guix Fosc' if j in (1,7) else 'Guix'\n        g.lathe(x,y,[(.0116,r*1.47),(.0157,r*1.467),(.01617,r*1.19),(.0171,r*1.37),(.01792,r*1.39),(.01842,r),(.0243,r*.991),(.0281,r*.943),(.0381,r*.913),(h-.003,r*.881),(h-.0024,r*1.224),(h,r*1.297),(h+.0021,r*1.188),(h+.0047,r*.21)],mat0,16)\n        u=abs(x)\n        if j not in (1,4,6,9):\n            g.roughblock(x,y+.021,.01446,r*3.435,.055,.0054,.00061,mat0,.00018)\n            g.roughblock(x,y+.021,.01855,r*3.021,.051,.0035,.00046,'Guix',.00015)\n    g.make('Perfils de guix · sòcol i mainells',cat)\n    # Small crumbs in contact with both fracture surfaces. They catch the side light.\n    g=Geo()\n    rng=Random(78453)\n    for j in range(260):\n        ang=rng.uniform(-2.865,2.641)\n        rad=rng.uniform(.039,.082)\n        x=.091+rad*cos(ang);y=.0196+rad*sin(ang)\n        s=.00037+.0037*rng.random()**3\n        g.sphere((x,y,.00419+.22*s),(s,.673*s,.547*s),'Guix' if j%4 else 'Guix Fosc',7,4,.348,ang)\n    g.make('Granulat i polsim',cat)"
    ],
    [
      ".041,-.106,.0149),-.491",
      ".029,-.093,.0149),-.418"
    ]
  ],
  "interlude": [
    [
      "g=Geo((-.756,.458,1.194),.391)",
      "g=Geo((-.896,.556,1.194),.391)"
    ],
    [
      "(i*.677,0,0),(.993",
      "(i*.887,0,0),(.926"
    ],
    [
      "(i*.072,0,0),(.018",
      "(i*.284,0,0),(.024"
    ],
    [
      "-.099,.121,.163,54.28",
      "-.099,.121,.157,48.44"
    ],
    [
      "-.073,.073,.091,56.35",
      "-.089,.086,.126,48.83"
    ],
    [
      "-.018,.011,.044,62.37",
      "-.021,-.003,.054,54.74"
    ],
    [
      "[575,.249,-.648,.526,.068,-.083,.016,70.76]",
      "[568,.225,-.681,.501,.066,-.103,.023,59.36],\n                   [575,.243,-.678,.512,.074,-.113,.019,59.94]"
    ],
    [
      ".091,a),blend(.142,-.134,a)",
      ".107,a),blend(.142,-.117,a)"
    ],
    [
      "(526,4,148,54,4.57,'ffe2b8',3.251,.142),(552,4,155,48,2.723,'ffbd80',4.912,.121),(576,4,162,46,.31,'f89e59',7.962,.071)",
      "(526,4,143,47,4.42,'ffe2b8',2.521,.122),(551,4,147,45,4.218,'ffcd9a',2.862,.106),(565,4,149,44,3.072,'ffc286',3.297,.071),(576,4,150,43,.53,'f89e59',5.211,.033)"
    ],
    [
      "(526,28),(540,34),(553,14.4),(558,17.7),(576,.383)",
      "(526,23),(540,25),(553,17.9),(558,16.7),(567,11.8),(576,.383)"
    ],
    [
      "lamp('Cel obert'",
      "sky=lamp('Cel obert'"
    ],
    [
      "# A broad, warm bounce",
      "anim(sky.data,'energy',[(526,6.867),(541,7.11),(564,4.972),(576,.118)],'BEZIER')\n# A broad, warm bounce"
    ],
    [
      "TallerC",
      "TallerD"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preAD06B")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
