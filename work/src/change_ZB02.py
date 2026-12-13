"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "reblert": [
    [
      "nx=311;ny=98",
      "nx=431;ny=156"
    ],
    [
      "top=.063+.065*heave+.084*bank+.015",
      "top=.062+.085*heave+.065*bank+.021"
    ],
    [
      "    sources=[]\n    # Material arrives from four small tipping points on each side. Static\n    # noise in world space preserves the stone faces as the fill advances.\n    for j in range(43):\n        px=(j%11-5)*4.341+rng.uniform(-1.9,1.764)\n        group=j//11\n        py=[4.32,7.03,8.952,10.74][group]+rng.uniform(-1.236,1.227)\n        time=145+group*4.221+abs(13.-abs(px))*.219+rng.uniform(-2.,2.3)\n        dist=np.sqrt(((x-px)*rng.uniform(.779,1.069))**2+((y-py)*rng.uniform(.87,1.162))**2+.34)\n        sources.append((time,rng.uniform(10.04,14.63),.723*dist,rng.uniform(1.671,3.524)))\n    for sign in [-1.,1.]:\n        for j in range(4):\n            d=np.hypot(x-sign*(25.764+rng.uniform(-.63,.71)),y-12.6-3.68*j)\n            sources.append((146+2.183*j+sign,13.71,d*.759,3.44))\n    def positions(frame):\n        f=float(frame)\n        influx=np.full_like(x,-10.383)\n        for s,d,H,over in sources:\n            if f<s:continue\n            t=min(1.,(f-s)/d)\n            h=-10.36+(10.33+over)*t\n            # Material first falls in a cone, then a gang compacts and rakes the head.\n            influx=np.maximum(influx,h-H)\n        m0=(10.36+influx)*.0965\n        rough=m0*(.182*heave+.093*bank)\n        compact=sm((f-167.)/11.)\n        layer=sm((f-161.)/17.)\n        z0=np.minimum(influx+rough,top+(.347*np.maximum(0.,heave+.65)+.23)*(1.-compact))\n        z0=np.maximum(z0,-10.366+(10.366+top)*layer)\n        z0=np.minimum(top+.887*(1.-compact),z0)\n        return np.vstack((np.stack((x,y,z0),-1).reshape(-1,3),toe)).astype('f').ravel()\n",
      "    # Roll from the actual rim. The old crypt is at 17 m north. Tipping starts\n    # on the south berm and continues from both returns. A bank is always connected\n    # to a piece of existing ground. No isolated centres of rising ground in the cut.\n    chi=rough_field(2.943*x,3.61*y)\n    grains=np.random.default_rng(25466).uniform(-.041,.066,x.shape)\n    swash=.804*heave+.352*bank+.227*chi+grains\n    face=.272*rough_field(2.08*x+8.,1.63*y)+.079*chi+grains\n    def windrows(f):\n        # The side deliveries start with the western abutment. Advance the fronts\n        # along short lengths, delimited by the retaining wall and footbridges.\n        a=sm((f-143.-1.319*np.sin(.481*x)-.321*x)/25.)\n        b=sm((f-144.+1.237*np.cos(y*.561)+.123*y)/21.176)\n        c=sm((f-153.+1.633*np.cos(y*.817)-.114*y)/16.446)\n        strip=1.348*np.cos(x*.634+.663)+.539*np.sin(1.731*x)\n        ua=blend(-7.561,14.241,a)-y+strip+2.16*swash\n        ub=blend(-8.323,8.784,b)-x-25.924+.363*y*.15+2.27*swash\n        uc=blend(-8.673,9.573,c)+x-26.043+.773*np.cos(y*.426)+1.691*swash\n        # Some open ground is slightly below the crown of the edge, to receive\n        # each additional load. The upper slope approaches the angle of repose.\n        h=np.maximum(ua,np.maximum(ub,uc))\n        spread=.55*np.maximum(.0,np.cos(3.29*x+.663*y)*.7+np.sin(y*1.193)*.114)\n        z=np.minimum(.628*h+.061+face,.163+.381*heave+.202*bank+.34*spread)\n        z=np.maximum(z,-10.46)\n        return z\n    def positions(frame):\n        f=float(frame)\n        z=windrows(f)\n        # Compaction proceeds after rough infill, in parallel strips progressing\n        # from both returns to the south kerb. Retain a few visible barrow tracks.\n        comp=sm((f-165.571-.892*heave-.971*bank+.382*y-.24*absx)/7.328)\n        patch=sm((f-162.326-.117*x-1.511*np.sin(y*.829)-1.91*heave)/14.1)\n        z0=np.maximum(z,-10.54+(10.54+top)*patch)\n        z0=z0*(1.-comp)+top*comp\n        track=.053*np.exp(-((y-4.126-.617*np.sin(x*.526))/.183)**2)+.047*np.exp(-((y-6.431+.477*np.sin(x*.247))/.193)**2)\n        z0-=track*comp\n        return np.vstack((np.stack((x,y,z0),-1).reshape(-1,3),toe)).astype('f').ravel()\n"
    ],
    [
      "first=142;last=178",
      "first=137;last=179"
    ],
    [
      "range(first+2,last+1,2)",
      "range(first+1,last+1)"
    ],
    [
      "[(f-2,0.),(f,1.)]+([(f+2,0.)]",
      "[(f-1,0.),(f,1.)]+([(f+1,0.)]"
    ]
  ],
  "crypt": [
    [
      "g.sector(0,0,a,a+.627,2.59,3.87,k*.451,(k+1)*.451-.009,rng.choice(DRESSED),5)",
      "tone=rng.choice(DRESSED)\n                for t in range(3):\n                    u=a+t*.20934\n                    w=3.851+.026*cos(k*.564+t*54.317+n*15.218)\n                    g.sector(0,0,u,u+.20573,2.589,w,k*.451,(k+1)*.451-.0141,tone if t!=1 else DRESSED[(k*7+n)%len(DRESSED)],4)\n                    g.sector(0,0,u-.003,u+.212,2.631,3.819,k*.451-.021,(k+1)*.451-.007,'Mortar',4)"
    ],
    [
      "if main:start=t+[-7,-10,-12,-9,-11,-8,-4,-3,0,-2,-1,-3,-2][index%13]",
      "if main:start=t+[-12,-10,-8,-6,-9,-13,-7,-4,-2,0,-1,-5,-9][index%13]"
    ],
    [
      "pieces=12 if main else 6",
      "pieces=23 if main else 6"
    ],
    [
      "                g=c(start+round(j*dt/pieces)+(round(1.46*sin(i*.92+j*.116)) if main else 0),drop=.053)",
      "                g=c(start+round(j*dt/pieces)+(round(1.515*sin(i*.67+j*.16+index*1.163)+1.23*sin(index*3.671+.816*i)) if main else 0),drop=.053)"
    ],
    [
      "offset=([-7,-10,-12,-9,-11,-8,-4,-3,0,-2,-1,-3,-2]",
      "offset=([-12,-10,-8,-6,-9,-13,-7,-4,-2,0,-1,-5,-9]"
    ],
    [
      "n=max(3,round(span/.796))",
      "n=max(3,round(span/(.389 if main else .796)))"
    ],
    [
      "for m1 in range(5):\n                f1=m1/5.;f2=(m1+1)/5.",
      "stages=17 if main else 5\n            for m1 in range(stages):\n                f1=m1/stages;f2=(m1+1)/stages"
    ],
    [
      "                    g=c(t+offset+1+round((dt+1)*(.63*f1+.37*rise))+j%3,drop=.079)",
      "                    g=c(t+offset+1+round((dt+1)*(.63*f1+.37*rise))+j%3+(round(.82*sin(1.915*m1+ii*.619)) if main else 0),drop=.046)"
    ],
    [
      "                g=c(laid+1+round(f1*3.249)+j%2+round(offset*.577),drop=.125)",
      "                g=c(laid+1+round(f1*3.249)+j%2+round(offset*.577)+(round(.67*sin(ii*4.271+.639*j)+1.023*cos(.527*m1+1.36*j)) if main else 0),drop=.058)"
    ],
    [
      "    g=c(laid+6,drop=.053)",
      "    if main:return\n    g=c(laid+6,drop=.053)"
    ],
    [
      "    for r in range(12):\n        dx=r*.312;g=c(169+r*.52,drop=.037)\n        g.box((0,18.2+dx,.037+r*.119),(14.47,.349,.148),CUT)\n    for j in range(16):\n        g=c(163+.47*j,drop=.051)\n        g.box(((j-7.5)*1.027,21.74,.311),(1.028,8.916,2.205),'Mortar')\n        g=c(159+j*.413,drop=.032)\n        g.box(((j-7.5)*1.667,15.819,-.396),(1.669,6.13,.902),EARLY)\n    for side in (-1,1):\n        g=c(158+side,drop=.066)\n        g.box((10.533*side,21.627,-.383),(5.426,7.003,.923),EARLY)\n        g.box((10.52*side,22.816,.187),(5.59,4.973,.226),'Mortar')\n",
      "    for r in range(12):\n        dx=r*.312\n        for i in range(18):\n            g=c(168+r*.531+1.571*sin(i*.641+r*.123)+abs(8.5-i)*.387,drop=.037)\n            g.box(((i-8.5)*.804,18.2+dx,.037+r*.119),(.794,.349,.148),CUT if i%3 else DRESSED[(i+r)%6])\n    for j in range(16):\n        for k in range(13):\n            x=(j-7.5)*1.027;y=17.641+.688*k\n            if k>8 and x*x+(y-23.5)**2>8.02**2:continue\n            f=161.7+.261*abs(j-9)+.244*k+1.424*sin(j*1.234+.617*k)+.73*cos(.619*j-.38*k)\n            g=c(f,drop=.081)\n            height=min(1.402,.239+.117*k) if k<6 else 1.389\n            g.box((x,y,(height-.619)*.5),(1.034,.689,height+.621),'Mortar')\n            g=c(f+1.321,drop=.075)\n            g.roughblock(x,y,height-.036,1.017,.676,.129,.011,DRESSED[(j*k+j+3*k)%7] if (j+k)%4 else EARLY,.007)\n        for k in range(11):\n            f=157.27+3.718*abs(7-j)/8+.357*k+1.995*sin(j*1.957+k*.317)+.631*cos(2.743*j-k)\n            for i in (0,1):\n                x=(j-7.5)*1.667+(i-.5)*.834\n                g=c(f+.319*i,drop=.029)\n                g.box((x,13.023+.556*k,-.427),(.832,.557,.944),EARLY)\n                g.roughblock(x,13.023+.556*k,.051,.827,.551,.109,.009,DRESSED[(i+j+k)%7],.006)\n    for side in (-1,1):\n        for j in range(7):\n            for k in range(10):\n                g=c(154+side+.664*k+2.541*sin(j*.627+.876*k)+.465*j,drop=.066)\n                g.box(((8.201+j*.773)*side,18.472+k*.702,-.383),(.771,.703,.923),EARLY)\n                if k>=3:g.roughblock((8.201+j*.773)*side,18.472+k*.702,.186,.766,.692,.226,.012,DRESSED[(k*j+j+1)%7],.007)\n"
    ]
  ],
  "cindria": [
    [
      "(2.293,6.317,168,177),(.752,6.51,169,181),(1.321,4.793,170,181)",
      "(2.293,6.317,168,190),(.752,6.51,169,194),(1.321,4.793,170,192)"
    ],
    [
      "ob,data=play(cat,aps_xy(r,a,z),a-pi*.5,who,1.692+.039*(i%3),f,e,f-3,e-f+3,False,",
      "ob,data=play(cat,aps_xy(r,a,z),a-pi*.5,who,1.692+.039*(i%3),f,e,f-3,e-f+3,False,"
    ]
  ],
  "early": [
    [
      "CriptaY",
      "CriptaZ"
    ],
    [
      "AbsisY",
      "AbsisZ"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preZB02")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
