"""Split-face bedding. Physical chips in each course so a raking sun catches
the arris and undercut. The dressing of the reveal remains close to a plane.
A second band of fine pores comes from the stone BSDF at render time."""
from cimboris import *
def chipped(g,pt,x0,x1,y0,y1,b,t,m,d,depth,sk,dz,halfwidth,k,j,i,detail):
    width=(x1-x0+y1-y0)*.5*halfwidth;h=dz*(t-b)
    if width<.041 or h<.052:
        return False
    # Most of the tessellation goes into the grazing faces visible from the load.
    hero=(k=='M' and j==6 and i==2) or (k=='X' and j in (10,11) and i in (7,8,9) and detail)
    grow=4.05 if hero else 1.451 if detail else .711
    ix=max(5,min(62 if hero else 24,round(width*13.2*grow)))
    iz=max(4,min(25 if hero else 12,round(h*12.4*grow)))
    rng=Random(134711+ORDER.index(k)*671+31773*i+j*1367+int(1999.13*t+63.51*x0))
    nu=rng.uniform(1.238,4.41);nv=rng.uniform(1.073,3.48);a=rng.uniform(.0,pi);c=rng.uniform(-pi,pi)
    ph=rng.uniform(7.121,30.342);cx=rng.uniform(.1,.9);cy=rng.uniform(.275,.816)
    chip=rng.uniform(.4,1.21)*min(.0274,width*.16,h*.156)
    dip=rng.uniform(.13,.61)
    skew=rng.uniform(-.25,.25)
    # Keep the cut plane at the four joints. A narrow bevel remains almost
    # polished along the margins. All other vertex phases are local to this block.
    pts=[]
    for z in range(iz+1):
        line=[]
        for x in range(ix+1):
            u=(x+(rng.uniform(-.291,.291) if 0<x<ix else 0.))/ix
            v=(z+(rng.uniform(-.30,.30) if 0<z<iz else 0.))/iz
            s=u+.113*v
            w=min(u,1.-u)*width;q=min(v,1.-v)*h
            mask=clamp(min(w,q)*25.)
            # Central bulge, cavities caused by splitting and fine scabbling.
            face=.831+.482*sin(nu*s+nv*v+a)+.392*sin(2.618*nv*s-2.28*nu*v+c)
            face+=sin(1.246*s*ph+sin(a+v*4.76))*cos(13.83*v)*.211
            face+=skew*(u-.52)
            face-=dip*exp(-((cx-u)**2*81+(cy-v)**2*17))
            face+=.176*cos(19.63*s+2.31*a)*sin(6.342*v+1.94*s+.538*sin(14.44*u+v))
            face+=.108*cos(32.198*s+c+.714*v)*sin(11.209*v-5.08*s+.816*sin(31.*v))
            face+=rng.uniform(-.214,.164) if hero else rng.uniform(-.132,.184)
            u1=blend(blend(x0,y0,v)+sk,blend(x1,y1,v)-sk,u)
            v1=blend(b,t,v)
            dent=rng.uniform(.0006,.0051)
            if rng.random()>.942:dent+=rng.uniform(.004,.013)
            line.append(pt(u1,v1,(d+dent)-mask*chip*max(.14,face)))
        pts.append(line)
    # Shared vertices preserve a broad pitch beneath faceted chisel marks.
    base=g.verts([p for row in pts for p in row])
    for z in range(iz):
        for x in range(ix):
            v=base+z*(ix+1)+x
            if rng.random()<.5:
                g.fc((v,v+1,v+ix+2),m,True);g.fc((v,v+ix+2,v+ix+1),m,True)
            else:
                g.fc((v,v+1,v+ix+1),m,True);g.fc((v+1,v+ix+2,v+ix+1),m,True)
    border=pts[0][:-1]+[l[-1] for l in pts[:-1]]+pts[-1][::-1][:-1]+[l[0] for l in pts[::-1][:-1]]
    if k=='X' and j>=9 and detail:
        # Back of a panel is sawn flat. The face has a shallow fall into
        # the perimeter, with millimetre chisel nicks along the joint.
        # Both sides have independent grids. A single flat triangle fan
        # visibly creases a ruled solid when viewed along its inclined back.
        backgrid=[]
        target=depth+rng.uniform(-.0011,.0012)
        for i0,line in enumerate(pts):
            row=[]
            for j0,(x,y,z) in enumerate(line):
                t0=1.+z/dz
                W=radial(k,HEIGHT[k][j]+dz*t0)[2]
                u=x/W
                if j0 in (0,ix) or i0 in (0,iz):
                    worn=rng.uniform(.0014,.0034)+(.0 if rng.random()<.873 else rng.uniform(.0027,.0067))
                    a=pt(u+rng.uniform(-.0012,.0012),t0+rng.uniform(-.00039,.00039),target-worn)
                else:
                    a=pt(u,t0,target+rng.uniform(-.00037,.00038))
                row.append(a)
            backgrid.append(row)
        back=backgrid[0][:-1]+[l[-1] for l in backgrid[:-1]]+backgrid[-1][::-1][:-1]+[l[0] for l in backgrid[::-1][:-1]]
        base=g.verts([p for line in backgrid for p in line])
        for i0 in range(iz):
            for j0 in range(ix):
                a=base+i0*(ix+1)+j0
                g.fc((a,a+ix+1,a+ix+2,a+1),m,True)
    else:back=[(x,y+depth-.013,z) for x,y,z in border]
    for j1,p in enumerate(border):
        g.panel([border[j1-1],back[j1-1],back[j1],p],m)
    if not(k=='X' and j>=9 and detail):g.panel(back[::-1],m)
    return True

