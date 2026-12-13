"""Keying the Nativity porticos into the stone core. Profile, repair and setting out."""
from portal import *
def tone(register,frame):
    for m in register:
        nt=m.node_tree;bs=nt.nodes.get('Principled BSDF')
        clr=bs.inputs['Base Color'].links[0].from_socket
        # Lift the floor of the camera's baked ambient shadows while preserving small recesses.
        lt=nd(nt,'ShaderNodeGamma',137,-289);edge(nt,clr,lt.inputs[0]);lt.inputs[1].default_value=.903
        h=mix(nt,lt.outputs[0],(1.174,.967,.746,1),'MULTIPLY',1.,369,151)
        h=mix(nt,h,(.182,.148,.12,1),'ADD',.131,562,347)
        h=mix(nt,h,(.423,.323,.224,1),'MIX',.035,781,96)
        edge(nt,h,bs.inputs['Base Color'])
        bs.location=(1083,185);nt.nodes.get('Material Output').location=(1530,128)
def grout(c,base,ang):
    rng=Random(9961)
    for s in [-1,1]:
        # Return the exposed edges into a stepped side pier. No flat projections on moving edges.
        for it,(u,d,r,h0) in enumerate([(18.043,4.887,.914,15.73),(16.825,5.764,1.161,16.616),(15.941,5.718,.778,18.476)]):
            for k in range(38):
                z0=k*h0/38.;z1=z0+h0/38.
                t=lift('N',0,z1)+(0 if s<0 else 2.147)+2.
                g=c(t,base,ang)
                d0=d+.176*sin(u+.163*k)-ease((z0/h0-.56)/.44)*1.93
                m=rng.choice([EARLY,CUT,NAT,NAT,REL])
                g.roughblock(s*u,-d0+1.828,(z0+z1)*.5,r*2.14,4.686,z1-z0-.005,.039,m,.026)
                if it==1:
                    g.roughblock(s*(u-.369),-d0-.315,(z0+z1)*.5,.628,1.052,z1-z0-.006,.038,m,.032)
                if k in (2,6,11,25,26,32):
                    g.cyl(s*u,-d0-.018,z1-.131,z1+.138,rng.uniform(.364,.563),CUT,10)
            for k in range(26):
                z0=4.862+k*(h0-5.877)/26.
                g=c(lift('N',0,z0+.246)+2.68,base,ang)
                for r1 in [-.341,.311]:
                    d0=d+.196-ease((z0/h0-.56)/.44)*1.93
                    g.rod((s*(u+r1),-d0,z0-.141),(s*(u+r1-.023),-d0-.021,z0+(h0-5.877)/26),.147,CUT if k%5 else REL,8,.179)
            g=c(lift('N',0,h0)+3.13,base,ang)
            g.lathe(u*s,-d+1.897,[(h0-1.772,.863),(h0-.873,.671),(h0-.216,.641),(h0+.25,.729),(h0+3.833,.137)],NAT,8)
            for a in circle(6):
                p=polar(u*s,-d+1.866,h0-.137,.7,a)
                q=polar(u*s,-d+1.866,h0+2.161,.566,a)
                g.rod(p,q,.121,REL,6,.211)
                for j in range(3):
                    g.sphere(vec(p,q,j*.347),(.173,.185,.192),CUT,7,5,.243)
        # Tall archivolts continue along the outer silhouette and disappear into the recesses.
        for i in range(2):
            for j in range(23):
                c0=j/33;c1=(j+1)/33
                def path(t):
                    u=s*(16.031-4.631*t+.217*sin(t*pi*1.36)-.376*i)
                    d=5.717-.641*i-.798*sin(t*pi)
                    return (u,-d,10.614+t*16.674)
                p=path(c0);q=path(c1);a=lift('N',0,q[2])+3.841
                g=c(a,base,ang)
                r=.389-.141*i+.035*sin(6*j)
                g.rod(p,q,r,rng.choice([REL,NAT,CUT]),9,r*.975)
                if j%3!=1:
                    g.rod(p,(p[0]+.31*s,p[1]-.107,p[2]+.715),r*.598,REL,7,.083)
                    g.sphere((q[0]+s*.143,q[1]-.104,q[2]+.096),(.213,.194,.277),REL,8,5,.198)
        # Recessed foliage and columns around the portal openings.
        for u,y0 in [(3.86,-2.313),(5.939,-4.254),(8.842,-4.261),(9.648,-3.862),(13.328,-4.373)]:
            for j in range(20):
                z0=1.421+.48*j
                t=lift('N',0,z0+.479)+3.471
                g=c(t,base,ang)
                g.cyl(u*s,y0,z0,z0+.482,.259 if j%7!=0 else .323,rng.choice([DARK,REL,NAT]),9,.241)
                if j>8:
                    p=(u*s,y0,z0)
                    g.rod(p,(u*s+.215,y0-.241,z0+.43),.14,REL,7,.055)
        # Recesses run up to the tracery, with no modern panels in the early shots.
        for j in range(18):
            z=5.282+.547*j;u=3.971+.178*sin(j*.343)
            t=lift('N',0,z+.47)+6.124
            g=c(t,base,ang)
            for x in [u,5.366]:
                g.roughblock(s*x,1.36-.95*x,z,1.39,.984,.544,.064,rng.choice([REL,DARK,NAT]),.047,-.576*s)
                for _ in range(6):
                    x0=x+rng.uniform(-.553,.423);d0=.978*x0-.51
                    p=(s*x0,-d0,z-.28);q=(s*x0+rng.uniform(-.231,.338),-d0-.236,z+.277)
                    g.rod(p,q,.143,rng.choice([NAT,EARLY,REL]),7,.069)
                    g.sphere(q,(.121,.143,.094),REL,7,5,.43)
        # Anchor both of the great palm shafts to their own low plinth.
        for x,d in [(7.418,-7.528),(15.238,-5.673),(11.357,-4.287)]:
            for i in range(5):
                g=c(273+1.218*i,base,ang)
                m=REL if i%3 else NAT
                g.cyl(s*x,d,i*.36-.077,i*.36+.283,1.211-.116*i,m,9,1.148-.11*i)
        # Slightly rougher corner work at the transition to each circular belfry.
        for j in range(24):
            z=11.41+.58*j
            g=c(lift('N',0,z+.58)+1.835,base,ang)
            g.roughblock(15.55*s,-4.003,z,1.423,1.534,.581,.027,rng.choice([NAT,EARLY,REL]),.019)
        for j in range(8):
            z=25.54+j*.578
            g=c(lift('N',0,z+.43)+5.14,base,ang)
            u=3.927-.178*j
            g.roughblock(u*s,-3.136+.04*j,z,.93,1.969,.573,.063,rng.choice([NAT,DARK,REL]),.042)
    # A dark open choir behind the carved central band. These lights were unglazed.
    g=c(316,base,ang)
    for k in range(5):
        x=(k-2)*1.222
        g.arch(x,-.944,16.488,.529,1.093,REL,.135,.389,13,.339)
        g.cyl(x-.578,-.923,9.886,16.489,.126,NAT,9)
        g.lancet(x,-.394,10.46,1.048,6.758,'Recess',DARK,.086,.112)
        ringfv(g,x,-1.223,16.649,.344,.059,REL,10)
    for j in range(6):
        g=c(294+j,base,ang)
        g.arch(0,-1.897+j*.421,6.818,3.268,3.964,NAT if j%2 else REL,.463,.601,32,.026)
    g=c(308,base,ang)
    for j in range(11):
        x=(j-5)*.371
        g.rod((x,-3.671,10.812),(x*.603,-4.249,14.829),.066,CUT,7,.036)
    bishop_star(g,0,-4.216,14.041,.965,'Brass',CUT,.144,10)
def joints(c,base,ang):
    rng=Random(19166)
    # The floor is carried back into the transept at 1.5 metres, on its own bedding.
    for i in range(4):
        g=c(270+i,base,ang)
        g.box((0,-3.196,(i+.5)*.388),(37.389,9.469,.392),rng.choice([NAT,EARLY,REL]))
    for s in [-1,1]:
        # Plinth steps jamb to jamb, three sculpted recesses standing proud of the blockwork.
        for i in range(10):
            z=1.473+.35*i
            g=c(278+i+1.41*s,base,ang)
            for j,(lo,hi,d) in enumerate([(3.052,4.84,3.248),(4.84,6.566,4.893),(8.164,9.99,4.617),(12.662,15.882,5.373)]):
                g.roughblock(.5*(lo+hi)*s,-d+.339,z+.172,hi-lo+.051,1.221,.346,.027,rng.choice([REL,NAT,NAT,EARLY]),.016,[.0,-.212*s,.21*s,-.168*s][j])
                if i in (0,2,9):g.box(((lo+hi)*.5*s,-d-.269,z+.255),(hi-lo+.029,.137,.124),CUT)
        # In 1915 Matamala's carved groups stand to either side of open lights.
        for j in range(2):
            x=(11.361+j*0.012)*s
            y=-4.326-.216*j
            g=c(312+j,base,ang)
            g.arch(x,y,13.219,1.237+.23*j,3.461+.299*j,NAT,.262,.509,19,.593)
            for side in (-1,1):
                g.cyl(x+(1.23+j*.236)*side,y,8.217,13.243,.192,REL,8)
            if j==0:
                g.lancet(x,y+.215,8.164,2.455,8.676,'Recess',OCC,.193,.24)
                g.cyl(x,y-.216,8.097,14.467,.11,CUT,8)
                ringfv(g,x,y-.176,14.634,.534,.136,REL,12)
            for k in range(14):
                t=k/13;xx=x+(t-.5)*2.821
                g.cyl(xx,y-.14,7.481,7.942+.179*cos(pi*t),.131,rng.choice([NAT,REL]),7,.097)
                g.sphere((xx,y-.177,8.117),(.155,.181,.136),EARLY,6,4,.17)
        # Stitch broken flanks into a carved buttress, in dated courses.
        # Recess structural ashlar behind the inclined carved surface.
        for u,d,lo,hi in [(14.74,4.74,10.871,21.755),(7.42,4.861,12.83,22.173),(4.687,4.54,16.24,24.974),(10.971,4.701,20.34,24.779)]:
            for k in range(24):
                f=k/24.;f1=f+1/24.
                z=blend(lo,hi,f);z1=blend(lo,hi,f1)
                d0=d-.653*f-.179*sin(6*f)
                g=c(lift('N',0,z1)+5.167+s*1.733,base,ang)
                g.roughblock(s*u,-d0+1.66,(z+z1)*.5,2.341,3.971,z1-z-.001,.032,rng.choice([REL,NAT,EARLY]),.013)
        for k in range(12):
            g=c(296+k*.693,base,ang)
            x=s*(.145+k*.275)
            g.box((x,-1.127,8.263),(.271,.293,3.963-.051*k),rng.choice(['Timber','463b30','584533','5b4d3d']))
            for z in [7.493,9.113]:g.box((x,-1.287,z),(.28,.091,.118),'Wrought')
