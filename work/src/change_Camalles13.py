"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "muntadors": [
    [
      "def crew(p,ang,label,height,arrive,leave,seed):",
      "def crew(p,ang,label,height,arrive,leave,seed,guiding=None):"
    ],
    [
      "    return mesh\n",
      "    if guiding:\n        # Re-sample the captured palm using the identical time transform and\n        # basis as the jacket. This is the contact for the guide rope, in world space.\n        hand,solveF=guiding\n        v0=actor[hand]\n        q0=Quaternion((.0,.0,1.),ang)\n        palm={}\n        for f in frames:\n            a0=tracks(f);i=min(int(a0),j-2);u=a0-i\n            palm[f]=p+q0@(V(v0[i]).lerp(V(v0[i+1]),u)*height)\n        solveF(palm,seed,p)\n    return mesh\n"
    ],
    [
      "    for d in (d1+.121,d2-.141):",
      "    # Wrap the end rail and pinch the mesh tight to each upright.\n    for a in range(5):\n        def end(x,b):return pt(d2+.011+.026*sin(x*pi),b,-h*x)\n        q0=a/5.;q1=(a+1)/5.\n        g.panel([end(q0,.116),end(q1,.116),end(q1,1.053),end(q0,1.053)],scrim)\n        g.rod(end(q0,1.041),end(q1,1.041),.009,zinc,6)\n    for d in (d1+.121,d2-.141):"
    ]
  ],
  "culminacio": [
    [
      "def receiving(first,last):",
      "def guidetrack(j,side):\n    # One line for each crew. At the beginning the nearest workers have\n    # a wide bight out. The last few metres are taken in at hand level.\n    from muntadors import keep,posed\n    k=['N','P','G','M'][j];A,X,_,H=AXES[k]\n    path=portion('apex')\n    a=.382*side\n    local=A*1.751+X*a+ZZ*(HALF+.146)\n    def rope(palm,seed,p):\n        tracks=[]\n        start=max(min(palm),1250);finish=min(max(palm),1278)\n        for f in range(start,finish+1):\n            t=min(f,1273)\n            x,y,z,r=[prop(t,[(q[0],q[i]) for q in path]) for i in [1,2,3,4]]\n            bearing=V((x,y,z))+Quaternion((0.,0.,1.),r)@(local-pick('apex'))\n            held=palm[f]\n            distance=(bearing-held).length\n            slack=.068+.041*distance+.041*sin(.728*f+1.78*j)+.221*ease((f-1272)*.471)\n            def free(u):\n                w=sin(u*pi)\n                return bearing.lerp(held,u)+w*(-ZZ*slack+X*side*(.076+.06*sin(4.61*u+.31*f+j))+(A*.149+XX*.127))\n            g=Geo()\n            nodes=[free(u/16.) for u in range(17)]\n            g.pipe(nodes,.016,'node',7)\n            g.rod(bearing,bearing.lerp(nodes[1],.651),.036,'node',8)\n            for i in (-1.,1.):\n                g.rod(bearing,bearing+A*.087+X*.041*i,.022,'node',7)\n            # The fall from the hand to the deck. Irregular turns in the bight.\n            floor=p+X*side*.296-A*.174+ZZ*.032\n            loose=[held.lerp(floor,w/7.)+sin(pi*w/7.)*(X*.058+A*-.127) for w in range(8)]\n            g.pipe(loose,.014,'node',7)\n            for i in range(3):\n                def ring(a):return floor+X*.181+A*(.178+.017*i)*sin(a)-X*(.178+.011*i)*cos(a)+ZZ*(i*.021)\n                g.pipe([ring(u*.2*pi) for u in range(11)],.014,'node',6)\n            tracks.append(g.v)\n        tri=np.array([(r[0],r[i],r[i+1]) for r in g.f for i in range(1,len(r)-1)],dtype='i')\n        rope=mat('Guia • cànem trenat %d'%j,('e4ccb4','854227','f4be72','9e8874')[j],.867)\n        ob=posed('Guia • braç superior %d'%j,np.asarray(tracks),tri,None,None,start,rope)\n        keep(ob,QUADRILLA);show(ob,start,finish+1)\n    return ('lhand' if side<0 else 'rhand',rope)\ndef receiving(first,last):"
    ],
    [
      "            crew(p,a,role,1.635+.042*((i+3*j)%6),arrival,off-1-((i+j)%3),6*j+i)",
      "            lane=[1,1,0,1][j];s0=[1.,1.,-1.,1.][j]\n            guide=guidetrack(j,s0) if i==lane else None\n            crew(p,a,role,1.635+.042*((i+3*j)%6),arrival,off-1-((i+j)%3),6*j+i,guide)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preCamalles13")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
