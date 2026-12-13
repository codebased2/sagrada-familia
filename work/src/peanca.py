"""Last complete upper panel observed from a circling camera in 2025."""
from vora import *
from elevador import paint
BASESEAT=V((*XY['X'],.0))
A=11;DIR=(A+.5)*T/12.
U=V((cos(DIR),sin(DIR),.0));W=V((-sin(DIR),cos(DIR),.0))
FINAL=BASESEAT+U*(top_r(151.266)-.351)+ZZ*154.859
def liftarc():
    # Jib slews to this azimuth before paying out the final three metres.
    points=[(1200.76,4.132,-10.614,5.732,.259),
            (1201,3.852,-9.471,5.731,.249),(1202,2.441,-5.351,4.786,.157),
            (1203,1.471,-2.664,3.751,.111),(1204,.707,-.883,2.623,.067),
            (1205,.172,-.194,1.127,.026),(1206,.046,-.027,.349,.006),(1207,.009,-.006,.051,.001),
            (1208,.0,.0,.0,.0),(1209,.0,.0,-.127,.0),(1210,.31,-.312,2.561,.128),
            (1212,3.614,-3.484,5.912,.557),(1215,6.74,-6.643,9.382,.921),
            (1218,4.812,-7.728,17.824,-.473),(1219,3.682,-6.727,17.24,-.429)]
    return [(t,*(FINAL+V((x,y,z))),angle) for t,x,y,z,angle in points]
def upper(hook):
    y,s,rust,iron,blue,cobalt,cement,foil,alert,zinc,rail=paint()
    strap=mat('Corda • cinta doble','c94524',.622)
    g=Geo(BASESEAT-FINAL)
    from random import Random
    blank(g,A,146.431,151.266,Random(14512+13+A))
    for u in [-1.,1.]:
        p=U*(top_r(151.266)-.39)+ZZ*151.262+W*.617*u
        g.beam(p-W*.124,p+W*.124,.144,.033,zinc)
        g.rod(p-ZZ*.21,p+ZZ*.175,.037,iron,8)
        for t in (-.083,.083):
            v=p+W*t
            g.rod(v,v+ZZ*.044,.021,iron,6)
        g.rod(p-U*.094+ZZ*.16,p+U*.094+ZZ*.16,.047,rail,9)
    fly=g.make('Dovella i espàrrecs • 146,43',JEWELS,1201,1209,parent=hook)
    seat=fly.copy();seat.parent=None;seat.animation_data_clear();seat.location=FINAL
    group(JEWELS).objects.link(seat)
    seat.name='Dovella • puntal acabat';show(seat,1209)
    def sling(sag):
        tape=Geo()
        for u in [-1.,1.]:
            p=-.039*U-ZZ*(3.597-.16-sag)+W*.617*u
            for sign in [-1.,1.]:
                q=p+U*(.07*sign)
                mid=q+ZZ*2.484+W*.177*u
                tape.rod(p,q,.071,iron,9)
                tape.beam(q,mid,.099,.041,strap)
                tape.beam(q.lerp(mid,.014),q.lerp(mid,.172),.121,.067,blue)
                tape.beam(q.lerp(mid,.824),mid,.127,.067,blue)
                for t in [-1.,1.]:
                    tape.rod(q+W*.033*t,mid+W*.033*t,.007,foil,5)
                tape.rod(mid+U*.041*sign,ZZ*-.071,.034,zinc,8)
                tape.beam(mid,mid+.114*ZZ,.126,.123,alert)
            tape.rod(mid+U*.088,mid-U*.241,.043,rail,9)
        tape.beam(mid+U*.103,mid-W*1.594+U*.103,.157,.192,y)
        for d in [-.076,.092]:
            p=mid+ZZ*d
            tape.beam(p+U*.106,p-W*1.598+U*.106,.19,.045,iron)
        ringfv(tape,.0,.0,-.149,.157,.031,iron,18,1.317)
        return tape
    straps=sling(.0)
    o=straps.make('Cinta i balancí • mur superior',JEWELS,1201,1219,parent=hook)
    o.shape_key_add(name='A tensió',from_mix=False)
    a=o.shape_key_add(name='Destensat',from_mix=False)
    a.data.foreach_set('co',np.array(sling(.127).v,'f').ravel())
    anim(a,'value',[(1208,.0),(1209,1.),(1210,.0)])

