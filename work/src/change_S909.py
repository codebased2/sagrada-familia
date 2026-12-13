"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "encofrats": [
    [
      "    # South-to-north ring around the presbytery.\n    for s in [-1.,1.]:\n        for j in range(3):\n            z=47.217\n            p=(s*6.559,15.904+j*7.273,z)\n            q=(s*6.559,15.904+(j+1)*7.273,z)\n            gg=c(825+j+s,None,0,849+j+int(s>0),.114)\n            warren(gg,p,q,green,light,1.17,1.253,.078)\n            if j<2:\n                gg.rod(p,(p[0]*.693,p[1]+1.416,58.534),.064,orange,6)\n                gg.rod((p[0]*.693,p[1]+1.416,58.534),(p[0],p[1]+2.714,z),.046,zinc,6)\n    radial(c,0,23.5,58.211,6.859,62.862,1.33,70.788,16,832,842,848,296,True)\n",
      "    final_apex(c)\n    c.build()\ndef final_apex(c):\n    orange,gold,zinc,light,red,green=tubes()\n    # South-to-north ring around the presbytery.\n    for s in [-1.,1.]:\n        for j in range(3):\n            z=47.217\n            p=(s*6.559,15.904+j*7.273,z)\n            q=(s*6.559,15.904+(j+1)*7.273,z)\n            gg=c(825+j+s,None,0,849+j+int(s>0),.114)\n            warren(gg,p,q,green,light,1.17,1.253,.078)\n            if j<2:\n                gg.rod(p,(p[0]*.693,p[1]+1.416,58.534),.064,orange,6)\n                gg.rod((p[0]*.693,p[1]+1.416,58.534),(p[0],p[1]+2.714,z),.046,zinc,6)\n    radial(c,0,23.5,58.211,6.859,62.862,1.33,70.788,16,832,842,848,296,True)\n"
    ],
    [
      "16,832,842,848,296,True)\n    c.build()",
      "16,832,842,848,296,True)"
    ]
  ],
  "altures": [
    [
      "    for sign in [-1.,1.]:\n        for i in range(3):\n            y=18.757+7.611*i\n            trek(cat,sign*8.071,y,58.129,803+i*3+sign,827+i*2+sign,845,2.153,2.621,k=i,work=i==1,platforms=i%2==1)\n            g=Geo()\n            for v in [-1.,1.]:\n                warren(g,(sign*8.071,y+v*.617,57.842),(sign*3.607,y+v*.617,57.842),green,zinc,1.424,1.147,.093)\n                g.rod((sign*8.131,y+v*.617,53.141),(sign*4.628,y+v*.617,57.472),.087,orange,7)\n            g.make('Suport de les bastides de l’absis',cat,828+2*i,845)\n",
      "    final_scaffold(cat)\ndef final_scaffold(cat,dedication=False):\n    orange,gold,zinc,light,red,green=tubes()\n    for sign in [-1.,1.]:\n        for i in range(3):\n            y=18.757+7.611*i\n            trek(cat,sign*8.071,y,58.129,803+i*3+sign,827+i*2+sign,852+i+int(sign>0),2.153,2.621,k=i,work=i==1 and not dedication,platforms=i%2==1)\n            g=Geo()\n            for v in [-1.,1.]:\n                warren(g,(sign*8.071,y+v*.617,57.842),(sign*3.607,y+v*.617,57.842),green,zinc,1.424,1.147,.093)\n                g.rod((sign*8.131,y+v*.617,53.141),(sign*4.628,y+v*.617,57.472),.087,orange,7)\n            g.make('Suport de les bastides de l’absis',cat,828+2*i,852+i+int(sign>0))\n"
    ]
  ],
  "claraboia": [
    [
      "if late:strength.default_value=.973",
      "if late:anim(strength,'default_value',[(844,.42),(849,.446),(854,.566),(859,.812),(865,.974)])"
    ]
  ],
  "dedicacio": [
    [
      "    forest(844,False)",
      "    if 'quiet' not in args:\n        from altures import final_scaffold,final_apex\n        final_scaffold(CONSTRUCTION,True)\n        c=Course('Últims cindris del temple',CONSTRUCTION,844)\n        final_apex(c)\n        c.build()\n    forest(844,False)"
    ],
    [
      "        lamp('Reflex de la capella '+str(j),'AREA',p,q,power,col,spread)",
      "        li=lamp('Reflex de la capella '+str(j),'AREA',p,q,power,col,spread)\n        delay=(j*5)%12\n        anim(li.data,'energy',[(844,.017*power),(846+delay,.035*power),(857+delay,.738*power),(868+delay,power),(910,power*1.043),(932,power*.94)])"
    ],
    [
      "(844,1.463),(853,1.217)",
      "(844,1.604),(853,1.269)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preS909")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
