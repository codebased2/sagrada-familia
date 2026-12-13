"""Ten. Two cuts. A walk through the coloured projections at floor level,
then the point of view of a second visitor. The pocket camera on the visitor's
rig has its own Cycles rendering from the actual lens, see src/pantalla.py."""
from vidre import *
from machina import frenet

lower=[
(933,-8.846,-39.391,.287, -13.849,-30.567,.424,42.849),
(942,-9.112,-38.796,.352,-13.862,-30.858,.657,43.718),
(953,-9.466,-37.946,.491,-13.95,-31.039,.973,44.763),
(959,-9.689,-37.427,.62,-14.022,-31.074,1.249,45.327),
(964,-9.843,-37.017,.776,-14.132,-31.128,1.573,45.831)]
upper=[
(965,-11.077,-36.475,1.207,-14.559,-34.049,2.035,43.67),
(972,-11.331,-36.048,1.354,-14.478,-34.174,1.951,46.126),
(980,-11.54,-35.797,1.468,-14.427,-34.317,1.912,48.113),
(988,-11.687,-35.595,1.491,-14.35,-34.165,1.862,49.836),
(995,-11.826,-35.328,1.49,-14.441,-34.186,2.127,44.05),
(1001,-11.983,-34.853,1.483,-15.643,-33.933,3.49,37.345),
(1007,-12.106,-34.121,1.584,-17.582,-33.78,6.691,31.418),
(1012,-12.184,-33.934,1.697,-18.269,-33.616,8.571,31.651)]
def staged():
    def low(t):return frenet(lower,t)
    def high(t):return frenet(upper,t)
    def foot(t):
        p=V(low(t)[0]);f=933+31*t
        q=V((-13.541-(f-963)*.04586,-31.371+(f-963)*.01904,.787))
        return (q-p).length
    def viewer(t):
        p,q,l=high(t)
        d=(V(p)-V((-13.323,-34.74,1.581))).length
        return blend(d+.09,(V(p)-V((-22.535,-33.86,6.56))).length,ease((t-.613)/.259))
    ca=camera('10a   Un pas dins del color',933,964,low,stop=2.487,focus=foot)
    cb=camera('10b   Vitralls de ponent',965,1012,high,stop=3.631,focus=viewer)
    anim(cb.data.dof,'aperture_fstop',[(965,3.17),(972,3.342),(985,3.531),(995,4.214),(1007,5.942)])
    return ca,cb

