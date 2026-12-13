"""Tapered planks, driven dogs, lashings and timber putlogs for the belfry works."""
from assembly import *
from bell import CASES,bellsize,lift
from envellit import oak
from cordage import strand_tones
def timber_floor(k,cat):
    from treball import labor
    name,rot,places,n,body,trim,smoke=CASES['N']
    _,x,y,h=places[k]
    rng=Random(81241+k*2217)
    steps=round((h-32.)/5.26)
    for j in range(steps):
        za=blend(32.,h,j/steps);ze=blend(32.,h,(j+1)/steps)
        rx,ry=bellsize('N',k,za);rx+=.791;ry+=.791
        a=round(lift('N',k,za))-5
        b=max(a+4,round(lift('N',k,min(ze+4.213,h)))+3)
        receive=k==0 and j==3
        if k==0 and j==4:a=424
        if k==0 and j==5:a=max(a,427)
        if j in (4,5) and k:a+=k%3-1
        if j>=steps-2:b=min(b,516-(3 if k in [1,3] else 1))
        origin=(x,y,za)
        levels=[]
        keep=[i for i,theta in enumerate(circle(12)) if not (k in (0,2) and cos(theta)>.52 or k in (1,3) and cos(theta)<-.52)]
        def angle(i):
            if receive and i==9:return 1.5*pi-.452
            return i*pi/6-pi/12
        tight=(k in (0,1) and j in (2,3,4,5,6))
        wood1=oak(2) if tight else 'Timber'
        wood2=oak(1,-1) if tight else 'Timber'
        knots=strand_tones() if tight else ['Rope']
        for t in range(2):
            zz=t*(ze-za)*.482
            pit=receive and t==1
            la=a+t
            # The collars used to get five frames ahead of the bedding, which at
            # the peak of a lift left transoms hanging two levels above the shaft.
            # Follow measured masonry height at each half lift. No deck goes over
            # the narrow landing until its load and fall are clear.
            if j>=4:
                la=max(la,round(lift('N',k,za+zz-1.861))-1)
                if t:la=max(la,levels[0]+1)
                if k==0 and j==4:la=max(la,424+t*2)
            levels.append(la)
            lb=max(la+5,b-t)
            if receive:lb=max(lb,430-t)
            if j>=steps-2:lb=min(lb,517-int(k in (1,3)))
            g=Geo(origin,rot)
            up=Geo(origin,rot)
            rig=Geo(origin,rot)
            boardsets=[Geo(origin,rot) for i in range(3)]
            railwork=Geo(origin,rot)
            upr={}
            def p(alpha,height=0.,d=0.):
                return (cos(alpha)*(rx+d),sin(alpha)*(ry+d),zz+height)
            def post(alpha,height=0.):
                return p(alpha,height,.43-.266*height/2.859)
            for i in keep:
                a0=angle(i);a1=angle(i+1)
                bay=pit and i in (8,9,10)
                plates=boardsets[((i+2*j+3*k)%12)//4]
                upr[i]=a0;upr[(i+1)%12]=a1
                # Radial support under each seam. The second brace passes into the open belfry.
                g.rod(p(a0,-.097,.558),p(a0,-.099,-1.571),.081,wood2,8,.076)
                g.rod(p(a0,-.172,.392),p(a0,-1.289,-1.141),.062,wood1,8)
                if (i+1)%12 not in keep:
                    g.rod(p(a1,-.104,.598),p(a1,-.102,-1.761),.088,wood2,8,.078)
                    g.rod(p(a1,-.174,.393),p(a1,-1.247,-1.141),.063,wood1,8)
                # Slightly warped, mismatched ends. At the apex skirt, follow the taper with each plank.
                width=1.594/6
                for n0 in range(6):
                    d=-1.081+n0*width
                    th=rng.uniform(.072,.095)
                    top=rng.uniform(.032,.046)
                    pl=oak(1,rng.choice([0,0,1,-1])) if tight and i in (8,9,10) else ('Formwork' if (i+j+n0)%5 else 'Timber')
                    limits=[d+.005,d+width-.006]
                    points=[]
                    for alpha,s in [(a0,1),(a1,-1)]:
                        shim=rng.uniform(.0007,.005)
                        eps=top+rng.uniform(-.004,.004)
                        points.append([p(alpha+s*shim,eps+h0,d0) for d0,h0 in ((limits[0],-th),(limits[1],-th),(limits[1],0),(limits[0],0))])
                    plates.strip(points,pl)
                    if tight:
                        for alpha,s in [(a0,1),(a1,-1)]:
                            q=p(alpha+s*.013,top+.002,d+.1+rng.uniform(.0,.07))
                            plates.cyl(q[0],q[1],q[2]-.009,q[2]+.009,.012,'Wrought',7,.014)
                        for l in range(3):
                            u=rng.uniform(.16,.8);v=rng.uniform(.014,.208)
                            aa=blend(a0,a1,u)
                            q0=V(p(a0+.004,top+.003,d+v))
                            q1=V(p(a1-.004,top+.003,d+v+.022))
                            plates.rod(q0.lerp(q1,u),q0.lerp(q1,u+rng.uniform(.016,.124)),.0026,rng.choice(['5e4234','ba9060','473a32']),4,.00086)
                if not(pit and i==9):
                    for z1 in ([1.032,.50] if i%2 and not bay else [1.019]):
                        lo=V(post(a0,z1));hi=V(post(a1,z1+.015*sin(i)))
                        npt=12 if tight else 5
                        dip=rng.uniform(.043,.099)
                        path=[lo.lerp(hi,t1/npt)-V((0,0,dip*sin(pi*t1/npt))) for t1 in range(npt+1)]
                        railwork.pipe(path,.0231 if tight else .031,rng.choice(knots),7)
                    if (i+j)%2 and not bay and not (receive and i==9):
                        railwork.rod(post(a0,.173),post(a1,2.365 if t==0 else 1.657),.047,wood1,7)
                if t==1 and i%4==j%4 and not bay:
                    plates.roughblock(*p((a0+a1)*.5,.29,-.418),.484,.402,.482,.02,CUT,.011,(a0+a1)*.5)
            for i,alpha in upr.items():
                # Spliced uprights reach down across the previous ledger. At the
                # taper, match its actual radius and angle, not the current floor.
                if j or t:
                    pz0=(ze-za)*(.482 if t else .518)
                    oldz=za if t else za-(ze-za)
                    rad=bellsize('N',k,oldz)
                    ang0=i*pi/6-pi/12
                    if k==0 and i==9 and ((j==3 and t) or (j==4 and t==0)):ang0=pi*1.5-.452
                    o1=((rad[0]+1.221)*cos(ang0),(rad[1]+1.221)*sin(ang0),zz-pz0-.16)
                    o2=post(alpha,.128)
                    rig.rod(o1,o2,.067,wood1,8,.059)
                    q=V(o1);qw=V(o2)
                    for u in (.091,.892):
                        v0=q.lerp(qw,u)
                        rig.hoop(*v0,.086,.023,'Rope',9,4)
                    # Independent low cross-brace to the masonry. It stays when the
                    # lower working floor is dismantled and releases with the starter.
                    vr=min(2.727,pz0*.993)
                    ri=bellsize('N',k,za+zz-vr)
                    seat=((ri[0]-.239)*cos(alpha),(ri[1]-.239)*sin(alpha),zz-vr)
                    rig.rod(seat,post(alpha,-.107),.071,wood2,7,.052)
                    rig.rod(seat,o1,.071,wood2,7,.059)
                    if t and i%4==1 or not t and i%4==2:
                        aa=alpha+pi/6
                        if (i+1)%12 in upr and not (receive and i in (8,9,10)):
                            rig.rod(o1,post(aa,-.166),.051,wood2,7,.044)
                z2=2.645 if t==0 else rng.uniform(1.442,2.281)
                if pit and i in (9,10):z2=1.209
                up.rod(post(alpha,-.331),post(alpha,z2),.066,wood1,9,.052)
                if tight:
                    # Wound directly around the line of the post. A diagonal redirects the running end.
                    for z1 in [.138,1.013]:
                        nturns=6 if z1<.6 else 4
                        knotpts=[]
                        for q in range(12*nturns+1):
                            u,v,z=post(alpha,z1+.0217*(q/12.-nturns*.5))
                            r=.078+.003*sin(q*.262)
                            knotpts.append((u+r*cos(pi*q/6),v+r*sin(pi*q/6),z))
                        railwork.pipe(knotpts,.012,rng.choice(knots),5)
                        railwork.rod(knotpts[0],knotpts[-1],.012,rng.choice(knots),5)
                else:
                    for ht in [.143,1.019]:
                        railwork.hoop(*post(alpha,ht),.069,.019,'Rope',9,5)
            # The transoms go in, the men plank out, then they lash the lines. Keep a clear bay
            # for the single load. The level above is planked only after the hook is retrieved.
            start=la-1
            rig.make('Peus drets i encaixos • %02d'%j,cat,start-1,lb+1)
            g.make('Travessers • %02d'%j,cat,start,lb+1)
            up.make('Muntants • %02d'%j,cat,start,lb)
            for num,obj0 in enumerate(boardsets):
                by=0 if receive else min(1,num)
                off=0 if receive else int(not num)
                obj0.make('Taulons • %02d · %d'%(j,num),cat,la+by,lb-off,bevel=.0038 if tight else 0)
            railwork.make('Cordes i nusos • %02d'%j,cat,la+1,lb)
        labor(cat,'N',k,j,x,y,rx,ry,rot,za,ze,max(levels)+1,lb-2,False)

