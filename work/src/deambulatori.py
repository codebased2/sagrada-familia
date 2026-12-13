"""The twelve supports limiting the sanctuary, a double return and polished stone floor.
Compare qa/interior/walk-short.png to SF09 and to 197452340. The outer ring
uses the 2017 survey with explicit bases, the inner columns are independent.
"""
from bosc import *
from forques import carving,collar
from random import Random
from porfir import ivori
def disk_light(g,p,angle,r,style):
    g.frame(p,angle)
    col=['fff3c9','ffead4','fff0b4','fffae3'][style%4]
    shade=mat('Disc del nus '+str(style),col,.29,.137,1.4+.225*(style%3))
    shade.cycles.emission_sampling='NONE'
    band=mat('Marc del nus • plata','b1a894',.341,.66)
    vdisc(g,0,-.033,0,r*.926,shade,48,1.096)
    for a,b,c,d in [(1.,.073,.0,band),(.938,.038,-.028,'Bronze'),(.852,.013,-.047,'Brass')]:
        ringfv(g,0,c,0,a*r,r*b,d,48,1.096)
    for j,a in enumerate(circle(12,pi/12)):
        def ray(rr,theta):return (r*rr*cos(theta),-.048,1.096*r*rr*sin(theta))
        g.rod(ray(.1,a),ray(.876,a),.005,band,5)
        g.rod(ray(.273,a),ray(.856,a+.239),.0063,'Brass',6)
    g.sphere((0,-.058,0),(.033,.019,.033),'Brass',8,6)
    g.frame()

def lights():
    g=Geo()
    for s in [-1,1]:
        for j,y in enumerate([-45.,-37.5,-30.,-22.5,-15.,15.]):
            r=.7 if j<4 else .875
            z=1.85*(8 if j<4 else 10)+r*2.112
            x=7.5*s
            for k in (0,1,2,3):
                a=k*pi*.5
                if k in [0,2] and j in [4,5]:continue
                p=(x+r*1.667*sin(a),y-r*1.667*cos(a),z)
                disk_light(g,p,a,r*.682,(k+j)%4)
    g.make('Llums circulars • nusos de la nau',COLUMNS)

def shafts():
    g=Geo()
    # A ring of twelve, of which the two on y=15 are shared with the crossing.
    for s in [-1,1]:
        for j,(u,y) in enumerate([(8.224,19.585),(8.294,23.478),(7.242,27.125),(5.261,29.953),(1.913,31.658)]):
            x=u*s+.041
            n=8 if j!=4 else 7
            r=.663 if j<4 else .583
            z0=2.028;end=16.037 if j<2 else 15.358
            m='Basalt' if j<3 else 'Granite • quartz'
            g.frame((x,y,0))
            g.lathe(0.,0.,[(.011,r*1.271),(1.875,r*1.272),(1.97,r*1.14),(2.114,r*1.102),(2.24,r*1.018)],m,n*2,pi/n)
            shape=[]
            for k in range(45):
                t=k/44
                ring=exact_section(n,round(t,7))
                scale=r/(n*.0875)
                shape.append([(a*scale,b*scale,blend(2.173,end,t)) for a,b in ring])
            g.strip(shape,m)
            for k in range(6):g.hoop(.0,.0,2.173+(k+1)*(end-2.173)/7.,r,.0081,m,40,5)
            # Festoon of bulbs at the upper shoulder of the darker stone.
            light=mat('Garlanda de l’absis','ffda93',.298,.179,2.794)
            light.cycles.emission_sampling='NONE'
            z1=end*.783
            g.hoop(.0,.0,z1,r*1.028,.027,'Brass',44,7)
            for i,a in enumerate(circle(34)):
                p=polar(.0,.0,z1+.061,r*1.022,a)
                g.sphere(p,(.041,.043,.062),light,7,5)
            collar(g,(0,0,end+.537),r*1.235,1.337,m,n=8)
            for a in circle(10):
                p=polar(0.,0.,end-.14,r*.978,a)
                q=polar(0.,0.,end+1.553,r*1.122,a)
                g.rod(p,q,.222,m,9,.203)
                g.sphere(q,(.204,.199,.178),m,9,6)
            toward=V((0,22.738,0))-V((x,y,0))
            toward.normalize()
            g.frame()
            for k in [-1,0,1]:
                sideways=V((toward.y,-toward.x,0))
                foot=V((x,y,end+.88))+sideways*.223*k
                p=V((x,y,28.489))+sideways*2.047*k+toward*(1.984 if k==0 else -1.342)
                carving(g,foot,p,.541,.396,ivori(),8,.012+k*.142,.32,waist=.051)
        g.frame()
    g.make('Presbiteri • columnes de retorn',COLUMNS)
    lights()
def paving():
    rng=Random(1242010)
    m=[pbr('Marbre del paviment '+str(i),c,'marble_01',2.691+.225*i,.562,.00162,.274+i*.013,.211,.00031)
      for i,c in enumerate(['94877b','a99987','ad9989','b0a69b','968679','99857a'])]
    gray=mat('Paviment • junt','423629',.478,.046)
    g=Geo()
    g.box((0,-4.76,-.114),(105,130,.215),gray)
    for j in range(81):
        for i in range(40):
            x=1.84375*(i-19.5);y=1.221*(j-45)
            if abs(x)>22.53 and abs(y)>16.73 or y>31.56 and abs(x)>16.13:continue
            mid=abs(x)<3.679 or abs(y)<2.666
            g.box((x,y,-.024),(1.8393,1.216,.049),rng.choice(m[:3] if mid else m[2:]))
    g.make('Paviment i sòcol',WINDOWS,bevel=.0016)
def skirt():
    # Close the sill below the measured gallery, leaving all the tall lights exposed.
    g=Geo()
    for j in range(28):
        a=-pi*j/28.;b=-pi*(j+1)/28.
        p=(21.06*cos(a),23.5-21.06*sin(a),.0);q=(21.06*cos(b),23.5-21.06*sin(b),.0)
        for z in range(7):
            start=V(p);start.z=.351+z*.749
            end=V(q);end.z=start.z
            g.beam(start,end,1.062,.754,HNY if z%4==1 else BONE)
    for s in [-1,1]:
        g.box((35.07*s,.0,2.477),(.811,31.6,5.272),HNY)
        g.box((28.57*s,18.648,10.791),(14.41,.671,22.348),LIT)
        g.box((28.57*s,-15.984,11.973),(14.41,.821,24.492),LIT)
        g.box((23.985*s,22.593,10.477),(.817,8.64,21.225),BONE)
        g.box((22.662*s,-34.51,.814),(.9,40.,1.631),BONE)
    g.box((0,-52.764,19.743),(49,1.43,41.891),BONE)
    g.make('Sòcol de les capelles',WINDOWS)

