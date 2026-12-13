"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "rustic": [
    [
      "        back=[]\n        for x,y,z in border:\n            t=1.+z/dz\n            W=radial(k,HEIGHT[k][j]+dz*t)[2]\n            u=x/W\n            worn=rng.uniform(.0005,.0024)+(.0 if rng.random()<.921 else rng.uniform(.0025,.0081))\n            back.append(pt(u+rng.uniform(-.0014,.0014),t+rng.uniform(-.00043,.00043),depth-worn))\n        centre=V(pt(.25*(x0+x1+y0+y1),1.+.5*(border[0][2]+border[iz+ix][2])/dz,depth))\n        centre.z=.5*(min(q[2] for q in back)+max(q[2] for q in back))\n        inner=[]\n        for v in back:\n            p=V(v).lerp(centre,rng.uniform(.009,.026))\n            p.y+=rng.uniform(.0014,.0031)\n            inner.append(p)\n        for a,b,c in zip(back[-1:]+back[:-1],back,range(len(back))):\n            g.panel([b,a,inner[c-1],inner[c]],m)\n            g.panel([inner[c],inner[c-1],centre],m)\n",
      "        # Both sides have independent grids. A single flat triangle fan\n        # visibly creases a ruled solid when viewed along its inclined back.\n        backgrid=[]\n        target=depth+rng.uniform(-.0011,.0012)\n        for i0,line in enumerate(pts):\n            row=[]\n            for j0,(x,y,z) in enumerate(line):\n                t0=1.+z/dz\n                W=radial(k,HEIGHT[k][j]+dz*t0)[2]\n                u=x/W\n                if j0 in (0,ix) or i0 in (0,iz):\n                    worn=rng.uniform(.0014,.0034)+(.0 if rng.random()<.873 else rng.uniform(.0027,.0067))\n                    a=pt(u+rng.uniform(-.0012,.0012),t0+rng.uniform(-.00039,.00039),target-worn)\n                else:\n                    a=pt(u,t0,target+rng.uniform(-.00037,.00038))\n                row.append(a)\n            backgrid.append(row)\n        back=backgrid[0][:-1]+[l[-1] for l in backgrid[:-1]]+backgrid[-1][::-1][:-1]+[l[0] for l in backgrid[::-1][:-1]]\n        base=g.verts([p for line in backgrid for p in line])\n        for i0 in range(iz):\n            for j0 in range(ix):\n                a=base+i0*(ix+1)+j0\n                g.fc((a,a+ix+1,a+ix+2,a+1),m,True)\n"
    ]
  ],
  "cimboris": [
    [
      "        edge(nt,mix(nt,veins,fossil,'MULTIPLY',.683,712,386),ps.inputs['Base Color'])",
      "        dust=nd(nt,'ShaderNodeAttribute',311,819);dust.attribute_name='Sorra de tall'\n        dry=mix(nt,veins,fossil,'MULTIPLY',.517,461,351)\n        edge(nt,mix(nt,dry,(.179,.149,.118,1.),'MULTIPLY',dust.outputs['Fac'],712,386),ps.inputs['Base Color'])"
    ],
    [
      "                ob.location=p;ob.rotation_euler.z=az\n                if on:",
      "                ob.location=p;ob.rotation_euler.z=az\n                if detail and k=='X' and j in (10,11) and i in (7,8,9):\n                    from patines import limestone\n                    limestone(ob,'X%d.%d'%(j,i))\n                if on:"
    ]
  ],
  "ajust": [
    [
      "    o.location=(.0,.0,-RIG)",
      "    from patines import limestone\n    limestone(o,'X11.8')\n    o.location=(.0,.0,-RIG)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".prePunts12")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
