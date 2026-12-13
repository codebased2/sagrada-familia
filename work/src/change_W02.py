"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "crypt": [
    [
      "        def stone(x,y,rad,n,a=0):\n            # Small bevel between the cylindrical faces and the horizontal bed.\n            edge=min(.0086,rad*.053)\n            g.lathe(x,y,[(z1,rad-edge),(z1+edge,rad),(z2-.0032-edge,rad),(z2-.0032,rad-edge)],tone,n,off=a,smooth=True)\n        stone(0,0,r,36,pi/16)\n        for j in range(8):\n            xx=r*.946*cos(j*pi/4);yy=r*.946*sin(j*pi/4)\n            rad=r*(.379 if j%2==0 else .209)\n            stone(xx,yy,rad,19)\n            if not i:turned(g,xx,yy,z1,[(0,rad*1.5),(.14,rad*1.1),(.176,rad*1.31),(.242,rad)],CUT,9)",
      "        from tascos import pilaster\n        pilaster(g,r,z1,z2,tone,not i)"
    ]
  ],
  "pedrera": [
    [
      "for n in range(5):\n                    g.hoop(post",
      "for n in range(0 if hero else 5):\n                    g.hoop(post"
    ]
  ],
  "envellit": [
    [
      "                pts=[]\n                for j in range(58):",
      "                from tascos import wrap\n                wrap(g,xx,py,h,sign,-.0092*sign,h*sign)\n                continue\n                pts=[]\n                for j in range(58):"
    ],
    [
      "g.make('Grapes, fibres i falques',cat,61,end+2,bevel=.0021)",
      "g.make('Grapes, fibres i falques',cat,61,end+2)"
    ]
  ],
  "rostres": [
    [
      "col=mix(nt,base,r,'MULTIPLY',.329,-118,-107)",
      "col=mix(nt,base,r,'MULTIPLY',.513,-118,-107)\n col=mix(nt,col,srgb('dfbd9c'),'MULTIPLY',.451,0,-64)"
    ],
    [
      "if label=='cseat':",
      "if label=='creceive':\n    yaw=-yaw\n    pit-=.15\n if label=='cseat':"
    ]
  ],
  "tascos": [
    [
      "q[:,0]+=np.sign(y)*r*.754*phase\n        q[:,1]-=np.sign(x)*r*.724*phase",
      "q[:,0]+=(np.sign(x)*r*.698+np.sign(y)*.054)*phase\n        q[:,1]+=(np.sign(y)*r*.647-np.sign(x)*.047)*phase\n        q[:,2]-=phase*.091 if not k else phase*.154"
    ],
    [
      "(.71,.039)",
      "(.71,.039),(.734,.032)"
    ],
    [
      "g.strip(loops+[loops[0]],wet,True,False,True)",
      "g.strip(loops+[loops[0]],wet,True,False,True)\n    g.cyl(0,0,.0,.041,.714,wet,106)"
    ]
  ],
  "early": [
    [
      "else 'CriptaU'",
      "else 'CriptaW'"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preW02")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
