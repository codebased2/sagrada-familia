"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "geo/casquet.py": [
    [
      "loft('Fe',right,",
      "loft('Fe',right[:7]+[(30.897,39.225,.634,37.755,.137),(31.34,38.742,.381,37.585,.038)],"
    ],
    [
      "loft('Caritat',key,.281,lambda z:chrono(z,1.871) if z<35.84 else 514.51+(z-35.84)*.383",
      "loft('Caritat',key[:13]+[(43.05,39.378,2.09,37.551,.261),(43.547,38.967,1.949,37.513,.079)],.281,lambda z:chrono(z,1.415) if z<39.512 else 514.01+(z-39.512)*.411"
    ]
  ],
  "caritat": [
    [
      "    # The Chi Rho-like sculpted Jesus monogram is surrounded by a cross and paired curled forms.\n    g=c(516,base,ang)\n    x=-.124;y=-7.674;z=38.49\n    for s in (-1,1):\n        for t in range(3):\n            ornament(g,x+s*(.83+t*.221),y+.179+t*.171,z+.272*cos(2*t),.541,rng.choice([REL,NAT,CUT]),rng,8)\n        g.rod((x+.069*s,y+.214,z+.617),(x+.614*s,y+.568,z+1.449),.214,NAT,12,.172)\n        for k in range(3):\n            g.rod((x+.59*s,y+.527,z+1.427),(x+(.233+.334*k)*s,y+.38,z+1.829),.219,REL,10,.057)\n    g.lathe(x,y+.134,[(z-1.339,.666),(z-1.226,.41),(z-.436,.272),(z+.764,.381),(z+1.311,.233)],DARK,12)\n    carved(g,'JHS',x,y-.286,z+.011,.961,REL,.47,.022,.761)\n    # The white pelican and chicks at the root of the Tree of Life.\n    ivory=smalt('e3dfd4',.019);shadow=smalt('a8967c',.021)\n    g=c(518,base,ang)\n    origin=(-.078,-6.131,42.19)\n    u,d,h=origin\n    g.sphere((u,d,h),(.397,.479,.573),ivory,20,14,.041)\n    g.pipe([(u,d-.323,h+.155),(u+.043,d-.466,h+.411),(u+.146,d-.511,h+.572),(u+.198,d-.562,h+.351)],[.172,.151,.134,.134],ivory,9)\n    g.rod((u+.193,d-.583,h+.397),(u+.014,d-.748,h-.022),.089,shadow,8,.023)\n    g.sphere((u+.181,d-.651,h+.459),(.019,.019,.019),OCC,7,5)\n    for s in (-1,1):\n        segs=[]\n        for j in range(9):\n            f=j/8\n            segs.append([(u+s*(.167+.461*f),d-.05+.157*f+(.199-.154*f)*co,h-.051+.712*f+(.373-.219*f)*si) for co,si in loop(9)])\n        g.strip(segs,ivory,smooth=True)\n        for i in range(7):\n            p=(u+.242*s,d-.17,h-.166+.059*i)\n            q=(u+s*(.437+.044*i),d-.026,h+.56+.044*i)\n            g.rod(p,q,.114,ivory,9,.019)\n    for j in range(3):\n        t=j-1\n        g.sphere((u+t*.287,d-.441,h-.255),(.141,.174,.219),ivory,10,8)\n        g.sphere((u+t*.266,d-.512,h-.058),(.079,.101,.094),ivory,10,7)\n        g.rod((u+t*.241,d-.55,h-.096),(u+t*.153,d-.563,h+.009),.054,shadow,7,.004)\n",
      "    # The monogram and crown are set to the registered dimensions of the upper face.\n    from xiprer import tree\n    tree(c,base,ang)\n"
    ],
    [
      "            z=20.05+i*.41",
      "            z=20.05+i*.41"
    ],
    [
      "            g=c(357.9+4.496*j+s,base,ang)",
      "            g=c(349.9+3.658*j+s,base,ang)"
    ],
    [
      "s*(2.747-.852*p+.077*d),-5.307-.654*(1.-p)+.649*d,31.29+6.674*p",
      "s*(2.347-.739*p+.021*d),-4.983-.692*(1.-p)+.649*d,29.87+6.223*p"
    ],
    [
      "g=c(513.98+j*.399,base,ang,drop=.132)",
      "g=c((374.35+j*2.528 if j<4 else 513.025+j*.42),base,ang,drop=.132)"
    ],
    [
      "ornament(g,x+.272*s*k,y-.536+.174*k,z+.427+rng.uniform(-.241,.169),rng.uniform(.266,.561),rng.choice([EARLY,NAT,REL]),rng,7)",
      "ornament(g,x+.184*s*k,y-.411+.103*k,z+.331+rng.uniform(-.291,.271),rng.uniform(.244,.413),rng.choice([EARLY,NAT,REL]),rng,5+k)"
    ],
    [
      "    u=11.201;d=-5.517\n    for s in (-1,1):\n        pts=[(u+1.331*s,d,28.278),(u+1.113*s,d+.036,29.447),(u+.618*s,d+.183,31.331),(u+.145*s,d+.294,32.573),(u-.264*s,d+.367,33.68),(u-.457*s,d+.651,34.649)]\n        for i in range(5):\n            dx=.117*s*(i-2)\n            g.pipe([(xx+dx,yy+.09*cos(i),zz)for xx,yy,zz in pts],[.213,.201,.154,.092,.049,.054],rng.choice([NAT,REL,EARLY]),10)\n        for i in range(4):\n            start=(u-.362*s,d+.585,33.882)\n            tip=(u-s*(.562+.069*i),d+.161+.17*i,35.864+.298*i)\n            g.rod(start,tip,.071,REL,6,.022)\n            for j in range(13):\n                p=vec(start,tip,.416+j*.042)\n                q=p+V(((-1)**j*.158,.036*sin(j),.23))\n                g.rod(p,q,.092,CUT,7,.016)\n",
      "    u=11.147;d=-6.018\n    # A continuous return down to the shoulders of the Faith gable and a\n    # pair of high sheaves that interweave through the opening above the eye.\n    for s in (-1,1):\n        path=[(u+1.081*s,d+.22,28.786),(u+.917*s,d+.073,29.728),(u+.716*s,d+.111,30.872),(u+.434*s,d+.294,31.798),(u+.204*s,d+.422,32.59),(u-.063*s,d+.449,33.37),(u-.338*s,d+.544,34.393)]\n        t=[.413,.366,.312,.225,.179,.14,.097]\n        g.pipe(path,t,REL,8,smooth=False)\n        for i in range(3):\n            dx=.129*s*(i-1)\n            g.pipe([(xx+dx,yy-.303+.031*i,zz)for xx,yy,zz in path],[.174,.113,.093,.081,.062,.049,.043],rng.choice([NAT,REL,EARLY]),7,smooth=False)\n        for i in range(4):\n            start=(u-.268*s,d+.347,33.784)\n            tip=(u-s*(.287+.087*i),d+.161+.136*i,35.622+.167*i)\n            g.rod(start,tip,.057,REL,6,.022)\n            for j in range(12):\n                p=vec(start,tip,.458+j*.044)\n                q=p+V(((-1)**j*.097,.035*sin(j),.205))\n                g.rod(p,q,.077,CUT,7,.016)\n        # Back-swept primary sprigs. A crown around the base seats the bottom of the oblique staffs.\n        for i in range(14):\n            t=i/13\n            p=(u+s*(1.362-.497*t),d+.086+.116*sin(i*.83),26.631+t*3.031)\n            g.rod((p[0],p[1]+.213,p[2]-.456),p,.31,REL,9,.252)\n            ornament(g,*p,rng.uniform(.18,.316),rng.choice([NAT,REL,EARLY]),rng,6)\n        g.rod((u+.427*s,d+.037,30.312),(u+.687*s,d-.047,30.248),.093,REL,8)\n        g.rod((u+.181*s,d+.143,29.219),(u+.357*s,d+.043,30.374),.069,NAT,7)\n    g=c(529,base,ang)\n    carved(g,'SALVA',-11.354,-6.951,27.665,.486,REL,.514,.063,.759)\n    carved(g,'NOS',-11.28,-6.849,26.417,.596,REL,.417,.119,.815)\n    g=c(521,base,ang)\n"
    ],
    [
      "30.493",
      "30.224"
    ],
    [
      "30.492",
      "30.224"
    ],
    [
      "30.49)",
      "30.224)"
    ]
  ],
  "xiprer": [
    [
      "g=c(515.13",
      "g=c(387.13"
    ]
  ],
  "montjuic": [
    [
      "for j in range(33):\n                c0=j/33;c1=(j+1)/33",
      "for j in range(23):\n                c0=j/33;c1=(j+1)/33"
    ],
    [
      "d=6.175-.68*i-.873*sin(t*pi)",
      "d=5.717-.641*i-.798*sin(t*pi)"
    ],
    [
      "r=.457-.143*i+.05*sin(6*j)",
      "r=.389-.141*i+.035*sin(6*j)"
    ],
    [
      "g.sphere((q[0]+s*.23,q[1]-.219,q[2]+.083),(.281,.232,.292)",
      "g.sphere((q[0]+s*.143,q[1]-.104,q[2]+.096),(.213,.194,.277)"
    ]
  ],
  "nascut": [
    [
      "    cypress(c,1)\n",
      ""
    ],
    [
      "keep&=~((w<5.953)&(z>34.735))",
      "keep&=~((w<5.953)&(z>35.366))"
    ],
    [
      "f=np.where((w<3.916)&(z>35.99)&(x>38.313),516.,f)",
      "f=np.where((w<3.916)&(z>35.99)&(x>38.313),373.,f)"
    ]
  ],
  "portview": [
    [
      "finish('PortX',",
      "finish('PortY',"
    ],
    [
      "paths=[",
      "paths=[(531,(60,-6,44),(37,0,49),28.),(530,(60,3,34),(37,0,38),63.),(533,(54,-8,23),(37,-11.,28.),26.),"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preY04")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
