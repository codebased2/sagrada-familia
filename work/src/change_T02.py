"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "guests/sastre.py": [
    [
      "def geom(self,frame,side,knuckle,wrist,elbow,edge,relax):",
      "def geom(self,frame,side,knuckle,wrist,elbow,edge,relax,wall=-.479,ang=None):"
    ],
    [
      "    long=unit(np.array([-side*np.cos(fold)",
      "    if ang is not None:fold=ang\n    long=unit(np.array([-side*np.cos(fold)"
    ],
    [
      "(-.479-.001*side)",
      "(wall-.001*side)"
    ]
  ],
  "indians": [
    [
      "def sastre():\n    with np.load(BASE/'guests/sastre.npz') as a:",
      "def sastre(label='cseat'):\n    with np.load(BASE/'guests'/('sastre.npz' if label=='cseat' else 'peo.npz')) as a:"
    ]
  ],
  "performance": [
    [
      "if label==\"cseat\":",
      "if label in ('cseat','creceive'):"
    ],
    [
      "me,xyz=sastre()",
      "me,xyz=sastre(label)"
    ],
    [
      "if label!=\"cseat\" and",
      "if label not in ('cseat','creceive') and"
    ],
    [
      "if label!='cseat' and",
      "if label not in ('cseat','creceive') and"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preT02")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
