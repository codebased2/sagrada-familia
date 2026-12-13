"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "guests/receive.py": [
    [
      "1.286,.035",
      "1.359,.052"
    ],
    [
      "[-.125,-.174,-.208,-.222,-.264,-.226,-.239,-.238,-.207,-.181,-.126]",
      "[-.142,-.197,-.233,-.241,-.247,-.257,-.269,-.267,-.248,-.193,-.132]"
    ]
  ],
  "rostres": [
    [
      "'cseat','cguide','cstrike'",
      "'cseat','cguide','creceive','cstrike'"
    ],
    [
      "'cguide':0",
      "'cguide':0,'creceive':0"
    ],
    [
      "if label=='cguide':",
      "if label in ('cguide','creceive'):"
    ],
    [
      "(.24,.043),(.366,-.14),(.511,.029),(.615,.283),(.755,.401)",
      "(.24,-.154),(.37,-.445),(.481,-.167),(.555,.138),(.66,.286),(.755,.315)"
    ],
    [
      "(.22,-.507),(.48,-.209)",
      "(.326,-.649),(.49,-.158)"
    ]
  ],
  "common": [
    [
      "        mesh.update()\n        ob=obj(name,mesh,cat)",
      "        mesh.update()\n        # Limit shared normals to continuous curved surfaces. Keep end grain planar.\n        if any(self.sm):mesh.set_sharp_from_angle(angle=radians(55.45))\n        ob=obj(name,mesh,cat)"
    ]
  ],
  "pedrera": [
    [
      "u=1.671 if hero",
      "u=1.837 if hero"
    ],
    [
      "x+1.278 if hero else x,y+.11 if hero",
      "x+1.359 if hero else x,y+.052 if hero"
    ],
    [
      "-1.46 if hero else .0,'cguide'",
      "-1.524 if hero else .0,'creceive' if hero else 'cguide'"
    ],
    [
      "1.741,contact-23,contact+11,contact-17",
      "1.741,contact-23,contact+14,contact-17"
    ],
    [
      "'685840',costume=2 if hero else 3",
      "'685840',scarf='733b2a' if hero else '4c4033',costume=2 if hero else 3"
    ],
    [
      "phase,period,True,cap,costume=costume)",
      "phase,period,True,cap,scarf='574939',costume=costume)",
      1
    ],
    [
      "ropes=g.make('Gafes i eslingues',cat,start,contact+4)",
      "ropes=g.make('Gafes i eslingues',cat,start,contact+13)"
    ],
    [
      "    for ob in [block,ropes]:",
      "    for ob in [block]:"
    ],
    [
      "    anim(ropes,'scale',[(contact,1.),(contact+1,.878),(contact+3,.661)],index=2)",
      "    # Loose legs draw together outside the sockets, then trail the moving hook.\n    sling_pos=[];sling_rot=[];sling_scale=[]\n    for (k,p),(_,a0) in zip(loc,rot):\n        dt=k-contact\n        down=prop(dt,[(0,1.),(1,.914),(2,.889),(4,.942),(6,1.018),(10,1.)])\n        away=prop(dt,[(0,1.),(2,1.),(3,.942),(5,.438),(7,.192),(12,.154)])\n        h=swing[len(sling_pos)][1][2]-1.946\n        lift=max(0.,h-p[2])+(1.-down)*1.141*ease((dt-1)/2.)\n        shift=-lane*ease((dt-2.)/6.)\n        sway=sin((dt-4)*.826)*.107*ease((dt-4.)/2.)\n        sling_pos.append((k,(p[0],p[1]+shift+1.56*sin(sway),p[2]+lift)))\n        sling_rot.append((k,(a0[0]+sway,a0[1],a0[2]-.133*ease((dt-3)/8.))))\n        sling_scale.append((k,(away,away,down)))\n    anim(ropes,'location',sling_pos);anim(ropes,'rotation_euler',sling_rot);anim(ropes,'scale',sling_scale)"
    ],
    [
      "(1,-.143),(2,-.177),(3,-.115),(5,.327)",
      "(1,-.108),(2,-.081),(3,.041),(5,.661)"
    ],
    [
      "disp=-lane*ease((frame_-contact-2.)/6.)",
      "disp=-lane*ease((frame_-contact-2.)/6.)"
    ]
  ],
  "crypt": [
    [
      "        at=blend(joint+6",
      "        at=blend(joint+8"
    ],
    [
      "        g.cyl(0,0,z1,z2-.005,r,tone,40,off=pi/16,smooth=True)",
      "        def stone(x,y,rad,n,a=0):\n            # Small bevel between the cylindrical faces and the horizontal bed.\n            edge=min(.0086,rad*.053)\n            g.lathe(x,y,[(z1,rad-edge),(z1+edge,rad),(z2-.0032-edge,rad),(z2-.0032,rad-edge)],tone,n,off=a,smooth=True)\n        stone(0,0,r,36,pi/16)"
    ],
    [
      "g.cyl(xx,yy,z1,z2-.0031,rad,tone,28,smooth=True)",
      "stone(xx,yy,rad,19)"
    ]
  ],
  "early": [
    [
      "CriptaM",
      "CriptaN"
    ],
    [
      "(71,2.995),(81,4.486),(89,5.944)",
      "(71,2.818),(81,4.113),(89,5.201)"
    ],
    [
      "(84,.106),(89,.157),(97,.105)",
      "(84,.075),(89,.074),(97,.094)"
    ],
    [
      "(89,-7.923,13.468,-2.28,-6.721,26.668,-7.896,45.92)",
      "(89,-7.923,13.468,-2.28,-6.727,26.668,-8.141,48.969)"
    ],
    [
      "(97,-10.339,8.761,1.836,-5.38,27.292,-7.23,41.614)",
      "(97,-10.339,8.761,1.836,-5.813,27.292,-7.23,44.614)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preN02")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
