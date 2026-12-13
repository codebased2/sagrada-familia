"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "bengala": [
    [
      "sparks,hot,path,curls",
      "sparks,hot,path,curls,glowcloud"
    ],
    [
      "'llum2'",
      "'llum3'"
    ],
    [
      "srgb('ffb456')",
      "srgb('ffb346')"
    ],
    [
      "density,1.842",
      "density,2.91"
    ],
    [
      "if energ>.021:",
      "for origin,age,speed,seed in glowcloud(s,t):\n            rng=Random(seed)\n            # Intense fragments at the end of a path. Draw the trajectory\n            # within the shutter interval for each fibre independently.\n            tint=emit('ffad37',514.571) if age<1.07 else emit('ff9629',161.37)\n            radius=(1.38-.17*age)*(.41+clamp(age*2.9))\n            g.sphere(origin,(radius,radius,radius*1.211),tint,9,6)\n            for j in range(116):\n                life=rng.uniform(.811,4.966)\n                direction=V((rng.gauss(.0,1.),rng.gauss(.0,1.),rng.gauss(.34,1.))).normalized()\n                direction*=rng.uniform(.73,4.17)\n                width=rng.uniform(.061,.293)\n                dt=age-rng.uniform(-.13,.562)\n                if dt<.0 or dt>life:continue\n                def tip(u):\n                    return V(origin)+direction*((1.-exp(-.39*u))*2.476)+V((-.156*u,.081*u,-.129*u*u))\n                c=clamp((1.-dt/life)*1.257)\n                rank=min(4,int(5.*c))\n                g.rod(tip(max(.0,dt-.519)),tip(dt+.144),width*(.2+.73*c),emit(colors[rank],[3.3,11.17,43.71,174.,496.][rank]),5,width*c*.364)\n        if energ>.021:"
    ],
    [
      ".139*energ",
      ".193*energ"
    ],
    [
      ".219*w",
      ".267*w"
    ],
    [
      ".36*w,.33*w,.314*w",
      ".472*w,.413*w,.421*w"
    ],
    [
      ".182*energ",
      ".216*energ"
    ],
    [
      "1.739,5.857,11.637,24.24,89.93",
      "2.761,8.931,19.429,65.84,138.93"
    ],
    [
      "43727.*hot(s,f)**1.23",
      "91216.*hot(s,f)**1.12+sum(248121.*exp(-a*.83) for _,a,_,_ in glowcloud(s,f))"
    ],
    [
      "24324.+9721.",
      "69624.+22171."
    ],
    [
      "def play():",
      "    # The changing gold reflected from the haze reads primarily on the\n    # porous front of the towers, below the main transom and in the pond.\n    for k,(p,q,pwr) in enumerate([((72.54,-15.61,57.36),(39.91,4.12,41.22),361238.),\n                                ((58.13,23.64,42.11),(38.94,-4.15,28.93),164616.),\n                                ((46.06,-9.17,81.63),(29.84,-28.33,40.71),85228.),\n                                ((54.73,18.78,98.14),(34.21,8.51,76.02),141621.)]):\n        ob=lamp('Reflexos de la festa','AREA',p,q,0.,'ffc762' if k%2 else 'ffbe4c',17.263,PART)\n        cues=[(1292,.0),(1295,.134),(1297,.237),(1300,.539),(1303,.813),(1304,.648),(1306,1.531),(1307,.961),(1308,1.392),(1309,1.613)]\n        anim(ob.data,'energy',[(f,pwr*a*(.968+.107*cos(f*3.1+2.4*k))) for f,a in cues])\ndef play():"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preFlama13")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
