import numpy as np,json,struct
from PIL import Image,ImageDraw
from pathlib import Path
from io import BytesIO
f=Path("models/ES_CAT_BCN_sagrada_familia.glb").read_bytes()
jlen=struct.unpack_from('<I',f,12)[0]
meta=json.loads(f[20:20+jlen]);off=28+jlen
print(meta['nodes'][:4],str(meta['images'][:5]),meta.get('extras'))
out=Image.new('RGB',(1080,7*180))
for i,m in enumerate(meta['images'][:42]):
 v=meta['bufferViews'][m['bufferView']]; pos=off+v.get('byteOffset',0)
 raw=f[pos:pos+v['byteLength']]
 im=Image.open(BytesIO(raw))
 im.thumbnail((179,179))
 out.paste(im,(i%6*180,i//6*180))
out.save('refs/GLB_textures.jpg', quality=88)
