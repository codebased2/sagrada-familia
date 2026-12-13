"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "teixit": [
    [
      "                sw=10.46 if r<225 else 10.02",
      "                if dim:\n                    # Give the 19 m octagonal intersections their own continuous surface.\n                    # Keep the transverse tram route proud of the crossing by 20 mm.\n                    crossing=14.33\n                    for i in range(20 if r<271 else 8):\n                        nstrips=20 if r<271 else 8\n                        u0=(i*2/nstrips-1)*crossing\n                        u1=((i+1)*2/nstrips-1)*crossing\n                        start=0\n                        for jj in range(nstrips+1):\n                            w=(2*jj/nstrips-1)*crossing\n                            dx=min(crossing,lane+crossing-abs(w))\n                            left,right=max(-dx,u0),min(dx,u1)\n                            if left>=right:\n                                start=0\n                                continue\n                            pp=g.verts([place1(q0+t,w,.0575) for t in (left,right)])\n                            if start:g.fc((pp-2,pp-1,pp+1,pp),mat1,True)\n                            start=1\n                sw=10.46 if r<225 else 10.02"
    ],
    [
      "(14.3,sw),(12.25,12.25),((14.3+lane)*.5,(14.3+lane)*.5)",
      "(14.3,sw),(13.472,13.472),((14.3+lane)*.5,(14.3+lane)*.5)"
    ],
    [
      "    for a,g in roads.items():g.make",
      "    # Aprons between the church wall and the outer kerbs. The corner with Mallorca\n    # descends over two metres in section. Patch the slope at setting-out accuracy.\n    bed=Geo();flank=Geo()\n    for kk in range(4):\n        def p(s,u,h=0.):\n            x,y=point_xy(kk,s,u)\n            return (x,y,level(x,y)+h)\n        sign=1 if kk%2 else -1\n        edge=abs(offset(kk))\n        e0=[52.692,52.702,51.639,48.874][kk]\n        s0,s1=(-54.436,52.861) if kk<2 else (-55.301,55.887)\n        count=132\n        near=3.317 if kk>=2 else 3.612\n        for j in range(count+1):\n            s=blend(s0,s1,j/count)\n            idx=bed.verts([p(s,sign*blend(e0,edge-8.017,u/16),.0043+.0031*kk) for u in range(17)])\n            if j:\n                for u in range(16):\n                    surf=curb if not old and (kk==1 or u>=11) else gray\n                    bed.fc((idx-17+u,idx-16+u,idx+1+u,idx+u),surf,True)\n            if j and j%2==0:\n                sp=blend(s0,s1,(j-2)/count)\n                for dd,h,w,d in [(1.637,.094,.142,.173),(1.779,.043,.181,.108),(1.516,.027,.147,.156)]:\n                    if abs(s-[27.,0.,-15.,29.][kk])<5.51:continue\n                    u=sign*(e0+dd)\n                    flank.beam(p(sp,u,h),p(s,u,h),w,d,curb)\n                if j%8==2:\n                    u=sign*(e0+1.911)\n                    for l in range(5):\n                        flank.beam(p(sp+.083*l,u,.052),p(sp+.083*l,u+.381*sign,.052),.047,.066,'Wrought')\n    bed.make('Replà de l’illa • rasants',LANE,basefr,upper)\n    flank.make('Rigola de contenció',LANE,fr(1910) if old else basefr,upper)\n    for a,g in roads.items():g.make"
    ]
  ],
  "barcelona": [
    [
      "if charted and inside==61:inside=51.6;step=min(step,7.8)",
      "if charted and inside==61:inside=48.6;step=min(step,4.78)"
    ],
    [
      "idx2=g.verts([(x,y,level(x,y)+zoffset) for x,y in xy])",
      "idx2=g.verts([(x,y,level(x,y)+zoffset-(.289*ease((r-135.)/346.) if charted and r<655 else 0.)-(.209*ease((91.-r)/19.) if charted and inside<68 else 0.)) for x,y in xy])"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preAD10")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
