"""Rest-space grain, chisel furrows and irregularity at the beds of the freestone.
For the close camera the wood is cut along its own grain and carries wrought iron clamps."""
from assembly import *
from farga import patinated
from cordage import rigged
def xyz_scaled(nt,co,vector,x=-1260,y=224):
 n=nd(nt,'ShaderNodeVectorMath',x,y);n.operation='MULTIPLY'
 n.inputs[1].default_value=vector;edge(nt,co,n.inputs[0]);return n.outputs[0]
def lime_rind(name,tint,amount=.85,scale0=1.):
 if name in D.materials:return D.materials[name]
 m=mat(name,tint,.813)
 nt=m.node_tree;bs=nt.nodes.get('Principled BSDF');bs.location=(1282,180);nt.nodes.get('Material Output').location=(1753,173)
 bs.inputs['Specular IOR Level'].default_value=.317
 co=nd(nt,'ShaderNodeTexCoord',-1727,167).outputs['Object']
 v=scale(nt,co,.555*scale0,-1495,481)
 term=pic(nt,BASE/'surf/rock_face_03_Diffuse.jpg',-1282,501,False,True)
 edge(nt,v,term.inputs['Vector'])
 grey=nd(nt,'ShaderNodeRGBToBW',-1029,451);edge(nt,term.outputs[0],grey.inputs[0])
 veins=noise(nt,xyz_scaled(nt,co,(.34,1.148,4.327),-1531,845),1.16*scale0,-1161,912,6,.645,.357)
 d=noise(nt,co,9.376*scale0,-1012,-64,7,.618,.397)
 p=noise(nt,co,84.*scale0,-1146,-443,5,.747,.47)
 pore=noise(nt,co,491.,-1172,-882,2,.69,.232)
 chalk=ramp(nt,grey.outputs[0],[(.021,(.296,.272,.244)),(.077,(.638,.621,.603)),(.164,(1.,1.,1.)),(.32,(1.426,1.461,1.523)),(.677,(1.97,1.976,2.081))],-776,484)
 stain=ramp(nt,veins,[(.331,'5c4a39'),(.481,'b2a196'),(.556,'d8c7b6'),(.63,'eeeae5'),(.712,'d4bc98')],-872,945)
 tint1=mix(nt,srgb(tint),chalk,'MULTIPLY',amount,-332,517)
 tone=mix(nt,tint1,stain,'MULTIPLY',.371,-93,381)
 patina=mix(nt,mix(nt,p,d,'MIX',.45,-752,-169),pore,'MIX',.381,-517,-83)
 plaster=ramp(nt,patina,[(.276,(.098,.082,.069)),(.404,(.372,.315,.251)),(.497,(1.018,.949,.886)),(.588,(1.797,1.783,1.719)),(.741,(2.25,2.192,2.036))],-218,-61)
 base=mix(nt,tone,plaster,'MULTIPLY',.713,166,372)
 col=mix(nt,base,(.571,.564,.506,1),'MIX',.038,369,375)
 edge(nt,col,bs.inputs['Base Color'])
 low=nd(nt,'ShaderNodeBump',327,-144);low.inputs['Distance'].default_value=.026;low.inputs['Strength'].default_value=.67
 edge(nt,grey.outputs[0],low.inputs['Height'])
 b=nd(nt,'ShaderNodeBump',558,-233);b.inputs['Distance'].default_value=.00427;b.inputs['Strength'].default_value=.567
 edge(nt,p,b.inputs['Height']);edge(nt,low.outputs['Normal'],b.inputs['Normal'])
 b1=nd(nt,'ShaderNodeBump',790,-258);b1.inputs['Distance'].default_value=.000931;b1.inputs['Strength'].default_value=.48
 edge(nt,pore,b1.inputs['Height']);edge(nt,b.outputs['Normal'],b1.inputs['Normal']);edge(nt,b1.outputs[0],bs.inputs['Normal'])
 return m
@lru_cache(8)
def oak(axis=2,pale=0):
 name='Roure antic • '+str(axis)+' / '+str(pale)
 if name in D.materials:return D.materials[name]
 m=mat(name,'534235',.759)
 nt=m.node_tree;p=nt.nodes.get('Principled BSDF')
 p.inputs['Specular IOR Level'].default_value=.295
 p.location=(1042,231);nt.nodes.get('Material Output').location=(1495,192)
 co=nd(nt,'ShaderNodeTexCoord',-1405,831).outputs['Object']
 vec=[1.71,1.71,1.71];vec[axis]=.176
 gr=xyz_scaled(nt,co,vec,-1132,740)
 fibers=noise(nt,gr,21.198,-864,641,7,.582,.262)
 cut=noise(nt,gr,78.185,-925,101,4,.633,.311)
 staining=noise(nt,co,.748,-925,-345,6,.744,.633)
 damp=noise(nt,co,8.155,-917,-703,5,.63,.139)
 e=mix(nt,mix(nt,fibers,cut,'MIX',.36,-581,662),damp,'MIX',.29,-331,667)
 ochre=['190f09','2b1b11','443324','755641','856446','af9066','c9b38d','e6d4b7']
 if pale>0:ochre=['1f1814','362617','5c3c2d','836348','a78361','bd9569','d4b089','eee3ce']
 if pale<0:ochre=['120d0b','241e17','362619','563c2f','735546','946e51','a28470','c8ac89']
 ochre=[(n,c)for n,c in zip([.288,.373,.411,.475,.5,.554,.603,.712],ochre)]
 hue=ramp(nt,e,ochre,-138,675)
 s=ramp(nt,staining,[(.28,'392d24'),(.462,'958576'),(.582,'bfb3a0'),(.647,'f3e4cf'),(.819,'c6b499')],-528,-121)
 mid=srgb('644931' if pale<0 else ('95724e' if pale>0 else '7d5d41'))
 wood=mix(nt,hue,mid,'MIX',.32,60,742)
 col=mix(nt,wood,s,'MULTIPLY',.614,287,543)
 edge(nt,col,p.inputs['Base Color'])
 b=nd(nt,'ShaderNodeBump',317,-279)
 edge(nt,mix(nt,e,cut,'MIX',.391,38,-66),b.inputs['Height'])
 b.inputs['Strength'].default_value=.705;b.inputs['Distance'].default_value=.0067
 edge(nt,b.outputs['Normal'],p.inputs['Normal'])
 return m
@lru_cache(8)
def moulding(kind):
 data=np.load(BASE/'surf'/(kind+'.npz'))
 v=np.ascontiguousarray(data['v'],dtype='f')
 f=np.ascontiguousarray(data['f'],dtype='i')
 me=D.meshes.new('Pedra picada • '+kind)
 me.vertices.add(len(v));me.vertices.foreach_set('co',v.ravel())
 me.loops.add(f.size);me.loops.foreach_set('vertex_index',f.ravel())
 me.polygons.add(len(f));me.polygons.foreach_set('loop_start',np.arange(0,f.size,3,dtype='i'))
 me.polygons.foreach_set('use_smooth',np.ones(len(f),dtype='?'))
 me.materials.append(lime_rind('Pedra • '+kind,'e4caa6' if kind=='dovella' else 'ceb499',.817))
 me.update(calc_edges=True)
 return me
def lathed(kind,cat,p,a,b):
 block=obj('Tambor de la cripta • '+kind,moulding(kind),cat)
 block.location=p
 show(block,a,b)
 return block
def cheek(g,x,y,top,h,iron):
 for s in [-1.,1.]:
    g.roughblock(x+.113*s,y,top+h*.546,.016,.245,h,.004,iron,.003)
    for k in [-1,1]:
        g.rod((x+s*.112,y,top+h*(.512+.393*k)),(x+s*.148,y,top+h*(.512+.393*k)),.033,iron,7)
        g.rod((x,y+.097*s,top+h*(.486+.364*k)),(x,y+.151*s,top+h*(.486+.364*k)),.029,iron,6)
def fray(cat,x,y,u,lane,top,end):
    rng=Random(7411)
    g=Geo()
    iron=patinated('Grapes de ferro');br=patinated('Fregament • grua',1)
    for sign in (-1,1):
        post=x+sign*u
        for v in [-lane-.779,.958]:
            py=y+v
            for z in (-9.89,-8.21,-5.27,top-.359):
                xx=post-.068*sign*clamp((z+9.84)/7.45)
                cheek(g,xx,py,z,.276,iron)
                for k in [-1,1]:
                    g.rod((xx-.099*k,py,z+.229),(xx-.149*k,py,z+.229),.023,br,6)
            # Individual bindings with a cross turn and a visible end.
            for h in [-9.252,-6.48,top-.113]:
                xx=post-.06*sign*clamp((h+9.84)/7.32)
                from tascos import wrap
                wrap(g,xx,py,h,sign,-.0092*sign,h*sign)
                continue
                pts=[]
                for j in range(58):
                    a=j*pi*.165
                    pts.append((xx+.135*cos(a),py+.135*sin(a),h-.103+j*.00352+.007*sin(2*a+1)))
                g.pipe(pts,.019,'86613d',7)
                g.pipe([(xx-.098,py-.112,h+.113),(xx-.059,py-.145,h+.021),(xx+.047,py-.128,h-.067),(xx+.097,py-.135,h-.122),(xx+.045,py-.129,h-.091),(xx+.081,py-.159,h-.169),(xx+.088,py-.117,h-.281)],.018,'92724c',8)
            # Irregular checks in the weathered face of four standing timbers.
            for j in range(33):
                h=rng.uniform(-9.636,top-.443);l=rng.uniform(.062,.42)
                u0=rng.uniform(-.087,.087)
                xx=post-.068*sign*clamp((h+9.86)/(top+10.479))
                g.panel([(xx+u0,py-.111,h),(xx+u0+rng.uniform(.002,.007),py-.111,h+.028),(xx+u0+.003,py-.111,h+l)],rng.choice(['392919','2b1c13','211815','87745a']))
        for h in [-lane-.787,.948]:
            for j in range(2):
                g.box((post,y+h+.243-.473*j,-9.795),(.521,.055,.029),iron)
                for s in (-1,1):g.cyl(post+s*.191,y+h+.241-.473*j,-9.79,-9.751,.033,br,6)
    g.make('Grapes, fibres i falques',cat,61,end+2)
    # Soil around the bearing plates and the handling lane.
    g=Geo()
    for j in range(1942):
        xx=x+rng.uniform(-4.23,4.114)
        yy=y+rng.uniform(-4.72,3.633)
        if min(abs(xx-x-u),abs(xx-x+u))<.287 and -3.981<yy-y<1.632:continue
        if abs(xx-x)<1.134 and abs(yy-y)<1.132:continue
        amp=.023+.052*abs(sin(xx*1.863+yy*2.216))**7
        if j%7==2:amp*=.387
        d=rng.uniform(.005,amp)
        g.sphere((xx,yy,-9.998),(.9*d,d*.82,.531*d),rng.choice(['81766a','766855','6f614f','8f7e63','a5937d','b2a086',EARLY,CUT]),5,3,.48,j*.563)
    for j in range(102):
        px=x+rng.choice([-1.,1.])*rng.uniform(1.828,2.279)
        py=y+rng.uniform(-3.797,1.623)
        u0=rng.uniform(-.073,.043);w=rng.uniform(.048,.286)
        g.panel([(px,py,-9.984),(px+.016,py-.025,-9.978),(px+u0,py+w,-9.99)],rng.choice(['83583e','8f6947','a17a5a','bDAA87','62402a']))
    g.make('Encenalls',cat,61,143)
def set_stone(cat,x,y,z):
    from tascos import putty
    return putty(cat,x,y,z)
def putty_old(cat,x,y,z):
    rng=Random(678)
    g=Geo()
    wet=pbr('Beurada','9b968b','gravel_ground_01',.327,.66,.013,.661,.648,.0022)
    for j in range(128):
        a=j*T/128
        d=.886+rng.uniform(-.036,.013)
        xx=x+d*cos(a);yy=y+d*sin(a)
        g.sphere((xx,yy,z+.004),(.084,.086,rng.uniform(.009,.024)),wet,7,4,.384)
    g.cyl(x,y,z-.013,z+.009,.874,wet,72)
    g.make('Beurada d’assentament',cat,61,166)
def apex_details(cat,hook):
    g=Geo()
    iron=patinated('Ferro de la cripta')
    steel=patinated('Passador',1)
    for s in [-1,1]:
        g.rod((s*.148,0,.031),(s*.192,0,.031),.036,steel,9)
        g.rod((s*.131,0,.022),(s*.151,0,.022),.064,iron,32)
        for k in range(6):
            a=T*k/6
            y=.099*cos(a);z=.021+.104*sin(a)
            g.rod((s*.126,y,z),(s*.138,y,z),.013,iron,6)
        g.box((s*.125,0,.081),(.017,.227,.032),iron)
        g.rod((0,s*.164,.033),(0,s*.193,.033),.035,iron,8)
        g.hoop(0,0,-.103*s,.134,.011,iron,27,6)
    g.make('Passador del ternal',cat,58,108,bevel=.003,parent=hook)
def side_light():
    # Soft blue illumination from the unoccluded side of the pit and a small extent of airborne lime.
    fill=lamp('Cel a la rasa','AREA',(-4.178,14.15,-1.281),(-7.33,25.16,-8.77),1182,'b3d3ff',12.2)
    anim(fill.data,'energy',[(71,1182),(81,1376),(89,889),(107,0.)])
    cloud=volume_slab('03 • 1883 — 1889/07   Jornals','Pols de calç',(-7.971,26.629,-6.894),(21.418,20.662,14.109),.0073,'fff7e7',.278)
    m=cloud.data.materials[0]
    s=next(n for n in m.node_tree.nodes if n.type=='VOLUME_SCATTER')
    anim(s.inputs['Density'],'default_value',[(71,.00414),(85,.0041),(89,.0053),(106,.00059),(109,0.)])
    show(cloud,67,109)
    dust('03 • 1883 — 1889/07   Jornals',(-7.55,23.451,-9.76),873,4.3,5.04,69,98)
    dust('03 • 1883 — 1889/07   Jornals',(-7.352,25.982,-9.19),216,.774,.322,89,102,True)

