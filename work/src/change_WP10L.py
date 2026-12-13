"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "guests/travessar.py": [
    [
      "crossfloor('woman-in-sweater'",
      "crossfloor('woman-in-casual-clothes'"
    ]
  ],
  "guests/retarget.py": [
    [
      " # Bend predominantly around",
      " if name=='woman-in-casual-clothes':\n    # Separate scan of both forearms. Connected UV islands keep each\n    # dangling sleeve entirely under the control of the arm to which it belongs.\n    ij=(z[p]<.708)&(z[q]<.708)\n    sub=coo_matrix((np.ones(ij.sum()),(p[ij],q[ij])),shape=mat.shape)\n    ns,ids=csgraph.connected_components(sub,directed=False)\n    for i,cnt in enumerate(np.bincount(ids)):\n        if cnt<=45:continue\n        ix=ids==i\n        if np.max(z[ix])>.632:\n            val=float(abs(np.median(x[ix]))>.11)\n            factor=bias(z[ix],.708,.656)\n            m[ix]=val*factor+(1.-factor)*m[ix]\n # Bend predominantly around"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preWP10L")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
