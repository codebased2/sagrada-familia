"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "gir": [
    [
      "dt=7 if s>0 else 0",
      "dt=5 if s>0 else 0"
    ],
    [
      "g.make('Bastida • descarregador'",
      "# The carriage runs down two timber ways through the first ledger.\n    for rail in (-.421,.421):\n        g.box((41.586,rail,-.118),(4.144,.154,.167),wood)\n        for k in range(8):\n            px=43.449-.366*k\n            g.rod((px,rail-.079,-.011),(px,rail+.081,-.011),.04,'Wrought',8)\n        g.beam((42.91,rail,-1.781),(40.081,rail,-.194),.154,.172,wood)\n    for k in range(11):\n        g.box((41.12,.18*(k-5),-.046),(2.811,.177,.084),wood)\n    g.make('Bastida • descarregador'"
    ],
    [
      "    sx=[(268,angle0),(279,angle0),(288,angle1),(295,angle1),(301,angle0),(305,angle0),(312,angle1),(318,angle1),(326,angle0)]\n    h=[(268,.833),(273,.834),(276,2.928),(280,6.443),(285,6.676),(289,3.864),(290,3.507),(292,3.507),(295,6.442),(299,6.379),(302,.849),(304,.849),(307,6.167),(309,7.113),(310,6.73),(311,5.984),(312,4.917),(313,4.126),(314,3.507),(316,3.507),(318,6.236),(321,6.956),(326,1.014)]\n",
      "    sx=[(268,angle0),(279,angle0),(286,angle1),(295,angle1),(301,angle0),(307,angle0),(310,blend(angle0,angle1,.12)),(313,blend(angle0,angle1,.56)),(315,blend(angle0,angle1,.921)),(317,angle1),(324,angle1),(332,angle0)]\n    h=[(268,.875),(273,.875),(276,2.924),(280,5.412),(283,5.447),(285,5.071),(288,3.821),(289,3.562),(290,3.507),(291,3.474),(292,3.369),(295,5.431),(298,5.367),(299,4.314),(300,2.077),(301,1.082),(302,.875),(303,.875),(304,.942),(306,1.534),(309,3.285),(312,4.941),(314,5.514),(315,5.582),(316,5.507),(318,4.586),(320,3.689),(321,3.527),(322,3.507),(323,3.494),(324,3.37),(326,4.714),(329,5.387),(332,3.059)]\n"
    ],
    [
      "[(290,303),(314,stop)]",
      "[(290,stop-dt),(322,stop-dt)]"
    ],
    [
      "fw+3,parent=axis",
      "fw+3,parent=axis"
    ],
    [
      "        anim(strap,'location',travel)",
      "        # As the bearers come to rest, both upper sling legs lose tension.\n        anim(strap,'location',[(f,(L,0,prop(min(f,fw)-dt,h)-z)) for f in range(267,338)])\n        strap.shape_key_add(name='Tensió',from_mix=False)\n        sk=strap.shape_key_add(name='Repòs',from_mix=False)\n        v=np.array(g.v,dtype='f')\n        t=np.clip((v[:,2]+.702)/.628,.0,1.)\n        v[:,2]-=t*.135\n        v[:,0]-=t*.075\n        sk.data.foreach_set('co',v.ravel())\n        anim(sk,'value',[(fw,.0),(fw+1,.208),(fw+2,1.)])"
    ],
    [
      "g.roughblock(0,0,-.421,.991,.641,.493,.049,'Montjuïc • early',.019,-.005)",
      "g.roughblock(0,0,-.421,.991,.641,.493,.019,'Montjuïc • early',.007,-.005)"
    ],
    [
      "            return (x+L*cos(angle),y+L*sin(angle),prop(min(f,fw)-dt,h)),angle",
      "            run=ease((f-fw-3)/12.) if when==290 else 0.\n            return (x+L*cos(angle)-run*3.427,y+L*sin(angle)+run*.014*s,prop(min(f,fw)-dt,h)+.012*sin(run*pi)),angle"
    ],
    [
      "range(min(a,pickup),fw+2)",
      "range(min(a,pickup),fw+18)"
    ],
    [
      "        player(cat,(flight.x-.904,flight.y+.367*s,flight.z+.005),pi*.45,'guide' if when==314 else 'tend',SAPPER,1.694,fw-4,min(last+dt,fw+6),13,cap='62513d')",
      "        from performance import play\n        play(cat,(flight.x-.637,flight.y+.667*s,flight.z+.007),.99 if s>0 else 2.317,'cguide' if when==322 else 'cduck',1.694,fw-10,min(last+dt,fw+7),fw-11,15,False,'62513d',costume=1 if when==290 else 2)\n        if when==290:\n            play(cat,(flight.x+.652,flight.y-.47*s,flight.z+.003),-1.232,'cwalk',1.718,fw+3,fw+20,fw+3,7,True,'49382e',walk=(flight.x-3.117,flight.y-.461*s,flight.z+.006),costume=2)"
    ]
  ],
  "yard": [
    [
      "    g.beam((-.57,0,.88),(L,0,H*.69),.245,.265,col)\n    g.beam((0,0,H*.52),(L,0,H*.69),.163,.208,col)",
      "    if tag=='Horse gin':\n        from envellit import oak\n        # Put the timber's long grain onto the local span before tilting it up.\n        for j,(x0,z0,w,d) in enumerate([(-.57,.88,.245,.265),(0.,H*.52,.163,.208)]):\n            m=oak(0,-1+j)\n            span=hypot(L-x0,H*.69-z0)\n            q=Geo()\n            q.roughblock(.5*span,0,0,span,w,d,.013,m,.0041)\n            for k in (.144,.618,span-.161):\n                q.box((k,0.,0.),(.061,w+.015,d+.014),'Wrought')\n                q.rod((k,-.5*w-.028,0.),(k,.5*w+.029,0.),.033,'Wrought',8)\n            beam=q.make('Mènsula • roure',cat,a,b,parent=axis,bevel=.004)\n            beam.location=(x0,0,z0)\n            beam.rotation_euler.y=-atan2(H*.69-z0,L-x0)\n    else:\n        g.beam((-.57,0,.88),(L,0,H*.69),.245,.265,col)\n        g.beam((0,0,H*.52),(L,0,H*.69),.163,.208,col)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preAF04")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
