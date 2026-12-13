"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "bell": [
    [
      "        return prop(z,[(-7,589),(-1,604),(0,607),(9,633),(13.95,642),(20.36,656),(30.11,665),(39,669),(50,675),(72,684),(91,693),(h,701)])+[.08,-.94,1.05,-1.5][k]\n",
      "        # 1954 subgrade. The 1965 west view and 1966 SACE aerial give\n        # the podium. In 1972-73 the centre belfries stand much higher\n        # than the outer pair. Tips present by the February 1977 flight.\n        rise=[(-8,578),(-3.2,595),(-1,603),(.01,608),(4.2,616),(10.3,626),(14.9,632),(17.96,637),(20.148,643)]\n        if k in (1,2):\n            seq=[(28.93,651),(37.21,658),(46.83,666),(59.68,672),(67.53,676),(76.77,681),(88.11,689),(98.66,694),(h,698.44)]\n        else:\n            seq=[(26.37,653),(31.7,662),(36.4,670),(40.99,675),(46.95,681),(62.37,685),(77.,689),(88.71,693),(h,696.41)]\n        return prop(z,rise+seq)+[.781,-.869,1.012,-.634][k]+.344*sin(.317*z+.769*k)\n"
    ]
  ],
  "portal": [
    [
      "            g=g0(z+3.194,8 if code=='N' else 1)\n            xx=11.25*side",
      "            if code=='P':\n                g=c(max(lift(code,k,z+2.55) for k in ([0,1] if side<0 else [2,3]))+.953,base,angle,drop=.087)\n            else:g=g0(z+3.194,8 if code=='N' else 1)\n            xx=11.25*side"
    ],
    [
      "when=524 if code=='N' else 699",
      "when=524 if code=='N' else 672"
    ]
  ],
  "passio": [
    [
      "z=v.normalized();u=V((1.,0.,0.)).cross(z).normalized()",
      "z=v.normalized();u=V((1.,0.,0.) if abs(z.x)<.985 else (0.,1.,0.)).cross(z).normalized()"
    ],
    [
      "    # Six angled forked front piers. Top of paired beam rises towards the crest.\n    for s in [-1,1]:\n        for j,(u,v,w,top,depth,h) in enumerate([(8.96,15.088,1.531,4.883,11.728,21.601),(16.631,13.214,1.376,11.984,10.863,17.747),(22.251,10.677,1.09,18.227,8.735,14.751)]):\n            p=(s*u,-v,.203);q=(s*top,-depth,h)\n            for i in range(13):\n                g=put(h*(i+1)/13,s,j*.328+2.4)\n                raker(g,p,q,w,.84*w,PAS,-.228,i/13,(i+1)/13)\n                if i==0:\n                    g.roughblock(p[0],p[1],.493,2.07*w,2.071*w,1.024,.072,PAS,.053)\n            g=put(h+1,s)\n            # Branches to the wall and the roof girders, leaving view corridors through the six piers.\n            raker(g,vec(p,q,.693),(s*(top-1.2),-4.175,h+.917),.419,.859,PAS,.06)\n            for sign in (-1,1):\n                raker(g,vec(p,q,.894),(s*top+1.883*sign,-depth,h+.298+.714*(-s*sign)),.482,.632,PAS)\n        def ak(t,z=0,y=0):return (s*20.267*t,-12.426+3.817*t**1.573+y,24.493-10.476*t+z)\n        for j in range(16):\n            p=ak(j/16);q=ak((j+1)/16)\n            g=put(q[2]+.58,s,4.627)\n            g.beam(p,q,1.961,1.268,PAS)\n            g.beam(ak(j/16,.698,-.725),ak((j+1)/16,.698,-.725),.773,.477,BONE)\n            g.beam(ak(j/16,-.611,-.941),ak((j+1)/16,-.611,-.941),.421,.237,HNY)\n            g.prism([p,q,(q[0],-3.021,q[2]-.446),(p[0],-3.021,p[2]-.446)],(0,0,.611),PAS)\n            g.beam(p,(p[0],-3.711,p[2]-.194),.288,.831,HNY)\n        # Upper gallery, completed decades later. Each rib carries its own perforated letter block.\n        for j in range(9):\n            t=(j+.64)/9.431;f=994+round((9-j)*5.23)+s*2\n            g=c(f,base,rot)\n            p=ak(t,.692,.016);q=ak(t,7.02-2.891*t,1.298)\n            q=(q[0]-s*.998,q[1],q[2]+.217)\n            raker(g,p,q,.749,.663,BONE,.182,0,1,True)\n            for u in [-1,1]:raker(g,vec(p,q,.822),(q[0]+u*.797,q[1],q[2]-.4*s*u),.244,.42,BONE)\n            xx=q[0];zz=q[2];y=q[1]\n            for v in [-1,1]:\n                g.rod((xx+v*.553,y-.555,zz-.084),(xx+v*.756,y-.533,zz+1.506),.168,BONE,7)\n            g.rod((xx-.841,y-.623,zz+.281),(xx+.793,y-.623,zz+.281),.18,BONE,7)\n            initial(g,'IESVSNAZA'[::-1][j] if s<0 else 'RENVSREXI'[j],xx,y-.899,zz+.935,.927,BONE,.513,0,.986)\n            g.beam((xx,y,zz+.016),(xx,-2.111,zz+1.258),1.998,.274,BONE)\n        g=c(1043,base,rot)\n        g.beam((0,-11.171,31.855),(s*19.517,-7.211,18.421),1.427,.769,BONE)\n    # Installed 2018.\n    g=c(1044,base,rot)\n    raker(g,(0,-9.671,31.478),(0,-9.67,38.978),.512,.39,BONE)\n    g.beam((-2.126,-9.67,36.534),(2.126,-9.67,36.534),.781,.761,BONE)\n    g.box((0,-9.67,36.534),(.928,.936,.945),BONE)\n    c.build()\n",
      "    from ponent import angled,gallery\n    angled(c,base,rot)\n    gallery(c,base,rot)\n    c.build()\n"
    ],
    [
      "g=put(0,1,j*.466)",
      "g=c(676.5+j*2.792,base,rot,drop=.047)"
    ],
    [
      "        g.box((0,-12.81+j*.374,.076+j*.162),(43.173-j*.118,11.872,.171),PAS)",
      "        for i in range(23):\n            W=(43.173-j*.118)/23\n            g=c(669.5+j*2.743+abs(i-11)*.686,base,rot,drop=.067)\n            g.box(((i-11)*W,-12.431+j*.298,.076+j*.162),(W-.012,10.528,.171),PAS)"
    ]
  ],
  "parvis": [
    [
      "def closeground(a=1,b=1441,modern=False):",
      "def closeground(a=1,b=1441,modern=False,west=False):"
    ],
    [
      "    g.make('Passeig • grade',COURT,a,b)",
      "    ob=g.make('Passeig • grade',COURT,a,b)\n    if west:\n        from rasants import excavation\n        excavation(ob,COURT)"
    ],
    [
      "    closeground(modern=year>1977)",
      "    closeground(modern=year>1977,west=year==1977)"
    ]
  ],
  "ponent": [
    [
      "            g.panel(sec[-1],HNY)",
      "            # The upper cap and lower soffit are indexed into the strip."
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preAA07")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
