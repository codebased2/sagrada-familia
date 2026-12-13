"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "finish/temps.py": [
    [
      "(73.972,77.833,.541,'THE STAR OF MARY')",
      "(75.954,78.396,.421,'THE STAR OF MARY')"
    ],
    [
      "        if k=='DS11' and t>73.64:\n            opacity*=1.-ease(77.023,77.971,t)",
      "        if k=='DV07' and t<38.4:\n            # Emerge from the dark workshop over 15 exposures.\n            opacity*=.417+.583*ease(37.411,37.713,t)\n            p[15,0]*=.302+.698*ease(37.39,38.041,t)\n            p[15,1:]=[.028,.021,.016]\n        if k=='DS11':\n            if n<=146:\n                p[15,0]*=1.-.249*ease(73.15,73.692,t)\n                p[15,1:]=[.049,.06,.087]\n            else:\n                # Carry a trace of bright sky onto the reverse shot.\n                p[15,0]*=.848+.152*ease(73.705,74.238,t)\n                p[15,1:]=[.587,.574,.561]\n            opacity*=1.-ease(77.864,78.519,t)"
    ],
    [
      "            burn=.282",
      "            burn=.282\n            if k=='DS11':burn+=.217*ease(73.24,73.691,t)*(1.-ease(75.22,76.05,t))"
    ]
  ],
  "finish/check_sala.py": [
    [
      "        assert not e,e",
      "        assert page.evaluate('!document.getElementById(\"film\").error')\n        # Chrome cancels a pending file range on seek. The decoded target and media error state above are authoritative.\n        errors=[x for x in e if not (x.startswith('net::ERR_ABORTEDfile:') and x.endswith('.mp4'))]\n        assert not errors,errors"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preCendra")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
