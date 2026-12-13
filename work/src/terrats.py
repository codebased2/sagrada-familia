"""Roofscape detail for the moving overhead sequences. All positions fit the registered lots.
Local photographs 61900330 and 158276432 are the references for the forms of
the stair enclosures, sills and service rooms. Individual uses are illustrative."""
from assembly import *
from functools import lru_cache
from groves import garden_mat
tiles=['af7156','a05d48','8b5b43','995d4e','bb8061','a57655','a3674b']
garden=['b8a17d','c3aa8d','aa906c','b89876','d1b08b','bea281','b49576','c4ada0']
ash=['767165','817974','aaa38f','87796d','c1a284','845f4b','7b776d']
iron=['523f35','463d35','48463d','716756','3d433d','4b433d','574f44']
@lru_cache(None)
def inventory():
    return json.loads((BASE/'city/cobertes.json').read_text())
def cover(tag,r):
    if r>513:return None
    return inventory().get(tag)
def terrazzo(index):
    tones=['967361','a36854','9e6853','b4836e','99644a','a6755b','b07f67','997361','805a48','ad7560','9b6950','a37963','9a735e','a37057','ab8e76','8c705c']
    return pbr('Terrat · '+str(index),tones[index%16],'brick_pavement',3.48+index*.261,.584,.024,.717,.711,.003)
def inclined(g,x,y,z,w,d,h,color,ridge,detailed):
    for s in (-1.,1.):
        g.beam((x,y,z+h),(x,y+d*.514*s,z),w+.192,.105,color)
        if detailed:
            g.rod((x-w*.5-.186,y+.513*d*s,z),(x+w*.5+.186,y+.513*d*s,z),.068,ridge,5)
            n=max(2,round(w/.32))
            for j in range(n+1):
                xx=x+(j/n-.5)*w
                g.rod((xx,y,z+h+.052),(xx,y+d*.51*s,z+.061),.039,ridge,5)
        g.panel([(x+w*.493*s,y-.5*d,z-.074),(x+w*.493*s,y+.5*d,z-.074),(x+w*.493*s,y,z+h)],'aa8667')
    g.rod((x-w*.52,y,z+h+.087),(x+w*.52,y,z+h+.087),.097,ridge,6)
def drying(g,w,d,rng):
    pos=rng.choice([.177,-.14])
    for s in [-1,1]:
        g.cyl(.45*w*s,pos,-.013,2.021,.036,'Wrought',6,.022)
        g.box((.45*w*s,pos,1.729),(.061,.666,.047),'Wrought')
    for ix in range(2):
        n=rng.randint(3,7 if w>3 else 4)
        yp=pos+(-1)**ix*.278;off=rng.random()*T
        for i in range(n):
            x0=-w*.45+i*.9*w/n;x1=-w*.45+(i+1)*.9*w/n
            za=1.694-.117*sin(i*pi/n);zb=1.694-.117*sin((i+1)*pi/n)
            g.beam((x0,yp,za),(x1,yp,zb),.016,.019,'5f5545')
            if not ix and rng.random()<.238:continue
            wt=(x1-x0)*.192;h=rng.uniform(.499,.986)
            w0=x0+wt*.31;w1=x1-wt*.42
            # A windward fold with two pins, on a line slung between the uprights.
            u=rng.uniform(.019,.217)
            m=rng.choice(['d9ccbb','eee3c8','cfd5cd','ddcdaf','9e7d57','8f6954','5c5964','e1ddce','d0a883'])
            for j in [0,1]:
                x=blend(w0,w1,(j+.5)/2)
                width=(w1-w0)*.25
                g.panel([(x-width,yp,za),(x+width,yp,zb),(x+.087+width,yp-u-.017,h*.08+zb-h),(x-width+.059,yp-u-.093,za-h)],m)
def inset(g,tag,z,n,r,year,ring):
    tag+='~'+','.join(str(round(t*1000)) for t in ring[0])+'~'+str(len(ring))
    plan=cover(tag,r)
    if not plan:return False
    rng=Random('solar'+tag)
    xx,yy,length,width=plan['site']
    a=plan['a']
    near=r<253;highdetail=r<195 and n>=2
    modern=year>1966
    for j,(kind,x,y,rad) in enumerate(plan['pts']):
        if r>337 and j>1 or r>268 and j>3:break
        if r>388 and rng.random()>.52:continue
        ang=a+(pi/2 if rng.random()<.281 else 0.)
        g.frame((x,y,z),ang)
        color=rng.choice(garden); m=rng.choice(ash);steel=rng.choice(iron)
        # An inset on less than 1.9 m radius is a single flue or vent.
        if rad<1.8 and kind in ('laundry','stair','gazebo'):kind='chimney'
        if kind in ('stair','shed','gazebo'):
            h=rng.uniform(2.214,2.946);w=rad*rng.uniform(.789,1.256);d=rad*rng.uniform(.753,1.04)
            if kind=='shed':h*=.663
            g.box((0,0,h*.5-.043),(w,d,h+.125),color)
            g.box((0,0,h-.041),(w+.226,d+.26,.182),m)
            if kind!='stair' or rng.random()<.459:
                inclined(g,0,0,h+.049,w,d,d*.144,rng.choice(tiles),rng.choice(tiles),highdetail)
            else:
                g.box((0,0,h+.082),(w+.212,d+.282,.149),rng.choice(tiles))
                g.box((0,-d*.412,h+.212),(w+.117,.121,.318),color)
                if rng.random()<.329:
                    rx=+.331*w;ry=-d*.181
                    g.cyl(rx,ry,h,h+.88,.159,steel,7)
                    g.cyl(rx,ry,h+.87,h+1.039,.24,m,7,.14)
                    if modern:
                        g.cyl(rx,ry,h+.97,h+4.297,.037,'Wrought',5)
                        for v in [3.41,3.99]:
                            g.rod((rx-1.073,ry,h+v),(rx+.997,ry,h+v),.024,'Steel',5)
                            for j0 in range(6):
                                px=rx+(j0-2.5)*.364
                                g.rod((px,ry-.361,h+v),(px,ry+.361,h+v),.015,'Steel',4)
            if r<=367:
                if r<258 and rng.random()<.675:
                    for s in [-1,1]:
                        for k in [-1,1]:
                            g.box((w*.474*s,d*.464*k,h*.481),(.197,.168,h*.993),rng.choice(ash))
                    g.rod((-.269*w,.518*d,h+.037),(-.269*w,.518*d,.026),.06,steel,6)
                g.box((-.161*w,-d*.501,h*.373),(.884,.042,min(h*.76,1.913)),steel)
                for k in range(2):
                    g.box((w*.501,(-.269+.448*k)*d,h*.621),(.057,d*.189,h*.293),'574c43')
                if highdetail:
                    for i in range(6):
                        g.box((-.161*w,-d*.516,h*.642-i*.105),(.741,.054,.074),'766554')
                if kind=='gazebo':
                    for j0 in [-1.,1.]:
                        g.cyl(w*.373*j0,-d*.789,-.063,h*.845,.063,steel,5)
                    g.beam((-.5*w,-.64*d,h*.856),(.5*w,-.64*d,h*.856),.3*d,.093,m,.218)
        elif kind=='skylight':
            w=min(rad*1.194,5.112);d=min(3.156,.843*rad)
            g.box((0,0,.189),(w+.183,d+.172,.536),rng.choice(garden))
            W=.493*w;H=.57+.127*d
            pane=rng.choice(['625952','73685d','4d5359','69665d','615c51','687272'])
            for s in [-1,1]:
                g.beam((-W,.237*d*s,H),(W,.237*d*s,H),d*.562,.096,pane,-.433*s)
                if near:
                    for i in range(6):
                        x1=-W+2*W*i/5
                        g.rod((x1,.006,H+.132*d),(x1,.483*d*s,H-.109*d),.034,m,5)
            g.box((0,0,H+.127*d),(w+.06,.103,.096),m)
        elif kind=='tank':
            h=rng.uniform(.86,1.59)
            g.box((0,0,.117),(1.06,1.19,.326),m)
            g.cyl(0,0,.222,h,.51,color if not modern else m,9,.593)
            g.cyl(0,0,h,h+.173,.642,steel,9,.529)
            if near:g.rod((.573,.168,h+.112),(.626,.174,0.),.053,steel,5)
        elif kind=='laundry' and r<334:
            drying(g,rad*1.714,rad,rng)
        else:
            w=rng.uniform(.398,.99);d=rng.uniform(.474,1.176);h=rng.uniform(.682,1.746)
            g.box((0,0,h*.5-.076),(w,d,h+.152),color)
            g.box((0,0,h),(w+.149,d+.146,.178),m)
            if kind=='stack':
                g.box((0,0,h+.271),(w*.676,d*.699,.439),steel)
                for t in [-1.,1.]:
                    g.box((w*.419*t,0,h+.226),(.117,d,.589),color)
                g.box((0,0,h+.518),(w+.171,d+.194,.113),rng.choice(tiles))
            elif near or r<394:
                for p in range(1 if w<.697 else 2):
                    k=(p-.5)*.358 if w>=.697 else 0.
                    top=h+rng.uniform(.444,.931)
                    g.cyl(k,0,h,top,.147,'Terracotta',6,.119)
                    g.cyl(k,0,top,top+.107,.169,m,6)
                    if near:g.cyl(k,0,top+.093,top+.248,.126,steel,6,.047)
        if near and kind not in ['chimney','stack'] and rng.random()<.335:
            for t in range(rng.randrange(1,4)):
                x1=-1.47+t*.548;y1=-min(rad*.676,2.171)
                g.cyl(x1,y1,.004,.498,.157,'a76543',6,.238)
                g.sphere((x1,y1,.694),(.351,.369,.358),garden_mat(rng.choice([0,2,5,6]),True),7,4,.419)
    g.frame()
    return True
def facade(g,rng,w,levels,h,r,year):
    # Only visible inner street fronts. Add independent fabric awnings and rolled esparto screens
    # to a small proportion of high balconies and the shaded ground-floor businesses.
    if w<6.619 or levels<2 or r>268:return
    tint=rng.choice(['b69166','bc8a51','b69b70','776e51','61725e','a37a59','806442','a6a38c'])
    spacing=w/max(2,round(w/3.259))
    for j in range(round(w/spacing)):
        x=(j+.5)*spacing
        if rng.random()>.714:continue
        z1=h/levels*.79
        mm=rng.choice(['544536','534f42','625345','434743'])
        if r<226:
            g.box((x,-.129,z1*.502),(spacing*.653,.091,z1),mm)
            g.box((x,-.237,z1),(spacing*.791,.301,.273),rng.choice([tint,'bca78d','948b77']))
        if j%3 and rng.random()<.5:
            g.beam((x,-.13,z1+.031),(x,-1.37,z1-.432),spacing*.994,.065,tint)
            g.box((x,-1.376,z1-.49),(spacing*.992,.059,.178),tint)
            for d in [-1.,1.]:
                g.rod((x+d*.411*spacing,-.086,z1-.896),(x+d*.411*spacing,-1.283,z1-.42),.031,'Wrought',5)
        for k in range(1,levels):
            if rng.random()>.214:continue
            top=(k+.833)*h/levels
            dx=spacing*.439
            bottom=top-rng.uniform(.223,1.414)
            g.box((x,-.083,top),(dx+.237,.134,.175),'857158')
            g.beam((x,-.091,top),(x,-.412,bottom),dx+.166,.063,rng.choice([tint,'a68559','646856','af9b7d']))
            g.box((x,-.449,bottom),(dx+.159,.058,.095),tint)

