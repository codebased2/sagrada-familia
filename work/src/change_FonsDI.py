"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "finish/positiu.py": [
    [
      "def negative(key):\n    return recut.get(key,key)",
      "def tracks(k):\n    if k=='DM10':return [('DM10',1,60),('EM10',61,145)]\n    if k=='DS11':return [('ES11',1,173),('ET11',174,292)]\n    return [('EL11' if k=='DL11' else recut.get(k,k),1,len(takes[k]['points']) if k in takes else 100000)]\ndef depth_source(k,n):\n    if k=='DS11':return 'ES11' if n<=173 else 'ET11'\n    return recut.get(k)"
    ],
    [
      "[(negative(key),first,last)]",
      "tracks(key)"
    ],
    [
      "[(negative(key),n,n)]",
      "tracks(key)"
    ],
    [
      "        p,z=plate(key,n,recut.get(key))",
      "        if key=='DM10' and 61<=n<=76:\n            from contrallum import visitor\n            src=visitor(n,self.m.src if src is None else src,frame)\n        p,z=plate(key,n,depth_source(key,n))"
    ]
  ],
  "finish/concert.py": [
    [
      "score='C'",
      "score='E'"
    ],
    [
      "'--score',default='C'",
      "'--score',default='E'"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preFonsDI")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
