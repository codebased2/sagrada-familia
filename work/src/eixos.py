"""Local field coordinates for the two families of streets, in metres.
A very small rotation in the street grid can be measured relative to the axis
of the church. Corner residuals in the georeferenced plans are 1–3 metres."""
from math import copysign
_spacing=133.46
def survey_axis(d,k):
    # d=0 long streets parallel to the nave, d=1 parallel to the transept
    if d==0:return -72.65+_spacing*(k+1) if k<0 else 74.91+132.54*k
    return -66.81+_spacing*(k+1) if k<0 else 63.92+_spacing*k
def site_xy(d,k,s,delta=0.):
    a=survey_axis(d,k)+delta
    if d:return (s,a+.0159*s)
    return (a-.0159*s,s)
def street_segment(d,k,j):
    # Exact distances along the line between the neighbouring crossing roads.
    a=survey_axis(d,k)
    return tuple((survey_axis(1-d,j+i)+(-.0159 if d else .0159)*a)/(1+.0159**2) for i in [-1,0])
def offset(k):return survey_axis(int(k>=2),-1+k%2)
def point_xy(k,s,v):
    return site_xy(int(k>=2),-1+k%2,s,v-offset(k))
def roadbase(x,y):
    # Corner grades are relative to 32.09 m. Keep the church setting-out plane.
    u=(x+72.5)/147.5;v=(y+66.5)/130.7
    return (31.3-1.80*u)*(1-v)+(34.7-1.1*u)*v-32.09
def ramp(t):
    t=min(1.,max(0.,t))
    return t*t*(3.-2.*t)
def grade(x,y,terrain,r):
    t=ramp(max((abs(x)-54.)/12.,(abs(y)-51.)/10.))
    if not t:return 0.
    if r>=371:return terrain
    h=roadbase(x,y)
    # Flat water datum. A low artificial bank rises to meet the eastern park walks.
    if 81.<x<174 and abs(y)<49.:
        k=ramp(max((abs(x-126.)-29.)/15.,(abs(y)-27.)/19.))
        h=k*h+(1.-k)*roadbase(126.,0.)
    return t*(h+(terrain-h)*ramp((r-193.)/178.))
