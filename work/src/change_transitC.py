"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "finish/positiu.py": [
    [
      "    if k=='DM10':return",
      "    if k=='DG06':return [('EG06',1,94)]\n    if k=='DH14':return [('DH14',1,136),('EO14',137,213),('EV14',214,279),('DH14',280,392)]\n    if k=='DN08':return [('DN08',1,122),('EN08',123,191),('DN08',192,228)]\n    if k=='DM10':return"
    ],
    [
      "def depth_source(k,n):",
      "def depth_source(k,n):\n    if k=='DN08' and 123<=n<=191:return 'EN08'"
    ],
    [
      "        if key=='DH14' and n<=32",
      "        if key=='DN08' and 211<=n<=228 and not debug:\n            from aspecte import ease\n            import cv2\n            base=image.copy()\n            glow=frame('EJ08',n,self.m.w,self.m.h)\n            other,z2=plate('DD09',1)\n            skies=grade(other,'DD09',1)\n            other[4,:3]=p[4,:3]\n            other[13,:]=p[13,:]\n            mix=ease(211,225,n)\n            image=cv2.addWeighted(base,1.-mix,self.m.expose(other,z2,skies,glow),mix,0.)\n        if key=='DH14' and n<=32"
    ]
  ],
  "audio/taulaB.py": [
    [
      "    fx=np.float32(taper(filt(fx",
      "    # A crane squeal swells from 5.3 to 5.8 kHz. Duck the top of the site\n    # recording while preserving the movement and body under the strings.\n    from scipy.signal import sosfiltfilt,butter\n    seg=fx[42*R:45*R]\n    soft=sosfiltfilt(butter(5,3680.,fs=R,output=\"sos\"),seg,axis=0)\n    wet=np.interp(np.arange(len(seg))/R,[0.,.822,.984,1.442,1.719,3.],[0.,0.,.871,.871,0.,0.])\n    seg+=np.float32((soft-seg)*wet[:,None])\n    ride(fx,[(0.,0.),(42.739,0.),(43.062,-2.654),(43.432,-2.516),(43.887,0.)])\n    fx=np.float32(taper(filt(fx"
    ]
  ],
  "audio/paisatgeB.py": [
    [
      "    sync(675978,808.92",
      "    weight(808.12,-31.449,2003,axis=-.128)\n    weight(812.17,-30.918,2004,axis=.143)\n    sync(675978,808.067"
    ],
    [
      "487084,817.63",
      "487084,812.083"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".pretransitC")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
