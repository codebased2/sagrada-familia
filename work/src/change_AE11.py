"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "parvis": [
    [
      "        places(era)",
      "        places(era)\n        if era==\"historic\":\n            from horts import abans,textura\n            abans();textura()"
    ],
    [
      "def scaffoldold():",
      "def scaffoldold():\n    from fusters import erect as scaffold,access\n    access(RIG)"
    ]
  ],
  "machina": [
    [
      "    player(cat,(43.196,-18.771,.024),.154,'chisel',SAPPER,1.718,268,306,13,cap='4e453b')\n    player(cat,(42.69,-15.481,.017),-1.734,'stone',VEST,1.684,285,325,19,cap='716254')",
      "    from pedrera import chisel\n    chisel(cat,44.226,-18.193,.066,-2.314,1.746,267,331,'Montjuïc • early','5e4734',14,3)\n    chisel(cat,44.129,-8.364,.071,-1.887,1.686,280,368,'Montjuïc • smoked','67685e',17,5)"
    ],
    [
      "    transit(cat,(44.934,-6.317,.011),(44.921,-15.623,.018),283,319,VEST,1.732,'walk',period=9,cap='52473a')",
      "    from performance import move\n    move(cat,(45.16,-6.317,.051),(45.296,-15.623,.027),'cwalk',1.732,283,319,cap='52473a',costume=2)"
    ],
    [
      "    g.make('Cart deck • oak with iron plates'",
      "    # Sand and spall in the rebates, irregular marks at the clamp lines.\n    dust=Random(1974)\n    for j in range(2):\n        for i in range(94):\n            x=dust.uniform(-.858,.858)\n            y=(-1 if j else 1)*dust.uniform(.433,.57)\n            rad=dust.uniform(.0012,.0073)\n            g.sphere((x,y,.651),(.81*rad,1.131*rad,rad*.77),dust.choice(['Loam','Quarry floor',umber,'Cut','Timber']),6,3,.362)\n        for l in [-.54,.54]:\n            s=(-1 if j else 1)\n            g.rod((l,.518*s,.379),(l,.542*s,.379),.059,iron,19)\n            g.rod((l,.543*s,.379),(l,.556*s,.379),.054,steel,21)\n    g.make('Cart deck • oak with iron plates'"
    ],
    [
      "[283,50.161,-24.16,1.447,46.371,bogie_y(283)+.151,1.288,35.262]",
      "[283,50.596,-24.573,1.439,46.451,bogie_y(283)-.152,1.152,35.016]"
    ],
    [
      "[290,51.218,-23.401,3.197,44.744,-17.539,2.169,31.639]",
      "[290,52.116,-23.776,2.983,45.069,-18.269,1.771,31.787]"
    ]
  ],
  "gir": [
    [
      "    player(cat,(x+.231,y-1.557,z),pi,'tend',VEST,1.69,a,b,14,cap='696158')",
      "    from pedrera import winch\n    winch(cat,(x+1.786,y-.762,z+.024),-pi*.114,1.749,'6a5540',a,b,(x+.125,y,H+.032),13,3)"
    ]
  ],
  "nadal": [
    [
      "NaixementAC",
      "NaixementAD"
    ],
    [
      "(377,0,-34,10.71,3.568",
      "(377,0,-34,10.71,3.864"
    ],
    [
      "(396,1,-56,20,6.032",
      "(396,1,-46,19.261,6.454"
    ],
    [
      ".894,(.462,.537,.652,1)",
      ".793,(.465,.544,.644,1)"
    ],
    [
      "(291,1,-16,30,6.926",
      "(291,1,-23,33,6.118"
    ],
    [
      "(309,1,-36,48,6.73",
      "(309,1,-43,45,6.336"
    ],
    [
      "(270,.062),(278,.052),(292,.114)",
      "(270,.091),(278,.115),(292,.201)"
    ]
  ],
  "fusters": [
    [
      "from assembly import *",
      "from assembly import *\nfrom furrows import spoil as mound"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preAE11")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
