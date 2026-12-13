"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "nascut": [
    [
      "    t=np.floor(z/.54)*.54+.491",
      "    # Fibre ends from the open boundary of the photogrammetric capture must\n    # return into a complete bearing, or be replaced by a solid stone section.\n    # Keep the portal returns. Only trim the discarded sky facing flaps.\n    on_rib=(np.abs(w-7.43)<1.162)|(np.abs(w-14.84)<1.274)\n    keep&=~((w>5.286)&(z>np.where(on_rib,21.471,23.82)))\n    keep&=~((w>5.072)&(w<6.721)&(z>22.54)&(x<39.33))\n    keep&=~((w<5.953)&(z>34.735))\n    keep&=~((w>4.04)&(w<6.001)&(z>26.307)&(x<38.825))\n    keep&=~((w>3.344)&(w<5.101)&(z>30.14)&(x<38.593))\n    t=np.floor(z/.54)*.54+.491"
    ],
    [
      "    for a in np.unique(ff[keep]):",
      "    from rosassa import voussoirs\n    voussoirs(c,frame)\n    for a in np.unique(ff[keep]):"
    ],
    [
      "        for j in range(25):\n            z=16.+j*.569\n            g=c(lift('N',0,z)+1.53,base,ang)\n            g.cyl(side*4.467,-1.872,z,z+.554,.758,rng.choice([REL,EARLY,NAT]),9)\n        # Supporting arch skin above the central light, and above Hope & Faith.\n    for bay in [-11.319,0,11.319]:\n        z0=31.198 if not bay else 20.628\n        depth=3.33 if bay==0 else 3.892\n        for j in range(13):\n            z=z0+j*.507\n            g=c(lift('N',0,z)+2.873,base,ang)\n            g.roughblock(bay,-depth+.873,z,5.662-j*.217,4.236,.499,.071,rng.choice([NAT,NAT,CUT,REL]),.028)\n        g=c(lift('N',0,z0+6.2)+3.35,base,ang)\n        g.lathe(bay,-depth-.084,[(z0+5.413,1.118),(z0+7.679,.679),(z0+10.311,.141)],REL,10)\n        for a in circle(7):\n            g.rod(polar(bay,-depth-.074,z0+5.68,1.288,a),polar(bay,-depth-.146,z0+8.42,.599,a),.231,CUT,7,.129)\n",
      "    # The intermediate splayed arch returns are keyed into the tower drums. Behind\n    # the tray of the central archivolt a nested ring is visible in profile.\n    from caritat import seat\n    seat(c,frame,base,ang)\n"
    ],
    [
      "    g=c(524,base,ang)\n    g.sphere((0,-4.472,40.145),(.596,.739,.926),CUT,11,7,.072)\n    for s in (-1,1):\n        g.rod((0,-4.127,39.959),(1.646*s,-4.849,41.744),.511,CUT,9,.079)\n        for j in range(8):g.rod((s*.867,-4.228,40.355),(s*(1.27+.144*j),-4.79,41.235+.158*j),.14,CUT,6,.022)\n",
      "    from caritat import coronament\n    coronament(c,base,ang)\n"
    ]
  ],
  "montjuic": [
    [
      "        for u,d,lo,hi in [(14.414,5.481,10.871,26.331),(6.989,5.338,12.891,31.287),(4.557,4.587,16.24,36.783),(10.971,4.892,21.24,31.229)]:\n            for k in range(30):\n                f=k/30;f1=f+1/30\n                z=blend(lo,hi,f);z1=blend(lo,hi,f1)\n                u0=u+.126*sin(12*f);d0=d-.651*f-.386*sin(6*f)\n                g=c(lift('N',0,z1)+5.167+s*1.733,base,ang)\n                g.roughblock(s*u0,-d0+1.486,(z+z1)*.5,2.554,3.86,z1-z+.016,.07,rng.choice([REL,NAT,EARLY]),.056)\n                g.rod((s*(u0-.16),-d0-.418,z-.09),(s*(u0-.09),-d0-.379,z1),.221,rng.choice([NAT,REL]),8,.193)\n                for j in range(3):\n                    q=rng.uniform(-.828,.864)\n                    p=((u0+q)*s,-d0-.471,z)\n                    tip=(p[0]+rng.uniform(-.227,.193),p[1]-rng.uniform(.05,.289),p[2]+rng.uniform(.367,.781))\n                    g.rod(p,tip,.146,rng.choice([REL,EARLY,NAT]),7,.089)\n                    g.sphere(tip,(.117,.161,.172),CUT if j==0 else NAT,7,5,.371)\n",
      "        # Recess structural ashlar behind the inclined carved surface.\n        for u,d,lo,hi in [(14.74,4.74,10.871,21.755),(7.42,4.861,12.83,22.173),(4.687,4.54,16.24,24.974),(10.971,4.701,20.34,24.779)]:\n            for k in range(24):\n                f=k/24.;f1=f+1/24.\n                z=blend(lo,hi,f);z1=blend(lo,hi,f1)\n                d0=d-.653*f-.179*sin(6*f)\n                g=c(lift('N',0,z1)+5.167+s*1.733,base,ang)\n                g.roughblock(s*u,-d0+1.66,(z+z1)*.5,2.341,3.971,z1-z-.001,.032,rng.choice([REL,NAT,EARLY]),.013)\n"
    ],
    [
      "d0=d+.478-ease((z0/h0-.56)/.44)*1.93",
      "d0=d+.196-ease((z0/h0-.56)/.44)*1.93"
    ],
    [
      "for j in range(16):\n            z=25.54+j*.578",
      "for j in range(8):\n            z=25.54+j*.578"
    ],
    [
      "g.roughblock(u*s,-4.418+.148*j,z,.93",
      "g.roughblock(u*s,-3.136+.04*j,z,.93"
    ]
  ],
  "portview": [
    [
      "finish('PortW',",
      "finish('PortX',"
    ],
    [
      "paths=[",
      "paths=[(468,(66,5,26),(36,0,27),29.),(529,(57,16,22),(37,11,30),39.),(526,(59,4,30),(38,0,42),41.),"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preX04")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
