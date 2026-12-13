"""The last symbol of the Tetramorph placed on 28 September 2023.

Tower J. The angle and hoist path in plan are shared by the crane and
lifted assembly. The lower collar remains on the eagle when the upper
sling lifts out. The next set of exposures records the steel core and
panel arrivals of the tenth order of the crossing tower.
"""
from cimboris import *
HAUL=10.918
FLIGHT=[
    (1144.678,5.873,-8.712,9.553,.381),
    (1145.,5.296,-7.948,9.125,.353),
    (1146.,3.247,-5.493,8.076,.209),
    (1147.,1.811,-3.276,6.685,.125),
    (1148.,.849,-1.632,5.319,.076),
    (1149.,.316,-.786,3.842,.039),
    (1150.,.081,-.228,2.774,.018),
    (1151.,.019,-.054,1.664,.0071),
    (1152.,.003,-.013,.743,.0018),
    (1153.,.0,-.002,.217,.0),
    (1154.,.0,.0,.0,.0),
    (1155.,.0,.0,-.213,.0),
    (1156.,.0,.0,1.548,.0),
    (1157.,.049,-.026,4.286,-.083),
    (1158.,-2.281,5.813,6.367,-.228)]
def traj():
    from tetramorf import azimuth,BASE_EV
    a=azimuth('J');x,y=XY['J']
    return [(f,x+cos(a)*u-sin(a)*d,y+sin(a)*u+cos(a)*d,BASE_EV+h+HAUL,a+b) for f,u,d,h,b in FLIGHT]
def wingload(g,hook,first,last):
    from tetramorf import azimuth,HEADS,DECK,BASE_EV
    x,y=XY['J'];a=azimuth('J')
    o=g.make('Joan • Àguila',HEADS,None if first>1154 else 1155)
    o.location=(x,y,BASE_EV);o.rotation_euler.z=a
    if first>1154:return
    fly=dupe(o,'Joan • tracció de l’àguila',DECK,(.0,.0,-HAUL),begin=1145,end=1155,parent=hook)
    ochre=mat('Roba de càrrega','c47839',.58)
    coir=mat('Cèrcol • polièster','773c26',.62)
    cable=mat('Cèrcol • cinta de plàstic','ac5840',.74)
    g=Geo()
    for s in (-1.,1.):
        for t in (-1.,1.):
            l=(s*1.091,.392*t-.149,3.314)
            g.rod(l,(.917*s,.398*t-.067,2.716),.082,coir,8)
            g.beam(l,(1.176*s,.417*t-.221,3.479),.171,.048,cable)
            g.beam(l,(s*1.117,-.404*t-.149,3.313),.166,.043,cable)
            g.rod(l,(1.201*s,.419*t-.212,3.617),.03,'Steel',7)
    collar=g.make('Tancament • Joan',DECK,1145,1155,parent=hook)
    collar.location=(0,0,-HAUL)
    dup=dupe(collar,'Tancament • espera',DECK,(x,y,BASE_EV),a,begin=1155,end=1158)
    def lanyard(f):
        g=Geo((0.,0.,-HAUL))
        mid=V((0.,0.,HAUL-.78))
        for s in (-1.,1.):
            for t in (-1.,1.):
                eyes=V((s*1.184,.404*t-.217,3.561))
                if f==1155:eyes.z+=.213
                if f>=1156:eyes+=V((-.112*s,-.061*t,.019))
                q=V((s*1.092,.331*t-.191,6.394))
                if f==1155:q+=V((.173*s,.091*t,.071))
                for j in range(7):
                    def fall(p,m,u,h):
                        return p.lerp(m,u)+sin(u*pi)*V((s*.272,t*.369,-.028))*h
                    def link(u):return fall(eyes,q,u,.68 if f==1155 else .039)
                    def tie(u):return fall(q,mid,u,.50 if f==1155 else .019)
                    g.rod(link(j/7.),link((j+1)/7.),.027,'Steel',6)
                    g.beam(tie(j/7.),tie((j+1)/7.),.092,.021,ochre)
                for e in (eyes,q):g.sphere(e,(.081,.075,.091),'Steel',8,5)
        g.rod(mid-V((0,0,.171)),mid+V((0,0,.083)),.119,'Steel',10)
        return g
    g=lanyard(1154)
    o=g.make('Quatre ramals • Joan',DECK,1145,1159,parent=hook)
    o.shape_key_add(name='Tensió',from_mix=False)
    for n,values in [(1155,[(1154,0.),(1155,1.),(1156,0.)]),(1156,[(1155,0.),(1156,1.)])]:
        other=lanyard(n)
        assert len(g.v)==len(other.v)
        shape=o.shape_key_add(name='Destensat '+str(n),from_mix=False)
        shape.data.foreach_set('co',np.asarray(other.v,dtype='f').ravel())
        anim(shape,'value',values)

