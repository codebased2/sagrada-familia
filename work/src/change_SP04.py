"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "guests/empeny.py": [
    [
      "amt+.013*np.sin(2*ar-.33)",
      "amt+.024*np.sin(2*ar-.33)"
    ],
    [
      "dz-.011*np.sin(2*ar+.23)",
      "dz-.0157*np.sin(2*ar+.23)"
    ],
    [
      ".307+.021*np.sin(2*ar-.33)",
      ".317+.026*np.sin(2*ar-.33)+.0345*side*np.sin(ar+.279)"
    ],
    [
      ".109-.014*np.sin(2*ar+.29)",
      ".116-.019*np.sin(2*ar+.29)-.011*side*np.sin(ar-.32)"
    ],
    [
      "q0=np.array([side*.669,.377,-.739])",
      "q0=np.array([side*(.54+.022*np.sin(ar[i])),.224,-.892])"
    ],
    [
      " hands=[]\n for i in range(len(seq)):",
      " # Smaller sleeve ease. Wrinkles bunch on the inside of the flexed elbow.\n smooth=lambda x:np.clip(x,0.,1.)**2*(3.-2.*np.clip(x,0.,1.))\n for i,q in enumerate(seq):\n    for s,side in [('l',1),('r',-1)]:\n        k=A[s+'shoulder'][i]\n        elbow=A[s+'elbow'][i]\n        rot=elbow-k\n        param=np.clip(((q-k)@rot)/(np.dot(rot,rot)+1e-9),0.,1.)\n        arm=arms&(np.sign(v[:,0])==side)\n        blend=smooth((v[:,2]-.49)/.096)*smooth((.866-v[:,2])/.141)*arm\n        d=q-(k+param[:,None]*rot)\n        phase=2*pi*i/(len(seq)-1)\n        angle=2*np.pi*param*4.693+np.sin(phase+v[:,1]*49.)*.271+v[:,0]*67.\n        g=(.117+.033*np.sin(angle)+.042*np.sin(.621*angle+1.12))*blend\n        q-=d*g[:,None]\n        q[:,1]+=.0037*blend*np.sin(2*phase+v[:,1]*27.161)\n hands=[]\n for i in range(len(seq)):"
    ]
  ],
  "machina": [
    [
      "    for i in range(6932):\n        x=46.576+rng.gauss(0,.749);y=rng.uniform(-29.36,-15.41)\n        r=rng.uniform(.008,.056)*(1 if i%6 else 1.537)\n        g.sphere((x,y,-.023+r*.44),(r*1.2,r*.775,r*.817),rng.choice(['Loam',DARK,EARLY,'Cut','Rough • 1','Quarry floor']),7,4,.387,rng.random()*T)\n",
      "    from saulo import stones\n    stones(g,cat,rng)\n"
    ],
    [
      "49.387,-25.646,.878",
      "49.529,-25.037,.824"
    ],
    [
      "49.867,-26.948,1.534",
      "50.096,-25.246,1.311"
    ],
    [
      "50.381,-27.964,2.163",
      "50.319,-26.725,2.036"
    ],
    [
      "47.126-.402*u",
      "47.126-.335*u"
    ],
    [
      ".402-1.062*u,.485+.582*u",
      ".402-1.223*u,.485+.653*u"
    ]
  ],
  "rostres": [
    [
      "pit=.131+.038*sin(T*t*2)",
      "pit=.142+.057*sin(T*t*2)+.035*cos(T*t)"
    ],
    [
      "yaw=.053*sin(T*t)-.158",
      "yaw=.084*sin(T*t)-.096"
    ]
  ],
  "nadal": [
    [
      "(279,2.421),(299,3.15)",
      "(277,2.813),(283,4.53),(286,4.99),(292,4.212),(299,3.153)"
    ],
    [
      "(278,.112),(284,.103),(289,.125)",
      "(278,.102),(284,.096),(289,.103)"
    ],
    [
      "finish('NaixementAOS' if 'void' in args else 'NaixementAO'",
      "finish(option('take','NaixementAP')"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preSP04")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
