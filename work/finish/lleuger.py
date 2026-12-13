"""Review downloaded camera tests in the digital intermediate, including titles."""
from positiu import *
from aspecte import design
from camera import plate
from PIL import Image
import sys
key,name,scale=sys.argv[1:4]
folder=root/'qa'/'di'/name
ql=Lab(1472,828,True)
testlist=sorted(folder.glob('*.jpg'))
output=Image.new('RGB',(int(scale)*3,(len(testlist)+2)//3*round(int(scale)*9/16)))
for i,t in enumerate(testlist):
    num=int(t.stem)
    ref=np.array(takes[key]['points'])[:,0]
    offset=num if key=='DS11' else int(np.argmin(abs(num-ref)))+1
    p,z=plate(key,num,name) if num<=len(ref) else (None,None)
    if p is None:
        from camera import path
        import zlib
        d=path/'z2880'/name
        p,z=plate(key,offset)
        j=json.loads((d/(str(num)+'.json')).read_bytes())
        z=zlib.decompress((d/(str(num)+'.z')).read_bytes())
        p[:3,:3]=np.asarray(j['view'])[:3,:3].T;p[2,:3]*=-1;p[0,3]=j['lens'];p[3]=[*j['sun'],j['power']]
    sky=design(p,key,offset);ql.letters.set(p,key,offset)
    a=Image.open(t).convert("RGB").resize((1472,828),Image.Resampling.LANCZOS)
    y=rgb8(ql.m.expose(p,z,sky,np.asarray(a).astype('uint16')*257))
    y=resize(y,int(scale))
    output.paste(y,(i%3*y.width,i//3*y.height))
output.save(folder.parent/('Atmos_'+name+'.jpg'),quality=97,subsampling=0)
