"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "audio/paisatgeB.py": [
    [
      "    # From stained glass to the new tower, looking out at the Mediterranean.",
      "    # A fingertip, a tiny double shutter and the room return on the black frame.\n    noise=np.random.default_rng(112014)\n    w=np.zeros(round(.238*R),'f')\n    for lag,tone,level0,width0 in [(0,1021,.48,.0061),(.0086,1780,.27,.004),(.0653,1746,.718,.0047),(.0812,1145,.318,.0027)]:\n        t=np.arange(round(.07*R),dtype='f')/R\n        burst=.469*np.sin(2*math.pi*tone*t)*np.exp(-t/.0035)\n        burst+=filt(noise.standard_normal(len(t),dtype='f'),339,6891,2)\n        burst=burst*np.exp(-t/width0)*(1.-np.exp(-t/.000473))\n        w[round(lag*R):round(lag*R)+len(t)]+=level0*burst\n    s.place('llosa',w,at_frame(973.),-22.92,.031,.17,ref=float(np.max(np.abs(w))),meta=dict(source='shutter'))\n    # From stained glass to the new tower, looking out at the Mediterranean."
    ],
    [
      "scene(170614,1068,1093,3.371,-39.627",
      "scene(581287,1064,1116,20.262,-34.934,(-.25,.11),1.137,.712,(1.248,1.51),68.,1773.)\n    scene(155859,1066,1103,43.027,-40.419,(.246,.051),.863,.804,(.91,.7),147,2789,'work')\n    scene(170614,1068,1093,3.371,-41.292"
    ],
    [
      "sync(487084,1066.79,20.21,-32.498,.013,.43,post=.393)",
      "sync(487084,1066.79,20.21,-35.284,.013,.43,post=.393,hi=3177.)"
    ],
    [
      "sync(389692,1087.24,4.77,-38.618,.091,.413,post=.307)",
      "sync(389692,1087.24,4.77,-40.214,.091,.413,post=.307,hi=4591.)"
    ]
  ],
  "audio/taulaB.py": [
    [
      "    step=read('llosa')",
      "    ride(tools,[(0,.0),(73.812,.0),(74.131,-5.663),(74.294,-6.91),(74.681,.0),(75.887,.0),(76.042,-1.074),(76.21,.0)])\n    step=read('llosa')"
    ],
    [
      "    stereo_mix=program+fx",
      "    # The high mallet in the score comes a beat after the chain. Curb only the attack.\n    excerpt=program[sec(78.067):sec(78.377)]\n    padding=filt(excerpt.copy(),3542.)\n    y=np.arange(len(excerpt))/R\n    excerpt-=padding*(.314*np.exp(-((y-.145)/.0487)**2))[:,None]\n    stereo_mix=program+fx"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preRauxaE")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
