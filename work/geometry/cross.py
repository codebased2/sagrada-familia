from previews import *
m=t.load_mesh('models/3619249/seccio_sagrada_familia_1.stl',process=True)
print('segments',len(m.split(only_watertight=False)))
for x in sorted(m.split(only_watertight=False),key=lambda x:-len(x.faces))[:20]:print(len(x.faces),np.round(x.bounds,3).tolist(),x.is_watertight)
for z in [0.1,1.1,2,3.5,5,10,11,14,22,32,49,56,67,70,79,86,89,96,120,126]:
 sec=m.section(plane_normal=(0,0,1),plane_origin=(0,0,z))
 if sec is not None:
  print(z,','.join(str(np.round([*p[:,:2].min(axis=0),*p[:,:2].max(axis=0)],1).tolist())for p in sec.discrete if p[0,1]<=1.5)[:320])
