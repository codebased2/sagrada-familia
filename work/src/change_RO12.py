"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "guests/cota.py": [
    [
      "    for d in [0,1]:\n        x=np.linspace(-.115",
      "        # Up and over the shoulder cap. The far end joins the front strap\n        # of the opposite sign. Interpolate the sampled vest across its top.\n        a=sample(np.column_stack((-sgn*.074+np.linspace(-.0135,.0135,8),np.full(8,.801))),1,.0082)\n        b=sample(np.column_stack((-sgn*.081+np.linspace(-.0145,.0145,8),np.full(8,.801))),0,.0099)\n        arc=[]\n        for j in range(13):\n            t=j/12.\n            m=a*(1-t)+b*t\n            m[:,:,2]+=(.035+.002*np.cos(t*3.+sgn))*np.sin(t*np.pi)**.642\n            m[:,:,0]+=.0021*np.sin(t*np.pi)\n            arc.append(m)\n        off=sum(a.shape[1] for a in surf);surf.append(np.concatenate(arc,axis=1))\n        for j in range(12):\n            for k in range(7):\n                m=off+j*8+k\n                faces.extend([(m,m+1,m+9),(m,m+9,m+8)])\n                c=7 if k not in (0,6) else 8\n                mats.extend([c,c])\n    for d in [0,1]:\n        x=np.linspace(-.115"
    ],
    [
      "[.087,.026,-.014,-.045,-.074]",
      "[.091,.028,-.011,-.041,-.074]"
    ],
    [
      "        w=np.exp(-d*d/.000037)",
      "        w=np.exp(-(d*d-d[:,:1]**2)/.000042)"
    ],
    [
      "            if not inner:z-=table((1179,.107),(1189,.173),(1193,.061),(1200,.157))",
      "            if not inner:z-=table((1179,.107),(1189,.173),(1193,.061),(1200,.157))\n            if sign<0 and inner:z-=table((1179,.317),(1186,.357),(1192,.119),(1194,.079),(1198,-.071))"
    ],
    [
      "inner else 3.195",
      "inner else 3.195"
    ]
  ],
  "ajust": [
    [
      ".00584,'Steel'",
      ".00718,'Steel'"
    ],
    [
      "'964534',.631",
      "'d59c63',.61"
    ],
    [
      "dark if k in (2,3,6) else strap",
      "dark if k in (2,3,6) else (strap if variant<0 else 'a7adb3')"
    ],
    [
      "    for name in PAIR:technician(name)",
      "    for name in PAIR:technician(name)\n    # Large indirect sources shaped by the unglazed upper annulus.\n    # Include a warm reflection from the upper scaffold on the west side.\n    for i,(p,q,energy,size,col) in enumerate([\n        ((.6,2.471,143.81),(.0,.442,139.779),112.2,4.64,'daecff'),\n        ((-2.137,2.78,141.654),(-.38,.581,139.868),32.8,1.987,'ffdfb9'),\n        ((2.18,.834,142.793),(1.034,.991,140.14),19.361,1.411,'ffe4ba')]):\n        o=lamp('Llum reflectida • '+str(i),'AREA',world(*p),world(*q),energy,col,size,PERSONAL)\n        anim(o.data,'energy',[(1178,0.),(1180,energy),(1197,energy*.92),(1200,energy*.778),(1202,.0)])"
    ]
  ],
  "cota": [
    [
      "-.579,3.408,140.422,.047,-.729,140.784,32.968",
      "-.857,3.284,140.763,.018,-.323,139.967,30.218"
    ],
    [
      "-.344,3.114,140.372,.022,.0,140.993,32.017",
      "-.577,3.18,140.668,.016,.0,140.055,29.121"
    ],
    [
      "-.122,2.967,140.324,.0,.0,140.599,31.787",
      "-.213,3.112,140.567,.0,.0,140.364,29.156"
    ],
    [
      ".161,2.821,140.263,-.082,.0,139.946,30.981",
      ".18,3.012,140.35,-.052,.0,140.021,29.636"
    ],
    [
      ".318,2.714,140.159,-.209,.132,139.796,29.926",
      ".391,2.927,140.248,-.126,.143,139.84,29.826"
    ],
    [
      ".377,2.688,140.142,-.242,.2,139.81,29.431",
      ".542,2.818,140.186,-.111,.167,139.807,29.662"
    ],
    [
      "stop=4.11",
      "stop=5.373"
    ],
    [
      "(1180,.35),(1191,.286),(1200,.32)",
      "(1180,.256),(1191,.176),(1200,.264)"
    ],
    [
      "(1180,.417),(1191,.451),(1198,.646),(1200,.733)",
      "(1180,.318),(1191,.397),(1198,.552),(1200,.668)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preRO12")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
