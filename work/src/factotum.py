"""The rope from a surveyed point on the moving frame to the centre of the
supporting glove. The lower end feeds through the glove to a coil on the deck.
Uses absolute shape keys so no frame-change handlers are needed."""
import numpy as np
from ajust import *
def lead(pt):
    target=V(pt(.341,.056,.461))
    att=target+YY*.126+ZZ*.016
    x,y,stature,sg,_=PAIR['oficial']
    grip=np.load(BASE/'guests/oficial.npz')['guide']
    hemp=mat('Maniobra • ànima tèxtil','b85229',.739)
    fleck=mat('Maniobra • vena','cea363',.813)
    sleeve=mat('Maniobra • abraçador','593b2a',.437,.592)
    with np.errstate(all='raise'):
        guide=[];parts=[]
        for t,(center,up) in enumerate(grip,1179):
            g=Geo()
            q=V(center)*stature+V((x,y,0.));axis=V(up)
            a,b,h,yaw=sitepath(min(t,1198.))
            R=Quaternion((0.,.0,1.),yaw)
            def node(pt):return R@pt+V((a,b,at0[2]-HEIGHT0+h))
            pin=node(target);eye=node(att)
            g.rod(pin,node(att-YY*.041),.0179,sleeve,10)
            g.rod(pin-YY*.019,pin+YY*.031,.038,sleeve,12)
            g.pipe([node(att+V((.0,.035*(cos(r)-1.),.042*sin(r)))) for r in circle(27)],.0089,'Steel',8,closed=True)
            lo=q-axis*.079;hi=q+axis*.079
            pts=[]
            dr=prop(t,[(1179,.211),(1182,.119),(1187,.036),(1192,.026),(1194,.04),(1197,.088),(1200,.159),(1202,.233)])
            for i in range(28):
                u=i/28.
                dn=V((sin(t*.379)*.187,-.337,-.873))*dr*sin(pi*u)
                dir0=eye-hi
                if dir0.length>.33:
                    dn.x-=.022*sin(2*pi*u+.164*t)*sin(pi*u)
                else:
                    dn.y+=.021*sin(pi*u)
                k=eye.lerp(hi,u)+dn
                if dir0.length<.7 and u>.641:
                    v=clamp((u-.641)/.359)
                    k=k.lerp(hi+axis*.024*sin((1.-u)*10.),v*v)
                pts.append(k)
            pts.extend([hi,q,lo])
            for i in range(1,29):
                u=i/28.
                pts.append(lo.lerp(V((.379,.647,.04)),u)+V((-.161-.11*cos(.379*t+u),.111+.093*sin(.481*t+u),-.026))*sin(pi*u))
            g.pipe(pts,.0099,hemp,9)
            for j in range(1,9):g.rod(pts[j-1],pts[j],.0131 if j<6 else .0123,fleck if j%3==0 else sleeve,8)
            for i in range(28):
                a=pts[i];b=pts[i+1];w=(b-a).normalized()
                if (b-a).length<1.e-5:w=ZZ
                s=V((.0064,.0064,.0))
                g.rod(a+s,(a*.31+b*.69)+s,.0021,fleck,5)
            parts.append(g)
    ob=parts[0].make('Cordill del darrer pany',PERSONAL,1179,1202)
    ob.location=world(.0,.0,HEIGHT0);ob.rotation_euler.z=angle0
    for j,g in enumerate(parts):
        sk=ob.shape_key_add(name='Càrrega %d'%(1179+j),from_mix=False)
        if not j:ob.data.shape_keys.use_relative=False
        assert len(g.v)==len(parts[0].v)
        sk.data.foreach_set('co',np.asarray(g.v,dtype='f').ravel())
        sk.interpolation='KEY_LINEAR'
    ks=ob.data.shape_keys
    anim(ks,'eval_time',[(1179,ks.key_blocks[0].frame),(1202,ks.key_blocks[-1].frame)])
    g=Geo(world(.0,.0,HEIGHT0),angle0)
    loops=[V((.379,.647,.04))]
    for j in range(5*47):
        a=T*j/47
        loops.append((.193+.179*cos(a)+.007*sin(.7*a),.69+.132*sin(a)+.014*cos(2.5*a),.023+.019*j/47))
    g.pipe(loops,.0099,hemp,8)
    g.make('Aplec de fibra',PERSONAL,1179,1202)

