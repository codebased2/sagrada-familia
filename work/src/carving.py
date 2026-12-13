"""Reproject registered photographs onto metre-scale reliefs.
Depth Anything V2 Small, Apache 2.0, estimates relative setback only.
https://huggingface.co/onnx-community/depth-anything-v2-small
"""
from pathlib import Path
import cv2 as cv,numpy as np,json,sys,os,csv
import onnxruntime as ort
from PIL import Image,ImageOps
R=Path(__file__).resolve().parents[1]
os.chdir(R)
cv.setNumThreads(2)
opts=ort.SessionOptions();opts.intra_op_num_threads=3;opts.inter_op_num_threads=1
model=ort.InferenceSession('relief/da.onnx',opts,providers=['CPUExecutionProvider'])
maps={}
for r in csv.DictReader(open('photography/portal_corners.csv')):
    maps.setdefault((r['id'],r['face']),[]).append((float(r['u']),1-float(r['v'])))
tlist=[('ann',175879185,'Charity / Annunciation',912,778),('cor',175879185,'Charity / Coronation',780,826),
    ('mon',175879185,'Charity / monogram',416,555),('lower',141874321,'Charity / lower relief',1232,1152),
    ('magi',141874321,'Charity / left Magi',671,354),('faith',141874321,'Faith / upper relief',646,871),
    ('teach',141874321,'Faith / teaching group',504,677),('holy',175879200,'Charity / Holy Family',832,706),
    ('hope',76779066,'Hope / wedding',478,618),('central',76779066,'Hope / central family',447,619),
    ('hope1',69767852,'Hope / lower relief',852,674),('faith1',69767770,'Faith / lower relief',911,656),
    ('tracery',132049685,'Charity / tracery',749,681),('shepherds',132049685,'Charity / shepherds',681,431),
    ('door',132049685,'Charity / red green foliage',500,382),('overdoor',97327991,'Charity / pre-door archivolt',831,529),
    ('cross',175879205,'Passion / Crucifixion',918,893),('right',97327990,'Passion / right sculpture',512,481),
    ('ledge',97327990,'Passion / ledge',715,480),('gospel',61803539,'Passion / Gospel lettering',532,718),
    ('nave',141874223,'Nave / Saint and lights',644,912),('lion',197452340,'Apse / medallion left',384,384),
    ('ox',197452340,'Apse / medallion right',384,384)]
data={}
prev=None
for key,id,title,W,H in tlist:
    data[key]={'id':id,'source':title}
    if Path('relief/'+key+'.npy').exists():continue
    if prev!=id:
        pic=np.array(ImageOps.exif_transpose(Image.open('photography/raw/'+str(id)+'.jpg')).convert('RGB'))
    prev=id
    source=np.float32(maps[str(id),title])*np.float32([pic.shape[1],pic.shape[0]])
    transform=cv.getPerspectiveTransform(source,np.float32([[0,H],[W,H],[W,0],[0,0]]))
    ref=cv.warpPerspective(pic,transform,(W,H),flags=cv.INTER_LANCZOS4)
    scale=476/max(W,H)
    inp=cv.resize(ref,(round(W*scale/14)*14,round(H*scale/14)*14),interpolation=cv.INTER_AREA)
    inp=(np.float32(inp)/255-np.float32([.485,.456,.406]))/np.float32([.229,.224,.225])
    d=model.run(None,{'pixel_values':np.ascontiguousarray(inp.transpose(2,0,1)[None])})[0].squeeze()
    # Remove slope due to perspective, retain hollow niches.
    v,u=np.mgrid[-1:1:complex(d.shape[0]),-1:1:complex(d.shape[1])]
    basis=np.c_[np.ones(d.size),u.ravel(),v.ravel()]
    residual=d-(basis@np.linalg.lstsq(basis,d.ravel(),rcond=None)[0]).reshape(d.shape)
    l,h=np.percentile(residual,[1.8,98.4])
    residual=np.float32(np.clip((residual-l)/(h-l),-.061,1.055))
    depth=cv.resize(residual,(W,H),interpolation=cv.INTER_CUBIC)
    gray=cv.cvtColor(ref,cv.COLOR_RGB2GRAY)/255.
    g=cv.GaussianBlur(gray,(0,0),1.31)
    shape=.775*depth+.22*g+.171*(g-cv.GaussianBlur(gray,(0,0),9))
    np.save('relief/'+key,np.float32(shape[::-1]))
    # Preserve detail but roll away wide illumination bias in the material.
    c=ref/255;illum=cv.GaussianBlur(gray,(0,0),W/19.)
    v=(.345*c+.488*gray[...,None]+.102)*np.clip(.544/(.15+illum[...,None]*.663),.69,1.42)
    if key in ('gospel','door'):v=.913*c
    elif key in ('lion','ox'):v=c
    else:v*=np.float32([1.071,1.004,.941])
    cv.imwrite('relief/'+key+'.jpg',np.uint8(np.clip(v,0,1)*255)[:,:,::-1],[cv.IMWRITE_JPEG_QUALITY,98])
    cv.imwrite('relief/'+key+'_d.png',np.uint8(np.clip(shape*255,0,255)))
    print(key,W,H,flush=True)
Path('relief/index.json').write_text(json.dumps(data,indent=1))

