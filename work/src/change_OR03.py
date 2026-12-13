"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "claraboia": [
    [
      "transept=(~gt)&accepted&(z>4.611)&(y>=-15.417)&(X>14.335)&~around",
      "northcorner=(X>9.625)&(y>9.493)\n    lowwall=(z>2.426)|((X>17.634)&(y>17.826)&(z>.821))\n    transept=(~gt)&accepted&lowwall&(y>=-15.417)&((X>21.674)|northcorner)&~around"
    ]
  ],
  "capelles": [
    [
      "(s*15.771,18.853,0)",
      "(s*16.977,20.784,0)"
    ],
    [
      "(s*18.867,15.458,0)",
      "(s*18.867,19.738,0)"
    ],
    [
      "(s*18.872,19.3,0)",
      "(s*19.165,22.027,0)"
    ],
    [
      "    g.frame()\n    g.box((0,-52.764",
      "        # Lower pier and plinth under the photographed choir.\n        g.frame((15.*s,15.,0))\n        g.lathe(.0,.0,[(-.03,1.061),(.137,1.044),(.326,.941),(.846,.874),(.923,.944),(.964,.863),(1.088,.799),(2.82,.751),(3.061,.639)],'Basalt',16)\n        for j in range(5):\n            g.box((s*(1.615+j*1.733),3.991,.446),(1.74,.755,.924),ivori())\n        g.frame()\n    g.frame()\n    g.box((0,-52.764"
    ]
  ],
  "dedicacio": [
    [
      "2052,'ff961a',4.315",
      "665,'ff9231',6.249"
    ],
    [
      "2196,'0b5fff',4.568",
      "783,'2576ff',6.876"
    ],
    [
      "1907,'ffad40',3.628",
      "337,'ffad40',7.256"
    ],
    [
      "1832,'165aff',3.617",
      "487,'165aff',6.217"
    ],
    [
      "3588,'ff721e',9.543",
      "1746,'ff790b',6.647"
    ],
    [
      "3493,'1b3dff',8.711",
      "1851,'125bff',6.551"
    ],
    [
      "3872,'475eff',6.077",
      "877,'3b53ff',6.077"
    ],
    [
      "-7.742,14.601,15.743",
      "-8.277,12.117,15.743"
    ],
    [
      "8.144,14.265,13.342",
      "8.486,11.765,13.342"
    ],
    [
      ".962),(932,1.109)",
      ".722),(932,.739)"
    ],
    [
      "((.093,29.615,22.354),(.485,30.874,43.06),2715",
      "((.093,26.033,23.785),(.485,30.874,43.06),2315"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preOR03")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
