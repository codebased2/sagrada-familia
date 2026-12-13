"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "finish/temps.py": [
    [
      "            if state[1]:canvas.alpha_composite(fade(credit(),state[1]/120.),(0,1840))",
      "            # Composer attribution travels in both file tags, the post and credits page."
    ],
    [
      "    return ('mark',round(ease(112.71,113.615,t)*120.)),ease",
      "    return ('mark',),ease"
    ],
    [
      "        if k=='DS11':\n            if n<=146:",
      "        if k=='DX13' and n<16:\n            p[15,0]*=.88+.12*ease(1,15,n)\n        if k=='DS11':\n            if n<=146:"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preSilenciJ")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
