"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "ajust": [
    [
      "    detail=nd(nt,'ShaderNodeAttribute'",
      "    tailored=label in PAIR and i in (0,1,2,7,8,9,10)\n    if tailored:\n        from sarja import samarreta\n        chalk,speck=samarreta(i,label,nt,bs)\n    detail=nd(nt,'ShaderNodeAttribute'"
    ],
    [
      "    node.inputs['Distance'].default_value=.00112",
      "    node.inputs['Distance'].default_value=.00075 if tailored else .00082"
    ],
    [
      "            cols=np.load(BASE/'qa'",
      "            import sarja\n            sarja.attach(me,name)\n            cols=np.load(BASE/'qa'"
    ],
    [
      "    with np.load(BASE/'guests'/(label+'.npz')) as a:",
      "    with np.load(BASE/'guests/cuir'/(label+'.npz')) as a:"
    ],
    [
      "        line=lifeline(a['ring'],sign,h)",
      "        import ferratge\n        line=ferratge.build(a,sign,h,PERSONAL)"
    ],
    [
      "    g.box((0.,.0821,.0054),(.072,.0092,.0128),dark)\n    g.rod((0.,.0854,.0051),(0.,.0938,.0051),.0086,buckle,16)",
      ""
    ],
    [
      "    # Adhesive service sticker on the back of the shell.\n    for k in range(7):\n        w=pi*.5-.247+k*.071\n        g.panel([rim(a,r,z) for a,r,z in [(w,1.018,.018),(w+.07,1.018,.018),(w+.07,.956,.041),(w,.956,.041)]],dark if k in (2,3,6) else (strap if variant<0 else 'a7adb3'))\n",
      "    import casc\n    casc.detail(g,m,rim,strap,buckle,dark,variant)\n"
    ]
  ],
  "cota": [
    [
      "(1180,-.674,3.399,140.761,.018,-.323,139.967,30.218)",
      "(1180,-.803,3.399,139.291,.121,-.167,140.001,29.518)"
    ],
    [
      "(1185,-.498,3.217,140.669,.016,.0,140.055,29.121)",
      "(1185,-.586,3.281,139.423,.117,-.04,140.06,28.845)"
    ],
    [
      "(1190,-.213,3.112,140.567,.0,.0,140.364,29.156)",
      "(1190,-.256,3.222,139.583,.036,.0,140.09,29.274)"
    ],
    [
      "(1195,.106,3.073,140.353,-.052,.0,140.021,29.636)",
      "(1195,.056,3.114,139.743,-.052,.0,140.01,29.861)"
    ],
    [
      "(1198,.243,3.036,140.263,-.126,.143,139.84,29.826)",
      "(1198,.226,3.059,139.791,-.111,.04,139.919,30.186)"
    ],
    [
      "(1200,.311,3.009,140.213,-.111,.167,139.807,29.662)",
      "(1200,.311,3.009,139.808,-.134,.071,139.887,30.311)"
    ],
    [
      "    from pols import speed,MAP12",
      "    from contra import optical\n    optical(1180,1200,SUN,world,PERSONAL)\n    from pols import speed,MAP12"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preRoba12")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
