"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "gir": [
    [
      "for j in range(9):\n        g.roughblock(43.648,.2257*(j-4)",
      "for j in range(13):\n        g.roughblock(43.648,.2257*(j-6)"
    ],
    [
      "u=j*.807",
      "u=j*1.113"
    ],
    [
      "u*1.226",
      "u*1.194"
    ],
    [
      "    sx=[(268,angle0),(279,angle0),(286,angle1),(295,angle1),(301,angle0),(307,angle0),(310,blend(angle0,angle1,.12)),(313,blend(angle0,angle1,.56)),(315,blend(angle0,angle1,.921)),(317,angle1),(324,angle1),(332,angle0)]\n    h=[(268,.875),(273,.875),(276,2.924),(280,5.412),(283,5.447),(285,5.071),(288,3.821),(289,3.562),(290,3.507),(291,3.474),(292,3.369),(295,5.431),(298,5.367),(299,4.314),(300,2.077),(301,1.082),(302,.875),(303,.875),(304,.942),(306,1.534),(309,3.285),(312,4.941),(314,5.514),(315,5.582),(316,5.507),(318,4.586),(320,3.689),(321,3.527),(322,3.507),(323,3.494),(324,3.37),(326,4.714),(329,5.387),(332,3.059)]\n    # The top of ledger one measures 3.04 m at the gate. Raise the\n    # touchdown to that plane. Clear the lip with 44 cm to spare, then\n    # ease into the last forty centimetres before the strops are slack.\n    h=[(f,t+.295*clamp((t-.875)/2.632)) for f,t in h if f<=303]\n    h.extend([(304,.953),(305,1.181),(306,1.551),(307,2.041),\n        (308,2.546),(309,3.036),(310,3.481),(311,3.883),(312,4.162),\n        (313,4.314),(314,4.359),(315,4.351),(316,4.288),(317,4.134),\n        (318,3.998),(319,3.903),(320,3.853),(321,3.818),(322,3.802),\n        (323,3.776),(324,3.733),(325,4.113),(327,4.87),(329,5.037),(332,3.441)])\n",
      "    sx=[(268,angle0),(274,angle0),(277,blend(angle0,angle1,.117)),(281,blend(angle0,angle1,.7)),(284,angle1),(293,angle1),(296,blend(angle0,angle1,.183)),(298,angle0),(301,angle0),(305,blend(angle0,angle1,.028)),(308,blend(angle0,angle1,.169)),(311,blend(angle0,angle1,.558)),(314,blend(angle0,angle1,.927)),(316,angle1),(324,angle1),(327,blend(angle0,angle1,.91)),(332,angle0)]\n    # Both hooks accelerate under load and come to rest directly above\n    # the bearing pads. The gantry slews through 43.8 degrees.\n    h=[(268,.875),(272,.875),(273,.998),(276,2.177),(279,3.872),(282,4.836),\n       (283,4.903),(284,4.831),(285,4.643),(286,4.458),(287,4.268),(288,4.008),\n       (289,3.874),(290,3.801),(291,3.769),(292,3.731),(293,4.37),(294,4.784),\n       (295,4.996),(296,4.533),(297,3.641),(298,1.436),(299,.875),(300,.895),\n       (301,1.042),(302,1.276),(303,1.621),(304,1.988),(305,2.401),(306,2.811),\n       (307,3.181),(308,3.524),(309,3.804),(310,4.097),(311,4.288),(312,4.415),\n       (313,4.446),(314,4.427),(315,4.365),(316,4.274),(317,4.159),\n       (318,4.051),(319,3.977),(320,3.902),(321,3.837),(322,3.801),(323,3.768),\n       (324,3.729),(325,4.084),(327,4.87),(329,5.037),(332,3.441)]\n"
    ],
    [
      "else 302)+dt",
      "else 299)+dt"
    ],
    [
      "(a if when==290 else 296+dt)",
      "(a if when==290 else 270+dt)"
    ],
    [
      "        play(cat,(flight.x-.637,flight.y+.667*s,flight.z+.007),.99 if s>0 else 2.317,'cguide' if when==322 else 'cduck',1.694,fw-10,min(last+dt,fw+7),fw-11,15,False,'62513d',costume=1 if when==290 else 2)\n        if when==290:\n            play(cat,(flight.x+.652,flight.y-.47*s,flight.z+.003),-1.232,'cwalk',1.718,fw+3,fw+20,fw+3,7,True,'49382e',walk=(flight.x-3.117,flight.y-.461*s,flight.z+.006),costume=2)\n",
      "        if when==290:\n            # The second mason follows the trolley along its skids.\n            walk0=(flight.x+.639,flight.y-.685*s,flight.z+.008)\n            walk1=(flight.x-3.568,flight.y-.69*s,flight.z+.008)\n            person,_=play(cat,walk0,-1.232,'cwalk',1.718,fw+1,fw+26,fw+3,7,True,'49382e',walk=walk1,costume=2)\n            anim(person,'location',[(fw+1,walk0),(fw+3,walk0),(fw+6,(walk0[0]-.473,walk0[1],walk0[2])),(fw+14,(walk1[0]+.661,walk1[1],walk1[2])),(fw+19,walk1),(fw+26,walk1)],'BEZIER')\n            px=flight.x+s*1.038*cos(angle1)\n            py=flight.y+s*1.038*sin(angle1)\n            play(cat,(px,py,flight.z+.007),angle1-s*pi/2,'crebedor',1.701,270+dt,stop,270+dt,61,False,'62513d',costume=1)\n"
    ]
  ],
  "performance": [
    [
      "'cseat','creceive','cpush'",
      "'cseat','creceive','cpush','crebedor'"
    ]
  ],
  "rostres": [
    [
      "return label in ('cpush'",
      "return label in ('crebedor','cpush'"
    ],
    [
      " if label=='cpush':\n    pit=",
      " if label=='crebedor':\n    f=j+270\n    pit=prop(f,[(270,.109),(281,-.241),(284,-.081),(287,.091),(292,.225),(299,.143),(306,.061),(313,-.152),(316,.057),(321,.132),(329,.251)])\n    yaw=prop(f,[(270,-.042),(276,-.43),(281,-.54),(286,-.062),(290,.061),(297,.762),(305,-.22),(310,-.569),(316,-.04),(323,.017),(330,.276)])\n if label=='cpush':\n    pit="
    ]
  ],
  "indians": [
    [
      "'creceive':'peo'",
      "'creceive':'peo','crebedor':'rebedor'"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preGP04")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
