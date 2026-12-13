"""Macrophotography of a hand-spliced sling. Every yarn winds in the opposite direction to its strand."""
from common import *
def strand_tones():
    colors=('8f7351','9f7c4c','947352','ad865c','7a5a39','927954','897154','a3835d')
    colors=list(colors)
    out=[]
    for col in colors:
        name='Cànem trenat • '+col
        if name in D.materials:out.append(D.materials[name]);continue
        m=mat(name,col,.962)
        nt=m.node_tree;p=nt.nodes.get('Principled BSDF')
        p.inputs['Specular IOR Level'].default_value=.096
        p.inputs['Sheen Weight'].default_value=.043
        p.inputs['Sheen Roughness'].default_value=.891
        co=nd(nt,'ShaderNodeTexCoord',-1282,54).outputs['Object']
        h=noise(nt,co,117.5,-1012,127,4,.733,.529)
        hi=noise(nt,co,481.,-1013,-337,2,.78,.26)
        low=noise(nt,co,7.186,-1054,571,4,.672,.43)
        val=mix(nt,h,hi,'MIX',.38,-714,113)
        patina=ramp(nt,val,[(.251,(.31,.207,.174)),(.471,(.91,.88,.864)),(.591,(1.247,1.201,1.154)),(.731,(2.16,2.179,2.114))],-503,292)
        worn=ramp(nt,low,[(.276,(.35,.307,.252)),(.519,(.921,.905,.857)),(.658,(1.241,1.271,1.294))],-714,614)
        grit=mix(nt,worn,patina,'MULTIPLY',.849,-149,340)
        fiber=mix(nt,grit,srgb(col),'MULTIPLY',1.,68,506)
        sep=nd(nt,'ShaderNodeSeparateXYZ',-1035,-837)
        edge(nt,co,sep.inputs[0])
        salt=ramp(nt,sep.outputs['Z'],[(.001,(.431,.431,.431)),(.091,(.0,.0,.0)),(.547,(0.,0.,0.)),(.606,(.28,.28,.28)),(.657,(.0,.0,.0))],-774,-857)
        loose=mix(nt,salt,hi,'MULTIPLY',.723,-294,-791)
        edge(nt,mix(nt,fiber,srgb('c9b49c'),'MIX',loose,347,418),p.inputs['Base Color'])
        b=nd(nt,'ShaderNodeBump',-288,-135);b.inputs['Distance'].default_value=.00086;b.inputs['Strength'].default_value=.82
        edge(nt,hi,b.inputs['Height']);edge(nt,b.outputs['Normal'],p.inputs['Normal'])
        out.append(m)
    return out
def interpolate(path,r,space):
    # Round over the arrises using a short quadratic elbow for each change of direction.
    p=[V(v) for v in path]
    trail=[p[0]]
    for i in range(1,len(p)-1):
        a=p[i-1];b=p[i];c=p[i+1]
        d=min(r*2.046,(b-a).length*.416,(c-b).length*.387)
        m=b+(a-b).normalized()*d;n=b+(c-b).normalized()*d
        trail.extend([m.lerp(b,j/9).lerp(b.lerp(n,j/9),j/9) for j in range(10)])
    trail.append(p[-1])
    xyz=[];arc=[];t=0.
    for a,b in zip(trail,trail[1:]):
        d=(b-a).length
        if d<.000002:continue
        n=max(1,ceil(d/space))
        for j in range(n):
            xyz.append(a.lerp(b,j/n));arc.append(t+d*j/n)
        t+=d
    xyz.append(p[-1]);arc.append(t)
    return xyz,arc
def rigged(g,path,r=.0272,shade=None,macro=True,seed=129,flatten=True):
    # Three strands, individual yarns and individual broken fibre tufts on the working part.
    rng=random.Random(seed);tone=strand_tones()
    points,arc=interpolate(path,r,r*(.122 if macro else .226))
    n=len(points)
    def transport(points):
        uvw=[];u=None
        for i,p in enumerate(points):
            w=(points[min(i+1,n-1)]-points[max(i-1,0)]).normalized()
            if u is None or abs(u.dot(w))>=.988:u=w.orthogonal().normalized()
            v=w.cross(u).normalized();u=v.cross(w).normalized()
            uvw.append((u,v,w))
        return uvw
    axis=transport(points)
    g.pipe(points,r*.562,shade or tone[4],7)
    start=len(g.v)
    for s in range(3):
        line=[]
        for p,d,(u,v,w) in zip(points,arc,axis):
            a=d/(r*5.622)*T+s*T/3+.11*sin(d*33.4+1.21*s)+.099*cos(d*14.627+s)
            line.append(p+(u*cos(a)+v*sin(a))*(r*(.493+.034*sin(75*d+s)+.014*cos(23.81*d+3.22*s))))
        g.pipe(line,r*.408,tone[s],8)
        axes=transport(line)
        runs=15 if macro else 10
        for k in range(runs):
            col=rng.choice([0,1,2,3,5,6,6,7,s])
            if k%7==5:col=4
            phase=k*T/runs+rng.uniform(-.049,.049)
            widths=[];yarns=[];strays=[]
            for i,((u,v,w),d,p) in enumerate(zip(axes,arc,line)):
                a=-d/(r*4.163)*T+phase+.128*sin(43.41*d+1.341*s)+.077*sin(93.*d+phase)
                vec=u*cos(a)+v*sin(a)
                size=.394+.027*sin(139.6*d+2*k)+.013*sin(52.11*d+k)+rng.uniform(-.014,.014)
                widths.append(r*(.111 if macro else .149)*(.968+.113*sin(63.5*d+k)+.061*cos(23.56*d+phase)+rng.random()*.056))
                yarns.append(p+vec*(r*size))
                if not macro:continue
                if rng.random()<.054 and abs(p.y)>.306 and p.z<.82:
                    w0=rng.uniform(.163,.418)
                    v0=rng.uniform(.12,.214)
                    root=p+vec*(.444*r)
                    top=p+vec*(r*(.493+v0))+(w+u*.127)*r*w0
                    end=top+(w*1.379+u*.089)*r*w0+vec*r*rng.uniform(-.25,.135)
                    g.pipe([root,top,end],[.000228,.000117,.000063],rng.choice(['cfb286','745132','cda471','ab8154']),3)
            g.pipe(yarns,widths,tone[col],5 if macro else 4)
            if macro:
                # A narrow continuous bundle riding each ridge.
                line2=[]
                for i,(a,pt,wid) in enumerate(zip(arc,yarns,widths)):
                    u,v,w=axes[i]
                    b=-a/(3.194*r)*T+phase+sin(33*a)*.247
                    line2.append(pt+(u*cos(b)+v*sin(b))*wid*.932)
                g.pipe(line2,r*.0231,rng.choice(['92815f','6c563a','b0996e','a8845d','c4a47d']),3)
    if flatten:
        # An oval contact area under the stone, easing into the vertical lengths of the sling.
        xc=path[3][0]
        for i in range(start,len(g.v)):
            x,y,z=g.v[i]
            g0=ease((.053-z)/.099)*ease((.449-abs(y))/.077)
            if g0>0:
                g.v[i]=(xc+(x-xc)*(1+.272*g0),y,z-(z+.022)*g0*.337)
def wedging(cat):
    # Short rough-sawn oak striking pieces. Rip fibres, the end grain and a flake at the lower arris.
    rng=random.Random(53271)
    g=Geo()
    from daurat import board,check
    for j in [-1,1]:
        timber=ring=board(j)
        xpos=.5767*j;depth=-.421-j*.0075
        g.frame((xpos,depth,.014),.01+j*.0286)
        origin=(0,0,.041)
        # End profiles show drying cracks, the adze cut and small splinters.
        run=[]
        n=84
        for index in range(10):
            span=[0,.0023,.0052,.009,.014,.026,.091,.178,.433,.83][index]
            pts=[]
            for i in range(n):
                theta=T*i/n
                u=cos(theta);v=sin(theta)
                q=max(abs(u),abs(v))
                xx=.0671*u/q;zz=.0412*v/q
                fi=(.00061+.00261*(1-index/10)**5)
                if index<4:
                    xx*=1-.071*(1-index/4.)*(rng.random()+.861*sin(i*.763)**8)
                    zz*=1-.058*(1-index/4.)*(rng.random()+.823*sin(i*.531)**6)
                dy=rng.uniform(-fi,fi)+(.0073*(1-index/10)**4)*sin(theta*3.1+.9*j)**8
                pts.append((xx+rng.uniform(-.00088,.00088),span+dy,.0412+zz+rng.uniform(-.00041,.00031)))
            run.append(pts)
        check(g,timber,j)
        g.strip(run,timber,caps=False)
        # More detail near the damaged rim. The split is confined to the surface.
        rings=[run[0]]
        rand=random.Random(1563319+j)
        for k in range(1,17):
            rr=(k/17)**1.179
            side=[]
            for x1,y1,z1 in run[0]:
                tx=x1*(1-rr);tz=.041+(z1-.041)*(1-rr)
                val=.00171+.000335*sin(tx*162+tz*145)*sin(tx*129-tz*52)+.000163*cos(921*tx+333*tz)
                val+=.00076*sin(366*tz+191*tx)**8+rand.uniform(-.000233,.000226)
                feather=min(1.,rr*21)
                side.append((tx,feather*val+(1.-feather)*y1,tz))
            rings.append(side)
        g.strip(list(reversed(rings)),ring,caps=False,smooth=True)
        g.panel(rings[-1],ring)
        g.panel(list(reversed(run[-1])),timber)
        for i in range(53):
            p=run[0][rng.randrange(n)]
            g.rod(p,(p[0]*1.006,p[1]-rng.uniform(.0013,.018),p[2]+rng.uniform(-.0024,.0029)),rng.uniform(.00049,.0018),'997953' if i%3==0 else timber,4,.00009)
        for k in range(5):
            x0=rng.uniform(-.061,.061)
            z0=rng.choice([.002,.0812]);dx=rng.uniform(-.009,.012)
            a=[(x0,.00191,z0),(x0+dx*.256,.00147,.811*z0+.009),(x0+dx,.00121,.658*z0+.016)]
            g.pipe(a,[.00119,.00051,.000159],'282119',4)
    g.make('Oak • end grain, checking and splintering',cat)

