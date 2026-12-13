"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "farm/pull.py": [
    [
      ".glob('D???*')",
      ".glob('[DE]???*')"
    ]
  ],
  "finish/positiu.py": [
    [
      "def unroll(",
      "recut={'DP02':'EP02','DC02':'EC02','DA03':'EA03'}\ndef negative(key):\n    return recut.get(key,key)\ndef unroll("
    ],
    [
      "[(key,first,last)]",
      "[(negative(key),first,last)]"
    ],
    [
      "[(key,n,n)]",
      "[(negative(key),n,n)]"
    ],
    [
      "p,z=plate(key,n)",
      "p,z=plate(key,n,recut.get(key))"
    ]
  ],
  "finish/temps.py": [
    [
      "4.473,7.528,.481",
      "4.296,7.02,.44"
    ],
    [
      "Buckley   ·   CC BY",
      "Buckley   ·   edited   ·   CC BY"
    ]
  ],
  "finish/concert.py": [
    [
      "'-c:v','h264_videotoolbox','-b:v','18M','-profile:v','high','-g','48','-allow_sw','0'",
      "'-c:v','libx264','-threads','8','-preset','fast','-crf','14','-profile:v','high','-g','48','-maxrate','24M','-bufsize','36M'"
    ],
    [
      "'-bsf:v','h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1:video_full_range_flag=0',",
      ""
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preCoureII")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
