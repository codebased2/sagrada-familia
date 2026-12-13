"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "llevant": [
    [
      "        for point in sk.data:\n            h=point.co.z\n            q=clamp((h-.683)/.79)\n            if q<=0:continue\n            s=1 if point.co.x>=0 else -1\n            t=1 if point.co.y>=0 else -1\n            point.co.z-=pull*q\n            point.co.x+=pull*(.164*q+.239*s*sin(q*pi))\n            point.co.y-=pull*(.316*q+.084*t*sin(q*pi))\n",
      "        co=np.array(g.v,dtype='f')\n        q=np.clip((co[:,2]-.683)/.79,0.,1.)\n        u=np.sin(q*pi)\n        co[:,2]-=pull*q\n        co[:,0]+=pull*(.164*q+.239*np.sign(co[:,0])*u)\n        co[:,1]-=pull*(.316*q+.084*np.sign(co[:,1])*u)\n        sk.data.foreach_set('co',co.ravel())\n"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preAE05")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
