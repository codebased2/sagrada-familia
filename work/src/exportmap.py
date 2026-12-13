"""Collect only the physically referenced files in a self-contained render
(no private reference plates, local user data or installed packages).
"""
import bpy,sys,os,json
from pathlib import Path
BASE=Path(__file__).resolve().parents[1]
for scene in sys.argv[sys.argv.index('--')+1:]:
    path=BASE/'3d'/(scene+'.blend')
    bpy.ops.wm.open_mainfile(filepath=str(path),load_ui=False,use_scripts=False)
    files=set()
    for i in bpy.data.images:
        if not i.users or i.source!='FILE' or i.packed_file:continue
        original=Path(bpy.path.abspath(i.filepath)).resolve()
        if '/work/' in str(original):
            candidate=BASE/str(original).split('/work/')[-1]
            if candidate.exists():original=candidate
        files.add(original.relative_to(BASE))
    assert not bpy.data.libraries
    assert not bpy.data.volumes
    for f in files:assert (BASE/f).exists() and f.suffix.lower() in ['.png','.jpg','.jpeg','.exr','.tif','.bmp','.hdr','.tiff','.webp','.tga']
    print('MANIFEST',scene,len(files),sum((BASE/f).stat().st_size for f in files)//1000000,'MB',set(f.parts[0] for f in files),flush=True)
    (BASE/'farm'/(scene+'.txt')).write_text(''.join(str(f)+'\n' for f in sorted(files)))

