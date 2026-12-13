"""Masons in the foreground. Cut and fit a portrait at the neckline.
The six theatrical heads are licensed CC0 • guests/portraits/credits.csv.
A soft eight-panel cap is fitted to the head bone. Local units are statures."""
from company import *
dressers=['young-man-head','bearded-man-head','middle-aged-man-head','latin-american-man-head','european-man-head','old-man-head']
def use(label):
 return label in ('crebedor','cpush','cseat','cguide','creceive','cstrike','ccrank','clift','cliftcycle','csight','csignal','ccarry','cwalk','cduck','cduckcycle','clook','csweep','csweepcycle','chammer','chammercycle')
def number(label,costume):
 return ((costume or 0)+{'cseat':0,'cguide':0,'creceive':0,'cstrike':5,'ccrank':1,'cwalk':1,'clift':4,'cliftcycle':4,'cduck':4}.get(label,0))%6
def base_garment(me,who,xyz):
 # Cull at a loop under the actual neckline rather than stretching triangles to a point.
 z=asset(who)[2][:,2];z=z/z.max()
 import bmesh
 bm=bmesh.new();bm.from_mesh(me)
 cut=z>.8716
 bm.verts.ensure_lookup_table()
 bmesh.ops.delete(bm,geom=[v for v in bm.verts if cut[v.index]],context='VERTS')
 bm.to_mesh(me);bm.free();me.update()
 assert len(me.vertices)==np.sum(~cut)
 return xyz[:,~cut,:]
@lru_cache(None)
def visage(no):
 name=dressers[no]
 me,d,v=asset(name);v=v.copy()/v[:,2].max()
 # The eye plane and back of cranium are individually supplied for each portrait.
 h,zc,yoff=[(.175,.57,.0097),(.174,.621,.008),(.176,.61,.017),(.173,.594,.011),(.178,.596,.009),(.175,.578,.0164)][no]
 z=v[:,2].copy()
 v[:,2]-=zc;v*=h
 v[:,1]+=yoff
 brow=soft(z,.64,.86)
 v[:,0]*=1.-.08*brow
 v[:,1]=yoff+(v[:,1]-yoff)*(1.-.046*brow)
 # Scanned neck meets the rotated collar. Avoid carry-through of any white T-shirt.
 collar=soft(z,.281,.15)*soft(v[:,1],-.023,.0)
 v[:,1]+=(.023-v[:,1])*.29*collar
 v[:,0]*=1.-.19*collar
 m=image_mat('Retrat • '+name,C/(name+'.jpg'),rough=.58,sat=.893,value=.724 if no!=5 else .661)
 nt=m.node_tree;bs=nt.nodes.get('Principled BSDF')
 bs.inputs['Specular IOR Level'].default_value=.253
 bs.inputs['Subsurface Weight'].default_value=.058
 bs.inputs['Subsurface Scale'].default_value=.00191
 co=nd(nt,'ShaderNodeTexCoord',-947,-383).outputs['Generated']
 freck=noise(nt,co,42.4,-746,-339,3,.701,.592)
 grain=noise(nt,co,221.48,-725,-715,4,.624,.317)
 base=bs.inputs['Base Color'].links[0].from_socket
 r=ramp(nt,freck,[(.2,'a77758'),(.399,'cd9d76'),(.525,'f6ddd1'),(.74,'fff8ed')],-415,-239)
 col=mix(nt,base,r,'MULTIPLY',.513,-118,-107)
 col=mix(nt,col,srgb('dfbd9c'),'MULTIPLY',.451,0,-64)
 bs.location=(210,123);nt.nodes.get('Material Output').location=(614,201)
 edge(nt,col,bs.inputs['Base Color'])
 b=nd(nt,'ShaderNodeBump',-257,-612)
 edge(nt,grain,b.inputs['Height']);b.inputs['Distance'].default_value=.00031;b.inputs['Strength'].default_value=.36
 edge(nt,b.outputs[0],bs.inputs['Normal'])
 head=me.copy()
 head.vertices.foreach_set('co',v.astype('f').ravel())
 head.name='Retrat • '+name
 head.materials.clear();head.materials.append(m)
 # The original collar of the portrait is behind the workman's shirt.
 import bmesh
 bm=bmesh.new();bm.from_mesh(head)
 bmesh.ops.delete(bm,geom=[w for w in bm.verts if z[w.index]<.124 or (z[w.index]<.202 and v[w.index,1]>.054)],context='VERTS')
 bm.to_mesh(head);bm.free();head.update()
 return head
@lru_cache(None)
def wool(col):
 if not isinstance(col,str) or len(col)!=6:return col
 m=mat('Gorra • '+col,col,.847)
 nt=m.node_tree;bs=nt.nodes.get('Principled BSDF')
 co=nd(nt,'ShaderNodeTexCoord',-997,-351).outputs['Generated']
 d=noise(nt,co,12,-775,254,5,.67,.37)
 r=ramp(nt,d,[(.285,(.433,.429,.412)),(.58,(1.13,1.092,1.06)),(.748,(1.852,1.826,1.821))],-543,167)
 edge(nt,mix(nt,srgb(col),r,'MULTIPLY',.85,-231,225),bs.inputs['Base Color'])
 b=nd(nt,'ShaderNodeBump',-342,-409)
 edge(nt,noise(nt,co,98.52,-738,-391,4,.595,.217),b.inputs['Height']);b.inputs['Distance'].default_value=.00069;b.inputs['Strength'].default_value=.6
 edge(nt,b.outputs[0],bs.inputs['Normal'])
 bs.inputs['Sheen Weight'].default_value=.113
 return m
def boina(g,cap,scarf):
 if cap:
    m=wool(cap)
    def xy(a,u,z):
        r=(1.+.0091*sin(a*8)+.006*cos(5*a-.451)+.011*cos(8*a+.2))*u
        return (.0591*r*cos(a)-.004*z/.076,.0114-.009*(z/.081)+.0703*r*sin(a),z+.0061*sin(a)*u+.0021*cos(a*3+.146)*u)
    rim=[(.876,.0189),(.91,.0225),(.901,.029),(.97,.03),(1.043,.036),(1.056,.041),(.999,.052),(.828,.0636),(.612,.071),(.279,.0769),(.018,.0794)]
    g.strip([[xy(a,u,z)for a in circle(48)]for u,z in rim],m,True,False,True)
    g.sphere((-.004,.004,.07937),(.0059,.0059,.00272),m,8,4)
    for a in circle(8):g.pipe([xy(a,u*1.007,z+.0001)for u,z in rim[3:]],.00063,m,5)
    # Short crescent peak, thickened and bound on its outer edge.
    loop=[]
    for j in range(19):
        a=j*pi/18;xx=cos(a)*.052;d=sin(a)
        loop.append([(xx,.0062-(.0495+.0325*r)*d,.0104+.0132*d-r*.0061*d) for r in [0,1]]+[(xx,.0062-(.0495+.0325*r)*d,.0137+.0132*d-r*.0061*d)for r in [1,0]])
    g.strip(loop,m,True,True,True)
    g.pipe([p[1] for p in loop],.0011,m,6)
 if scarf:
    g.sphere((0,.019,-.084),(.058,.061,.018),scarf,20,7,.07)
    g.pipe([(-.041,-.022,-.088),(-.034,-.043,-.095),(-.024,-.042,-.113)],.009,scarf,8)
def aim(label,j,n,base):
 t=j/(n-1)
 pit=0.;yaw=0.
 if label in ('cguide','creceive'):
    pit=prop(t,[(0,.257),(.24,-.154),(.37,-.445),(.481,-.167),(.555,.138),(.66,.286),(.755,.315),(1.,.279)])
    yaw=prop(t,[(0,-.584),(.326,-.649),(.49,-.158),(.624,-.062),(.722,.104),(1.,-.141)])
 if label=='creceive':
    yaw=-yaw
    pit-=.15
 if label=='cseat':
    pit=prop(t,[(0,.951),(.172,.841),(.267,.513),(.389,.045),(.495,.111),(.567,.081),(.67,-.159),(.83,-.17),(1.,.329)])
    yaw=prop(t,[(0,-.579),(.232,-.626),(.362,-.588),(.455,-.391),(.511,-.145),(.675,.054),(1.,-.081)])
 if label=='crebedor':
    f=j+270
    pit=prop(f,[(270,.109),(281,-.241),(284,-.081),(287,.091),(292,.225),(299,.143),(306,.061),(313,-.152),(316,.057),(321,.132),(329,.251)])
    yaw=prop(f,[(270,-.042),(276,-.43),(281,-.54),(286,-.062),(290,.061),(297,.762),(305,-.22),(310,-.569),(316,-.04),(323,.017),(330,.276)])
 if label=='cpush':
    pit=.142+.057*sin(T*t*2)+.035*cos(T*t)
    yaw=.084*sin(T*t)-.096
 if label=='ccrank':pit=.242+.041*sin(T*t)
 if label=='cstrike':pit=.284+.04*cos(T*t)
 if label.startswith('clift'):pit=.177
 return base@Quaternion((0,0,1),yaw)@Quaternion((1,0,0),pit)

