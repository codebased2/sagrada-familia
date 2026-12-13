"""Survey-based colour, chronology and working access to the Nativity façade."""
from assembly import *
register_dir=BASE/'qa/pedra/delivery'
def mortar(mm,frame):
    # Neutral scalar contrast in measured UV space. No specular or normal is taken
    # from a photograph. The coloured bounce, exposure and direct sun are computed in Cycles.
    for j,m in enumerate(mm):
        nt=m.node_tree;bs=nt.nodes.get('Principled BSDF')
        prev=bs.inputs['Base Color'].links[0].from_socket
        tex=pic(nt,register_dir/'detail'/('detail%02d.png'%j),797,852,True)
        tex.interpolation='Linear';tex.label='Detall · 16 càmeres'
        split=nd(nt,'ShaderNodeSeparateColor',1103,853)
        edge(nt,tex.outputs[0],split.inputs[0])
        gain=nd(nt,'ShaderNodeMath',1355,824);gain.operation='MULTIPLY_ADD'
        gain.label='Detall sobre gris neutre'
        edge(nt,split.outputs['Red'],gain.inputs[0])
        v=float(option('contrast','1.325'))
        gain.inputs[1].default_value=v;gain.inputs[2].default_value=1.-128./255*v
        grade=nd(nt,'ShaderNodeHueSaturation',1035,156)
        edge(nt,prev,grade.inputs['Color'])
        grade.inputs['Saturation'].default_value=.861
        grade.inputs['Hue'].default_value=.512
        grade.inputs['Value'].default_value=.917 if frame<570 else .807
        out=mix(nt,grade.outputs[0],gain.outputs[0],'MULTIPLY',1.,1515,329)
        edge(nt,out,bs.inputs['Base Color'])
        bs.location=(1840,327)
        nt.nodes.get('Material Output').location=(2250,308)
        bs.inputs['Specular IOR Level'].default_value=.246
        bs.inputs['Roughness'].default_value=.811
        for q in nt.nodes:
            if q.type=='BUMP':
                q.inputs['Distance'].default_value=.0128;q.inputs['Strength'].default_value=.552
def periods(c,base,ang,f,x,y,z):
    # Registration masks on all 499999 triangles of the uncropped source.
    fp=register_dir/'period'
    a=dict(np.load(fp/'suggestions.npz'))
    b=dict(np.load(fp/'side_gables.npz'))
    # The central figure is visible on a 1917 cover. Two side groups are recorded complete in 1934.
    for n,label in enumerate(['faith_inner_left','faith_inner_right']):
        when=522+n*2
        f=np.where(a[label],when,f)
        g=c(291+3*n,base,ang,struck=when)
        x0=8.76 if n==0 else 12.75
        for i in range(6):
            g.roughblock(x0,-4.21,5.815+(i+.5)*.367,1.604,.963,.367,.018,NAT if i%3 else REL,.009)
            if i==0:g.roughblock(x0,-4.59,5.851,1.67,.668,.089,.016,CUT,.007)
        for s in (-1,1):
            g.cyl(x0+.74*s,-4.633,5.75,8.037,.093,CUT,7)
    f=np.where(a['coronation'],575.,f)
    f=np.where(a['annunciation'],581.,f)
    f=np.where(b['hope_upper'],454.,f)
    f=np.where(b['faith_upper'],462.,f)
    return f
def gate(c,x,w,d,h,j,base,ang):
    # Board-and-rail barriers visible in COAC12. Light can pass through to the other side.
    g=c(287+j,base,ang,struck=572)
    rng=Random(2034+j)
    # Bottom shoes, head pieces and rising brace.
    z0=1.562;y0=-d+.121
    middle=j in (1,2)
    height=1.379 if middle else 1.99
    length=w*2-.083
    width=.12 if middle else .155
    for sign in (-1,1):
        g.box((x+sign*(w-.037),y0,z0+.5*height),(.112,.158,height+.21),'Timber')
        for zz in [z0+.186,z0+height-.117]:
            g.box((x+sign*(w-.071),y0-.082,zz),(.279,.057,.054),'Wrought')
            g.sphere((x+sign*(w-.133),y0-.113,zz),(.023,.016,.026),'Steel',7,5)
    for zz in [.166,height-.102]:g.box((x,y0+.054,z0+zz),(length,.066,.124),'Timber')
    for k in range(round(length/.142)):
        xx=x-length/2+.091+k*.142
        col=rng.choice(['64503a','60482f','77634c','Timber','745740'])
        g.roughblock(xx,y0,z0+height/2,width*.75,.067,height+rng.uniform(-.087,.066),.003,col,.004,.016*sin(2.*k))
    s=1 if j in [1,3] else -1
    g.beam((x+s*(w-.098),y0-.077,z0+.18),(x-s*(w-.116),y0-.077,z0+height-.126),.085,.119,'Formwork')
    # Timber bridges as in period photographs. No tall sealed doors here.
    g=c(288+j,base,ang,struck=572)
    for i in range(17):
        g.box((x,-.177-.381*i,1.517),(2*w-.019,.365,.126),'Formwork',.004*sin(i+.182))
    for s in [-1,1]:
        g.beam((x+s*.697,-6.779,1.387),(x+s*.697,.311,1.39),.117,.162,'Timber')
    if not middle:return
    # Front key of the central trumeau shown from the inclined path.
    if j==1:
        g=c(286,base,ang)
        g.cyl(.013,-2.017,1.327,5.851,.177,CUT,13,.124)
        g.lathe(.013,-2.017,[(1.35,.387),(1.811,.353),(2.093,.251),(2.174,.289),(2.31,.261),(2.491,.161)],REL,11)
        g.lathe(.013,-2.017,[(4.81,.163),(5.129,.255),(5.21,.236),(5.314,.351),(5.473,.394),(5.544,.431)],NAT,11)
        for t in circle(10):
            q=polar(.013,-2.017,5.073,.254,t);p=polar(.013,-2.017,5.585,.611,t)
            g.rod(q,p,.094,REL,8,.154)
            g.sphere(p,(.116,.127,.193),CUT,7,5,.173)
def backways(c,base,ang):
    # Portals connect to a temporary working floor. The side doors have a deeper, darker reveal.
    for side in [-1,1]:
        for j in range(10):
            g=c(279+j,base,ang)
            for x in [9.727,12.965]:
                g.roughblock(side*x,1.719,1.553+(j+.5)*.379,.445,9.37,.379,.013,NAT if j%2 else REL,.009)
            for x in [3.362]:
                g.roughblock(side*x,2.565,1.553+(j+.5)*.412,.553,7.846,.411,.026,NAT if j%2 else DARK,.005)
            if j==9:g.box((side*11.346,.87,5.541),(3.41,10.17,.591),NAT)
    for j in range(10):
        g=c(283+j,base,ang)
        g.box((0,.38+j*.569,1.256),(26.953,.578,.59),EARLY)
    # Continuous support courses, with the same doorway gap maintained to the back.
    for x,w,h in [(-11.35,1.414,4.621),(0,3.141,5.437),(11.35,1.416,4.621)]:
        for i in range(5):
            g=c(296+i,base,ang)
            g.arch(x,1.327*i,h,w,.481*w,REL if i%2 else NAT,.24,1.48,19,.094)
    # Gentle tracks pressed into earth. Thin planks at the edges of the approach.
    g=c(287,base,ang,struck=571)
    for x in (-14.71,-6.8,-2.87,3.06,6.327,15.581):
        for s in [-1,1]:
            y=-6.857
            for j in range(22):
                g.rod((x+s*.561+.043*sin(j*.234),y,.982-j*.061),(x+s*.561+.043*sin((j+1)*.234),y-.212,.921-j*.061),.043,'Loam',6)
                y-=.212

