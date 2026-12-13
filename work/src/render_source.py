from pathlib import Path
s=Path('src/render.py')
t=s.read_text()
t=t.replace("out=p/'render'/seq", "out=Path(os.environ.get('CASA_SPOOL',str(p)))/'render'/seq")
t=t.replace("s=bpy.context.scene","""s=bpy.context.scene
for im in bpy.data.images:
 if im.source!='FILE' or not im.users or im.packed_file:continue
 original=Path(bpy.path.abspath(im.filepath)).resolve()
 if '/work/' in str(original):
  cached=p/str(original).split('/work/')[-1]
  if cached.is_file() and cached!=original:
   im.filepath=str(cached)
   original=cached
 if sys.platform=='darwin' and original.is_file() and original.stat().st_flags&0x40000000:
  with original.open('rb') as f:
   if not f.read(2):raise RuntimeError(f'Asset has no local data: {im.name}')
""")
s.write_text(t)
