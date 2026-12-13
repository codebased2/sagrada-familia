"""Column to vault junctions in the crossing. Section references in geo/creus.py.
One geometric schedule for the cast lifts, shuttering ends and rebar. Quadrants
are local, so x,y are *away* from the centre. The cross has three main stems,
a long straight continuation with a late bifurcation, and two shorter supports.
These form a roughly triangular section readily visible at z=34m."""
from math import copysign
def ribs(x,y,n,at):
    sx=copysign(1.,x);sy=copysign(1.,y)
    def pt(dx,dy,z):
        return (x+sx*dx,y+sy*dy,z)
    def piece(t,p,q,r,w,b,e,hitch=False):
        a=pt(*p);d=pt(*q)
        return (at+t,a,d,r,w,b,round(e),hitch)
    if n==12:
        # Crossing soffit is 60m. Distance from the centre of a pier to the
        # crossing axis is 10.61m. The roots are thicker than the outer limbs.
        j=(-.919,-.938,37.274)
        jj=(-1.466,-1.454,44.572)
        yield piece(13.16,(-.347,-.352,24.541),j,.947,.853,1.07,at+17.07,True)
        yield piece(17.14,j,jj,.849,.839,1.,at+20.713,True)
        for k,(a,b) in enumerate([(-3.21,-1.82),(-1.82,-3.21)]):
            yield piece(20.15+k*.94,jj,(a,b,58.683),.613,.529,1.628,836+sx,False)
        for k in range(2):
            def p(u,v,z):return (u,v,z) if k==0 else (v,u,z)
            split=p(1.329,.072,34.591)
            yield piece(13.913+k*.743,p(.501,.217,24.714),split,.708,.553,1.071,at+18.312+k*.718,True)
            yield piece(18.234+k*.743,split,p(3.433,-.137,43.987),.457,.423,1.6,830+sx,False)
            yield piece(19.606+k*.743,split,p(.946,1.071,43.884),.381,.354,1.563,830+sx,False)
        return
    # The decagonal basalt shafts run diagonally out of the crossing.
    # The outer pair of small ribs die into the 30m vault. Two longer limbs
    # straddle this bay and bifurcate at the level of the upper galleries.
    shift=0 if abs(y)>10 else 1
    for k in range(2):
        def p(u,v,z):return (u,v,z) if k==0 else (v,u,z)
        knot=p(.579,.719,24.896)
        if k==0:yield piece(12.871,(.232,.321,20.804),knot,.737,.634,1.,at+15.55,True)
        yield piece(15.621+k*.742,knot,p(1.904,.722,30.034),.451,.389,1.544,827+sx,False)
        pair=p(-1.844,-.202,32.676)
        yield piece(13.631+k*.719,p(-.393,.061,20.638),pair,.624,.529,1.086,at+18.57,True)
        for l in [-1.,1.]:
            end=p(-2.673,.176+1.182*l,43.885)
            e=(829 if abs(y)>10 else 816)+sx+.368*k
            yield piece(18.073+k*.554+.483*l,pair,end,.386,.331,1.539,e,False)
        # A short splay fills the remaining corner of the neighbouring square.
        yield piece(16.085+k*.66,p(-1.093,-.317,26.144),p(-1.903,-1.879,30.031),.324,.258,1.561,825+sx,False)
def lift_count(p,q):
    return max(1,min(5,round((q[2]-p[2])/3.24)))
def finish(a,p,q):
    return round(a)+lift_count(p,q)-1
def angels(c,x,y,n,at,carving,collar,m):
    for j,(a,p,q,r,w,b,e,d) in enumerate(ribs(x,y,n,at)):
        ncast=lift_count(p,q)
        last=finish(a,p,q)
        for i in range(ncast):
            g=c(round(a)+i,drop=.058)
            carving(g,p,q,r,w,m,8 if r>.521 else 7,.17*j,.213,i/ncast,(i+1)/ncast,.055,1.159,b)
        if d:
            g=c(max(last,min(round(a+1.746),e-1)),drop=.041)
            collar(g,q,w,w*1.681,m,.166*j,n=8)
def replace(X,Y,z):
    # Keep the full triangulated shell over z=42 and mask duplicate stems
    # below it. Do not cut away the lower soffit at 30m on the outside.
    inner=(X<11.376)&(Y<11.376)
    outer=((X>11.312)&(X<16.237)&(Y<9.471))|((Y>11.312)&(Y<16.237)&(X<9.471))
    return ((inner&(z<41.373))|(outer&(z<28.692)))
