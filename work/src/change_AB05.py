"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "guests/seat.py": [
    [
      "            z1=zr/H",
      "            # Stagger the boots, the back heel taking the last kick of the sling.\n            push=table([(392,.0),(399,.004),(405,.061),(408,.078),(413,.052),(417,0.)])\n            for joint in ['ankle','toe','knee']:\n                k=q[i+joint]\n                kk=.49 if joint=='knee' else 1.\n                k[:,1]+=((.118*sg+.011-push*(1.5 if joint=='knee' else .0))*kk)/H\n                k[:,0]+=.023*sg*kk/H\n                if joint=='ankle' and i=='l':k[:,2]+=.28*push/H\n            if i=='r':\n                xr=table([(392,-.266),(398,-.393),(402,-.461),(404,-.47),(405,-.378),(408,-.317),(410,-.316),(412,-.382),(413,-.411),(414,-.474),(415,-.511),(416,-.516),(418,-.398)])\n                yr=table([(392,-.213),(398,-.361),(402,-.472),(404,-.51),(405,-.534),(408,-.524),(410,-.511),(412,-.581),(413,-.634),(414,-.568),(415,-.454),(416,-.359),(418,-.201)])\n                zr=table([(392,.896),(398,.966),(401,1.223),(403,1.341),(404,1.288),(405,1.102),(406,.833),(408,.495),(409,.445),(411,.626),(412,.794),(413,.953),(414,1.079),(415,1.162),(416,1.078),(418,.843)])\n            z1=zr/H"
    ],
    [
      "            q[i+'elbow']+=delta*.502",
      "            q[i+'elbow']+=delta*.502\n            if i=='r':\n                # Constrain the wrist and elbow on the pull cord, preserving humerus length.\n                for j,f in enumerate(frames):\n                    if f<410:continue\n                    v=q[i+'hand'][j]*H;root=q[i+'shoulder'][j]*H\n                    axis=unitv(v-root); wrist=v-.078*axis\n                    if np.linalg.norm(wrist-root)>.623:wrist=root+.623*axis\n                    d=np.linalg.norm(wrist-root)\n                    out=np.array([-.894,.126,-.671])\n                    out=unitv(out-np.dot(out,axis)*axis)\n                    u=(d*d+.34**2-.292**2)/(2*d)\n                    elbow=root+u*axis+out*np.sqrt(max(0.,.34**2-u**2))\n                    a=np.clip((f-409)/3,0,1)\n                    q[i+'elbow'][j]=q[i+'elbow'][j]*(1-a)+a*elbow/H\n                    q[i+'wrist'][j]=q[i+'wrist'][j]*(1-a)+a*wrist/H\n                    q[i+'hand'][j]=q[i+'hand'][j]*(1-a)+a*(wrist+.081*axis)/H"
    ]
  ],
  "guests/sastre.py": [
    [
      "surf.geom(frame,side,a[j+'hand'][i],a[j+'wrist'][i],a[j+'elbow'][i],edge0,release)",
      "surf.geom(frame,side,a[j+'hand'][i],a[j+'wrist'][i],a[j+'elbow'][i],edge0,max(release,np.interp(frame,[410,413],[.0,.998])) if j=='r' else release,wall=-.464)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preAB05")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
