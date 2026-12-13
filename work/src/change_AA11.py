"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "roser": [
    [
      "def rosette(g,x,y,z,r,window=True):",
      "def rosette(g,x,y,z,r,window=True,make=None):"
    ],
    [
      "        u=x+s*r*.926",
      "        if make:g=make(i,s)\n        u=x+s*r*.926"
    ],
    [
      "    g.rod((x-r*1.726,",
      "    if make:g=make(0,-1)\n    g.rod((x-r*1.726,"
    ],
    [
      "            for i in range(29):\n                z=i*.331\n                g=c(a+.61*i,base,rot,drop=.061)\n                # Marry successive ashlars into a coursed wall. Clearances between the beds are 7 mm.\n                if i%5==0:g.box((xx,-d+4.217,z+.819),(w,7.63,1.666),NAT)\n                count=rng.randint(3,5)\n                u=xx-w*.5\n                for j in range(count):\n                    nx=(xx+w/2 if j==count-1 else xx-w*.5+w*(j+1)/count+rng.uniform(-.20,.20))\n                    g.roughblock((nx+u)*.5,-d+.221+rng.uniform(-.017,.022),z+.164,nx-u-.006,.472,.324,.011,rng.choice(mc),.008)\n                    u=nx\n",
      "            h0=6.803 if k else 6.685\n            rlight=1.011 if k else .876\n            front=-d-.079\n            # Set back the rubble core. The dressed stones return into each reveal\n            # throughout the lift. There is never a filled-in hole at sill level.\n            for i in range(29):\n                z=i*.331\n                g=c(a+.61*i,base,rot,drop=.061)\n                if i%4==0:g.box((xx,-d+4.612,z+.631),(w,6.744,1.346),NAT)\n                openbay=bool(k and 6<=i<=15)\n                if openbay:gap=1.667\n                elif i>=18 and z<h0+rlight*2.84:\n                    gap=rlight*(1.739 if z<=h0+.407*rlight else max(.241,1.749-(z-h0-.407*rlight)*1.038/rlight))\n                    if z>h0+rlight*1.475:gap=rlight*max(.223,.769-(z-h0-rlight*1.614)*.482/rlight)\n                    if i==18:gap*=.917\n                else:gap=0.\n                spans=[(-w/2,-gap),(gap,w/2)] if gap else [(-w/2,w/2)]\n                for u0,u1 in spans:\n                    count=max(1,round((u1-u0)/rng.uniform(.833,1.381)))\n                    u=xx+u0\n                    g.box((xx+.5*(u0+u1),-d+.952,z+.166),(u1-u0,1.016,.334),rng.choice(mc))\n                    for j in range(count):\n                        nx=(xx+u1 if j==count-1 else xx+u0+(u1-u0)*(j+1)/count+rng.uniform(-.11,.102))\n                        g.roughblock((nx+u)*.5,-d+.221+rng.uniform(-.017,.022),z+.164,nx-u-.006,.472,.324,.011,rng.choice(mc),.008)\n                        u=nx\n                    if gap:\n                        sign=1. if u0>0 else -1.\n                        g.box((xx+sign*(gap+.089),-d+.301,z+.163),(.198,.718,.323),rng.choice(mc))\n                if gap:\n                    g.box((xx,-d+1.127,z+.163),(2*gap+.132,.106,.343),'Recess')\n                if i==5 and k:g.box((xx,-d+.288,z+.271),(3.565,1.261,.246),NAT)\n                if i==15 and k:\n                    for j in range(11):\n                        u=(j-5)*.33\n                        g.roughblock(xx+u,-d+.413,5.181,.324,1.182,.371,.011,rng.choice(mc),.004)\n                if k and openbay:\n                    for sn in (-1.,1.):\n                        g.roughblock(xx+sn*1.852,front+.087,z+.164,.398,.49,.324,.029,rng.choice(mc),.007)\n                        g.cyl(xx+sn*1.658,front+.027,z,z+.327,.079,CUT,9)\n                        g.cyl(xx+sn*1.597,front+.106,z,z+.327,.064,NAT,8)\n            # Two removable shoring frames, strips of sawn centering and cross-pieces.\n            for i in [0,1]:\n                if not k and not i:continue\n                h=[5.006,5.957][i]\n                z=[2.007,5.296 if k else 3.12][i]\n                g=c(a+4.371+i*6.471,base,rot,struck=round(a+12.317+6.431*i),drop=0)\n                for u in (-1.392,-.406,.427,1.327):\n                    g.box((xx+u,-d+.097,(z+h)/2),(.117,.213,h-z),'Timber')\n                g.beam((xx-1.486,-d-.078,z+.186),(xx+1.451,-d-.078,h-.093),.112,.144,'Formwork')\n                g.beam((xx+1.489,-d-.067,z+.183),(xx-1.472,-d-.067,h-.097),.112,.146,'Timber')\n                for yy in [-.049,.191,.415]:g.box((xx,-d+yy,h-.055),(3.373,.237,.11),'Formwork')\n"
    ],
    [
      "rosette(g,xx,front,6.803 if k else 6.685,1.011 if k else .876,k>0)",
      "rosette(g,xx,front,h0,rlight,k>0,lambda i,s:c(a+(17.015 if i else 13.991+.827*(s+1)),base,rot,drop=.093))\n            # The lower moulding comes first. The three trefoils follow as separate stones.\n            g=c(a+11.046,base,rot,drop=.092)"
    ],
    [
      "                # Sills and shuttered doors, closed timber initially, then patterned glass or iron.\n                for s in [-1,1]:\n                    for j in range(9):\n                        g.roughblock(xx+s*w*.412,front-.048,2.208+.379*j,.374,.29,.372,.021,rng.choice([REL,NAT,EARLY]),.007)\n                for z in [2.114,5.061]:\n                    g.box((xx,front-.037,z),(w*.759,.241,.221),NAT)\n                g.box((xx,front-.008,3.561),(w*.733,.136,2.903),'Recess')\n                if k==1:\n                    gr=c(a+21.031,base,rot,struck=596)\n                    for j in range(22):\n                        gr.box((xx+(j-10.5)*.146,front-.097,3.523),(.14,.056,2.684+rng.uniform(-.04,.01)),'Timber')\n                g=c(max(596,a+21.131),base,rot)\n                g.box((xx,front-.101,3.545),(w*.71,.068,2.782),'Glass')\n                for j in range(4):\n                    g.box((xx+(j-1.5)*1.057,front-.146,3.596),(.064,.081,2.825),'Wrought')\n                for j in [0,1]:g.box((xx,front-.153,3.118+j*.928),(3.266,.069,.053),'Wrought')\n",
      "                # Initially shuttered. Recess both the vertical boards and the later fixed glass.\n                for z in [2.066,5.178]:\n                    g=c(a+(4.104 if z<3. else 9.93),base,rot,drop=.046)\n                    g.box((xx,front+.036,z),(w*.759,.403,.211),NAT)\n                    g.box((xx,front+.078,z+.096),(w*.824,.582,.078),REL)\n                if k==1:\n                    from envellit import oak\n                    stain=[oak(2,0),oak(2,1),'Timber','624b36','544532','67513a']\n                    for j in range(22):\n                        gr=c(a+11.372+2.211*(j//11)+j%11*.063,base,rot,struck=596,drop=.027)\n                        u=xx+(j-10.5)*.149\n                        gr.box((u,front+.367+rng.uniform(-.009,.017),3.571),(.143,.087,2.946+rng.uniform(-.04,.01)),rng.choice(stain))\n                        for z1 in (2.381,3.629,4.809):\n                            gr.rod((u,front+.286,z1),(u,front+.359,z1),.016,'Wrought',7)\n                    for sg in [-1.,1.]:\n                        gr=c(a+12.074+(sg+1),base,rot,struck=596,drop=.003)\n                        for z1 in (2.381,3.629,4.809):\n                            gr.box((xx+sg*.821,front+.314,z1),(1.608,.049,.106),'Wrought' if z1>3.9 else '55402e')\n                        gr.beam((xx+sg*1.538,front+.429,2.327),(xx+sg*.043,front+.436,4.792),.133,.129,'Formwork')\n                        gr.box((xx+sg*.069,front+.295,3.564),(.122,.104,2.978),'59402b')\n                        gr.rod((xx+sg*.148,front+.316,3.298),(xx+sg*.148,front+.183,3.298),.042,'Wrought',9)\n                        gr.hoop(xx+sg*.148,front+.164,3.298,.086,.014,'Wrought',16,6)\n                g=c(max(596,a+21.131),base,rot)\n                g.box((xx,front+.522,3.545),(w*.738,.155,2.892),'Glass')\n                for j in range(5):\n                    g.box((xx+(j-2)*.81,front+.412,3.596),(.062,.09,2.896),'Wrought')\n                for j in [0,1]:g.box((xx,front+.403,3.118+j*.928),(3.266,.083,.053),'Wrought')\n"
    ],
    [
      "            g=c(a+22.193,base,rot)\n            for s in [-1,1]:",
      "            for s in [-1,1]:\n                g=c(a+20.723+.878*s,base,rot,drop=.158)"
    ],
    [
      "            g.prism([(xx-.243",
      "            g=c(a+22.307,base,rot,drop=.081)\n            g.prism([(xx-.243"
    ]
  ],
  "pescant": [
    [
      "[(-w,w,381,515),(-12.58,-w,381,452),(w,12.519,381,455),(-17.714,-12.58,381,445),(12.519,17.688,381,448)]",
      "[(-3.214,3.214,376,515),(-w,-3.214,377,513),(3.214,w,378,514),(-12.58,-w,379,452),(w,12.519,380,455),(-17.714,-12.58,381,445),(12.519,17.688,382,448)]"
    ],
    [
      "posts=[u if u<0 else v,(u+v)*.5] if k>2 else [u if u<0 else v]",
      "posts=[u if u<0 else v,(u+v)*.5] if k>2 else ([-8.571,-5.847] if k==1 else [5.847,8.571])"
    ],
    [
      "else:posts=[-8.571,-5.847,-3.112,3.112,5.847,8.571]",
      "else:posts=[-3.112,3.112]"
    ],
    [
      "g,lo,hi-(1 if side<0 else 0),.376 if k else 0)",
      "g,lo+int(side>0),hi-(1 if side<0 else 0),.327 if k else .081)"
    ]
  ],
  "portview": [
    [
      "for j,(f,p,q,L) in enumerate(paths):",
      "paths.extend([(546,(56.,-15.,86.),(33.52,-14.91,86.),21.),(547,(48.,-16.,97.),(33.52,-14.91,95.313),25.),(548,(69.,-12.,84.),(33.52,-14.91,84.),24.),(549,(54.,-26.,9.),(39.,-22.86,6.3),26.),(550,(72.,-7.,44.),(35,0.,47.9),28.5)])\nfor j,(f,p,q,L) in enumerate(paths):"
    ],
    [
      "finish('PortY'",
      "finish('PortAC'"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preAA11")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
