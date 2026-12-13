"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "colors": [
    [
      "from fosca import staged\n        staged()",
      "from claror import passage\n        passage()"
    ]
  ],
  "pantalla": [
    [
      "s.frame_start=964",
      "s.frame_start=932"
    ],
    [
      "range(964,1013)",
      "range(932,1013)"
    ],
    [
      "frame_start=964;tx.image_user.frame_duration=49",
      "frame_start=932;tx.image_user.frame_duration=81"
    ],
    [
      "frame_offset=963",
      "frame_offset=931"
    ],
    [
      "(964,.722),(970,1.251),(981,1.351),(984,1.271),(986,1.236),(987,.027),(988,.024),(989,1.094),(992,1.346)",
      "(932,.194),(946,.311),(951,.642),(957,.782),(965,1.251),(974,1.351),(977,1.271),(979,1.236),(980,.016),(981,.017),(982,1.094),(985,1.346)"
    ]
  ],
  "vivian": [
    [
      "    n,l=coordinates.shape[:2]",
      "    from blens import flyaways\n    coordinates,radii=flyaways(coordinates,radii,rig,CATEGORY)\n    n,l=coordinates.shape[:2]"
    ],
    [
      "    cloth(ms)",
      "    bpy.context.view_layer.update()\n    from blens import alterhair\n    alterhair(next(m for m in ms if m.name.startswith('Vivian_geo')))\n    cloth(ms)"
    ],
    [
      "    g.rod((-.0591,.00658,0.)",
      "    icon=mat('Control circular','fbfcff',.177,.113,1.571)\n    g.pipe([(-.0442+.00497*cos(t),.006548,.005*sin(t)) for t in circle(36)],.00048,icon,6,True)\n    g.rod((-.0442,.006544,.0),(-.0442,.006447,.0),.003748,icon,26)\n    g.rod((-.0591,.00658,0.)"
    ],
    [
      "w=prop(f-22,",
      "w=prop(f-15,"
    ],
    [
      ".474*(1.-w)",
      ".534*(1.-w)"
    ],
    [
      "                    touch=.0043*exp(-((f-987.)/1.824)**2) if n=='Thumb' and s<0 else 0.\n                    if n=='Thumb':rel=V((s*((.074-.0067*m) if s>0 else (.067-.0082*m)),.0168-touch,-.031+m*(.0051 if s>0 else .01)))",
      "                    thumb=s<0 and n=='Thumb'\n                    reach=exp(-((f-980.)/3.595)**2) if thumb else 0.\n                    touch=.0072*exp(-((f-980.)/1.464)**2) if thumb else 0.\n                    if n=='Thumb':\n                        if s>0:rel=V((.0716-.0057*m+.0046*sin(f*.208),.0146+.003*(1.-w),-.029+m*(.0051+.0017*sin(f*.138))))\n                        else:rel=V((-(.069-.0036*m-.00433*m*reach),.01721+.0024*sin(f*.366)-touch,-.0317+m*(.0049+.0059*reach)))"
    ]
  ],
  "rosetons": [
    [
      "        g.cyl(x,-1.486,z-.143,z-.112,.143,'Bronze',24)\n        g.cyl(x,-1.486,z-.145,z-.138,.118,mat('Llums del cant • halogen','fff0d2',.29,.06,7.165),24)",
      "        g.lathe(x,-1.486,[(z-.158,.059),(z-.162,.114),(z-.156,.144),(z-.127,.167),(z-.107,.163),(z-.088,.118)],'Bronze',24)\n        g.hoop(x,-1.486,z-.147,.146,.012,'Brass',24,6)\n        g.hoop(x,-1.486,z-.156,.098,.009,'Wrought',24,6)\n        m=mat('Llums de l’ampit '+str(j%2),'ffcd88',.217,.06,4.663+.681*(j%2))\n        g.cyl(x,-1.486,z-.163,z-.131,.084,m,20)\n        g.sphere((x,-1.486,z-.157),(.045,.045,.012),mat('Llums • filament','fff1dc',.21,.107,12.33),16,7)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".prePX10")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
