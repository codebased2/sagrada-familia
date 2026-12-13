import os,bpy,sys,json
from pathlib import Path
base=Path(__file__).resolve().parents[1]
for scene in sys.argv[sys.argv.index('--')+1:]:
    file=base/'3d'/(scene+'.blend')
    bpy.ops.wm.open_mainfile(filepath=str(file),load_ui=False,use_scripts=False)
    paths=[]
    for im in bpy.data.images:
        if im.source=='FILE' and im.users and not im.packed_file:
            p=Path(bpy.path.abspath(im.filepath)).resolve()
            if base in p.parents:name=str(p.relative_to(base))
            elif '/work/' in str(p):name=str(p).split('/work/')[-1]
            else:name=str(p)
            paths.append(name)
    (base/'logs'/(scene+'.assets')).write_text('\n'.join(sorted(set(paths)))+'\n')
    print('ASSETS',scene,len(paths),flush=True)
