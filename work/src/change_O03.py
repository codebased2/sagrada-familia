"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "groves": [
    [
      "    src=cluster(kind,far)",
      "    from vegetal import trunk\n    src=trunk(kind,x,y,far)"
    ],
    [
      "        src=cluster(code,hypot(*o.location.xy)>172)",
      "        from vegetal import trunk\n        src=trunk(code,*o.location.xy,hypot(*o.location.xy)>172)"
    ]
  ],
  "apse": [
    [
      "(186,1,28,14,5.08,'ffd190',1.37,.324)",
      "(186,1,-16,15,5.833,'ffd190',1.19,.312)"
    ],
    [
      "(206,1,7,35,6.97,'ffefd0',1.027,.379)",
      "(206,1,-32,28,6.479,'ffe6bb',1.027,.361)"
    ],
    [
      "(220,1,-28.331,38,4.264,'f9edda',2.441,.501)",
      "(219,1,-56.331,45,4.376,'f9edda',2.441,.48)"
    ],
    [
      "(233,1,-136,38,5.53,'fff4dd',1.44,.426)",
      "(226,1,-127,59,4.998,'fff4dd',1.74,.492),\n (235,1,-159.5,46,5.783,'ffebd5',1.51,.407)"
    ],
    [
      "(249,2,-172,26,6.163,'ffebcf',1.04,.382)",
      "(249,2,-199,31,6.235,'ffebcf',1.04,.384)"
    ],
    [
      "(260,2,-191.4,15.762,6.394,'ffdbac',.922,.282)",
      "(260,2,-215.4,17.762,6.394,'ffdbac',.92,.295)"
    ],
    [
      "(269,0,-196.5,10.319,5.68,'ffce8c',1.036,.263)",
      "(269,0,-228.5,11.319,5.766,'ffce8c',1.036,.252)"
    ],
    [
      "a=blend(.30,1.873,k)",
      "a=blend(.213,1.266,k)"
    ],
    [
      "r=blend(47.38,108.635,k)+8.228*sin(k*pi)",
      "r=blend(51.49,106.635,k)+8.624*sin(k*pi)"
    ],
    [
      "h=5.495+19.836*k+2.994*sin(k*pi)",
      "lift=exp(-((t-.637)/.169)**2)\n        h=6.848+18.819*k+3.376*sin(k*pi)+2.744*lift"
    ],
    [
      "a-=.213*ease((t-.36)/.781)",
      "a-=.284*ease((t-.436)/.583)"
    ],
    [
      "j=ease((t-.541)/.611)",
      "j=ease((t-.521)/.611)"
    ],
    [
      "r+=47.382*j",
      "r+=52.341*j"
    ],
    [
      "z+=59.536*j",
      "z+=63.987*j"
    ],
    [
      "x=9.026*(1.-k)+7.229*j",
      "x=8.618*(1.-k)+10.776*j"
    ],
    [
      "-1.321*j",
      "-1.321*j-2.213*lift"
    ]
  ],
  "crypt": [
    [
      "        shed(cm,x,y,w,d,h,71,289,aa)",
      "        if x==38.1:\n            shed(cm,x,y,w,d,h,71,186,aa)\n            shed(cm,47.51,30.6,w,d,h,186,289,-1.394)\n        else:shed(cm,x,y,w,d,h,71,289,aa)"
    ],
    [
      "            for j in range(rng.randint(6,28)):",
      "            if x>0 and x<38.1 and abs(y)<19.38:x=40.173+(x-32)*.84\n            for j in range(rng.randint(6,28)): "
    ],
    [
      "cm,71,269)",
      "cm,71,270)"
    ]
  ],
  "early": [
    [
      "finish('AbsisN'",
      "finish('AbsisO'"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preO03")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
