"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "guests/visita.py": [
    [
      "import requests,hashlib,csv",
      "import subprocess,hashlib,csv"
    ],
    [
      "            s=requests.get(url,timeout=51)\n            if not s.ok:print(n,s.status_code);return\n            response=s.content",
      "            response=subprocess.check_output(['curl','--retry','1','--max-time','55','-fsSL',url])"
    ],
    [
      "except requests.RequestException",
      "except subprocess.SubprocessError"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preCO09")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
