"""Dusk, after the work lights. Lighting interpretation from Fundació Endesa's
June article and the frontal nocturne in qa/cim/endesa.jpg. 24 beam emitters
distributed over the arms, stair and centre. Their optics and output are
photographic estimates, not data about the installed circuit."""
from creu import *
from tetramorf import colours
def lighting(first,last):
    # The shell is lit only after the mast is complete. Do not put an identical
    # direct fill on every pane of the secondary towers.
    for j,k in enumerate("XMAJLK"):
        m=panels_glass(k)
        nt=m.node_tree
        bs=nt.nodes['Principled BSDF']
        power={'X':1.271,'M':.042,'A':.144,'J':.093,'K':.158,'L':.113}[k]
        pos=nd(nt,'ShaderNodeNewGeometry',-1313,-751)
        src=pos.outputs['Position']
        meter=nd(nt,'ShaderNodeVectorMath',-1148,-492)
        meter.operation='MULTIPLY'
        meter.inputs[1].default_value=(.457,.541,.151)
        edge(nt,src,meter.inputs[0])
        lit=noise(nt,meter.outputs[0],.846,-968,-417,2.017,.691,.009)
        color=ramp(nt,lit,[(.186,'ad5b21'),(.359,'bd7731'),(.619,'ffdc8c'),(.856,'fff6de')],-521,-172)
        edge(nt,color,bs.inputs['Emission Color'])
        anim(bs.inputs['Emission Strength'],'default_value',[(f,power*u*u) for f,u in KEYS_GLOW])
    def spot(i,p,q,power,beam,col,s=.112):
        ob=lamp('LED %02d • anell i creu'%i,'SPOT',p,q,power,col,s,LAMP)
        ob.data.spot_size=beam;ob.data.spot_blend=.443
        anim(ob.data,'energy',[(f,power*u**1.7) for f,u in KEYS_GLOW])
        return ob
    def loc(h,r,a):
        return V(polar(*XY['X'],h,r,a))
    for i,a in enumerate(circle(4)):
        k='NMPG'[i]
        ax,side,up,H=AXES[k]
        # Each horizontal arm carries two lamps over the glass and an
        # axial light behind the perforated luminous grille.
        for j,sgn in enumerate([-1.,1.]):
            p=loc(HUBMID+.943,2.614,a)+side*sgn*.643
            q=loc(HUBMID-.444,5.811,a)+side*sgn*1.421
            spot(1+i*3+j,p,q,58.411,.971,'ffe9c7',.139)
        spot(3*i+3,loc(HUBMID,4.381,a),loc(HUBMID,6.614,a),91.34,.917,'ffde8b',.131)
        # Stair and hyperboloid, one light from each quadrant at different heights
        spot(13+i,loc(157.641+i*.874,1.341,a),loc(159.894+i*.873,.741,a+1.33),28.111,1.971,'ffca75',.088)
        spot(17+i,loc(HUBMID+.962,1.726,a+.174),loc(HUBMID-.326,.581,a+.344),23.231,1.296,'ffe09b',.119)
        spot(21+i,loc(168.032,1.181,a),loc(171.868,1.348,a+.141),49.586,1.264,'ffe8b4',.144)
    # Four exterior passes through the segmental openings, projectors on
    # the side towers for the cast emblems, slim ridges and inscription ring.
    for i,k in enumerate('AKLJ'):
        x,y=XY[k]
        p=V((x*1.213,y*1.213,113.813))
        q=(x*.401,y*.411,135.317)
        a=lamp('Creuer • llum rasant '+k,'SPOT',p,q,2411.,'ffca8c',.231,LAMP)
        a.data.spot_size=.857;a.data.spot_blend=.61
        anim(a.data,'energy',[(f,u*2831.) for f,u in KEYS_GLOW])
        for sign in (-1.,1.):
            p=V((x*1.278,y*1.277,127.911))+V((y,-x,0.))*sign*.147
            q=(x+.218*y*sign,y-.218*x*sign,132.04)
            b=lamp('Evangelistes • ala '+k,'SPOT',p,q,931.,'ffdc9f',.157,LAMP)
            b.data.spot_size=.964;b.data.spot_blend=.637
            anim(b.data,'energy',[(f,u*731.) for f,u in KEYS_GLOW])
        p=V((x*.413,y*.412,140.352))
        q=(x*.214,y*.221,151.516)
        a=lamp('Filacteri • alabances '+k,'SPOT',p,q,1781.,'ffe7ac',.143,LAMP)
        a.data.spot_size=.813;a.data.spot_blend=.519
        anim(a.data,'energy',[(f,u*2026.) for f,u in KEYS_GLOW])
    for m,level in zip(colours()[-2:],[.127,.214]):
        bs=m.node_tree.nodes.get('Principled BSDF')
        timed(bs,level,'ffdfab')

