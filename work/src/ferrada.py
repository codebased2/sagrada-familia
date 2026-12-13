"""Two rope-access technicians finishing Mary's fork. The sling pins and the
granite stirrups belong to the actual mast. Blue jackets and white hats after
the November 2021 high view, arquiu qa/armadura/06.jpg. The technicians are
original extras using the same capture library as the cross assembly.
"""
from manto import *
from muntadors import crew,vest,DISGUISE,COS,posed,keep
def guides():
    zinc=inox()
    belt=mat('Marina • amarratge','d77d22',.554)
    steel=mat('Marina • corda','c1aa89',.671)
    for i,k in enumerate([1,-1]):
        a=.358641+pi/3. if k==1 else .358641-pi/3.
        X=V((cos(a),sin(a),0.));Y=V((-sin(a),cos(a),.0));Z=V((0.,.0,1.))
        offset=.073 if k==1 else -.161
        z=130.431 if k==1 else 130.593
        pier=P+X*1.676+Y*offset+Z*z
        t0=1070.891+i*.832;t1=1094.618+i*2.479
        g=Geo(pier,a)
        # Fixed strop and the band clamping the mast.
        for s in (-.183,.183):
            g.box((-.498,s,-.031),(1.075,.053,.051),zinc)
            g.rod((.022,s,-.063),(-.54,s,-.517),.021,zinc,8)
            g.rod((-.437,s,.028),(-.437,s,-.274),.034,zinc,8)
        for j in range(7):
            g.box((-.272+j*.072,.0,-.046),(.057,.619,.052),zinc)
        g.box((-.056,.0,-.067),(.566,.681,.027),'3c4349')
        hook=V((-.312,.321*k,133.464-z))
        for j in range(3):
            g.rod(hook,hook+V((-.102,-.169*k,-.037*j)),.043,zinc,8)
        for u in (-.047,.047):
            # Traverse line around the hip and over the top carabiner.
            path=[hook+Y0 for Y0 in (V((.0,u,.0)),V((.448,.136*k+u,-.461)),V((.506,.006*k+u,-1.273)),V((.461,.071*k+u,-3.824)),V((.386,.112*k+u,-6.994)),V((1.219,.01*k+u,-8.33)))]
            g.pipe(path,.0124,belt if u>0 else steel,6)
        g.make('Cinta • coronament %d'%i,OBRES,1069,1116)
        start=1070;end=1116
        heading=a-pi/2.+.037*k
        seed=210+i*2
        def descend(t):
            return -.014+.019*(1.-ease((t-t0)/3.14))+.059*sin(pi*ease((t-t1)/2.627))+5.78*ease((t-t1-3.01)/10.568)
        def offdeck(t):
            # Move beyond the grating, turn over the edge, then lower on the line.
            lean=ease((t-t1)/2.918)
            turn=ease((t-t1-1.47)/5.624)
            return X*(.617*lean-.092*turn)+Y*(-k*.512*turn)-Z*descend(t)
        def belay(palm,seed,p):
            frames=list(range(start-1,end+1))
            positions=[]
            anchor=p+X*.172+Y*(.339*k)+Z*(133.026-z)
            for t in frames:
                at=palm[t]+offdeck(t)
                cleat=at+X*.037
                g=Geo()
                path=[anchor.lerp(cleat,u)+sin(u*pi)*(X*.151+Y*.157*k) for u in np.linspace(.0,1.,14)]
                g.pipe(path,.0123,steel,6)
                h=p+X*.181-Y*.064*k+Z*.929+offdeck(t)
                g.pipe([cleat.lerp(h,u)+sin(u*pi)*(X*.175-Z*.187) for u in np.linspace(.0,1.,12)],.012,belt,6)
                g.rod(h,h+.067*Z,.039,zinc,6)
                positions.append(g.v)
            tris=np.array([(p[0],p[j],p[j+1]) for p in g.f for j in range(1,len(p)-1)],'i')
            line=posed('Coronament • guia %d'%i,np.array(positions),tris,None,None,start,steel)
            keep(line,OBRES);show(line,start,end)
        ob=crew(pier,heading,'look' if i==0 else 'hammer',1.692+.073*i,start,end,seed,('rhand' if k<0 else 'lhand',belay))
        ob.data.materials[1]=vest(7+i,1)
        ob.data.materials[0]=vest(7+i,0)
        ob.data.materials[2]=vest(7+i,2)
        for c in ob.children:
            if c.name.startswith('Protecció'):
                for j,m in enumerate(c.data.materials):
                    if m and 'casc' in m.name:c.data.materials[j]=mat('Maria • casc blanc','ede6d6',.357,.031)
        anim(ob,'location',[(t,pier+offdeck(t)) for t in range(start-1,end+1)])

