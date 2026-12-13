from projectset import *
dest=ROOT/'delivery'
def loadset(folder='detail',name='detail'):
 return np.stack([cv2.imread(str(dest/f'{folder}/{name}{j:02}.png'),0) for j in range(8)])
def pair(cam,dim,detail,weight,name,exponent=1.5):
 w,h=dim
 p=np.r_[ray(*cam[:7]),lens(cam[7])]
 idx,z,b=raster(project(v,p,w,h),w,h)
 base=sample_atlas(idx,b)
 a=sample_atlas(idx,b,detail)
 cover=sample_atlas(idx,b,weight)
 valid=idx>=0
 xyz=points(idx[valid],b[valid])
 brightness=(base.astype('f')+8.)/263
 factor=np.clip(1.+exponent*(a.astype('f')-128.)/255.,.24,2.)
 rev=np.clip(263*brightness*np.sqrt(factor)-8.,0,255).astype('B')
 base[~valid]=34;rev[~valid]=34;a[~valid]=120
 pair=np.hstack([base,np.full((h,7),14,'B'),rev])
 cv2.imwrite(str(dest/f'proof/{name}.png'),pair)
 cv2.imwrite(str(dest/f'proof/{name}-data.png'),np.hstack([a,cover]))
 sel=valid
 high=cover[sel];stamps=[0.,6.,12.,20.,28.,34.,39.]
 result=[]
 for lo,hi in zip(stamps[:-1],stamps[1:]):
  chose=(xyz[:,2]>=lo)&(xyz[:,2]<hi)
  if not chose.any():continue
  ok=high[chose]
  result.append(dict(view=name,zlo=lo,zhi=hi,n=len(ok),light=round(float((ok>46).mean()),4),strong=round(float((ok>120).mean()),4),mean_byte=round(float(ok.mean()),2)))
 print(name,'median',np.median(high),'light,strong',np.mean(high>46),np.mean(high>120),'gain sd',np.std(rev[sel].astype('f')-base[sel]),flush=True)
 return result
def main():
 detail=loadset();weight=loadset(name='support')
 configs={
 'axis':([134.,-.7,20.,38.,0.,19.5,0.,85.],(1060,990)),
 'upper':([70.,2.3,23.,38.,.15,26.,0.,69.],(1120,1020)),
 'bethlehem':([56.,.7,8.6,38.,.27,11.,0.,46.],(995,827)),
 'hope':([53.,-17.9,5.5,38.,-11.41,10.,0.,62.],(865,1005)),
 'faith':([58.,11.7,10.9,38.,11.65,11.9,0.,67.],(914,978)),
 'vault':([45.,.73,2.9,38.,.21,19.,0.,41.],(1068,860))}
 stats=[]
 for n,(cam,dim) in configs.items():
  stats+=pair(cam,dim,detail,weight,n)
 with open(dest/'coverage.csv','w') as g:
  w=csv.DictWriter(g,fieldnames=list(stats[0]));w.writeheader();w.writerows(stats)
if __name__=='__main__':main()
