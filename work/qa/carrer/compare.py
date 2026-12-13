"""Study map, site coordinates in metres. Local rasters via ICGC, land use study."""
import numpy as np,cv2,csv,json
from pathlib import Path
base=Path('../../archival')
db={row['id']:row for row in csv.DictReader((base/'index.csv').open())}
p=json.load(open('../../city/parts.json'))
o=np.array(p['origin']);b=np.array(p['basis'])
controls=list(csv.DictReader((base/'map-controls.csv').open()))
dest=np.array([[float(row['ETRS89_UTM31N_E_m']),float(row['ETRS89_UTM31N_N_m'])] for row in controls])
src=np.array([[float(row['CAT1668_x_px']),float(row['CAT1668_y_px']),1]for row in controls])
xy=(dest-o) @ b
world,_,_,_=np.linalg.lstsq(src,xy,rcond=None)
coeff=np.vstack((world.T,[0,0,1]))
origin=np.array([430987,4583894])
def save(fn,im):
 cv2.imwrite(str(fn),im,[cv2.IMWRITE_JPEG_QUALITY,96])
grids=Path("maps")
grids.mkdir(exist_ok=True)
def reg(k):
 raw=cv2.imread(str(base/db[k]['local_file']))
 if k=='CAT1668':return raw,coeff
 w=raw.shape[1]
 m=768./w
 mat=np.array([[m,0,origin[0]-o[0]-384],[0,-m,origin[1]-o[1]+384],[0,0,1]])
 basis=np.eye(3);basis[:2,:2]=b.T
 return raw,basis@mat
def projected(im,mat,x0=-260,x1=260,y0=-240,y1=240,scale=3):
 out=np.array([[scale,0,-x0*scale],[0,-scale,y1*scale],[0,0,1]])
 return cv2.warpAffine(im,(out@mat)[:2],((x1-x0)*scale,(y1-y0)*scale),flags=cv2.INTER_CUBIC)
def axes(im,s=3,x0=-260,y1=240):
 h,w=im.shape[:2]
 im=cv2.copyMakeBorder(im,32,67,55,25,cv2.BORDER_CONSTANT,value=(25,24,23))
 def put(t,x,y,c=(222,226,224),font=.46):cv2.putText(im,t,(x,y),cv2.FONT_HERSHEY_SIMPLEX,font,c,1,cv2.LINE_AA)
 for x in range(-250,260,10):
  j=55+(x-x0)*s
  cv2.line(im,(j,32),(j,22 if x%50==0 else 28),(165,224,235),1)
  cv2.line(im,(j,32+h),(j,42+h if x%50==0 else 36+h),(165,224,235),1)
  if x%50==0:put(str(x),j-14,17)
 for y in range(-230,240,10):
  j=32+(y1-y)*s
  cv2.line(im,(55,j),(45 if y%50==0 else 51,j),(165,224,235),1)
  cv2.line(im,(55+w,j),(65+w if y%50==0 else 59+w,j),(165,224,235),1)
  if y%50==0:put(str(y),4,j+4)
 for y in range(-200,240,50):
  for x in range(-250,260,50):
   i,j=55+(x-x0)*s,32+(y1-y)*s
   cv2.drawMarker(im,(i,j),(31,42,59),cv2.MARKER_CROSS,11,3,cv2.LINE_AA)
   cv2.drawMarker(im,(i,j),(98,201,251),cv2.MARKER_CROSS,11,1,cv2.LINE_AA)
 put('Project grid   |   +X right, +Y up   |   metres   |   marks 50 m   |   Approximate surface positions',55,h+67)
 put(db[k]['year']+'  /  ICGC  '+k+'  /  CC BY 4.0  /  reprojected study',w-500,h+67)
 return im
ids=['CAT1668','ICGC1945-1946','ICGC1956-1957','ICGC1970-1977','ICGC1983-1989','ICGC1994-1997','ICGC2000-2003','ICGC2004-2005','ICGC2025']
if __name__=='__main__':
 with open('junctions.csv','w') as fo:
  table=csv.writer(fo)
  table.writerow(['Junction','X_m','Y_m','CAT1668_to_2025_fit_m','CAT1668_heldout_m'])
  for j,(row,point) in enumerate(zip(controls,xy)):
   training=np.arange(len(src))!=j
   reduced=np.linalg.lstsq(src[training],xy[training],rcond=None)[0]
   fit=np.linalg.norm(src[j]@world-point)
   loo=np.linalg.norm(src[j]@reduced-point)
   table.writerow([row['junction'],*point.round(1),round(fit,3),round(loo,3)])
 for k in ids:
  im,mat=reg(k)
  rect=projected(im,mat)
  save(grids/(k+'.jpg'),axes(rect))
  rect=projected(im,mat,-215,215,-105,105,3)
  save(grids/(k+'-site.jpg'),rect)
 for k in ['CAT2442','CAT2444','CAT2347','CAT2309','CAT2365','CAT4059','CAT1207','MBCSALVANY9643','W50743801','W25162355','W109758732','W109758727']:
  img=cv2.imread(str(base/db[k]['local_file']))
  if img is None:continue
  a=1200/max(img.shape)
  save(grids/(k+'-index.jpg'),cv2.resize(img,None,fx=a,fy=a,interpolation=cv2.INTER_AREA))
