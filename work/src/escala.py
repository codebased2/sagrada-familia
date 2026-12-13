"""Temporary octagonal putlogs at the crowns of the two apse stair turrets.
Contact starts inside the drum. Progress up one bay at a time and strike from above."""
from assembly import *
from performance import play
def steps(c,t,x,y,sgn,cat):
    phase=0. + (.218 if sgn>0 else -.123)
    r=Random(9182+sgn)
    for i in range(12):
        a=phase+i*pi/6;b=phase+(i+1)*pi/6
        time=t+41+int(i*.288)
        end=t+63-int(i*.217)
        g=Geo((x,y,0))
        g.rod(polar(0,0,33.812,4.223,a),polar(0,0,35.896,6.214,a),.127,'Timber',8,.103)
        g.rod(polar(0,0,35.801,3.816,a),polar(0,0,35.802,6.448,a),.126,'Timber',8,.116)
        g.rod(polar(0,0,35.763,5.921,a),polar(0,0,34.479,4.369,a),.077,'Formwork',7)
        g.make('Permòdols • tram %02d'%i,cat,time,end)
        for j in range(4):
            g=Geo((x,y,0))
            z=35.942+2.381*j
            z1=z+2.412
            start=time+1+int(j*1.543);finish=end-1-j
            A=6.16-.107*j;B=A-.107
            rho=4.984-.258*j
            for h,m in ((A,'Timber'),(rho,'Formwork')):
                P=polar(0,0,z-.193,h,a)
                Q=polar(0,0,z1+.317,h-(.107 if h==A else .258),a)
                g.rod(P,Q,.077,m,7,.066)
                g.rod(polar(0,0,z-.092,h,a-.019),polar(0,0,z-.091,h,b+.037),.077,'Timber',7)
                g.cyl(P[0],P[1],z-.151,z-.027,.099,'Rope',8)
            g.rod(polar(0,0,z+.218,A,a),polar(0,0,z1-.059,B,b),.061,'Timber',7)
            g.rod(polar(0,0,z-.088,rho-.401,a),polar(0,0,z-.087,A+.22,a),.077,'Timber',8)
            for n in range(4 if (i+j)%3 else 3):
                rad=A-.262-n*.282
                g.beam(polar(0,0,z+.029,rad,a-.019),polar(0,0,z+.021,rad,b+.027),.262,.078,r.choice(['Formwork','Timber','Formwork']))
            if j in (0,3):
                g.rod(polar(0,0,z+.927,A-.078,a-.013),polar(0,0,z+.919,B+.018,b+.033),.047,'Formwork',7)
            g.make('Taulons • coronament %d • %d'%(i,j),cat,start,finish)
            if j==3 and i in (1,5,8,10) and start+2<finish:
                a0=.5*(a+b)
                p=polar(x,y,z+.073,5.071,a0)
                play(cat,p,a0-pi/2,'ctend' if False else 'cguide',r.uniform(1.59,1.81),start+1,finish-1,start,10,False,cap='776458',costume=i%3)

