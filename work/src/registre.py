"""Registered, dated geometry, processed separately from the engineered supporting masonry.
Photogrammetry by 9of9, Barcelona Nov 2017, CC BY, see guests/natal.json and interiors.json."""
from stage import *
from functools import lru_cache
H=BASE/'guests'
class Survey:
    def __init__(self,name):
        a=np.load(H/name/'survey.npz')
        self.name=name;self.folder=H/name
        self.v=np.load(self.folder/'world.npy')
        self.f=a['f'];self.m=a['m'];self.uv=a['uv'];self.images=list(a['images'])
        self.meta=json.loads((H/(name+'.json')).read_text())
    def centre(self):return self.v[self.f].mean(axis=1)
    def range(self):return np.ptp(self.v[self.f],axis=1)
    def make(self,pick,label,cat,a=None,b=None,materials=None,start=None,amount=.144,offset=(0,0,0),smooth=True,v=None):
        detail=getattr(self,'fitted',None)
        if detail is None:
            selection=self.f[pick];m0=self.m[pick]
        else:
            selection=detail['f'][pick].reshape(-1,3);m0=np.repeat(self.m[pick],4)
            v=detail['v']
        if len(selection)<1:return
        p,F=np.unique(selection.reshape(-1),return_inverse=True)
        f=F.astype(np.int32,copy=False)
        xyz=(self.v if v is None else v)[p]
        me=D.meshes.new(label)
        me.vertices.add(len(p))
        me.vertices.foreach_set('co',np.ascontiguousarray(xyz,dtype='f').ravel())
        me.loops.add(len(f))
        me.loops.foreach_set('vertex_index',f.ravel())
        me.polygons.add(len(m0))
        me.polygons.foreach_set('loop_start',np.arange(0,len(f),3,dtype=np.int32))
        if isinstance(materials,(list,tuple)):
            for ma in materials:me.materials.append(M(ma))
            me.polygons.foreach_set('material_index',np.ascontiguousarray(m0,dtype=np.int32))
            uv=(self.uv if detail is None else detail['uv'])[selection.reshape(-1)]
            ul=me.uv_layers.new(name='RealityCapture',do_init=False)
            ul.data.foreach_set('uv',np.ascontiguousarray(uv,dtype='f').ravel())
            if detail is not None:
                for channel in ('high','low'):
                    tex=detail[channel][p]
                    u2=me.uv_layers.new(name='Pedra '+channel,do_init=False)
                    u2.data.foreach_set('uv',np.ascontiguousarray(tex[f,:2],dtype='f').ravel())
                    attr=me.attributes.new('Relleu '+channel,'FLOAT','POINT')
                    attr.data.foreach_set('value',np.ascontiguousarray(tex[:,2],dtype='f'))
                me.uv_layers.active_index=0
                me.uv_layers[0].active_render=True
        elif materials:me.materials.append(M(materials))
        else:me.materials.append(M('b9a285'))
        for channel,uvw in getattr(self,'channels',{}).items():
            attr=me.attributes.new('Pla • '+channel,'FLOAT_VECTOR','POINT')
            attr.data.foreach_set('vector',np.ascontiguousarray(uvw[p],dtype='f').ravel())
        if smooth:me.polygons.foreach_set('use_smooth',np.ones(len(m0),dtype=np.bool_))
        me.update(calc_edges=True)
        o=obj(label,me,cat);o.location=offset
        o['Adapted from']=self.meta['name']+'  /  9of9  /  CC BY'
        o['Source']=self.meta['viewerUrl']
        o['Adaptation']='re-surveyed · cleaned · realigned · mounted · relit'
        show(o,a,b)
        if start is not None:drop(o,start,amount,3,(.023,.01))
        return o
    def looks(self,sat=.954,gain=1.,em=0.,weather=0.):
        mlist=[]
        for i,m in enumerate(self.images):
            key=('Pedra de llevant' if self.name=='natal' else 'Sostre • creuer')+' / 9of9  № %02d'%i
            if D.materials.get(key):mlist.append(D.materials[key]);continue
            material=image_mat(key,self.folder/m,.838,em=em,sat=sat,value=gain)
            if weather>0:
                nt=material.node_tree;bs=nt.nodes.get('Principled BSDF');bs.location=(751,213)
                nt.nodes.get('Material Output').location=(1240,115)
                co=nd(nt,'ShaderNodeTexCoord',-1150,-201).outputs['Object']
                clr=bs.inputs['Base Color'].links[0].from_socket
                ns=noise(nt,co,1.839,-876,-246,4.686,.695,.264)
                grime=ramp(nt,ns,[(.23,'87705e'),(.487,'c6ae9b'),(.752,'f5eae2')],-505,-244)
                body=mix(nt,clr,grime,'MULTIPLY',weather,-123,197)
                edge(nt,body,bs.inputs['Base Color'])
                pore=noise(nt,co,41.6,-487,-648,5,.63,.286)
                bump=nd(nt,'ShaderNodeBump',506,-177);bump.inputs['Strength'].default_value=.53;bump.inputs['Distance'].default_value=.0094
                edge(nt,pore,bump.inputs['Height']);edge(nt,bump.outputs['Normal'],bs.inputs['Normal'])
            mlist.append(material)
        return mlist
