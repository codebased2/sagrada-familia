"""Camera-gate crop of the actual 4K ray sample. Args after render.py args are
left,top,right,bottom in pixels of a 960x540 reference gate."""
from pathlib import Path
blob=(Path(__file__).resolve().parent/'render.py').read_text()
exec(blob.replace('s.render.use_file_extension=True',"""
x,y,u,v=map(int,args[6].split(','))
s.render.use_border=True
s.render.use_crop_to_border=True
s.render.border_min_x=x/960.
s.render.border_max_x=u/960.
s.render.border_min_y=1-v/540.
s.render.border_max_y=1-y/540.
s.render.use_file_extension=True
"""))
