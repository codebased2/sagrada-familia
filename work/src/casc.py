"""Hard-hat rear shell details. Follow the actual helmet rings and
pitch so a retroreflective strip and vent trims stay adhered through motion.
"""
from common import *
def detail(g,m,rim,strap,buckle,dark,variant):
    rubber=mat('Ajust • goma perfilada','39393a',.518)
    grey=mat('Ajust • visor','797a75',.342,.123)
    pale=mat('Ajust • etiqueta','d1d0c8',.491,.071)
    clip=mat('Ajust • regulador','aa381d' if variant<0 else '266074',.612,.018)
    gold=mat('Ajust • rebló','968573',.388,.57)
    zvals=[.0083,.0114,.014,.027,.034,.049,.061,.071,.077,.081,.083,.0837]
    rvals=[1.04,1.057,1.017,1.014,.968,.913,.821,.694,.518,.296,.134,.019]
    def pt(u,z,p=.004):
        return rim(u+pi*.5,np.interp(z,zvals,rvals)+p,z)
    def label(u1,u2,z1,z2,M,delta=.004,n=11):
        steps=np.r_[z1,[z for z in zvals if z1<z<z2],z2]
        grid=[[pt(a,z,delta) for a in np.linspace(u1,u2,n)] for z in steps]
        g.strip(grid,M,False,False,True)
    # Continuous rear trim, straps, and a low-profile wheel with finger grips.
    g.pipe([pt(a,.015,.006) for a in np.linspace(-1.311,1.311,51)],.00081,m,6)
    g.pipe([(.0576*cos(a),.0065+.073*sin(a),.00274+.0008*sin(a)) for a in np.linspace(-.2,pi+.2,47)],.00382,rubber,7)
    for sign in [-1,1]:
        trace=[]
        for t in np.linspace(.0,1.,12):
            trace.append((sign*(.006+.036*t),.0842-.019*t**1.91,.00441-.001*t))
        g.pipe(trace,.0047,rubber,10)
        g.pipe([V(v)+V((.0,.002,.00337)) for v in trace],.00121,clip,7)
        for q in trace[4:10]:
            v=V(q)+V((0.,.0042,0.))
            g.rod(v-ZZ*.002,v+ZZ*.002,.00041,dark,6)
    for lo,hi,r,M in [(.079,.0833,.0123,dark),(.0834,.0863,.01071,grey),(.0863,.0913,.00988,buckle),(.0913,.0925,.00916,rubber),(.0925,.0931,.00564,clip),(.0931,.0935,.00303,gold)]:
        g.rod((0.,lo,.0037),(0.,hi,.0037),r,M,28)
    for a in circle(26):
        v=V((.00964*cos(a),.0861,.0037+.00964*sin(a)))
        g.rod(v,v+YY*.00541,.000753,rubber,6)
    g.rod((.0,.0935,.0037),(.0,.09372,.0037),.00091,buckle,6)
    # Four cut-in air slots and a lipped rim with recessed backing.
    for s in [-1.,1.]:
        for j in range(5):
            u=s*(.514+.162*j);v=u+s*.049
            z=.0452-.0011*j
            label(min(v,u)-.016,max(v,u)+.016,z-.0021,z+.0069,rubber,.0052)
            label(min(v,u)-.007,max(v,u)+.005,z-.0013,z+.0057,dark,.0067)
            outline=[pt(u,z-.0017,.0057),pt(v,z-.0017,.0057),pt(v,z+.0067,.0063),pt(u,z+.0067,.0063)]
            g.pipe(outline,.000934,m,7,True)
        label(s*.443,s*.784,.021,.028,grey,.00471)
        label(s*.462,s*.765,.022,.0268,pale,.0058)
        for k in range(4):
            p=.516+k*.058
            label(s*p,s*(p+.02),.022,.0268,grey,.0072,3)
        for i in [0,1]:
            a=s*(.991+i*.249)
            q=pt(a,.0185,.00241);t=V((-sin(a),cos(a),0.))
            g.rod(q,q+.00174*t,.00234,gold if i==0 else rubber,12)
    label(-.231,.231,.0223,.0394,pale,.0053)
    label(-.218,.214,.0231,.0278,clip,.0076)
    label(-.209,-.124,.0289,.0384,clip,.0076)
    for k in range(11):
        l=-.091+.027*k
        r=l+(.015 if k%4 else .006)
        label(l,r,.0291,.0331 if k%3 else .0347,dark,.0078,2)
    for k in range(3):label(-.099,.136-k*.026,.03455+k*.00134,.03511+k*.00134,grey,.0078)
    # Wear at the raised crown.
    for u in [-.336,-.193,.193,.336]:
        w=np.linspace(.048 if abs(u)>.2 else .053,.0796,21)
        g.pipe([pt(u*(z/.054)**1.37,z,.007) for z in w],[.00163*sin(pi*(i+.1)/len(w))**.6 for i in range(len(w))],m,9)
ZZ=V((0,0,1));YY=V((0,1,0))
