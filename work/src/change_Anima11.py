"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "tetramorf": [
    [
      "    belt=mat('Trinquet • cincha vermella','b43b29',.615)\n    sling=mat('Trinquet • eslinga','e58137',.665)\n    rubber=mat('Peça tèxtil • goma','423d3a',.719)\n    def rig(level,fall,slip):\n        # All four belts stay on the protected marble. Canvas tails fall\n        # after the upper steel thimbles have been released. Advance the\n        # shutter through a slack stage before withdrawing the four links.\n        g=Geo((.0,.0,-DROP-level))\n        for s in [-1.,1.]:\n            for d in [-1.,1.]:\n                u=V((s*1.087,d*.771,3.251))\n                p=V((s*1.383,.822*d,4.011))\n                f=V((s*1.437,.816*d,4.422))\n                a=V((1.018*s,.462*d,6.623))\n                r=a+V((-.513*slip*s,-.362*slip*d,level-.121*slip))\n                q=a+V((.176*s*fall,.223*d*fall,-.362*fall))\n                q=q.lerp(V((s*1.371,d*1.307,3.39-.218*d)),slip)\n                g.beam(u,p,.141,.029,belt)\n                g.rod(p,p+V((0.,.107,.216)),.118,rubber,9)\n                g.rod((s*1.373,-.81,3.851),(s*1.406,.793,3.86),.059,belt,7)\n                g.beam((.193*s,.963*d,2.726),(1.513*s,.506*d,3.137),.136,.036,belt)\n                g.beam((s*1.52,.506*d,3.136),f,.142,.038,belt)\n                end=V((0.,0.,DROP-.798+level))\n                for j in range(9):\n                    def bowed(w,t,b,shift):\n                        return w.lerp(t,b)+sin(pi*b)*shift\n                    def web(b):\n                        start=p.lerp(f,slip)\n                        mid=V((.218*fall*s,.322*fall*d,-.073*fall))\n                        mid=mid.lerp(V((.191*s,.507*d,.412)),slip)\n                        return bowed(start,q,b,mid)\n                    def link(b):\n                        return bowed(f,q,b,V((.177*fall*s,-.213*fall*d,.119*slip)))\n                    def upper(b):\n                        return bowed(r+V((0.,0.,.261)),end,b,V((.091*s*fall,.066*d*fall,-.011)))\n                    l=j/9.;h=(j+1)/9.\n                    g.beam(web(l),web(h),.104,.026,belt)\n                    g.rod(link(l),link(h),.037,'Cable',8)\n                    g.beam(upper(l),upper(h),.089,.022,sling)\n                g.rod(r,r+V((0.,0.,.277)),.059,'Steel',9)\n                g.sphere(q,(.078,.072,.067),'Steel',8,5)\n        g.rod((0.,.0,DROP-.977+level),(.0,.0,DROP-.61+level),.133,'Steel',9,.061)\n        return g\n    g=rig(.0,.0,.0)\n    straps=g.make('Marc • quatre eslingues',DECK,1133,1145,parent=hook)\n    straps.shape_key_add(name='Tensió',from_mix=False)\n    for t,level,fall,slip in [(1142,-.362,.856,.169),(1143,.739,.523,.823),(1144,2.994,.021,1.)]:\n        other=rig(level,fall,slip)\n        assert len(g.v)==len(other.v)\n        shape=straps.shape_key_add(name='Desenganxament %d'%t,from_mix=False)\n        shape.data.foreach_set('co',np.ascontiguousarray(other.v,dtype='f').ravel())\n        anim(shape,'value',[(t-1,.0),(t,1.),(t+1,.0)])\n",
      "    from cingos import pulleys\n    pulleys(hook)\n"
    ],
    [
      "        (1131,-11.314,-12.731,9.993,.381),(1133,-4.483,-5.716,8.691,.216),\n        (1134,-1.315,-1.796,6.733,.107),(1135,-.771,-.977,5.314,.069),\n        (1136,-.381,-.572,4.129,.049),(1137,-.147,-.223,2.913,.021),\n        (1138,-.018,-.052,1.744,.008),(1139,-.001,-.002,.723,.003),\n        (1140,.0,.0,.221,.0),(1141,.0,.0,.0,.0),(1142,.0,.0,-.362,.0),\n        (1143,.0,.0,.739,.0),(1144,.0,.0,2.994,.0)]:\n",
      "        (1131,-7.114,-8.317,9.114,.241),(1133,-1.416,-2.291,6.842,.098),\n        (1134,-.937,-1.473,5.992,.081),(1135,-.511,-.762,5.079,.056),\n        (1136,-.279,-.332,4.067,.037),(1137,-.124,-.164,2.839,.021),\n        (1138,-.048,-.067,1.753,.011),(1139,-.007,-.019,.854,.005),\n        (1140,.0,-.002,.219,.001),(1141,.0,.0,.0,.0),(1142,.0,.0,-.218,.0),\n        (1143,.0,.0,.618,.0),(1144,.0,.0,2.329,.0)]:\n"
    ],
    [
      "        for curve in scripture(letter[idx]):polyline(g,glyph,curve,.087,red,rng,.024)",
      "        if k=='K':\n            from cingos import mosaic\n            mosaic(g,glyph,letter[idx])\n        else:\n            for curve in scripture(letter[idx]):polyline(g,glyph,curve,.087,red,rng,.024)"
    ]
  ],
  "pols": [
    [
      "MAP11=[(1128,1115),(1129,1116),(1131,1119),(1135,1125),(1139,1133),\n       (1142,1140),(1144,1144),(1145,1145)]",
      "MAP11=[(1132,1115),(1133,1116),(1135,1120),(1138,1127),(1141,1136),(1143,1141),(1144,1144),(1145,1145)]"
    ]
  ],
  "geo/entall.py": [
    [
      ".047+.041*cos(v*3.017)",
      ".024+.026*cos(v*3.017)"
    ],
    [
      "m.line(inc,.026,True,n=33)",
      "m.line(inc,.038,True,n=33)"
    ],
    [
      "m.ell((.0,1.603,2.275),(.538,.366,.173),.061,exp=2.3)",
      "m.ell((0.,1.563,2.275),(.493,.411,.176),.086,exp=2.47)\n    m.ell((0.,1.251,2.263),(.676,.407,.404),.151)"
    ],
    [
      "(.0,2.067,3.021),(.301,.221,.148),.057",
      "(.0,2.043,3.028),(.287,.187,.176),.094"
    ],
    [
      "(.0,2.209,2.843,.026),(.161*s,2.202,2.949,.073),(.265*s,2.14,2.942,.064),(.351*s,2.053,2.93,.021)",
      "(.064*s,2.231,2.901,.026),(.133*s,2.164,2.91,.074),(.183*s,2.127,2.974,.077),(.221*s,2.056,2.917,.043)"
    ],
    [
      "(.0,2.047,2.479,.082),(.218*s,1.984,2.425,.074),(.491*s,1.83,2.391,.065),(.672*s,1.723,2.436,.048),(.776*s,1.596,2.561,.019)",
      "(.0,2.037,2.491,.089),(.218*s,1.954,2.439,.078),(.491*s,1.824,2.394,.081),(.672*s,1.723,2.437,.084),(.777*s,1.606,2.614,.031)"
    ],
    [
      "(.0,1.893,2.331,.078),(.278*s,1.883,2.304,.073),(.457*s,1.816,2.317,.059)",
      "(.0,1.871,2.331,.082),(.267*s,1.819,2.271,.071),(.457*s,1.771,2.32,.054)"
    ],
    [
      "    m.done(415670,.617)",
      "    m.ell((.0,1.214,2.161),(.723,.378,.371),.152)\n    for s in SIDES:\n        m.ell((s*.397,1.211,2.343),(.417,.375,.359),.083)\n        m.line([(.224*s,1.58,3.582,.023),(.343*s,1.596,3.643,.049),(.462*s,1.594,3.66,.041),(.572*s,1.553,3.654,.032),(.684*s,1.499,3.567,.012)],.032,n=13)\n        m.line([(.278*s,1.522,3.453,.028),(.464*s,1.512,3.469,.041),(.626*s,1.486,3.444,.019)],.031,n=13)\n        m.line([(.277*s,1.49,3.48,.051),(.464*s,1.494,3.481,.058),(.626*s,1.44,3.481,.046)],.053,n=17)\n        m.ell((s*.494,1.435,3.461),(.153,.129,.171),.057)\n        m.ell((s*.717,1.22,3.601),(.168,.251,.271),.071)\n        m.ell((s*.547,1.37,3.807),(.227,.136,.247),.065)\n    m.done(423264,.731)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preAnima11")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
