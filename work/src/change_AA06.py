"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "interlude": [
    [
      "    sheet=image_mat('1885 · Planta general',BASE/'archival/files/W123594916.jpg',.859,0,.779,.912)\n    def page(x,y,z,angle,w,h,m,roll):\n        g=Geo((x,y,z),angle)\n        N=79;H=49\n        coords={}\n        for j in range(H+1):\n            t=j/H\n            for i in range(N+1):\n                s=i/N\n                q=(s-.5)*2;v=(t-.5)*2\n                fold=.00072*sin(q*11+v*2)**3+.00045*sin(q*5-v*6)+.00131\n                lip=roll*(abs(q)**18*abs(v)**3+.22*abs(v)**12+.32*abs(q)**9)\n                coords[i,j]=((s-.5)*w+r.uniform(-.0004,.0004),(t-.5)*h,fold+lip)\n        for j in range(H):\n            for i in range(N):\n                uv=[(i,j),(i+1,j),(i+1,j+1),(i,j+1)]\n                if (i>N-3 and j<20 and r.random()<.297):continue\n                g.panel([coords[p] for p in uv],m,[(i/N,j/H) for i,j in uv],True)\n        g.make('Papers and shallow folds',cat)\n    page(-.111,.091,.001,-.061,1.02,.783,'bfa27e',.008)\n    page(-.072,.054,.003,.127,.946,.788,sheet,.016)\n",
      "    from pols import drawing\n    drawing(cat)\n"
    ],
    [
      "    g.frame((.181,-.138,.019),-.6)\n    for s in [-1,1]:\n        g.beam((0,0,0),(.119,s*.048,0),.011,.007,'Brass')\n        g.rod((.113,s*.046,0),(.162,s*.064,0),.0032,'Steel',7,.00063)\n    g.cyl(0,0,-.007,.008,.012,'Brass',20)\n    g.cyl(0,0,.008,.011,.0058,'Wrought',14)\n    g.box((.081,0,0),(.004,.093,.004),'Brass')\n    g.make('Compàs, llapis',cat)\n",
      "    g.make('Mines · llapis de dibuix',cat)\n    from pols import compass\n    compass(cat)\n"
    ],
    [
      "    def shaft(g,x,y,z,rx,ht,broken):\n        n=32\n        rings=[]\n        scar=[r.uniform(-.26,.186) if broken else 0 for i in range(n)]\n        for j in range(20):\n            t=j/19\n            radius=rx*(1.08-.697*t**1.718)\n            if j<4:radius+=rx*.1\n            ring=[]\n            for i,a in enumerate(circle(n)):\n                d=radius*(.885+.053*sin(a*12+.4*t)+.066*(i%2))+r.uniform(-.000614,.00061)\n                ring.append(polar(x,y,z+ht*t+scar[i]*rx*t**8,d,a))\n            rings.append(ring)\n        g.strip(rings,'Guix')\n        for j in range(7):\n            g.hoop(x,y,z+j*ht*.043+.021,rx*1.054,.00214,'Guix Fosc',20,5)\n        for a in circle(12):\n            path=[]\n            for j in range(18):\n                t=.08+j*.878/17\n                radius=rx*(1.08-.697*t**1.718)\n                path.append(polar(x,y,z+ht*t,radius,a))\n            g.pipe(path,.0031,'Guix',6)\n        if not broken:\n            g.lathe(x,y,[(z+ht-.011,.026),(z+ht+.036,.018),(z+ht+.064,.016),(z+ht+.074,.008)],'Guix',8)\n            g.sphere((x,y,z+ht+.091),(.022,.014,.023),'Guix',12,7,.03)\n        else:\n            for k in range(3):\n                a=k*2.094\n                g.rod(polar(x,y,z+ht-.011,rx*.238,a),polar(x,y,z+ht+r.uniform(.007,.039),rx*.277,a+.07),.0011,'Wrought',5)\n    g=Geo((-.266,.206,.014),.052)\n    g.roughblock(.133,0,.014,.551,.21,.029,.002,'Guix Fosc',.003)\n    for i,(x,h) in enumerate([(-.074,.31),(.017,.472),(.197,.364),(.286,.229)]):\n        shaft(g,x,0,.026,.041,h,i!=1)\n    for i,z in enumerate([.044,.093,.133]):\n        for k in [-1,1]:\n            g.arch(.108,-.022*k,z,.083,.104,'Guix',.012,.042,14,.62)\n    g.make('Assaig de campanars, esquerdes',cat)\n    g=Geo((.173,.006,.069),-.376)\n    # A fallen finial, on its side with exposed steel rods.\n    for j in range(11):\n        a=j*.56\n        g.rod((.042,.051*cos(a),.051*sin(a)),(.216,.024*cos(a+.091),.024*sin(a+.091)),.0083,'Guix',7,.0031)\n        for i in range(9):\n            v=i/9;d=.052-.027*v\n            g.rod((.042+v*.171,d*cos(a),d*sin(a)),(.042+v*.171,d*cos(a+.605),d*sin(a+.605)),.0052,'Guix Fosc',6)\n    g.rod((.207,0,0),(.302,.0,-.008),.027,'Guix',7,.016)\n    g.sphere((.322,0,-.024),(.036,.015,.048),'Guix',9,6,.113,.25)\n    g.make('Una corona trencada',cat)\n",
      "    from pols import castings\n    castings(cat)\n"
    ],
    [
      ".016),.298)",
      ".0087),.298)"
    ],
    [
      ".017+.00224*k",
      ".01069+.00086*k"
    ],
    [
      ".24,-.246,-.441",
      ".031,-.214,-.391"
    ],
    [
      "(-.195,-.327,.132)",
      "(-.179,-.324,.146)"
    ],
    [
      "(.001688+.00905*r.random()**4)",
      "(.000718+.00719*r.random()**4)"
    ],
    [
      "d*=4.48",
      "d*=3.47"
    ],
    [
      "h*.72",
      "h*.561"
    ],
    [
      ".009 if -.534",
      ".005 if -.534"
    ],
    [
      "h=d*r.uniform(.34,1.12)",
      "h=d*r.uniform(.19,.941)"
    ],
    [
      "r.randint(4,6),3,.45",
      "r.randint(5,7),4,.364"
    ],
    [
      "    a=.122+.422*t\n    return ((.902*sin(a)-.22,-.906*cos(a)-.166,.524+.14*t),(-.017,.016,.146-.127*t),55.1+6.59*t)\ncamera('06   Silenci   •   juliol de 1936',527,575,easeout,stop=3.511,focus=lambda t:1.228-.057*ease(t))\n",
      "    from machina import frenet\n    return frenet([[527,-.131,-.781,.253,-.088,.123,.154,59.72],\n                   [541,-.041,-.748,.310,-.067,.097,.103,60.23],\n                   [556,.111,-.713,.392,-.018,.041,.045,62.37],\n                   [575,.244,-.678,.491,.039,-.051,.021,66.93]],t)\ndef focal(t):\n    p,q,L=easeout(t)\n    a=np.interp(t,[0,.275,.53,.763,1.],[0.,.087,.476,.727,1.])\n    where=V((blend(-.089,.103,a),blend(.139,-.11,a),blend(.124,.02,a)))\n    return (V(p)-where).length\ncam=camera('06   Silenci   •   juliol de 1936',527,575,easeout,stop=4.74,focus=focal)\nanim(cam.data.dof,'aperture_fstop',[(527,5.091),(544,4.686),(560,4.391),(575,3.872)])\n"
    ],
    [
      "sc.cycles.samples=58",
      "sc.cycles.samples=47\nsc.render.motion_blur_shutter=.329\nsc.view_settings.exposure=.081"
    ],
    [
      "finish('Taller'",
      "finish('TallerB'"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preAA06")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
