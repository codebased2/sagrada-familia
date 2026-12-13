"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "barcelona": [
    [
      "from teixit import finish_block,old_blocks,weather",
      "from teixit import finish_block,old_blocks,weather\n        from bastir import schedule,Neighbours\n        around=Neighbours(era)"
    ],
    [
      "        g=bs[a];ele=level(x,y);",
      "        ar=a\n        if modernise:_,a=schedule(era,idx,r,a)\n        g=bs[a];ele=level(x,y);"
    ],
    [
      "        mid=512 if r<440",
      "        if modernise and r<311:around.scaffold(idx,r,xy,x,y,ele,h,n,ar,wall)\n        mid=512 if r<440"
    ],
    [
      "if modernise:old_blocks(era);weather()",
      "if modernise:around.finish(cat);old_blocks(era);weather()"
    ]
  ],
  "teixit": [
    [
      "    blocks=json.loads((P/'earlier.json')",
      "    from bastir import schedule,Neighbours\n    around=Neighbours(era)\n    blocks=json.loads((P/'earlier.json')"
    ],
    [
      "        a=max(1,a//9*9 if a>origin else 1)",
      "        a=max(1,(a//(3 if r<311 else 9))*(3 if r<311 else 9) if a>origin else 1)\n        ar=a\n        _,a=schedule(era,ref,r,a)\n        b,_=schedule(era,ref,r,b)"
    ],
    [
      "        if r<566:roof=terrazzo",
      "        if r<311:around.scaffold(ref,r,poly,x,y,z0,h,n,ar,wall)\n        if r<566:roof=terrazzo"
    ],
    [
      "    note('Interpreted earlier lots',count)",
      "    around.finish(TOWN)\n    note('Interpreted earlier lots',count)"
    ]
  ],
  "barris": [
    [
      "g.make('Camp de joc • before the garden',OEST,fr(1917),fr(1928.57))",
      "g.make('Camp de joc • before the garden',OEST,fr(1917),fr(1928.18))"
    ],
    [
      "    parcel(g,-196.,-58.43,-82.44,51.737,lawn(0),.126)\n    perimeter(g,-196.,-58.43,-82.44,51.73,11.1,'Paving',True)",
      "    parcel(g,-196.,-58.43,-82.44,51.737,dusty('Site soil'),.111)\n    g.make('Ram de terra • terra remoguda',OEST,fr(1928.18),flag+12)\n    perimeter(gg:=Geo(),-196.,-58.43,-82.44,51.73,11.1,'Paving',True)\n    gg.make('Plaça • vorera i fanals',OEST,flag-1)\n    # Keep the corners clipped on every pass. Roll the new lawns out in\n    # separate beds with cut edges along the walking lines.\n    grass=defaultdict(Geo)\n    for j in range(44):\n        for i in range(38):\n            pts=[]\n            for ii,jj in [(i,j),(i+1,j),(i+1,j+1),(i,j+1)]:\n                y=blend(-58.43,51.737,jj/44.)\n                cut=max(0.,11.1-min(51.737-y,y+58.43))\n                x=blend(-196.+cut,-82.44-cut,ii/38.)\n                pts.append(station(x,y,.135))\n            day=flag+round(1.886+j*.118+.064*i+1.203*sin(i*.238+j*.367))\n            grass[day].panel(pts,lawn(0 if i<24 or j>25 else 2))\n    for f,gg in grass.items():gg.make('Jardiners • terres i gespa',OEST,f)"
    ],
    [
      "    paths=[path(g,q,paving,.205+.006*i,k==1) for i,(q,k) in enumerate(zip(walks,[1,1,1,1,0,0]))]",
      "    paths=[]\n    for i,(q,k) in enumerate(zip(walks,[1,1,1,1,0,0])):\n        g=Geo();paths.append(path(g,q,paving,.205+.006*i,k==1))\n        g.make('Plaça • traçat i sauló',OEST,flag-1+i)\n    g=Geo()"
    ],
    [
      "g.make('Plaça • longitudinal and diagonal walks',OEST,flag)",
      "g.make('Plaça • longitudinal and diagonal walks',OEST,flag+6)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preAH05")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
