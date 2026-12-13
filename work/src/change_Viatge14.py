"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "arcada": [
    [
      "(.045,.05,.094)",
      "(.042,.047,.084)"
    ],
    [
      "1.514",
      "1.36"
    ],
    [
      "1.174",
      "1.051"
    ],
    [
      "88.401,.0,-19.241,91.118,27.542",
      "88.401,.0,-19.241,94.124,26.926"
    ],
    [
      "91.674,.0,-16.714,91.412,28.832",
      "91.674,.0,-16.714,95.221,27.931"
    ],
    [
      "95.436,.0,-16.129,89.317,29.132",
      "95.436,.0,-16.129,93.129,28.671"
    ],
    [
      "102.789,.0,-14.938,85.327,29.557",
      "102.789,.0,-14.938,87.721,29.143"
    ],
    [
      "exposure();cloud()",
      "def strike():\n    # The last lift is done. The head and the cable remain until the jib has\n    # swung to the Passion side. Remove two mast units per exposure, then\n    # take off the boom when it clears the roof.\n    import elevador as e\n    e.FAR=1379\n    e.ERECT=1369\n    prev=e.level_h\n    heights=[(1372,117.894),(1373,106.494),(1374,95.094),(1375,83.694),(1376,72.294),(1377,66.594),(1378,60.894),(1379,55.194)]\n    e.level_h=lambda f:prev(f) if f<1372 else prop(f,heights)\n    path=[(1368,-12.835,-53.131,139.183,6.688),(1369,-19.748,-52.453,141.839,6.931),\n       (1370,-24.42,-43.147,150.433,7.233),(1371,-28.631,-32.238,155.29,7.41),\n       (1372,-32.614,-26.457,151.147,7.691),(1373,-34.241,-23.422,138.94,7.781),\n       (1374,-33.441,-25.411,125.719,7.723),(1375,-32.417,-24.327,115.321,7.863),\n       (1376,-38.717,-25.265,99.37,7.725),(1377,-46.151,-25.291,86.381,7.711),\n       (1378,-51.109,-26.317,69.981,7.825),(1379,-53.313,-26.213,57.093,7.822)]\n    prior=set(sc.objects)\n    e.machine(path,1369,1378)\n    fresh=set(sc.objects)-prior\n    for o in fresh:\n        if o.type!='MESH':continue\n        for ch in ('hide_render','hide_viewport'):\n            anim(o,ch,[(1368,True),(1369,False)],'CONSTANT')\n    note('Bowed out',len(fresh))\nexposure();cloud();strike()"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preViatge14")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
