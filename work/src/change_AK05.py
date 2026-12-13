"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "rovell": [
    [
      "    for i in range(4):\n        g=Geo();a=pi*.5+(i%2-.5)*.18",
      "    for i in range(1):\n        g=Geo()"
    ],
    [
      "a=[508,502,498,504,495]",
      "a=[514,502,498,514,495]"
    ]
  ],
  "barris": [
    [
      "    eastworks(era)\n    lake(era)",
      "    eastworks(era)\n    from rovell import pati\n    pati(era)\n    lake(era)"
    ]
  ],
  "llevant": [
    [
      "g.roughblock(j*.213,.007,.423,.422,.861,.492,.036,NAT if j==1 else CUT,.039,j*.012)",
      "g.roughblock(j*.213,.007,.423,.422,.892,.492,.026,NAT if j==1 else CUT,.024,j*.009)"
    ],
    [
      ".175*sin(f*.511)*wet",
      ".151*sin(f*.511)*wet"
    ]
  ],
  "andami": [
    [
      "labor(cat,'N',k,j,x,y,rx,ry,rot,za,ze,max(levels)+1,lb-1,False)",
      "labor(cat,'N',k,j,x,y,rx,ry,rot,za,ze,max(levels)+1,lb-2,False)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preAK05")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
