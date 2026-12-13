"""Evaluate potential parishioners in scene units before assigning any walks."""
import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from common import *

class Figura:
    def __init__(self,key,n=1):
        existing=set(D.objects)
        self.key=key
        bpy.ops.import_scene.gltf(filepath=str(BASE/'guests'/(key+'.glb')),import_pack_images=True,merge_vertices=False,import_shading='NORMALS',bone_heuristic='TEMPERANCE')
        self.ob=list(set(D.objects)-existing)
        self.mesh=[o for o in self.ob if o.type=='MESH']
        self.arm=[o for o in self.ob if o.type=='ARMATURE']
        self.top=[o for o in self.ob if o.parent is None]
        self.acts=[o for o in self.ob if o.animation_data and o.animation_data.action]
        self.key=key
        if self.acts:
            ac=self.acts[0].animation_data.action
            self.begin,self.end=ac.frame_range
        else:self.begin,self.end=0,1
        self.duration=max(1.,self.end-self.begin)
    def set(self,f):
        sc.frame_set(int(f),subframe=f-int(f))
        bpy.context.view_layer.update()
        dg=bpy.context.evaluated_depsgraph_get()
        pos=[]
        for o in self.mesh:
            q=o.evaluated_get(dg)
            v=np.zeros(len(q.data.vertices)*3,np.float32)
            q.data.vertices.foreach_get('co',v)
            m=np.asarray(q.matrix_world)
            pos.append(v.reshape(-1,3)@m[:3,:3].T + m[:3,3])
        return np.vstack(pos)
    def bones(self,include):
        dg=bpy.context.evaluated_depsgraph_get()
        def name(a):
            return next((z for z in include if z in a),None)
        return {name(b.name):np.array(q.matrix_world@b.head) for a in self.arm for q in [a.evaluated_get(dg)] for b in q.pose.bones if name(b.name)}
    def report(self):
        views=[]
        for f in [self.begin, self.begin+self.duration*.5, self.end]:
            x=self.set(f)
            views.append(dict(min=x.min(0).tolist(),max=x.max(0).tolist(),j={k:v.tolist() for k,v in self.bones(['Hips','Head','LeftUpLeg','LeftToeBase','LeftFoot','RightFoot','LeftLeg','LeftShoulder','RightShoulder','Spine2']).items()}))
        return dict(key=self.key,interval=[self.begin,self.end],poses=views,tracks=[o.name for o in self.acts],roots=[o.name for o in self.top])

if __name__=='__main__':
    from stage import *
    group=option('actors','kana,leisure,talk,tablet,sitj,sitm,sitb,sitw,sitt,sitn,sitc,sitf').split(',')
    data={}
    for i,key in enumerate(group):
        figure=Figura(key)
        info=data[key]=figure.report()
        x=figure.set(1)
        base=x.min(0);hi=x.max(0)
        center=.5*(hi+base);center[2]=base[2]
        scale=(1.782 if i<4 else 1.357)/(hi[2]-base[2])
        root=obj('Prova • '+key,None,'Prova')
        for o in figure.top:o.parent=root
        root.scale=(scale,)*3
        p=np.array([((i%6)-2.5)*1.357,0 if i<6 else 9.,.013])
        root.location=p-scale*center
        (BASE/'qa/interior/actors.json').write_text(json.dumps(data))
    g=Geo()
    g.box((0,4.,-.093),(66,58,.186),'Granite • quartz')
    g.make('Terra','Prova')
    for j in range(2):
        y=j*9
        lamp('Finestra alta','AREA',(-2.77,y-3.4,6.23),(0,y,1.),511,'fff2d8',6.33)
        lamp('Contrallum','AREA',(4.3,y+2.116,3.826),(0,y,1.),407,'adc6ff',3.8)
    atmosphere(interior=True,glow=.055)
    sc.render.use_motion_blur=False
    sc.cycles.max_bounces=3
    sc.cycles.diffuse_bounces=2
    sc.view_settings.exposure=.313
    camera('Prova 1',1,2,lambda t: ((.012,-11.81,1.764),(.005,0,.988),49.),stop=7.712)
    camera('Prova 2',3,4,lambda t: ((.012,-2.81,1.764),(.005,9.,.867),49.),stop=7.712)
    camera('Prova 3',5,6,lambda t: ((-.04,18.61,1.416),(.019,9.,.961),39.374),stop=7.)
    camera('Prova 4',7,8,lambda t: ((-.04,10.81,1.52),(.019,0.,.864),43.723),stop=7.)
    sc.frame_start=1;sc.frame_end=8
    finish(option('take','GentA'),'1,3,5,7',1)

