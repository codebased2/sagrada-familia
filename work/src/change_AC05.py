"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "llevant": [
    [
      "g.make('Bigues en volada',cat,393,417,bevel=.005)",
      "g.make('Bigues en volada',cat,394,417,bevel=.005)"
    ],
    [
      "rig=g.make('Eslingues',cat,393,418,parent=tray)",
      "rig=g.make('Eslingues',cat,393,421,parent=tray)"
    ],
    [
      "release=prop(f,[(411,.0),(412,-.113),(413,-.154),(414,-.035),(415,.268),(416,.543)])",
      "release=prop(f,[(411,.0),(412,-.088),(413,-.121),(414,-.085),(415,.132),(416,.363),(417,.723)])"
    ],
    [
      "if f>413:x+=.492*ease((f-413)/4)",
      "if f>414:x+=.492*ease((f-414)/3)"
    ],
    [
      "    anim(rig,'scale',[(410,(1,1,1)),(412,(1.,1.,.911)),(414,(1.,1.,.651)),(416,(1.,1.,.472))],'BEZIER')\n    anim(rig,'rotation_euler',[(410,.0),(412,.046),(414,.327),(416,.775),(417,1.081)],'BEZIER',index=1)\n",
      "    # On the ground the net visibly slackens. The four outer legs stay at their\n    # deck bearings and the eye falls onto the stone after the retaining pin is drawn.\n    rig.shape_key_add(name='Tensió',from_mix=False)\n    for name,pull,at in [('Alleujament',.137,[(410,0.),(413,1.),(415,.0)]),('Repòs',.728,[(413,0.),(414,.124),(415,.592),(417,1.)])]:\n        sk=rig.shape_key_add(name=name,from_mix=False)\n        for point in sk.data:\n            h=point.co.z\n            q=clamp((h-.683)/.79)\n            if q<=0:continue\n            s=1 if point.co.x>=0 else -1\n            t=1 if point.co.y>=0 else -1\n            point.co.z-=pull*q\n            point.co.x+=pull*(.164*q+.239*s*sin(q*pi))\n            point.co.y-=pull*(.316*q+.084*t*sin(q*pi))\n        anim(sk,'value',at)\n    from pescant import cordeta\n    cordeta(cat,deck,block,stage)\n"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preAC05")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
