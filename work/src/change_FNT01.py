"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "barcelona": [
    [
      "from teixit import finish_block,old_blocks,weather",
      "from teixit import finish_block,old_blocks,weather\n        from teulades import blinds"
    ],
    [
      "        if modernise:_,a=schedule",
      "        shutter_rng=random.Random(str(idx)+' Persianes')\n        if modernise:_,a=schedule"
    ],
    [
      "                    if close:\n                        g.box((wx,-.053,zb",
      "                    if modernise and 235<=r<488 and -x*uy+y*ux>-.174*r and shutter_rng.random()<.64:\n                        blinds(g,wx,zb,zb+hh,ww,shutter_rng,r<345)\n                    if close:\n                        g.box((wx,-.053,zb"
    ]
  ],
  "teixit": [
    [
      "    from font import facade as workshop",
      "    from teulades import blinds\n    from font import facade as workshop"
    ],
    [
      "        wind=rng.choice(['433c35'",
      "        secondary=Random(str(ref)+' Persianes')\n        wind=rng.choice(['433c35'"
    ],
    [
      "                        if r<283 and",
      "                        if 246<r<488 and sin(a1)*x-cos(a1)*y<.16*r and secondary.random()<.633:\n                            blinds(g,xx,z1,z2,w,secondary,r<341)\n                        if r<283 and"
    ]
  ],
  "nadal": [
    [
      "NaixementAM",
      "NaixementAN"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preFNT01")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
