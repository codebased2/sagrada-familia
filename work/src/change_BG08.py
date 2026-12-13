"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "forques": [
    [
      "    # Four crossing pillars plus the eight octaves of basalt immediately outside.\n    top=z+r*3.264\n    center=V((x,y,0.))\n    for k,(u,v) in enumerate([(-1,-1),(1,1),(-1,1),(1,-1)]):\n        tocenter=(x*u<0 and y*v<0)\n        if n==12:\n            height=57.793 if tocenter else (43.858 if x*u<0 or y*v<0 else 30.448)\n            radius=1.617 if tocenter else 1.41\n        else:\n            height=43.871 if (abs(x)>10 and v*y<0 or abs(y)>10 and u*x<0) else 29.31\n            radius=1.34\n        if top+1.317>=height:height=top+2.318\n        midz=min(top+10.721,top+.568*(height-top))\n        p=(x+.314*u,y+.317*v,top-.13)\n        q=(x+radius*u,y+radius*v,midz)\n        g=c(f+13.174+k*.791)\n        carving(g,p,q,r*.672,r*.492,stone,8,.374*k,.443,.0,1.,.045,1.184,1.071)\n        g=c(f+15.711+k*.556)\n        collar(g,q,r*.495,r*.839,stone,n=7)\n        for k2,l in enumerate([-1.,1.]):\n            end=(x+(2.637+.829*l)*u,y+(2.648-.814*l)*v,height)\n            g=c(f+17.466+k*.513+k2*.719)\n            if height>53:\n                inter=vec(q,end,.563)\n                carving(g,q,inter,.514,.414,stone,7,.117*k,.441,0.,1.,.07,1.163,1.077)\n                collar(g,inter,.442,.885,stone,n=7)\n                g=c(f+21.883+k*.486+k2*.393)\n                for k3,h in enumerate([-1.,1.]):\n                    zz=(end[0]+h*.988,end[1]+h*.976,end[2]+.241)\n                    carving(g,inter,zz,.384,.324,stone,7,.457,.464,0.,1.,.097,1.161,1.471)\n            else:\n                carving(g,q,end,r*.402,r*.339,stone,7,.373,.564,.0,1.,.126,1.083,1.451)\n\n",
      "    from nervis import angels\n    stone=pbr('Pedra del creuer • calcària de motlle','bfc2c1' if n==12 else 'cec8bf','grey_plaster_02',4.861,.191,.0038,.537,.099,.00089)\n    angels(c,x,y,n,f,carving,collar,stone)\n"
    ]
  ],
  "esperes": [
    [
      "                    top=1.85*n+n*.0875*3.264\n                    for k,(a,b) in enumerate([(-1,-1),(1,1),(-1,1),(1,-1)]):\n                        toward=x*a<0 and y*b<0\n                        if n==12:\n                            height=57.793 if toward else (43.858 if x*a<0 or y*b<0 else 30.448)\n                            rad=1.617 if toward else 1.41\n                        else:\n                            height=43.871 if (abs(x)>10 and b*y<0 or abs(y)>10 and a*x<0) else 29.31\n                            rad=1.34\n                        midz=min(top+10.721,top+.568*(height-top))\n                        p=(x+rad*a,y+rad*b,midz)\n                        release=(836 if height>53 else 830 if abs(x)<10 else 816)+round(.76*sign)\n                        for l0,l in enumerate([-1.,1.]):\n                            q=(x+(2.637+.829*l)*a,y+(2.648-.814*l)*b,height)\n                            if height>53:\n                                inter=vec(p,q,.563)\n                                for v in [-1,1]:\n                                    end0=(q[0]+v*.988,q[1]+v*.976,q[2]+.241)\n                                    collar(inter,end0,.358,at+21.883+k*.486+l0*.393,release,v>0)\n                            else:\n                                collar(p,q,n*.0875*.426,at+17.466+k*.513+l0*.719,release,l<0)\n",
      "                    from nervis import ribs\n                    for k,(af,p,q,r,w,tip,e,tipcollar) in enumerate(ribs(x,y,n,at)):\n                        collar(p,q,w*tip*.968,af,e,k%3!=1)\n"
    ]
  ],
  "jerusalem": [
    [
      "'e69a3f','ba6c25','de8938','edab4c','dc822c','eead50','ffca6b','f2ce89','f3b75a','e8a537','d57a27'",
      "'c28a16','834209','af6910','cd8f19','b86209','dc9917','ffcd52','f8ca66','f8c23a','eaa31a','c4610b'"
    ],
    [
      "'684521'",
      "'311e0f'"
    ],
    [
      "'443229'",
      "'251b11'"
    ],
    [
      "529.",
      "108."
    ],
    [
      "[181.,144.,218.,204.]",
      "[121.,104.,153.,132.]"
    ],
    [
      "'ffe1a1'",
      "'ffea7b'"
    ],
    [
      "'ffde9b'",
      "'fff1a1'"
    ],
    [
      ".379 if shiny else .121",
      ".351 if shiny else .067"
    ]
  ],
  "claraboia": [
    [
      "('175879188',.663,1.663),('175879204',.836,1.043)",
      "('62232348',.802,.887),('175879188',.912,.873),('175879204',.991,.931)"
    ],
    [
      "    nave=(y",
      "    from nervis import replace\n    gt&=~replace(X,Y,z)\n    nave=(y"
    ],
    [
      "raw=hsv(nt,base,.541,1.136",
      "raw=hsv(nt,base,.621,.947"
    ],
    [
      ".737,power",
      "1.07,power"
    ],
    [
      "=.712;edge(nt,raw",
      "=.875;edge(nt,raw"
    ],
    [
      ".114 if not late else .063",
      ".044 if not late else .038"
    ],
    [
      "(.887,1.074,1.267,1.)",
      "(.859,1.098,1.322,1.)"
    ],
    [
      ".817,(1.235,1.235,1.235)),(1.,(3.61,3.61,3.61)",
      ".817,(.876,.876,.876)),(1.,(1.837,1.837,1.837)"
    ]
  ],
  "geo/lucerna.py": [
    [
      "(.051+.0035*d+.006712*abs(xyz[:,1]+8.)).clip(.054,.216)",
      "(.135+.0055*d+.00712*abs(xyz[:,1]+8.)).clip(.091,.391)"
    ],
    [
      "dot,.192",
      "dot,.116"
    ],
    [
      "1.347*smooth(reliability,4)",
      "1.633*smooth(reliability,3)"
    ],
    [
      "d-dep-.136)*3.58",
      "d-dep-.211)*2.68"
    ],
    [
      ".013)*16.91",
      ".006)*31.97"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preBG08")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
