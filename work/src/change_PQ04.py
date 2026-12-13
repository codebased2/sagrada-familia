"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "guests/empeny.py": [
    [
      "    c=unit(wrist-e);b=unit(np.cross(c,k));a=np.cross(b,c)\n    if a[2]<0:a=-a\n    tube=[]\n    for f,r,t in [(-.371,.042,.039),(-.112,.049,.041),(.143,.046,.039),(.511,.039,.036),(.816,.037,.029),(.947,.036,.024),(1.034,.035,.024)]:\n        tube.append(e+(wrist-e)*f+co*b*r+si*a*t)\n    hand.ring(np.array(tube),5,side>0)\n    loops=[]\n    for off,h,w,d in [(.123,.052,.024,.022),(.093,.048,.033,.025),(.072,.045,.04,.024),(.048,.046,.048,.022),(.021,.053,.049,.021),(.006,.055,.047,.018),(-.009,.052,.044,.015),(-.023,.048,.037,.008)]:\n        loops.append(origin+v*off+k*h+u*co*w+k*si*d)\n    hand.ring(np.array(loops),5,side>0)",
      "    c=unit(wrist-e);b=unit(np.cross(k,c));a=np.cross(c,b)\n    # Single wrist skin. Pronated radius, thumb pad and four extensor ridges\n    # break the silhouette without an intersection seam between the two pieces.\n    tube=[]\n    for f,r,t in [(-.362,.042,.039),(-.204,.047,.041),(-.082,.049,.042),(.037,.048,.041),(.149,.048,.04),(.266,.047,.039),(.413,.043,.037),(.521,.04,.035),(.667,.037,.033),(.752,.036,.03),(.793,.0355,.029),(.878,.034,.027),(.924,.034,.025),(.967,.0349,.025),(.992,.035,.024)]:\n        k1=min(1.,max(.0,(f-.6)*2.5))\n        rr=co*(r+.002*np.sin(2*ph[:,None])*side)\n        yy=si*t*(1.+.055*side*co)\n        pt=e+(wrist-e)*f+(b*(1-k1)+u*k1)*rr+(a*(1-k1)+k*k1)*yy\n        pt[:,2]+=.0013*k1*np.cos(11*ph)*np.maximum(0.,si[:,0])\n        tube.append(pt)\n    for off,h,w,d,x0 in [(.085,.047,.036,.024,.007),(.074,.046,.039,.023,.006),(.062,.045,.043,.023,.004),(.05,.046,.046,.022,.002),(.035,.049,.047,.021,.001),(.021,.051,.048,.02,.0001),(.012,.053,.046,.018,0.),(.003,.054,.045,.017,0.),(-.008,.052,.043,.014,0.),(-.016,.048,.034,.008,0.)]:\n        p=origin+v*off+k*h+u*(co*w+x0*side)+k*si*d\n        p[:,2]+=.002*(1+.377*np.cos(6*ph))*np.cos(12.42*ph-.14)*np.maximum(0.,si[:,0])\n        tube.append(p)\n    hand.ring(np.array(tube),5,False)"
    ],
    [
      "        hand.ring(np.array(loops),5,side>0)",
      "        hand.ring(np.array(loops),5,False)"
    ],
    [
      "        q-=d*g[:,None]",
      "        q-=d*g[:,None]\n    # The waist cloth stretches, with several folds at the back of the vest.\n    x,y,z=v.T\n    sign=np.sign(x)\n    base=smooth((z-.506)/.042)*smooth((.865-z)/.051)*(~arms)\n    h1=2*np.pi*(14.7*z-2.9*x+.232*np.cos(27.*y+13.*x-22.*z+.227*np.sin(phase*2)))\n    q[:,1]+=np.sign(y-.02)*base*(.00223*np.cos(h1)+.00136*np.cos(1.621*h1+4.2*x))\n    q[:,0]+=sign*base*(.00224*np.cos(.893*h1+48.*y)-.00119*np.sin(h1*2.177))\n    for s,side in [('l',1),('r',-1)]:\n        blend=smooth((v[:,2]-.49)/.096)*smooth((.866-v[:,2])/.141)*arms*(np.sign(v[:,0])==side)"
    ]
  ],
  "performance": [
    [
      "        rostres.boina(g,cap,scarf)",
      "        rostres.boina(g,cap,scarf if label!='cpush' else None)"
    ],
    [
      "            dark=rostres.wool('724733')\n            for i in range(4):\n                g.sphere((0,.022+.009*i,-.076-.008*i),(.058+.0025*i,.059+.005*i,.016),dark,27,11,.073*i)\n            g.sphere((.054,.009,-.086),(.021,.022,.011),dark,17,8)\n            g.pipe([(.056,.01,-.085),(.063,.017,-.091),(.066,.009,-.102)],.011,dark,9)",
      "            dark=rostres.wool('50322c')\n            stripe=rostres.wool('695042')\n            def band(t,j):\n                rr=.0435+.0015*j+.00175*cos(j*1.91+sin(t)*2)+.0023*sin(5*t-.46*j)\n                return (rr*cos(t),.019+.0018*j+rr*1.019*sin(t),-.067-j*.0039+.005*sin(t+.13*j)+.0021*cos(3*t+.283*j))\n            g.strip([[band(t,j) for t in circle(48)] for j in range(10,-1,-1)],dark,True,True,True)\n            for j in [1,3,7]:\n                g.pipe([band(t,j) for t in circle(48)],.00068,stripe,5,True)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".prePQ04")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
