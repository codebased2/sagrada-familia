"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "barcelona": [
    [
      "if modernise:from teixit import finish_block,old_blocks,weather",
      "if modernise:\n        from teixit import finish_block,old_blocks,weather\n        from terrats import inset,cover,terrazzo,facade as inhabited"
    ],
    [
      "        top=[(a1,b,z) for a1,b in xy]",
      "        if modernise and r<651:roof=terrazzo(random.Random(str(idx)+str(year)).randrange(16))\n        top=[(a1,b,z) for a1,b in xy]"
    ],
    [
      "            if r>760 and length<4:continue",
      "            if modernise and r<272 and length>6.111 and n>=2 and -x*uy+y*ux>-.186*r:\n                g.frame((x1,y1,ele),atan2(dy,dx))\n                inhabited(g,random.Random(str(idx)+' balkó '+str(x1)),length,n,h,r,year);g.frame()\n            if r>760 and length<4:continue"
    ],
    [
      "        if r<395 and n>=2:",
      "        active=modernise and inset(g,'B'+str(idx),z,n,r,year)\n        if not active and r<395 and n>=2:"
    ],
    [
      "if modernise:finish_block(g,idx,xy,x,y,z,n,r,year)",
      "if modernise and not active:finish_block(g,idx,xy,x,y,z,n,r,year)"
    ]
  ],
  "teixit": [
    [
      "def old_blocks(era):\n    if era=='late':return",
      "def old_blocks(era):\n    if era=='late':return\n    from terrats import inset,terrazzo,facade as inhabited"
    ],
    [
      "        g.panel([(u,v,z) for u,v in poly],roof)",
      "        if r<566:roof=terrazzo(Random(str(ref)+'rajola').randrange(16))\n        g.panel([(u,v,z) for u,v in poly],roof)"
    ],
    [
      "            if r<424:",
      "            if r<273 and math.sin(a1)*x-math.cos(a1)*y<.176*r:\n                inhabited(g,Random(str(ref)+'baixa'+str(x1)),length,n,h,r,begin)\n            if r<424:"
    ],
    [
      "if r<433 and len(poly)>3:",
      "if not inset(g,'O'+str(ref),z,n,r,begin) and r<433 and len(poly)>3:"
    ]
  ],
  "barris": [
    [
      "fr(1907+2.24*i),fr(1969-.77*(i%2))",
      "fr(1918+1.02*i),fr(1972-.77*(i%2))"
    ]
  ],
  "machina": [
    [
      "from farga import patinated,wheel,sideboard",
      "from farga import patinated,wheel,sideboard\n    from envellit import lime_rind,oak"
    ],
    [
      "    g=Geo((46.576,-28.615,.046),pi/2)",
      "    g=Geo((46.576,-28.615,.046),pi/2)"
    ],
    [
      ".234,1.341,.141,.011,'Timber'",
      ".234,1.341,.141,.011,oak(1,-1)"
    ],
    [
      "wood=pbr('Track • oily grain','49372c','medieval_wood',.87,.558,.0062,.71,.87,.002)",
      "wood=oak(0,-1)"
    ],
    [
      "saddle=pbr('Crossing timber • resin','9c7a52','medieval_wood',1.611,.407,.0061,.68,.84,.0019)",
      "saddle=oak(1,0)"
    ],
    [
      "limestone(g,(0,0,rise*.5),(.737,w,rise),['Rough • 1','Rough • 2'][j],.0126,1611+j*271)",
      "limestone(g,(0,0,rise*.5),(.737,w,rise),lime_rind('Carreu al peu • '+str(j),'b49c81' if not j else 'cfb493',.996,2.542+j*.423),.0073,1611+j*271)"
    ],
    [
      "rigged(g,path,.0158,macro=False",
      "rigged(g,path,.0158,macro=True"
    ],
    [
      "rigged(g,path,.0086,macro=False",
      "rigged(g,path,.0086,macro=True"
    ],
    [
      "(43.196,-18.771,.444),.154,'chisel',SAPPER,1.718,268,306,13",
      "(43.196,-18.771,.024),.154,'chisel',SAPPER,1.718,268,306,13,cap='4e453b'"
    ],
    [
      "(42.69,-15.481,.571)",
      "(42.69,-15.481,.017)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preAB10")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
