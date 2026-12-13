"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "treball": [
    [
      "    moving(BASTIDA)",
      "    moving(BASTIDA)\n    from lliurament import fall\n    fall(BASTIDA,CREW)"
    ],
    [
      "        carriage=empty('Galera • rail',BASTIDA);carriage.parent=rider\n        x0=36.95 if b<440 else 36.006 if b<478 else 35.414\n        ys=-width*.813;yf=-width*.364\n        if a%2==0:ys*=.641\n        if a==393:ys,yf=-16.166,-13.971\n        elif a%3==0:ys,yf=-ys,-yf\n        anim(carriage,'location',[(a-1,(x0,ys,level0+z)),(a+(b-a)*.428,(x0,ys,level0+z)),(b-1,(x0,yf,level0+z))],'BEZIER')\n        g=Geo()\n        for side in [-1,1]:\n            g.box((-1.435,side*.446,.395),(6.366,.168,.161),m)\n            for x in [33.52-x0-1.507,33.52-x0+1.508]:\n                g.rod((x-.169,.446*side,.673),(x+.183,.446*side,.673),.159,'Wrought',12)\n            g.rod((1.641,.115*side,.394),(1.672,-.097*side,-.092),.042,'Wrought',6)\n        g.rod((1.639,-.19,.067),(1.639,.19,.067),.164,'Wrought',12)\n        g.rod((-.712,0,.519),(1.639,0,.221),.028,r,5)\n        g.rod((-3.925,0,.472),(-3.74,0,1.449),.077,m,7)\n        g.rod((-3.74,0,1.424),(1.639,0,.369),.023,r,5)\n        g.make('Corriola',BASTIDA,a,b,parent=carriage)\n        g=Geo()\n        for s in [-1,1]:g.rod((1.644+.106*s,0,0),(1.644+.057*s,0,-1.),.019,r,6)\n        line=g.make('Cordes • doble',BASTIDA,a,b,parent=carriage)\n        g=Geo()\n        g.rod((0,-.114,0),(0,.112,0),.107,'Wrought',12)\n        g.rod((0,0,0),(0,0,-.252),.037,'Wrought',7)\n        for s in [-1,1]:\n            for t in (-1,1):\n                g.rod((0,0,-.217),(.367*s,.466*t,-1.19),.023,r,7)\n            g.box((s*.354,0,-1.211),(.117,1.114,.103),'Timber')\n            g.roughblock(s*.254,0,-.891,.481,.932,.523,.047,rr.choice([REL,EARLY,CUT]),.038,-.005*s)\n        load=g.make('Adovelles • elevació',BASTIDA,a,b,parent=carriage)\n        loc=[];length=[];rot=[]\n        for f in range(a-1,b+2):\n            t=(f-a)/(b-a-1)\n            start=min(level0*.257,(b-a)*1.01) if a%3 else 9.378\n            lineheight=.778+start*(1.-ease((t+.033)/.616))+2.917*ease((t-.687)*3.209)\n            if a==393:lineheight=prop(f,[(392,15.8),(395,9.66),(397,4.2),(398,2.646),(399,1.637),(400,1.451),(401,1.95),(402,2.481),(403,2.518)])\n            length.append((f,lineheight))\n            loc.append((f,(1.644,.0,-lineheight)))\n            rot.append((f,(-.044*sin(6.27*t),.071*cos(6.19*t),.529*sin(t*4.35)+.074*sin(13*t))))\n        anim(load,'location',loc);anim(load,'rotation_euler',rot);anim(line,'scale',length,index=2)\n",
      "        if a<418:\n            carriage=empty('Galera • rail',BASTIDA);carriage.parent=rider\n            x0=36.95 if b<440 else 36.006 if b<478 else 35.414\n            ys=-width*.813;yf=-width*.364\n            if a%2==0:ys*=.641\n            if a==393:ys,yf=-16.166,-13.971\n            elif a%3==0:ys,yf=-ys,-yf\n            anim(carriage,'location',[(a-1,(x0,ys,level0+z)),(a+(b-a)*.428,(x0,ys,level0+z)),(b-1,(x0,yf,level0+z))],'BEZIER')\n            g=Geo()\n            for side in [-1,1]:\n                g.box((-1.435,side*.446,.395),(6.366,.168,.161),m)\n                for x in [33.52-x0-1.507,33.52-x0+1.508]:\n                    g.rod((x-.169,.446*side,.673),(x+.183,.446*side,.673),.159,'Wrought',12)\n                g.rod((1.641,.115*side,.394),(1.672,-.097*side,-.092),.042,'Wrought',6)\n            g.rod((1.639,-.19,.067),(1.639,.19,.067),.164,'Wrought',12)\n            g.rod((-.712,0,.519),(1.639,0,.221),.028,r,5)\n            g.rod((-3.925,0,.472),(-3.74,0,1.449),.077,m,7)\n            g.rod((-3.74,0,1.424),(1.639,0,.369),.023,r,5)\n            g.make('Corriola',BASTIDA,a,b,parent=carriage)\n            g=Geo()\n            for s in [-1,1]:g.rod((1.644+.106*s,0,0),(1.644+.057*s,0,-1.),.019,r,6)\n            line=g.make('Cordes • doble',BASTIDA,a,b,parent=carriage)\n            g=Geo()\n            g.rod((0,-.114,0),(0,.112,0),.107,'Wrought',12)\n            g.rod((0,0,0),(0,0,-.252),.037,'Wrought',7)\n            for s in [-1,1]:\n                for t in (-1,1):\n                    g.rod((0,0,-.217),(.367*s,.466*t,-1.19),.023,r,7)\n                g.box((s*.354,0,-1.211),(.117,1.114,.103),'Timber')\n                g.roughblock(s*.254,0,-.891,.481,.932,.523,.047,rr.choice([REL,EARLY,CUT]),.038,-.005*s)\n            load=g.make('Adovelles • elevació',BASTIDA,a,b,parent=carriage)\n            loc=[];length=[];rot=[]\n            for f in range(a-1,b+2):\n                t=(f-a)/(b-a-1)\n                start=min(level0*.257,(b-a)*1.01) if a%3 else 9.378\n                lineheight=.778+start*(1.-ease((t+.033)/.616))+2.917*ease((t-.687)*3.209)\n                if a==393:lineheight=prop(f,[(392,15.8),(395,9.66),(397,4.2),(398,2.646),(399,1.637),(400,1.451),(401,1.95),(402,2.481),(403,2.518)])\n                length.append((f,lineheight))\n                loc.append((f,(1.644,.0,-lineheight)))\n                rot.append((f,(-.044*sin(6.27*t),.071*cos(6.19*t),.529*sin(t*4.35)+.074*sin(13*t))))\n            anim(load,'location',loc);anim(load,'rotation_euler',rot);anim(line,'scale',length,index=2)\n"
    ]
  ],
  "andami": [
    [
      "j==4:a=419",
      "j==4:a=424"
    ],
    [
      "419+t*2",
      "424+t*2"
    ],
    [
      "max(a,423)",
      "max(a,427)"
    ]
  ],
  "bastir": [
    [
      "    finish=min(to,begin",
      "    if era==\"historic\" and begin>496:begin=496+round((begin-496)*.417)+source.choice([-2,-1,0])\n    finish=min(to if era!=\"historic\" else 512,begin"
    ],
    [
      "                # Render the built",
      "                if r<240 and floors and length>3.35:\n                    # Material brought up to be worked on this course, inboard of the parapet.\n                    if i%3!=1:\n                        x2=length*(.318+.071*(i%4))\n                        for row in range(2):\n                            for w in range(3+(i+phase)%3):\n                                g.box((x2+.031*sin(w+i+row),-sign*(.564+row*.274),floors*dz-.023+w*.081),(min(3.2,.439*length),.259,.081),plank)\n                    if i%2==1:\n                        for j in range(2):\n                            g.box((length*.772,-sign*(.74+j*.56),floors*dz+.115),(.88,.544,.348),brick)\n                        g.box((length*.772,-sign*.993,floors*dz+.384),(.72,.915,.193),band)\n                # Render the built"
    ]
  ],
  "pescant": [
    [
      "    stage('Capçal i tirants',g,419,514)",
      "    stage('Capçal i tirants',g,419,514)\n    for s,b in [(-1.,444),(1.,447)]:\n        g=Geo()\n        for y in [-1.506,1.506]:\n            g.rod((.352,1.514,7.724),(15.806*s,y,5.289),.034,'Cable',6)\n            g.rod((15.806*s,y,5.064),(15.806*s,y,5.342),.078,iron,7)\n        stage('Contratirants de volada',g,419,b)"
    ]
  ],
  "nadal": [
    [
      "'NaixementAHS' if 'void' in args else 'NaixementAH'",
      "'NaixementAJS' if 'void' in args else 'NaixementAJ'"
    ],
    [
      "(270,4.387),(279,4.728),(299,5.581),(325,6.174)",
      "(270,3.854),(279,2.421),(299,3.15),(325,5.572)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preAL05")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
