"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "pescant": [
    [
      "oak(3)",
      "oak(2,-1)"
    ],
    [
      "stage('Pont • carril central' if not k else 'Pont • extrem de la biga',g,lo,hi-(1 if side<0 and k else 0),",
      "stage('Pont • carril central' if not k else 'Pont • extrem de la biga',g,lo,hi-(1 if side<0 else 0),"
    ]
  ],
  "parvis": [
    [
      "    # Photographs from 1929 show a full-height headframe bridging the high pair.\n    c=Course('Cimbra entre els campanars',RIG)\n    for i in range(20):\n        za=36.121+i*3.413;zz=za+3.413\n        a=round(lift('N',1,za))-11\n        if za>=84:a=473+2*(i-14)\n        b=523-int((i+1)*.391)\n        g=c(a,(33.41,0,0),pi/2,struck=b,drop=.0)\n        w=3.323+max(0,za-60)*.034\n        for v in [-1.581,1.581]:\n            for u in (-w,-.119,w):\n                g.beam((u,v,za),(u,v,zz+.123),.212,.233,'Timber')\n                g.beam((u,v,zz-.242),(u,-v,zz-.241),.147,.171,'Timber')\n            g.beam((-w-.565,v,zz-.13),(w+.565,v,zz-.13),.197,.203,'Timber')\n            for j in range(2):\n                u=blend(-w,w,j*.5)\n                g.rod((u,v+.151,za+.033),(u+w,v+.151,zz-.19),.062,'Timber',6)\n                if i%2==1:g.rod((u+w,v+.151,za+.041),(u,v+.151,zz-.191),.056,'Timber',6)\n        if i%3==0 or i>=16:\n            for j in range(10):g.box((0,(j-4.5)*.331,zz+.022),(w*2+.386,.318,.157),'Formwork')\n        if i in (4,9,12,16,19):\n            for s in [-1,1]:\n                g.box((s*w,0,zz+.077),(2.867,3.579,.158),'Formwork')\n            t=round(lift('N',1,zz+14.)) if i<12 else 476 if i==12 else 496 if i==16 else 515\n            t=min(b,t,392) if i==4 else min(b,t)\n            if t>a+5 and i in (4,12,19):\n                derrick(RIG,33.43,.272,zz+.144,7.418,9.379,a+1,t,-1.376,1.291,False,23,za-22.819,zz+5.21,'Winch • overhead bridge')\n    c.build()",
      "    from pescant import spine\n    spine(RIG)"
    ]
  ],
  "bell": [
    [
      "(49.344,397),(50.103,410),(53.476,415),(60,424),(72,444)",
      "(49.344,397),(49.74,415.39),(50.87,418.84),(53.476,421.239),(60,428.314),(72,444)"
    ],
    [
      "(88,497),(96,505),(h,513)",
      "(88,494),(96,503),(h,511)"
    ],
    [
      "(87,498),(99,507),(h,514)",
      "(87,495),(99,505),(h,512)"
    ]
  ],
  "treball": [
    [
      "    rr=Random(556)\n    for level0",
      "    from pescant import moving,height\n    moving(BASTIDA)\n    rr=Random(556)\n    for level0"
    ],
    [
      "(48.78,393,417,17.806)",
      "(48.78,393,418,17.806)"
    ],
    [
      "(55.781,417,424,17.382)",
      "(55.781,418,424,17.382)"
    ],
    [
      "(75.891,446,458,12.016),(81.371,458,479,11.647),(86.864,479,492,10.78)",
      "(75.891,446,458,9.434),(81.371,458,479,9.432),(86.864,479,492,9.432)"
    ],
    [
      "(92.26,492,502,11.677),(97.781,502,509,11.105),(103.181,509,516,11.782)",
      "(92.26,492,502,9.432),(97.781,502,509,9.432),(103.181,509,514,9.432)"
    ],
    [
      "        g=Geo((33.52,0,level0),pi/2)\n        # The rails are carried on posts at both sides of the temporary central tower.\n        m='Timber'\n        r='Rope';z=5.123\n        if width>13.1:\n            sup=[-15.916,-11.443,-6.981,-3.191,3.191,6.981,11.443,15.916]\n        else:sup=[-8.83,-5.68,-3.4,3.4,5.68,8.83]\n        sections=int(round(width/.987))\n        dx=width*2./sections\n        for j in range(2):\n            y=(j-.5)*3.017\n            for x in sup:\n                g.beam((x,y,-.414),(x,y,z+.216),.185,.196,m)\n                g.beam((x,y,z-.213),(x,-y,z-.207),.167,.213,m)\n                g.beam((x,y,.815),(x,-y,.814),.133,.229,m)\n                for s in (-1,1):\n                    g.rod((x,y,z-1.738),(x+s*.987,y,z-.024),.078,m,7)\n                g.rod((x,y,.948),(x,y*.2,z-.35),.062,m,7)\n            for za in [.13,z,z+.481]:\n                g.beam((-width,y,za),(width,y,za),.18,.231,'Wrought' if za>z else m)\n            for i in range(sections):\n                x=-width+i*dx;v=rr.uniform(-.06,.061)\n                g.beam((x,y,z+.019),(x+dx,y,z+.484),.117,.141,m)\n                g.beam((x,y,z+.477),(x+dx,y,z),.107,.141,m)\n                g.rod((x,y,z+.056),(x,-y,z+.061),.088,m,7)\n                if i%3==0:\n                    g.rod((x,y,-.04),(x+dx,y,4.726),.027,'Cable',5)\n            for dy in [-.281,.0,.281]:\n                g.box((.0,y+dy,.281),(width*2+.088,.274,.124),'Formwork')\n            # Lean over only the central gap, leaving both working faces open.\n            for x in [-3.,3.]:\n                for i in range(3):\n                    g.rod((x,y,.248+.332*i),(-x,y,.248+.332*i),.026,r,5)\n            g.rod((-width,y,.199),(-width,y,z+.618),.139,m,6)\n            g.rod((width,y,.212),(width,y,z+.511),.133,m,6)\n        for side in [-1,1]:\n            for i in range(7):\n                x=side*(.144+i*.286)\n                g.box((x,0,.271),(.272,3.263,.135),'Formwork')\n        g.make('Grua de pont • travessers',BASTIDA,a,b)\n",
      "        # The traveller, slings and banksmen stay together through the rise.\n        m='Timber';r='Rope';z=5.123\n        rider=empty('Cota de maniobra',BASTIDA)\n        anim(rider,'location',[(f,(0,0,height(f)-level0)) for f in range(a-2,b+2)])\n"
    ],
    [
      "carriage=empty('Galera • rail',BASTIDA)",
      "carriage=empty('Galera • rail',BASTIDA);carriage.parent=rider"
    ],
    [
      "ys=-width*.829;yf=-width*.236",
      "ys=-width*.813;yf=-width*.364"
    ],
    [
      "start=level0*.721 if a%3 else 13.457",
      "start=min(level0*.257,(b-a)*1.01) if a%3 else 9.378"
    ],
    [
      ".639+start*(1.-ease((t+.105)/.592))+2.926*ease((t-.754)*4.1)",
      ".778+start*(1.-ease((t+.033)/.616))+2.917*ease((t-.687)*3.209)"
    ],
    [
      "rr.uniform(1.618,1.779),a+1,b,13)",
      "rr.uniform(1.618,1.779),a+1,b,13,parent=rider)"
    ],
    [
      "transit(CREW,start,end,a+1,b,VEST,1.721,'walk',period=9,cap='515044')",
      "transit(CREW,start,end,a+1,b,VEST,1.721,'walk',period=9,cap='515044',parent=rider)"
    ],
    [
      "(40.864,-.054,.749),pi/2,9.223,52.542,472,513,524,",
      "(40.864,-.054,.749),pi/2,9.223,52.542,472,511,522,"
    ]
  ],
  "andami": [
    [
      "if k==0 and j==4:a=418",
      "if k==0 and j==4:a=416"
    ],
    [
      "if k==0 and j==5:a=max(a,420)",
      "if k==0 and j==5:a=max(a,420)\n        if j in (4,5) and k:a+=k%3-1\n        if j>=steps-2:b=min(b,516-(3 if k in [1,3] else 1))"
    ]
  ],
  "machina": [
    [
      "[397,44.293,-20.143,48.671,38.627,-15.42,49.814,40.759]",
      "[397,44.378,-20.663,48.822,38.553,-15.471,50.168,39.859]"
    ],
    [
      "[402,45.577,-20.642,50.786,38.236,-15.431,51.306,44.013]",
      "[402,45.154,-21.224,50.969,38.184,-15.37,51.146,46.886]"
    ],
    [
      "[409,47.249,-20.829,52.012,37.267,-15.211,50.654,43.188]",
      "[409,46.528,-22.197,52.145,37.462,-15.307,50.725,46.275]"
    ],
    [
      "[415,49.115,-23.484,53.75,36.577,-14.627,52.364,41.656]",
      "[415,47.993,-23.864,53.552,36.74,-14.747,51.829,42.041]"
    ],
    [
      "[511,184.293,61.415,116.13,18.613,1.723,48.861,24.173]",
      "[511,190.293,68.415,116.13,18.613,1.723,47.461,24.173],\n     [521,218.256,92.176,125.012,12.193,4.168,36.771,24.517]"
    ],
    [
      "[526,224.283,97.135,127.18,11.119,4.887,35.402,24.572]",
      "[526,221.94,95.68,126.053,11.25,4.571,35.739,24.636]"
    ]
  ],
  "nadal": [
    [
      "NaixementZ",
      "NaixementAA"
    ],
    [
      "(526,0,-9.86,12.63,6.394,'ffb97a',1.324,.302)",
      "(521,0,-17.22,14.785,5.669,'ffca93',1.447,.348),\n (526,0,-16.25,14.029,5.592,'ffc48f',1.383,.352)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preAA05")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
