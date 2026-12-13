"""Blancafort Opus 150 in the apse. Two opposing flames in the front pipes.
Visible silhouettes by survey and manual picks in geo/orgue.py. See also
https://www.orguesblancafort.com/caract-en.pdf . The ranks behind the
two faces are schematic. This is the visual casework, not an acoustic model.
"""
from vidre import *
from random import Random
@lru_cache(None)
def materials():
    dark=mat('Interior del tub','1a191b',.618,.217)
    tin=mat('Estany • flautat','c6bcb0',.178,.812)
    flash=mat('Llavi del flautat','ded7c7',.13,.86)
    zinc=mat('Zinc • cos posterior','968d7f',.398,.679)
    brass=mat('Registre daurat','ca9945',.231,.732)
    cedar=pbr('Orgue • cedre','69371c','weathered_brown_planks',2.32,.317,.0017,.462,.33,.00041)
    return dark,tin,flash,zinc,brass,cedar
def mouth(g,x,y,foot,mid,high,r,inclination,az,visible):
    # Bright rolled lip. The holes at the top are almost black at a grazing angle.
    g.frame((x,y,.0),az)
    dark,tin,flash,zinc,brass,cedar=materials()
    n=22 if visible else 12
    body=tin if visible else zinc
    top=[(r*u,r*v,high+inclination*r*v) for u,v in loop(n)]
    rings=[[(u,v,mid+.011) for u,v,z in top],[(u,v,z-.014) for u,v,z in top],top]
    g.strip(rings,body,True,False,True)
    inner=[(.917*u,.917*v,z-.0031) for u,v,z in top]
    g.strip([top,inner],flash,True,False)
    g.strip([inner,[(u,v,z-.312) for u,v,z in inner]],dark,True,True,True)
    g.panel([(u,v,z-.012) for u,v,z in inner],dark)
    g.lathe(0,0,[(foot,.013),(foot+.059,r*.31),(mid-.046,r*.976),(mid-.019,r),(mid-.012,r)],tin,n,smooth=True)
    g.cyl(0,0,mid-.031,mid+.025,r*.916,dark,n)
    g.box((0,-r*.926,mid),(.728*r,.163*r,.432*r),dark)
    g.panel([(-.438*r,-r*1.014,mid+.17*r),(.438*r,-r*1.014,mid+.17*r),(.357*r,-.932*r,mid+1.01*r),(-.357*r,-.932*r,mid+1.01*r)],flash)
    if visible:
        g.hoop(0,0,mid-.028,r,.0038,flash,n)
        g.hoop(0,0,foot+.052,r*.341,.0061,brass,n)
    g.frame()
def organ():
    dark,tin,flash,zinc,brass,cedar=materials()
    # The two cases reflect one another. The upper chorus rises on the outer edge of each half.
    count=0
    for s in (-1,1):
        g=Geo();rng=Random(17341+s)
        x=s*3.194+.077
        g.box((x,31.459,2.723),(3.349,2.231,2.512),cedar)
        for j in range(24):
            dx=(j-11.5)*.139
            y=29.754+.757*(abs(dx)/1.661)**1.88
            h=3.558+.402*(abs(dx)/1.661)**1.583
            g.box((x+dx,(y+32.2)/2.,(1.6+h)/2),(.141,32.2-y,h-1.585),cedar)
            g.box((x+dx,y-.008,(1.6+h)/2),(.013,.021,h-1.582),'432d24')
            g.box((x+dx,y+.076,h+.028),(.139,.183,.063),'975722')
            g.box((x+dx,y+.076,h+.068),(.143,.154,.016),brass)
        for y in [31.096,31.834]:
            g.box((x,y,3.827),(3.206,.272,.12),brass)
            g.box((x,y,5.268),(3.205,.056,.073),zinc)
        # 21 bright façade mouths. The flame apex sits inside centre.
        for j in range(21):
            u=(j-10)/10.
            lo=3.513+.517*abs(u)**1.677
            mid=4.571+.094*u
            hi=8.796-3.917*(abs(u+.246)/1.246)**.786
            if u<-.246:hi=8.796-2.567*(abs(u+.246)/.754)**1.028
            dx=s*(1.566*u)
            y=29.82+.592*u*u
            radius=.062+.015*(1-abs(u))**.863
            mouth(g,x+dx,y,lo,mid,hi,radius,1.3,s*.553*u,True)
        # Smaller flame, rising through the outer group.
        for j in range(11):
            d=(j-5.)/5.
            dx=s*(.831+.717*d)
            y=30.701+.197*d*d
            mouth(g,x+dx,y,3.82,4.744,8.682-1.693*abs(d)**1.264,.059+.010*(1.-abs(d)),1.16,s*.511*d,True)
        # Fourteen real 16-foot pipes face into the ambulatory.
        for j in range(14):
            u=(j-6.5)/6.5
            dx=1.484*u*s
            y=32.402-.071*abs(u)
            mouth(g,x+dx,y,3.717,4.372,7.198-1.147*abs(u-.347)**1.111,.088+.022*(1.-abs(u-.149)),1.871,pi-.266*s*u,False)
        # 700 shorter pipes per case, behind the visible fronts.
        for k in range(14):
            for j in range(50):
                u=(j-24.5)/24.5
                dx=1.515*u
                y=30.907+.095*k
                height=.517+2.353*(1.-.786*abs(u+.152))**1.226*(.466+.474*(k%5)/5)
                g.cyl(x+dx,y,3.864,3.864+height,.018+.007*(1.-abs(u)),zinc,7)
        count+=746
        for a in [-1,1]:
            for j in range(13):
                y=30.569+j*.138
                hi=5.314+.331*sin(.21*j)
                g.box((x+a*1.626,y,(hi+3.92)*.5),(.051,.143,hi-3.917),cedar,.21)
            for j in range(4):
                g.box((x+1.35*a,31.481,3.181+j*.439),(.408,.219,.086),'281a12')
        ob=g.make('Blancafort OM · op. 150 / '+('Marina' if s>0 else 'Sardenya'),CHANCEL)
        ob['Nominal pipes represented']=746
    note('Flautats • dos cossos',count)

