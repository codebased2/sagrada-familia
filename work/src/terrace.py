"""Retaining wall and drainage gallery around the crypt. Survey plate W139648442."""
from dressing import *
def terrace():
    cat='03 • 1883 — 1889/06   Contenció i desguàs'
    rng=Random(407)
    c=Course('Curtain around the apse',cat,frame=70,finish=188)
    y0=Y0
    for k in range(12):
        a=(k+.5)*pi/12.;p=aps_xy(22.972,a-pi/24,0);q=aps_xy(22.972,a+pi/24,0)
        center,rot,L=along(p,q)
        start=42+abs(k-6)*2.68
        for j in range(21):
            h=.464;z=-9.994+j*h
            g=c(start+1.124*j,center,rot,drop=.049)
            slurry(g,0,.126,z+.227,L+.162,1.236,h,None,.021,1.56)
            if j in [6,13,18,20]:slurry(g,0,.872,z+.22,L+.034,.274,h*.536,CUT,.009,1.83)
            else:
                for sign in (-1,1):
                    if j%3==1 and sign==1:continue
                    g.roughblock(sign*(L*.461-.17),.848,z+.246,.419,.596,.46,.015,EARLY,.014)
            if k%2==0:
                front(g,p,a-pi/24)
                if j%2==0:
                    for s in (-1,1):g.roughblock(.44*s,.889,z+.232,.557,.461,.464,.021,DARK,.009)
                else:g.roughblock(0,.856,z+.225,1.052,.478,.449,.028,REL,.014)
        g=c(start+24,center,rot,drop=.058)
        slurry(g,0.,.144,-.116,L+.176,1.776,.276,CUT,.009,1.557)
        g.box((0,-1.775,-.426),(L+1.337,3.756,.712),'Loam')
        for x in (-L*.399,L*.399):
            g.cyl(x,.753,-9.773,-.55,.209,CUT,12)
            turned(g,x,.753,-1.28,[(0,.224),(.23,.327),(.51,.343),(.636,.435)],CUT,8)
    c.build()
    for j in range(12):
        a=(j+.5)*pi/12.
        g=Geo(aps_xy(24.51,a,0),a+pi/2)
        for i in range(4):
            if i==2 and j%3:continue
            x=(i-1.5)*1.637
            g.roughblock(x,0,.251,1.441,.864,.516,.029,rng.choice(DRESSED),.034,.134*sin(i+j))
            if (i+j)%3==2:g.roughblock(x,.04,.743,1.196,.722,.486,.031,rng.choice(DRESSED),.028,-.136)
        g.make('Header blocks • reserved',cat,62+rng.randrange(26),116+rng.randrange(44))
    for j,(x,y,theta) in enumerate([(3.81,39.6,.813),(-14.993,34.993,1.53),(14.707,32.140,-.836),(-7.26,37.347,2.14)]):
        g=Geo((x,y,-9.944),theta)
        for sign in (-1,1):
            beam_wood(g,(sign*1.437,0,0),(sign*.94,.13,7.681),.203)
            if sign==1:beam_wood(g,(sign*1.437,.0,-.092),(sign*.94,1.71,6.957),.171)
        for z in (2.69,5.16,7.031):
            g.rod((-1.536,.147,z),(1.546,.147,z),.104,'Timber',8)
            for k in range(3):g.box((.15,k*.231-.2,z+.141),(2.78,.232,.072),'Formwork')
        g.rod((-1.128,.247,6.975),(1.62,.177,3.146),.069,'Timber',6)
        g.rod((-1.211,.147,2.776),(1.487,.147,5.169),.07,'Timber',6)
        ladder(g,.312,-1.514,-.017,7.614,-.207,.542)
        g.make('Torre de fusta • platforms',cat,64+j*4,102+j*6)
        player(cat,g.local((-.48,.18,5.342)),theta, 'tend', [SAPPER,GREEN,VEST,'lumberjack'][j],1.736,65+j*4,101+j*6,15)
    transit(cat,(.36,46.26,.051),(9.771,44.14,.053),61,98,GREEN,1.736,'walk',11)
    g=Geo()
    for j in range(21):
        a=rng.uniform(.328,2.85);r=rng.uniform(2.893,14.871)
        x,y,z=aps_xy(r,a,-9.99)
        from pedrera import clear
        if not clear(x,y):continue
        size=rng.uniform(.284,.488)
        if j%2:
            for k in range(rng.randrange(1,4)):
                g.cyl(x,y,z+.421*k,z+.421*k+.414,size,rng.choice(DRESSED),12)
        else:
            g.rod((x,y,z+size),(x+.72,y+.34,z+size),size,rng.choice(DRESSED),10)
    g.make('Loose shaft drums and bases',cat,63,119)

    for j in (-1,1):
        start=131+4*j
        c=Course('Temporary bridge • inclined',cat,finish=186)
        local=(j*9.742,11.541,.005)
        for i in range(4):
            g=c(start+i,local,drop=0)
            for s in [-1,1]:
                y0=-9.29+i*3.365;y1=y0+3.39
                z=.112+i*.038
                g.beam((s*.713,y0,z),(s*.713,y1,z+.041),.201,.188,'Timber')
                if i in (1,2,3):
                    g.rod((.72*s,y0,-9.938),(.72*s,y0,z+.163),.115,'Timber',8)
                    g.rod((.72*s,y0,-3.874),(-.73*s,y0,z-.027),.079,'Timber',7)
                g=c(start+6+i,local,drop=0)
                g.rod((s*.917,y0,z+.871),(s*.917,y1,z+.912),.046,'Timber',6)
                g=c(start+i,local,drop=0)
        for k in range(47):
            g=c(start+3+round(k/6.),local,drop=.108)
            y=-9.18+.281*k;z=.219+.00361*k
            g.box((.018,y,z),(2.033,.273,.089),'Formwork',rng.uniform(-.017,.018))
            if k%9==0:
                for s in (-1,1):g.rod((s*.874,y,z-.281),(s*.874,y,z+.88),.061,'Timber',7)
        p=g.local((0,-8.71,.287));q=g.local((0,3.92,.436))
        c.build()
        for k in range(2):
            a=start+10+k*22
            transit(cat,p,q,a,a+19,[GREEN,SAPPER][k] if j==1 else [VEST,'factory-worker-character'][k],1.703,'walk',period=6+k)
