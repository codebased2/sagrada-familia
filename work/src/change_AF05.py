"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "andami": [
    [
      "        if k==0 and j==4:a=418",
      "        if k==0 and j==4:a=419"
    ],
    [
      "        if k==0 and j==5:a=max(a,420)",
      "        if k==0 and j==5:a=max(a,423)"
    ],
    [
      "        origin=(x,y,za)",
      "        origin=(x,y,za)\n        levels=[]"
    ],
    [
      "            la=a+t;lb=max(la+4,b-t)",
      "            la=a+t\n            # The collars used to get five frames ahead of the bedding, which at\n            # the peak of a lift left transoms hanging two levels above the shaft.\n            # Follow measured masonry height at each half lift. No deck goes over\n            # the narrow landing until its load and fall are clear.\n            if j>=4:\n                la=max(la,round(lift('N',k,za+zz-1.861))-1)\n                if t:la=max(la,levels[0]+1)\n                if k==0 and j==4:la=max(la,419+t*2)\n            levels.append(la)\n            lb=max(la+5,b-t)\n            if receive:lb=max(lb,426-t)\n            if j>=steps-2:lb=min(lb,517-int(k in (1,3)))"
    ],
    [
      "            plates=Geo(origin,rot)",
      "            rig=Geo(origin,rot)\n            boardsets=[Geo(origin,rot) for i in range(3)]"
    ],
    [
      "                bay=pit and i in (8,9,10)",
      "                bay=pit and i in (8,9,10)\n                plates=boardsets[((i+2*j+3*k)%12)//4]"
    ],
    [
      "                z2=2.645 if t==0 else rng.uniform(1.442,2.281)",
      "                # Spliced uprights reach down across the previous ledger. At the\n                # taper, match its actual radius and angle, not the current floor.\n                if j or t:\n                    pz0=(ze-za)*(.482 if t else .518)\n                    oldz=za if t else za-(ze-za)\n                    rad=bellsize('N',k,oldz)\n                    ang0=i*pi/6-pi/12\n                    if k==0 and i==9 and ((j==3 and t) or (j==4 and t==0)):ang0=pi*1.5-.452\n                    o1=((rad[0]+1.221)*cos(ang0),(rad[1]+1.221)*sin(ang0),zz-pz0-.16)\n                    o2=post(alpha,.128)\n                    rig.rod(o1,o2,.067,wood1,8,.059)\n                    q=V(o1);qw=V(o2)\n                    for u in (.091,.892):\n                        v0=q.lerp(qw,u)\n                        rig.hoop(*v0,.086,.023,'Rope',9,4)\n                    # Independent low cross-brace to the masonry. It stays when the\n                    # lower working floor is dismantled and releases with the starter.\n                    vr=min(2.727,pz0*.993)\n                    ri=bellsize('N',k,za+zz-vr)\n                    seat=((ri[0]-.239)*cos(alpha),(ri[1]-.239)*sin(alpha),zz-vr)\n                    rig.rod(seat,post(alpha,-.107),.071,wood2,7,.052)\n                    rig.rod(seat,o1,.071,wood2,7,.059)\n                    if t and i%4==1 or not t and i%4==2:\n                        aa=alpha+pi/6\n                        if (i+1)%12 in upr and not (receive and i in (8,9,10)):\n                            rig.rod(o1,post(aa,-.166),.051,wood2,7,.044)\n                z2=2.645 if t==0 else rng.uniform(1.442,2.281)"
    ],
    [
      "            start=416 if k==0 and j==4 else la-2\n            g.make('Travessers • %02d'%j,cat,start,lb+1)\n            up.make('Muntants • %02d'%j,cat,max(la-1,start),lb+1)\n            plates.make('Taulons • %02d'%j,cat,la,lb,bevel=.0038 if tight else 0)\n            railwork.make('Cordes i nusos • %02d'%j,cat,la+1,lb)\n        labor(cat,'N',k,j,x,y,rx,ry,rot,za,ze,a+1,b-1,False)",
      "            start=la-1\n            rig.make('Peus drets i encaixos • %02d'%j,cat,start-1,lb+1)\n            g.make('Travessers • %02d'%j,cat,start,lb+1)\n            up.make('Muntants • %02d'%j,cat,start,lb)\n            for num,obj0 in enumerate(boardsets):\n                by=0 if receive else min(1,num)\n                off=0 if receive else int(not num)\n                obj0.make('Taulons • %02d · %d'%(j,num),cat,la+by,lb-off,bevel=.0038 if tight else 0)\n            railwork.make('Cordes i nusos • %02d'%j,cat,la+1,lb)\n        labor(cat,'N',k,j,x,y,rx,ry,rot,za,ze,max(levels)+1,lb-1,False)"
    ]
  ],
  "llevant": [
    [
      "    g.make('Bigues en volada',cat,394,417,bevel=.005)",
      "    from pescant import height\n    boom=g.make('Bigues en volada',cat,394,427,bevel=.005)\n    anim(boom,'location',[(f,(0.,0.,height(f)-48.78)) for f in range(393,429)])"
    ],
    [
      "cat,393,417",
      "cat,393,427"
    ],
    [
      "cat,393,421,bevel=.003",
      "cat,393,425,bevel=.003"
    ],
    [
      "cat,393,421,parent=tray",
      "cat,393,424,parent=tray"
    ],
    [
      "    for f in range(392,423):",
      "    for f in range(392,429):\n        fixed=54.049+height(f)-48.78"
    ],
    [
      "(392,-8.3),(395,-4.819),(396,-3.097),(397,-1.851),(398,-.867),(399,-.054),(400,.639),(401,.981),(402,1.196),(403,1.224)",
      "(392,-2.376),(395,-1.048),(396,-.674),(397,-.392),(398,-.057),(399,.257),(400,.548),(401,.812),(402,1.036),(403,1.137)"
    ],
    [
      "        if f>414:x+=.492*ease((f-414)/3)",
      "        if f>414:x+=1.604*ease((f-414)/5)"
    ],
    [
      "        z=deck+a+1.884+release",
      "        z=deck+a+1.884+release+max(0.,fixed-54.049)*ease((f-415)/4.)+.883*ease((f-417.)/4)"
    ],
    [
      "1.758,391,418,392,26,cap='564236',costume=1)",
      "1.758,391,424,392,26,cap='564236',costume=1)\n    anim(ob,'location',[(416,(37.718,-15.927,deck+.001)),(418,(37.66,-16.111,deck+.016)),(419,(37.582,-16.204,deck+.034)),(421,(37.443,-16.629,deck+.021)),(423,(37.327,-16.882,deck+.023))])\n    anim(ob,'rotation_euler',[(416,pi),(419,2.765),(423,2.223)],index=2)"
    ],
    [
      "1.665,390,417,392,21",
      "1.665,390,421,392,24"
    ],
    [
      "ob,a,392,21,390,417",
      "ob,a,392,24,390,421"
    ],
    [
      "cat,390,421)",
      "cat,390,426)"
    ]
  ],
  "pescant": [
    [
      "cat,394,417)",
      "cat,394,426)"
    ]
  ],
  "treball": [
    [
      "            player(CREW,p,x1*2.081,'guide' if x1==1 else 'tend',SAPPER if x1==1 else VEST,rr.uniform(1.618,1.779),a+1,b,13,parent=rider)",
      "            from performance import play\n            if x1==1:\n                person,_=play(CREW,p,1.87,'csightcycle',rr.uniform(1.622,1.792),a,b,a-3,14,True,cap='675946',parent=rider,costume=4)\n                anim(person,'location',[(a,tuple(p)),(a+(b-a)*.37,(32.046,-.923,level0+.339)),(b-1,(32.442,-1.227,level0+.34))])\n                anim(person,'rotation_euler',[(a,1.77),(a+.487*(b-a),.949),(b,2.321)],index=2)\n            elif b-a>7:\n                person,_=play(CREW,(32.294,.551,level0+.338),.267,'cduckcycle',rr.uniform(1.653,1.752),a+2,b,a+1,15,True,cap='635041',parent=rider,costume=3)\n                g=Geo();g.box((32.447,.119,level0+.471),(.467,.41,.262),'Formwork')\n                g.cyl(32.327,.114,level0+.622,level0+.954,.137,'Timber',7,.113)\n                g.make('Falca • corretgera',CREW,a,b,parent=rider)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preAF05")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
