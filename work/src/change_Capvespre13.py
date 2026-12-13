"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "creu": [
    [
      "timed(bs,.224+.018*sin(j),'f3dfce')",
      "timed(bs,1.273+.18*sin(j),'ffde9f')"
    ],
    [
      "timed(bs,1.003+.119*j,'ffdda6',.004+.001*j)",
      "timed(bs,2.019+.226*j,'ffcf79',.004+.001*j)"
    ],
    [
      "timed(lining.node_tree.nodes.get('Principled BSDF'),1.88,'ffcf83')",
      "timed(lining.node_tree.nodes.get('Principled BSDF'),3.471,'ffda83')"
    ],
    [
      "(1279,.096),(1286,.615),(1292,.981)",
      "(1279,.0),(1286,.021),(1288,.078),(1290,.571),(1292,.987)"
    ]
  ],
  "manto": [
    [
      "(1281,.111),(1286,2.341),(1295,3.258),(1296,0.),(1421,0.),(1431,1.621),(1440,3.729)",
      "(1281,.116),(1286,.531),(1295,.773),(1296,0.),(1421,0.),(1431,.643),(1440,1.061)"
    ]
  ],
  "culminacio": [
    [
      "    # The glazed tile takes direct light",
      "    from brases import lighting\n    lighting(first,last)\n    # The glazed tile takes direct light"
    ],
    [
      "11361.*t",
      "15471.*t"
    ],
    [
      "1747.*t",
      "537.*t"
    ],
    [
      "152.916,51.322",
      "157.867,46.124"
    ],
    [
      "150.878,49.763",
      "155.972,45.436"
    ],
    [
      "147.014,47.471",
      "152.881,44.172"
    ],
    [
      "144.437,46.687",
      "149.116,42.928"
    ],
    [
      "140.832,46.378",
      "145.752,41.977"
    ],
    [
      "1286,4,-174.091,2.022,.316,'ff7640',1.917,.0431",
      "1286,4,-174.091,2.022,.321,'ff7640',1.917,.0812"
    ],
    [
      "1290,4,-175.147,.596,.019,'ff613b',2.322,.015",
      "1290,4,-175.147,.596,.026,'ff8a63',2.322,.032"
    ],
    [
      "1295,4,-176.139,.164,.006,'ff5938',2.449,.0076",
      "1295,4,-176.139,.164,.009,'ff7b52',2.449,.0176"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preCapvespre13")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
