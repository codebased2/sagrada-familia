from probe import *
def bands(a,mask):
 x=np.log(a.astype('f')+10.)
 out=[]
 for low,high in [(.65,2.3),(1.5,5.)]:
  hi=(lowpass(x,low)-lowpass(x,high))
  # normalize local RMS to avoid a few dark edges dominating
  sd=np.sqrt(lowpass(hi*hi,high*1.8)+.0004)
  pix=(hi/sd)[mask].astype(float)
  out.append(pix)
 return out
def score(r,target):
 return [float(np.corrcoef(x,y)[0,1]) for x,y in zip(r,target)]
def test(n,detail,weight,S=2921):
 s=spec(n)
 assert not s['adapt']
 W,H=worksize(s)[-2:]
 w,h,q,mask0=setup(s,sc=min(1.,S/max(W,H)))
 ref=cv2.resize(workimg(s),(w,h),interpolation=cv2.INTER_AREA)
 i,z,b=raster(q,w,h)
 old=sample_atlas(i,b)
 d=sample_atlas(i,b,detail)
 support=sample_atlas(i,b,weight)
 c=np.clip(1.+1.35*(d.astype('f')-128.)/255.,.3,2.)
 new=np.clip((old.astype('f')+8.)*np.sqrt(c)-8.,0.,255.).astype('B')
 # fixed masks independent of observed texture. Ignore projected relief boundaries bordering empty triangles.
 ok=cv2.erode(((i>=0)&(mask0>180)&(support>98)).astype('B'),np.ones((9,9),'B'))>0
 truth=bands(ref,ok)
 a=score(bands(old,ok),truth)
 g=score(bands(new,ok),truth)
 row=dict(n=n,side_px=S,pixels=int(ok.sum()),base_fine=a[0],detail_fine=g[0],base_medium=a[1],detail_medium=g[1])
 print(n,int(ok.sum()),np.round(a,4),np.round(g,4),np.round(np.subtract(g,a),4),flush=True)
 return row
def landing(detail,weight):
 w,h=3840,2160
 p=np.r_[ray(112.916,17.256,22.772,32.512,.201,25.865),lens(23.568)]
 i,z,b=raster(project(v,p,w,h),w,h)
 old=sample_atlas(i,b);d=sample_atlas(i,b,detail)
 support=sample_atlas(i,b,weight)
 pix=(i>=0)
 xyz=points(i[pix],b[pix])
 region=(abs(xyz[:,1])<16.0)&(xyz[:,2]>=6)&(xyz[:,2]<37.8)&(xyz[:,0]>34.22)
 data=support[pix][region]
 print('396',len(data),(data>46).mean(),(data>120).mean())
 y,x=np.where(pix)
 print('xy',x.min(),x.max(),y.min(),y.max())
 c=np.clip(1.+1.35*(d.astype('f')-128.)/255.,.3,2.)
 new=np.clip((old.astype('f')+8.)*np.sqrt(c)-8.,0.,255.).astype('B')
 old[~pix]=30;new[~pix]=30
 patch=np.s_[590:1750,1420:2420]
 cv2.imwrite(str(dest/'proof/landing.png'),np.hstack([old[patch],new[patch]]))
 data=dict(view='Approximate landing lens using values in src/machina.py applied only to original survey',count=len(data),light=float((data>46).mean()),strong=float((data>120).mean()))
 (dest/'proof/landing.json').write_text(json.dumps(data,indent=2))
def main():
 detail=loadset();weight=loadset(name='support');landing(detail,weight)
 rows=[test(n,detail,weight) for n in study]
 with open(dest/'comparison.csv','w') as g:
  w=csv.DictWriter(g,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
if __name__=='__main__':main()
