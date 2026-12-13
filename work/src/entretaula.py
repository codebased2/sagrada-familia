"""Lower lights behind the Portal of Charity, not the open upper Coronation.
W109758743 shows a handful of bright pinholes at this level. The thickness
and construction of this temporary, removable inner shutter are estimates."""
from portal import *

def embrasure(c,frame,base,ang):
    rng=Random(82409)
    for side in (-1,1):
        for j in range(12):
            z=15.472+.438*j
            g=c(300.33+.941*j+.749*side,base,ang,drop=.124)
            span=1.579+(.205 if j%2 else .006)
            x=side*(2.384+.5*span)
            g.roughblock(x,1.276,z+.218,span,2.56,.437,.018,rng.choice([NAT,REL,DARK]),.012)
            g.cyl(side*2.402,.03,z,z+.441,.138,NAT,12)
        for k in range(13):
            a=k/13;b=(k+1)/13
            def p(u,d=0):
                return (side*2.396*cos(u*pi*.5),.146+d,20.686+1.432*sin(u*pi*.5))
            g=c(310.+k*.177+.287*side,base,ang,drop=.144)
            for d in [0,.437,.897,1.381]:
                g.rod(p(a,d),p(b,d),.245,rng.choice([EARLY,NAT,REL]),9,.241)
    for j in range(4):
        g=c(300.+j*.917,base,ang,drop=.126)
        for k in range(5):
            u=(k-2)*1.093+(-.146 if j%2 else .111)
            g.roughblock(u,1.17,14.406+j*.392,1.091,2.328,.39,.016,rng.choice([NAT,DARK,REL]),.007)
    # Board up to the springing, retaining narrow light gaps and deep shaded returns.
    for j in range(3):
        g=c(305.38+j,base,ang,struck=832)
        y=1.741;z=16.021+j*2.284
        g.box((0,y,z),(5.371,.24,.161),'Timber')
        if j<2:
            g.beam(((-1)**j*2.318,y+.162,z),((-1)**(j+1)*2.318,y+.162,z+2.284),.107,.169,'Timber')
    for j in range(28):
        g=c(307.46+j*.154,base,ang,struck=832)
        x=(j-13.5)*.1782
        y=1.579+rng.uniform(-.019,.012)
        top=20.72+1.424*sqrt(max(0.,1.-(x/2.432)**2))
        dep=top-15.863
        w=.145 if j in (6,14,19,24) else .1785
        g.roughblock(x,y,top-dep*.5,w,.104,dep,.004,rng.choice(['674d38','Timber','634a31','564637','Formwork']),.002)
        for z in (16.021,18.305,20.589):
            g.sphere((x+.045,y-.049,z),(.012,.012,.014),'Wrought',6,4)
    # Glazed from the interior fit-out. The visible external figural group is a separate mesh.
    g=c(832,base,ang)
    for j in range(7):
        x=(j-3)*.679
        g.box((x,1.45,18.381),(.677,.091,5.114),'Recess')
        g.cyl(x-.339,1.34,15.721,21.11,.044,'Wrought',7)
    g.arch(0,1.51,20.789,2.271,1.41,CUT,.175,.343,25,.552)

