"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "bosc": [
    [
      "from vidre import *",
      "from vidre import *\nfrom instants import fust,volta\nfrom forques import tree"
    ],
    [
      "                f=(731+round(j*3.516)+sign*1.566+(2 if u==7.5 else 0)) if j<4 else 780+2.846*j+sign*1.776\n                if j==4:f=772+sign*2\n",
      "                f=fust(j,u,sign)\n"
    ],
    [
      "                capital(c,x,y,top,n,f+11.14,COLUMNS,sign)\n                # Paired main limbs branch into further crowns, converging at the vault springs.\n                for k,(s,v) in enumerate([(1,1),(-1,-1),(1,-1),(-1,1)]):\n                    p=(x+.225*r*s,y+.313*r*v,top+2.835*r)\n                    if n==12:\n                        z1=35.51 if y*v<0 and x*s<0 else 30.357\n                        z2=54.113 if y*v<0 and x*s<0 else 41.726\n                        offset=3.112\n                    elif n==10:\n                        z1=27.131;z2=41.31 if s*x<0 else 29.151;offset=2.113\n                    elif n==8:\n                        z1=24.387 if s*x<0 else 21.711\n                        z2=41.781 if s*x<0 else 28.131;offset=2.178\n                    else:z1=19.271;z2=27.641;offset=2.114\n                    q=(x+offset*s,y+2.114*v,z1)\n                    g=c(f+14+k*.717)\n                    branch(g,p,q,r*.617,r*.493,m,n,sign)\n                    g.sphere(q,(r*.741,r*.768,r*1.114),m,12,8)\n                    for l in (-1,1):\n                        p1=(q[0]+l*1.374*s,q[1]+l*1.424*v,z2)\n                        if z2>34:\n                            mid=vec(q,p1,.498)\n                            mid.x-=s*.417\n                            g=c(f+16+k*.513+1.07*l)\n                            branch(g,q,mid,r*.362,r*.295,m,9,s)\n                            g.sphere(mid,(r*.472,r*.467,r*.861),m,10,8)\n                            for b in [-1,1]:\n                                endpoint=(p1[0],p1[1]+1.216*b,z2)\n                                g=c(f+22+k*.69+l*.417)\n                                branch(g,mid,endpoint,r*.232,r*.167,LIT,8,b)\n                                g.cyl(*endpoint[:2],endpoint[2]-.228,endpoint[2]+.412,r*.318,LIT,9,r*.762)\n                        else:\n                            g=c(f+17+k*.57+l*.961)\n                            branch(g,q,p1,r*.388,r*.236,m,9,l)\n                            g.cyl(*p1[:2],z2-.298,z2+.388,r*.223,m,9,r*.761)\n",
      "                tree(c,x,y,top,n,m,f,sign,construction)\n"
    ],
    [
      "765+j*3+s-i",
      "volta(j,s,i)"
    ],
    [
      "787+j*3+s",
      "volta(j,s,2)"
    ],
    [
      "777+j*3+s",
      "772+j*2+s"
    ],
    [
      "829+2*u+v",
      "836+2*u+v"
    ],
    [
      "812+j*2+u+v",
      "815+j*2+u+v"
    ],
    [
      "808+j*2+u+v",
      "811+j*2+u+v"
    ],
    [
      "807+v+u",
      "814+v+u"
    ],
    [
      "                r=n*.0875;",
      "                r=n*.0875;"
    ],
    [
      "                g=c(f,(x,y,0))",
      "                g=c(f,(x,y,0),drop=.078)"
    ],
    [
      "for k in range(4):\n                        g=c(f+k*2.32,(x,y,n*.1+h*k/4),struck=round(f+4+k*2.37),drop=.0)",
      "for k in range(4):\n                        g=c(f+k*2.32-1,(x,y,n*.1+h*k/4),struck=round(f+4+k*2.37),drop=.0)"
    ]
  ],
  "vidre": [
    [
      "from passio import *",
      "from passio import *\nfrom instants import lateral,volta,altell"
    ],
    [
      "def baymesh(sign,variant=0):",
      "def baymesh(sign,variant=0,subset=0):"
    ],
    [
      "    me.from_pydata(A['v'].tolist(),[],A['f'].tolist())",
      "    ind=A['m']<2 if subset==1 else A['m']>=2 if subset==2 else np.ones_like(A['m'],dtype=bool)\n    faces=A['f'][ind]\n    idx,tri=np.unique(faces,return_inverse=True)\n    me.from_pydata(A['v'][idx].tolist(),[],tri.reshape(-1,3).tolist())"
    ],
    [
      "me.polygons.foreach_set('material_index',A['m'])",
      "me.polygons.foreach_set('material_index',A['m'][ind])"
    ],
    [
      "A['uv'][A['f'].reshape(-1)]",
      "A['uv'][faces.reshape(-1)]"
    ],
    [
      "sign,index=0,begin=1):",
      "sign,index=0,begin=1,subset=0):"
    ],
    [
      "baymesh(sign,index%3)",
      "baymesh(sign,index%3,subset)"
    ],
    [
      "            f=732+round((4-j)*2.43)+s*3\n            a=1 if intro>=f else f\n            g=c(f,base,rot)\n            windowframe(g)\n            stained(WINDOWS,(base[0],y,1.621),rot,s,j,a)\n            g=c(f+17,base,rot)\n            upperwindow(g,s,s>0)\n",
      "            f=lateral(s,j)\n            a=1 if intro>=f+13 else f+13\n            g=c(f+10,base,rot)\n            windowframe(g,False)\n            g=c(altell(s,j),base,rot)\n            choir(g,depth=-6.791)\n            g.box((0.,-3.486,14.578),(7.5,6.626,.823),LIT)\n            point=(base[0],y,1.621)\n            if intro<840:\n                stained(WINDOWS,point,rot,s,j,a,1)\n                # Individual glazed lights are fitted later. For years there is\n                # daylight through the empty mullions and no coloured bounce.\n                stained(WINDOWS,point,rot,s,j,812+3*j+2*s,2)\n            else:stained(WINDOWS,point,rot,s,j,1,0)\n            g=c(745+j*3+2*s,base,rot)\n            upperwindow(g,s,s>0)\n"
    ],
    [
      "f=740+round((4-j)*2.37)+side*3",
      "f=lateral(side,j)"
    ],
    [
      "g=c(f+i*3,base,a)",
      "g=c(f+[2,7,11,38,42][i],base,a)"
    ],
    [
      "g=c(f+15,base,a)",
      "g=c(753+2*j+2*side,base,a)"
    ],
    [
      "patch(c,f+18,base,a",
      "patch(c,755+2*j+2*side,base,a"
    ],
    [
      "g=c(787+j*4+side,base,a)",
      "g=c(800+j*3+side,base,a)"
    ],
    [
      "g=c(f+23,base,a)",
      "g=c(volta(j,side,0)+1.,base,a)"
    ],
    [
      "g=c(785+j*3,base,a)",
      "g=c(volta(j,side,2)+3.,base,a)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preAA08")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
