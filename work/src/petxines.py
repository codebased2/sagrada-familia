"""Bearing frames, decking and the successive quarters of the pendentives.
The sequence is an interpretation of the shoring and turnover of the
short reusable trusses. SF04 page 6 and the CSIC paper on the mixed method
for the side aisles, nave and central vaults. The scan supplies the soffit.
"""
from encofrats import *
import numpy as np
def coursing(x,y,z,middle,north,nave,previous):
    # Alternating work fronts meet over the four longitudinal and transverse
    # sets of guides. No random per-triangle lag on the survey.
    X=np.abs(x);Y=np.abs(y)
    A=np.maximum(X,Y);B=np.minimum(X,Y)
    sign=(x>.0).astype('i');south=(y<.0).astype('i')
    # The four decagonal imposts in the 30 m vault, then the 45 m bays.
    exterior=np.where(X>22.5,818,815)+sign+south
    outside=np.where(z<32.5,exterior-3,exterior+np.where(z>=42,1,0))
    # Side wall back to crossing. Complete piers, webs, cell and key,
    # one eight-sided vault at a time.
    diagonal=np.abs(X-Y)
    order=(X<Y).astype('i')
    diagonal_time=823+south+2*sign
    zone=np.where(A>=11.73,1,0)
    haunch=diagonal_time+np.where(z<38.,0,1)+np.where(z>=44.8,1,0)
    lower=np.where(A>13.2, np.minimum(outside+3,haunch),haunch)
    saddle=826+south+sign+order+np.where(diagonal<5.,0,1)+np.where(z<43.,0,1)
    rim=830+south+sign+order+np.where(diagonal<3.06,0,1)
    high=832+south+sign+np.where(A>5.891,0,1)+np.where(B>2.9,0,1)
    core=836+sign+np.where(np.hypot(X,Y)>3.312,0,1)
    crossing=np.where(A>=10.641,lower,np.where(z<45.164,saddle,
        np.where(z<50.694,rim,np.where(A>4.216,high,core))))
    # The extensions of the nave directly in front of and behind the
    # crossing rest on the same corner columns.
    wing=np.where(B>6.07,lower,saddle)
    corners=np.where(A>10.641,wing,crossing)
    previous=np.where(middle,np.where(X>14.778,outside,corners),previous)
    # Order each chapter of the crown around the apse. The massive drum
    # at the springing is in place before the high angled vaults.
    hip=np.hypot(x,y-23.5)
    f=811+np.floor(np.clip(16.-hip,0,7)*.774)+sign+(y<20)
    drum=821+np.floor(np.clip(z-33.0,0,19.)*.441)+sign+south
    dome=832+np.floor(np.clip(z-49.,0,21.)*.371)+sign+(hip<4.)
    apse=np.where(z<35.,f,np.where(z<49.,drum,dome))
    previous=np.where(north,apse,previous)
    # Temporary boards carry the Catalan tiled sails during this span.
    return previous

def undercroft(cat):
    orange,gold,zinc,light,red,green=tubes()
    rng=Random(18820521)
    c=Course('Petxines • recolzament de l’arc',cat)
    # A sliding pair of low transverse beams at each side of the lantern.
    # Supports extend from the upper corners of the shoring towers, not the
    # floor of the nave. Work boards and centring are pulled in pairs.
    for k in range(4):
        az=k*pi/2
        b0=[817,816,819,817][k]; b1=[839,840,838,840][k]
        def p(x,y,z):return (x*cos(az)-y*sin(az),x*sin(az)+y*cos(az),z)
        mat0=[red,green,orange,zinc][k]
        for t in [-1,1]:
            g=c(b0+(t>0),None,0,b1,.061)
            for x in [7.721,10.861,13.621]:
                foot=p(x,t*7.486,38.971)
                target=p(x,t*7.486,40.871)
                g.beam(foot,target,.153,.153,light)
                g.rod(foot,p(x-.819,t*7.463,40.771),.064,mat0,8)
                g.rod(foot,p(x+.996,t*7.463,40.771),.064,green,7)
            for x in (7.496,10.207,13.59):
                warren(g,p(x,t*7.439,40.671),p(x,t*.0,40.671),mat0,zinc,1.334,1.131,.085)
            warren(g,p(7.484,t*7.456,40.681),p(14.122,t*7.456,40.681),green,light,1.343,1.163,.066)
            for j in range(7):
                h=t*(7.384-j*1.111)
                begin=b0+2+(j//2)+(t>0)
                struck=b1-2-(j//3)
                g=c(begin,None,0,struck,.053)
                joist(g,p(7.229,h,40.985),p(14.243,h,40.985),gold,.439,.197)
                for l in range(7):
                    x=7.921+l*.91
                    z=44.17-.051*abs(h)+.222*cos(x*.811)
                    g.cyl(*p(x,h,41.013),z-.17,.044,orange if (j+l)%2==0 else zinc,6)
                    g.cyl(*p(x,h,z-.314),z,.067,light,7)
                    g.box(p(x,h,z),(.379,.33,.099),red,az)
                    g.rod(p(x,h,41.831),p(x+(-1)**j*.831,h,z-.159),.029,light,6)
                for side in range(2):
                    x=7.581+3.64*side
                    g=c(begin+1,None,0,struck-1,0.)
                    for i in range(4 if j in (0,3,6) or side==1 else 2):
                        y=h-t*(.074+.274*i)
                        g.beam(p(x,y,41.248),p(x+3.591,y,41.248),.263,.076,board(rng.choice([1,1,3,2,4])))
                # A band of hoists and inclined shores between both levels.
                if j in [0,1,3,5]:
                    g=c(begin+3,None,0,struck-1,.061)
                    g.rod(p(8.177,h,40.352),p(6.795,h,51.282),.071,red,8)
                    g.rod(p(8.327,h,43.391),p(6.842,h,47.853),.051,light,7)
                    g.rod(p(7.616,h,46.316),p(10.448,h,41.135),.067,green,7)
                    g.beam(p(7.647,h,45.012),p(8.168,h-t*1.126,45.047),.077,.081,zinc)
        # Narrow boarding along the outer edge, over the twelve apostle piers.
        for i in [-1,1]:
            g=c(b0+5,None,0,b1-2,0.)
            x=13.471 if i>0 else 7.733
            for h in [-7.274,-5.174,-3.074,-.974,1.126,3.226,5.326,7.426]:
                g.rod(p(x,h,41.121),p(x,h,42.346),.033,orange,6)
            for z in [41.773,42.293]:
                g.rod(p(x,-7.274,z),p(x,7.426,z),.031,zinc,6)
    c.build()

