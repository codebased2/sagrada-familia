from pathlib import Path
q=Path('src/handling.py')
b=Path('src/handling_05.bak')
if not b.exists():b.write_text(q.read_text())
s=b.read_text()
s=s[:s.index('    for xc,wid')]+'''    k=np.load(BASE/'surf/lime.npz')
    me=D.meshes.new('Raked and dressed')
    v=k['v'];mesh=me.from_pydata(v.tolist(),[],k['f'].tolist())
    me.materials.append(m)
    me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),dtype=np.bool_))
    me.update()
    o=obj('Lime putty • yielding around the edges',me,cat)
    o.shape_key_add(name='Raked')
    key=o.shape_key_add(name='Bedded')
    x,y,z=v.copy().T
    near=soft(abs(y),.185,.427)
    v[:,0]*=1.+.027*soft(abs(x),.38,.541)
    v[:,1]+=near*(.025+.014*np.sin(np.pi*soft(z,.012,.113))+.007*np.cos(x*26.)+.004*np.sin(x*42.5))*np.sign(y)
    v[:,2]=np.minimum(.1018+.004*np.cos(y*54+x*46),z*(.874-.090*near))
    key.data.foreach_set('co',v.ravel())
    for f,val in [(1,0),(48,0),(50,.21),(53,.932),(58,1)]:
        key.value=val;key.keyframe_insert(data_path='value',frame=f)
''' + s[s.index('def release('):]
s=s.replace('.016*np.sign(y)', '.049*np.sign(y)').replace('(.159*lateral*np.sign(x)-.021*soft(z,.614,1.9))','(.224*lateral*np.sign(x)-.056*soft(z,.614,1.9)+.034*np.sin(np.clip(z/.634,0,1)*pi)*np.sign(-x))')
s=s.replace('pivot(p,.292,.871,theta,upper)','''look=-.262-.153*ease((f-15)/34)
        pivot(p,.598,1.588,look,soft(z,1.532,1.655))
        pivot(p,.292,.871,theta,upper)''').replace('crown=V((0,.63,1.86))',"""crown=V((0,.598,1.588))+Matrix.Rotation(look,3,'X')@V((0,.032,.272))""").replace('theta-.031','theta+look-.025')
# The cap aims with the head. Positive pitch tips the nose down along -Y.
s=s.replace('look=-.262-.153','look=.232+.114')
q.write_text(s)
r=Path('src/render.py');s=r.read_text()
if 'tile_size=' not in s:r.write_text(s.replace('s.cycles.samples=int(spp)','s.cycles.tile_size=4096\ns.cycles.samples=int(spp)'))

