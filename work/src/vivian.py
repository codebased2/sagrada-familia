"""Pose studies of the rigged 30017 sample. The digital files are local only.
Use limited to rendered film. https://3dpeople.com/en/terms-and-conditions/"""
import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from common import *
source=BASE/'guests/scans/30017'
def loadrig():
    existing=set(D.objects)
    bpy.ops.import_scene.fbx(filepath=str(source/'30017_w_Vivian.fbx'),automatic_bone_orientation=False,use_anim=False,use_image_search=False)
    new=sorted(set(D.objects)-existing,key=lambda o:o.name)
    arm=next(o for o in new if o.type=='ARMATURE')
    meshes=[o for o in new if o.type=='MESH']
    return new,arm,meshes

if __name__=='__main__' and 'prova' not in args:
    new,arm,meshes=loadrig()
    for o in meshes:print(o.name,'METRES',list(o.dimensions),len(o.data.vertices),[m.name for m in o.data.materials])
    print('armature',arm.name,arm.matrix_world)
    for b in arm.pose.bones:
        print('bone',b.name,'parent',b.parent.name if b.parent else 'none',*['%.4f'%a for a in arm.matrix_world@b.head], *['%.4f'%a for a in arm.matrix_world@b.tail],sep=' ')

from mathutils import Matrix
X=V((1.,0.,0.));Y=V((0.,1.,0.));Z=V((0.,0.,1.))
CATEGORY="07 • Llum/06   Visitants/La fotografia"
def cloth(ms,shirt='829091',pant='47474c',shoes='8c6e52'):
    m=mat('V • visitant amb càmera','8e7667',.5)
    nt=m.node_tree;bs=nt.nodes.get('Principled BSDF')
    def tex(name,x,y,raw=False):
        return pic(nt,source/('30017_w_Vivian_'+name+'.jpg'),x,y,raw).outputs[0]
    diffuse=tex('D_8k',-1541,841)
    skin=tex('02Skin',-1541,-665,True)
    normal=pic(nt,source/'30017_w_Vivian_N_8k.png',-1136,-1325,True).outputs[0]
    masks=[tex(k,-1541,452-381*i,True) for i,k in enumerate(['05Tshirt','06Pant','04Shoes'])]
    for i,(col,q) in enumerate(zip([shirt,pant,shoes],masks)):
        diffuse=mix(nt,diffuse,srgb(col),'MULTIPLY',q,-846+i*213,764-i*298)
    # Dye the weave surviving along the untinted seams. The plate is
    # neutral-blue in unbleached regions, warmer than red on skin.
    rgb=nd(nt,'ShaderNodeSeparateColor',-352,674)
    edge(nt,diffuse,rgb.inputs[0])
    def fmath(op,a,b,x,y,limit=False):
        h=nd(nt,'ShaderNodeMath',x,y);h.operation=op;h.use_clamp=limit
        edge(nt,a,h.inputs[0])
        if isinstance(b,bpy.types.NodeSocket):edge(nt,b,h.inputs[1])
        else:h.inputs[1].default_value=b
        return h.outputs[0]
    cool=fmath('MULTIPLY',rgb.outputs['Red'],.67,-117,851)
    blue=fmath('SUBTRACT',rgb.outputs['Blue'],cool,-13,697)
    border=fmath('SUBTRACT',blue,.051,194,693)
    edge_mask=fmath('MULTIPLY',border,21.,406,693,True)
    dye=mix(nt,diffuse,srgb('627378'),'MULTIPLY',edge_mask,615,672)
    edge(nt,dye,bs.inputs['Base Color'])
    bs.inputs['Subsurface Scale'].default_value=.00089
    ss=fmath('MULTIPLY',skin,.372,111,-63)
    edge(nt,ss,bs.inputs['Subsurface Weight'])
    sh=mix(nt,(.681,.681,.681,1.),(.427,.427,.427,1.),'MIX',skin,-321,-84)
    edge(nt,sh,bs.inputs['Roughness'])
    bs.inputs['Specular IOR Level'].default_value=.322
    n=nd(nt,'ShaderNodeNormalMap',-604,-1077)
    edge(nt,normal,n.inputs['Color']);n.inputs['Strength'].default_value=.692
    edge(nt,n.outputs[0],bs.inputs['Normal'])
    for me in ms:
        me.data.materials.clear();me.data.materials.append(m)
        me.data.polygons.foreach_set('use_smooth',np.ones(len(me.data.polygons),bool))

def topknot(rig):
    letters=np.load(BASE/'qa/interior/cabells.npz')
    coordinates,radii=letters['p'],letters['r']
    from blens import flyaways
    coordinates,radii=flyaways(coordinates,radii,rig,CATEGORY)
    n,l=coordinates.shape[:2]
    h=D.hair_curves.new('Pèls solts')
    h.add_curves([l]*n)
    h.attributes['position'].data.foreach_set('vector',coordinates.ravel())
    a=h.attributes.get('radius') or h.attributes.new('radius','FLOAT','POINT')
    a.data.foreach_set('value',radii.ravel())
    ob=D.objects.new('Reflex de coure',h)
    group(CATEGORY).objects.link(ob)
    ob.parent=rig;ob.parent_type='BONE';ob.parent_bone='Head'
    bpy.context.view_layer.update()
    ob.matrix_parent_inverse=ob.matrix_world.inverted()
    m=mat('Castany • reflexos','502313',.416)
    nt=m.node_tree
    sh=nd(nt,'ShaderNodeBsdfHairPrincipled',-441,60)
    sh.parametrization='MELANIN'
    for name,v in [('Melanin',.79),('Melanin Redness',.46),('Random Color',.197),('Random Roughness',.124),('Roughness',.353),('Radial Roughness',.37),('IOR',1.55)]:
        if name in sh.inputs:sh.inputs[name].default_value=v
    edge(nt,sh.outputs[0],nt.nodes['Material Output'].inputs['Surface'])
    h.materials.append(m)
    return ob

def camera_phone(root):
    g=Geo()
    anodized=mat('Càmera · bisell','9f9e99',.225,.816)
    black=mat('Ebonita · càmera','201d1a',.26,.381)
    glass=mat('Òptica','261e2d',.136,.513)
    g.box((0.,0.,0.),(.139,.0091,.071),anodized)
    g.box((0.,-.00489,0.),(.1365,.00248,.0692),black)
    g.box((0.,.00498,0.),(.1365,.00194,.0693),glass)
    # UVs viewed from behind the camera, along -Y. 16:9 image plus controls.
    screen=mat('Pantalla • reflex','483521',.322,.179,.812)
    g.panel([(.0557,.00642,-.0301),(-.0513,.00642,-.0301),(-.0513,.00642,.0301),(.0557,.00642,.0301)],screen,[(0.,0.),(1.,0.),(1.,1.),(0.,1.)])
    icon=mat('Control circular','fbfcff',.177,.113,1.571)
    g.pipe([(-.0442+.00497*cos(t),.006548,.005*sin(t)) for t in circle(36)],.00048,icon,6,True)
    g.rod((-.0442,.006544,.0),(-.0442,.006447,.0),.003748,icon,26)
    g.rod((-.0591,.00658,0.),(-.0591,.00598,0.),.00464,anodized,20)
    g.rod((-.0591,.00662,0.),(-.0591,.00638,0.),.00387,black,20)
    for x in [-.043,-.02]:
        g.box((x,-.001,.0355),(.015,.004,.002),anodized)
    g.rod((.054,-.007,.021),(.054,-.005,.021),.0083,anodized,18)
    g.rod((.054,-.0079,.021),(.054,-.007,.021),.0069,glass,18)
    g.rod((.038,-.0066,.021),(.038,-.006,.021),.0036,'Cream',12)
    o=g.make('Càmera de butxaca',CATEGORY,parent=root,bevel=.0014)
    return o
def frame(d,plane):
    a=V(d).normalized()
    c=a.cross(V(plane)).normalized()
    b=c.cross(a).normalized()
    return Matrix((a,b,c)).transposed().to_quaternion()
def elbow(P,Q,a,b,pole):
    d=Q-P;w=d.normalized()
    x=(a*a-b*b+d.length_squared)/(2.*d.length)
    n=(pole-w*pole.dot(w)).normalized()
    return P+w*x+n*sqrt(max(0.,a*a-x*x))
def visitor(point=(-18.43,-32.76,.018),rot=-1.41,size=1.694):
    things,rig,ms=loadrig()
    if not ms:raise RuntimeError('No skin')
    bpy.context.view_layer.update()
    from blens import alterhair
    alterhair(next(m for m in ms if m.name.startswith('Vivian_geo')))
    cloth(ms)
    for me in ms:
        if me.name.startswith('Teeth'):
            me.hide_render=True;me.hide_viewport=True
        elif me.name.startswith('Vivian_geo'):
            sub=me.modifiers.new('Detall de les mans','SUBSURF');sub.levels=1;sub.render_levels=1
    root=empty('Un record de la nau',CATEGORY)
    child=group(CATEGORY)
    for ob in things:
        if not ob.parent:ob.parent=root
        for grp in list(ob.users_collection):
            if grp!=child:grp.objects.unlink(ob)
        if child not in ob.users_collection:child.objects.link(ob)
    hair=topknot(rig)
    phone=camera_phone(root)
    bpy.context.view_layer.update()
    world=rig.matrix_world.copy()
    pose={b.name:b for b in rig.pose.bones}
    rest={k:world@b.bone.matrix_local for k,b in pose.items()}
    P={k:m.translation.copy() for k,m in rest.items()}
    q0={k:m.to_quaternion() for k,m in rest.items()}
    last={};errors=[]
    # Solve the arm chains in world-space on a retimed set of gestures.
    for i,f in enumerate(range(925,1022,2)):
        w=prop(f-8,[(925,.0),(936,.022),(942,.191),(950,.613),(958,.943),(963,1.024),(968,.994),(979,1.),(985,1.001),(991,.987),(999,.82),(1008,.711),(1022,.664)])
        x=-.002+.026*sin(f*.092)+.0032*sin(f*.341)
        lens=V((x,-.387-.047*w-.004*cos(f*.289),1.263+.494*w+.005*sin(f*.429)))
        basis=Quaternion(Z,-.077*sin(f*.094))@Quaternion(X,-.547-.009*sin(f*.338)+.534*(1.-w))@Quaternion(Y,.016*sin(f*.164))
        phone.rotation_mode='QUATERNION';phone.rotation_quaternion=basis;phone.location=lens
        for attr in ('location','rotation_quaternion'):phone.keyframe_insert(data_path=attr,frame=f)
        # Absolute rotations around the bind pose. The solver derives local keys
        # before writing them to the skinned rig, so no drivers are needed.
        delta={};pos={}
        def aff(k):
            pair=pose[k].parent
            if pair is None:return P[k],Quaternion()
            pn=pair.name
            if pn not in delta:apply(pn,None)
            q=delta[pn]
            return pos[pn]+q@(P[k]-P[pn]),q
        def apply(k,q):
            a,p=aff(k)
            pos[k]=a;delta[k]=q if q is not None else p
            if q is None:return
            v=q0[k].inverted()@p.inverted()@q@q0[k]
            if k in last and v.dot(last[k])<0:v.negate()
            v.normalize();last[k]=v
            pb=pose[k];pb.rotation_mode='QUATERNION';pb.rotation_quaternion=v
            pb.keyframe_insert('rotation_quaternion',frame=f)
        apply('Spine1',Quaternion(Y,.018+.024*sin((f-921)*.094)-.031*w)@Quaternion(Z,.053+.031*cos(f*.079)+.037*w))
        apply('Spine2',Quaternion(Z,.024*sin(f*.107))@Quaternion(X,.052-.096*w))
        apply('Neck',Quaternion(X,.041-.085*w)@Quaternion(Z,.017+.041*sin(f*.103)))
        apply('Head',Quaternion(Z,-.047*sin(f*.073))@Quaternion(X,.452-.797*w+.014*sin(f*.411)))
        for s,k in [(-1,'R_'),(1,'L_')]:
            a,b,c=k+'UpperArm',k+'Forearm',k+'Hand'
            hand=frame(basis@V((-.257*s,-.766,.539)),basis@V((.026*s,-.446,.331+.443)))@frame(P[k+'Middle1']-P[c],P[k+'Index1']-P[k+'Pinky1']).inverted()
            attach=lens+basis@V((s*.0816,.0063,-.0124+(.004 if s>0 else 0)))
            wrist=attach-hand@(P[k+'Middle1']-P[c])
            sh,pr=aff(a)
            j=elbow(sh,wrist,(P[b]-P[a]).length,(P[c]-P[b]).length,V((.576*s,.083,-.984)))
            upper=frame(j-sh,wrist-j)@frame(P[b]-P[a],-Y).inverted()
            fore=frame(wrist-j,V((-.218*s,.515,.714)))@frame(P[c]-P[b],-Y).inverted()
            apply(a,upper);apply(b,fore);apply(c,hand)
            errors.append((wrist-pos[c]).length)
            # Sides wrap the rim. Index fingertips meet the upper bezel.
            for no,n in enumerate(['Index','Middle','Ring','Pinky','Thumb']):
                k0=k+n
                t=[.032,.009,-.0124,-.032,.002][no]
                for m in range(1,4):
                    cur=k0+str(m);nxt=k0+(str(m+1) if m<3 else 'Nub')
                    loc,_=aff(cur)
                    thumb=s<0 and n=='Thumb'
                    reach=exp(-((f-973.)/3.595)**2) if thumb else 0.
                    touch=.0072*exp(-((f-973.)/1.464)**2) if thumb else 0.
                    if n=='Thumb':
                        if s>0:rel=V((.0716-.0057*m+.0046*sin(f*.208),.0146+.003*(1.-w),-.029+m*(.0051+.0017*sin(f*.138))))
                        else:rel=V((-(.069-.0036*m-.00433*m*reach),.01721+.0024*sin(f*.366)-touch,-.0317+m*(.0049+.0059*reach)))
                    else:rel=V((s*(.079-.0142*m),-.0171+(.0048 if m>1 else 0.),t-.009+.0037*m))
                    intended=lens+basis@rel
                    r=hand@(P[nxt]-P[cur])
                    new=r.normalized().rotation_difference((intended-loc).normalized())@hand
                    apply(cur,new)
    root.location=point;root.rotation_euler=(0.,0.,rot);root.scale=(size/1.84,)*3
    note('Residuals at the wrists',np.percentile(errors,[5,50,95]))
    return root
def study():
    from stage import camera,atmosphere,basic_sky,finish
    visitor((0.,0.,0.),0.,1.709)
    g=Geo();g.box((0.,0.,-.051),(100.,100.,.098),M('Paving'));g.make('Paviment',CATEGORY)
    views=[(0.,-3.473,1.214),(-1.074,-2.3,1.398),(-1.451,.781,1.534),(-.884,.32,1.449),(.887,.131,1.544),(.644,-1.118,1.603),(.12,.981,1.557),(.097,-.953,1.684)]
    def around(t):
        n=max(0,min(round(7*t),7))
        return views[n],(0.,-.167,1.283 if n<3 else 1.469),41.3 if n<3 else 52.541
    camera('Prova · braços i espatlles',933,1003,around,stop=9.3)
    basic_sky(2,-92,26,5.136,'fff1df',1.03,.671)
    sc.render.use_motion_blur=False
    sc.frame_start=933;sc.frame_end=1003
    finish('VivianA','933,943,953,963,973,983,993,1003',973)
if __name__=='__main__' and 'prova' in args:study()

