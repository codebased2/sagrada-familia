from pathlib import Path
p=Path(__file__).parent
src=(p/'optic.py').read_text()
src=src.replace('for i,f in enumerate(frames):',(p/'depth_part.py').read_text()+'\nvista=Vista(s,seq,p)\nfor i,f in enumerate(frames):')
src=src.replace(' status=bpy.ops.render.render(write_still=True)',' vista.measure(f,when,s.render.motion_blur_shutter,scene,s)\n status=bpy.ops.render.render(write_still=True)\n vista.read(f)')
assert 'vista.measure' in src and 'vista.read(f)' in src
(p/'optica.py').write_text(src)
(p/'exposeZ').write_text((p/'expose').read_text().replace('optic.py','optica.py'))
(p/'exposeZ').chmod(0o700)
(p/'layerZ.py').write_text((p/'layer.py').read_text().replace('./src/expose\x27','./src/exposeZ\x27'))
compile(src,'optica.py','exec')
