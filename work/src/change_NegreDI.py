"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "finish/temps.py": [
    [
      "99.936,106.932",
      "100.421,106.932"
    ]
  ],
  "finish/positiu.py": [
    [
      "        return self.m.expose(p,z,sky,src)",
      "        image=self.m.expose(p,z,sky,src)\n        if key=='DH14' and n<=32 and not debug:\n            from crepuscle import dissolve\n            base=image.copy()\n            tail=frame('EF13',n,self.m.w,self.m.h)\n            p,z=plate('DE13',114)\n            skies=grade(p,'DE13',114)\n            p[4,2]+=n\n            image=dissolve(self.m.expose(p,z,skies,tail),base,n)\n        return image"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preNegreDI")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
