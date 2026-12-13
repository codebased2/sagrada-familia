"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "vidre": [
    [
      "    me.from_pydata(A['v'][idx].tolist(),[],tri.reshape(-1,3).tolist())",
      "    verts=A['v'][idx].copy()\n    if relief:\n        # Shallower rebate in the upper boss and the radiating petals.\n        # They take light at much steeper angles than the lower groups.\n        height=verts[:,2];depth=verts[:,1]\n        factor=np.interp(height,[0,4.87,7.031,9.667,12.551],[1,1,.771,.422,.314])\n        depth*=np.where(depth>0,factor,.541+.451*factor)\n    me.from_pydata(verts.tolist(),[],tri.reshape(-1,3).tolist())"
    ],
    [
      "power=(1.612 if cold else 1.224)",
      "power=(2.637 if cold else 1.973)"
    ]
  ],
  "rosetons": [
    [
      "    # Thin side lancets above doors",
      "    # Side reveal continues to the other half of the doorway.\n    for i in range(6):\n        h=3.128+.469*i\n        g.box(p(.866,.162,h+.235),(.629,.514,.469),st[(i+3*k)%6])\n        g.panel([p(.654,-.419,h),p(.903,-.178,h),p(.903,-.178,h+.47),p(.654,-.419,h+.47)],st[(i+2)%6])\n    # Thin side lancets above doors"
    ],
    [
      "    g.box((0.,.078,16.858),(7.536,.659,.548),st[2])",
      "    g.box((0.,.078,17.102),(7.536,.659,.544),st[2])"
    ],
    [
      "(-.213,16.576),(.244,16.77),(.264,17.136)",
      "(-.213,16.932),(.244,17.11),(.264,17.212)"
    ]
  ],
  "fosca": [
    [
      "(995,-11.826,-35.016,1.49,-14.568,-34.227,2.187,45.04)",
      "(995,-11.826,-35.016,1.49,-14.574,-34.212,2.278,44.05)"
    ],
    [
      "(1001,-11.983,-34.516,1.483,-15.376,-33.78,2.981,39.183)",
      "(1001,-11.983,-34.516,1.483,-15.643,-33.933,3.49,37.345)"
    ],
    [
      "(1007,-12.071,-33.768,1.493,-16.876,-33.686,4.796,31.716)",
      "(1007,-12.106,-33.779,1.584,-17.582,-33.78,6.691,31.418)"
    ],
    [
      "(1012,-12.201,-33.174,1.696,-18.886,-34.115,8.285,28.971)",
      "(1012,-12.184,-33.563,1.697,-18.269,-33.784,8.103,31.104)"
    ]
  ],
  "vivian": [
    [
      "s*(.066-.008*m),.0168-touch,-.031+m*.0091",
      "s*((.074-.0067*m) if s>0 else (.067-.0082*m)),.0168-touch,-.031+m*(.0051 if s>0 else .01)"
    ],
    [
      "if n=='Thumb' and s>0",
      "if n=='Thumb' and s<0"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preVH10")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
