"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "creu": [
    [
      "def enameled(g,quad,normal,rng,du,dv,scale=1.):\n    # Flat tiles in 2 directions with slightly differing normal angles.\n    # One solid setback and independent expansion joints for each group.\n    tiles,lining,mortar,nickel,gasket,glass,haze=enamel()\n    a,b,c,d=quad\n    p=lambda u,v: a.lerp(b,u).lerp(d.lerp(c,u),v)\n    n=normal.normalized()\n    if (b-a).cross(d-a).dot(n)<0:quad=quad[::-1]\n    g.prism(quad,-n*.117,mortar)\n    if du<1 or dv<1:return\n    for j in range(dv):\n        for i in range(du):\n            u0,u1=(i+rng.uniform(.0037,.0068))/du,(i+rng.uniform(.9937,.9971))/du;v0,v1=(j+rng.uniform(.0031,.0068))/dv,(j+rng.uniform(.9933,.9969))/dv\n            h=.0036+rng.uniform(-.00087,.00083)\n            w=[p(u,v)+(h+rng.uniform(-.00143,.00151))*n for u,v in [(u0,v0),(u1,v0),(u1,v1),(u0,v1)]]\n            if (w[1]-w[0]).cross(w[3]-w[0]).dot(n)<0:w=w[::-1]\n            # Triangular enamel modules, broad edge bevel and white grout.\n            # The alternating diagonal is visible in the November 25 photograph.\n            if (i+j)%2:w=w[1:]+w[:1]\n            for loop in ([w[0],w[1],w[2]],[w[0],w[2],w[3]]):\n                centre=sum(loop,ZERO)/3\n                near=[x.lerp(centre,.0121) for x in loop]\n                inner=[x.lerp(centre,.0254)+n*.0012 for x in loop]\n                tile=rng.choice(tiles)\n                g.panel(inner,tile)\n                for j0 in range(3):g.panel([near[j0-1],near[j0],inner[j0],inner[j0-1]],tile)\n                g.panel([x-n*.003 for x in loop],mortar)\n",
      "@lru_cache(None)\ndef filet():\n    m=mat('Creu • cantells arrodonits','f4f3ee',.363,.042)\n    bs=m.node_tree.nodes.get('Principled BSDF')\n    bs.inputs['Coat Weight'].default_value=.324\n    bs.inputs['Coat Roughness'].default_value=.184\n    timed(bs,.914,'ffdfad')\n    return m\n\ndef enameled(g,quad,normal,rng,du,dv,scale=1.,phase=0):\n    # Ruled sheet, sampled on a triangular lattice. Alternately a tip and\n    # a full tile touch the edge of each course. Edge cut pieces share the\n    # same bedding surface as the full modules. A glossier rim stands 5 mm\n    # out from the inset and the thumb-rounded corners avoid needle highlights.\n    tiles,lining,mortar,nickel,gasket,glass,haze=enamel()\n    a,b,c,d=quad\n    n=normal.normalized()\n    p=lambda u,v: a.lerp(b,u).lerp(d.lerp(c,u),v)\n    if (b-a).cross(d-a).dot(n)<0:quad=quad[::-1]\n    g.prism([x-.018*n for x in reversed(quad)],-n*.098,mortar)\n    if du<1 or dv<1:return\n    def die(j):\n        return [0.]+[(i+.5)/du for i in range(du)]+[1.] if ((j+phase)%2 and du>=2) else [i/du for i in range(du+1)]\n    hot=filet()\n    for j in range(dv):\n        L=die(j);R=die(j+1)\n        lower=[p(u,j/dv) for u in L];upper=[p(u,(j+1)/dv) for u in R]\n        i=k=0\n        while i<len(L)-1 or k<len(R)-1:\n            if k==len(R)-1 or i<len(L)-1 and L[i+1]<=R[k+1]:\n                tri=[lower[i],lower[i+1],upper[k]];i+=1\n            else:\n                tri=[lower[i],upper[k+1],upper[k]];k+=1\n            normal1=(tri[1]-tri[0]).cross(tri[2]-tri[0])\n            if normal1.dot(n)<0:tri.reverse();normal1.negate()\n            if normal1.length<1.e-7:continue\n            normal1.normalize()\n            mid=sum(tri,ZERO)/3\n            r=min((pt-mid).length for pt in tri)\n            tile=rng.choice(tiles)\n            if r<.031:\n                g.panel(tri,tile)\n                continue\n            # The outermost strips meet along the median, with a slim\n            # recessed white joint and relief along the inner bevel.\n            outer=g.verts(tri)\n            for h in range(3):\n                q=tri[h]\n                g.panel([q,tri[h-1],tri[h-1]-.023*n,q-.023*n],mortar)\n            scale=min(1.23,.137/r)\n            corners=[]\n            for h in range(3):\n                q=tri[h]\n                u=q.lerp(tri[h-1],.047*scale)\n                v=q.lerp(tri[(h+1)%3],.047*scale)\n                corners.extend([u,q.lerp(mid,.016*scale),v])\n            h=.00663+rng.uniform(-.00091,.00094)\n            pos=[]\n            for u,z in ((.037*scale,.00064),(.069*scale,h),(.119*scale,h-.0004),(.159*scale,.00203)):\n                loop=g.verts([x.lerp(mid,u)+normal1*z for x in corners])\n                if pos:\n                    for t in range(9):\n                        tt=(t+1)%9\n                        g.fc((pos[-1]+t,pos[-1]+tt,loop+tt,loop+t),hot if len(pos)<3 else tile)\n                else:\n                    for f in range(3):\n                        y=3*f;pr=(y+8)%9\n                        g.fc((outer+(f+2)%3,outer+f,loop+y,loop+pr),mortar)\n                        g.fc((outer+f,loop+y+2,loop+y+1,loop+y),mortar)\n                pos.append(loop)\n            g.fc(tuple(range(loop,loop+9)),tile)\n"
    ],
    [
      "enameled(g,q,normal,rng,6,1)",
      "enameled(g,q,normal,rng,6,1,phase=j)"
    ],
    [
      "enameled(g,q,norm,rng,5,1)",
      "enameled(g,q,norm,rng,5,1,phase=j)"
    ],
    [
      ".242+.038*cos(j*.644)",
      ".267+.056*cos(j*.644)"
    ],
    [
      ".415+.126*cos(1.74*j)",
      ".321+.14*cos(1.74*j)"
    ],
    [
      ".142+.061*cos(j*1.616)",
      ".218+.054*cos(j*1.616)"
    ],
    [
      "'f1ece3','e5e1dc','efedeb','ebe9e5','f1eeea','e3e2db','edeae7'",
      "'e9e6e1','e4e2df','e8e6e2','e6e4df','eceae5','e5e2df','e8e6e1'"
    ]
  ],
  "finestra": [
    [
      "enameled(g,quad,normal,rng,stop,1)",
      "enameled(g,quad,normal,rng,stop,1,phase=i)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preCuita13")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
