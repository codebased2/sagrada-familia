"""One uninterrupted move through the reflected glass with a pull to infinity.
Explicit pan and tilt angles prevent swings as the focus distance shortens."""
from vidre import *
from machina import frenet
STOPS=[
# Frame, XYZ, pan from Passion, elevation, extra, focal length
(933,-9.208,-38.839,.335,59.144,1.96,0,42.996),
(940,-9.581,-38.182,.433,56.755,3.662,0,43.709),
(946,-9.99,-37.596,.589,52.278,5.749,0,44.855),
(953,-10.548,-36.986,.897,46.019,9.071,0,45.83),
(959,-11.003,-36.566,1.196,40.701,10.897,0,46.898),
(966,-11.382,-36.165,1.397,35.263,10.91,0,48.317),
(971,-11.632,-35.815,1.482,30.741,11.109,0,48.79),
(973,-11.704,-35.702,1.513,29.213,11.67,0,47.88),
(977,-11.798,-35.469,1.551,24.348,14.74,0,43.711),
(983,-11.891,-35.026,1.61,16.617,24.978,0,36.399),
(988,-11.994,-34.561,1.659,10.138,35.226,0,32.117),
(994,-12.064,-34.178,1.719,4.778,44.336,0,31.394),
(1000,-12.142,-33.934,1.756,1.622,48.117,0,31.766),
(1006,-12.203,-33.768,1.799,.469,49.019,0,32.452),
(1012,-12.265,-33.678,1.844,.122,49.112,0,33.471)]
def passage():
    def cart(t):
        p,(pan,tilt,_),lens=frenet(STOPS,t)
        a,b=radians(pan),radians(tilt)
        target=V(p)+V((-cos(a)*cos(b),sin(a)*cos(b),sin(b)))
        return p,target,lens
    def plane(t):
        f=933+79*t
        p=V(cart(t)[0])
        q=V((-13.327-(f-963)*.03481,-31.072+(f-963)*.01137,.742))
        focus=V((-13.297,-34.794,blend(1.332,1.59,ease((f-947.)/16.))))
        d=blend((p-q).length,(p-focus).length,ease((f-934.)/18.))
        far=(p-V((-22.535,-33.86,blend(6.56,14.513,ease((f-980.)/13.))))).length
        return 1.0/blend(1./d,1./far,ease((f-975.)/10.481))
    ca=camera('10   Un instant, cent anys',933,1012,cart,stop=3.2,focus=plane)
    anim(ca.data.dof,'aperture_fstop',[(933,2.686),(947,3.029),(958,3.649),(969,4.15),(976,4.517),(987,4.936),(1007,5.966)])
    return ca
