"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "common": [
    [
      "def anim(ob,prop,points,kind=",
      "def channels(ob):\n    # 4.5 may attach a second object slot to a deformation action when\n    # the character has expression keys. Resolve by RNA slot, not the\n    # compatibility view of the first channelbag.\n    data=ob.id_data.animation_data\n    act=data.action\n    if not act:return ()\n    if len(act.slots)<2 or not data.action_slot:return act.fcurves\n    slot=data.action_slot.handle\n    return [c for layer in act.layers for strip in layer.strips for bag in strip.channelbags if bag.slot_handle==slot for c in bag.fcurves]\ndef anim(ob,prop,points,kind="
    ],
    [
      "for c in act.fcurves:",
      "for c in channels(ob):",
      1
    ]
  ],
  "performance": [
    [
      "for cu in ob.animation_data.action.fcurves:",
      "for cu in channels(ob):"
    ]
  ],
  "company": [
    [
      "curves=data.shape_keys.animation_data.action.fcurves",
      "curves=channels(data.shape_keys)"
    ],
    [
      "for fc in hat.animation_data.action.fcurves:",
      "for fc in channels(hat):"
    ]
  ],
  "empeny": [
    [
      "for cu in thing.animation_data.action.fcurves:",
      "for cu in channels(thing):"
    ]
  ],
  "temps": [
    [
      "        for cu in action.fcurves:",
      "        curves=[c for layer in action.layers for strip in layer.strips for bag in strip.channelbags for c in bag.fcurves]\n        for cu in curves:"
    ],
    [
      "                fs={i[0] for i in T}",
      "                fs={i[0] for i in T}\n                if cu.data_path=='eval_time':\n                    fs.update(i*.5 for i in range(794,1053))"
    ],
    [
      "                    fs.update(k.co.x+d*j for j in reps if 397.<k.co.x+d*j<526.)",
      "                    fs.update(k.co.x+d*j for j in reps if 397.<k.co.x+d*j<526.)\n                if cu.data_path=='eval_time':\n                    fs.update(start+d*j+.002 for j in reps if 397.<=start+d*j<526.)"
    ]
  ],
  "nadal": [
    [
      "NaixementAES",
      "NaixementAFS"
    ],
    [
      "else 'NaixementAE'",
      "else 'NaixementAF'"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preAJ05")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
