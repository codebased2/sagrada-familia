"""Advisory triangle selections in the 2017 survey and QA diagrams. No production edits."""
from projectset import *
def interest():
 c=v[f].mean(axis=1);x,y,z=c.T
 def cut(poly,inside=0.):
  a=np.zeros(len(x),bool)
  for (y1,z1),(y2,z2) in zip(poly,poly[1:]+poly[:1]):
   if z1==z2:continue
   a^=((z>z1)!=(z>z2))&(y<y1+(z-z1)*(y2-y1)/(z2-z1))
  return a
 left=cut([(8.013,5.83),(9.577,5.83),(9.516,6.52),(9.475,6.651),(9.184,7.012),(9.081,7.266),(9.1,7.642),(8.73,7.791),(8.28,7.721),(8.062,7.374),(7.961,6.75)])&(x>38.255)&(x<40.15)
 right=cut([(12.,5.835),(13.418,5.835),(13.568,6.442),(13.470,7.114),(13.411,7.644),(13.16,7.971),(12.824,8.024),(12.62,7.824),(12.401,7.943),(12.235,7.93),(12.061,7.67),(11.976,7.111)])&(x>38.325)&(x<40.25)
 seated=cut([(10.55,8.18),(11.352,8.18),(11.426,9.498),(11.523,9.968),(11.275,9.972),(11.226,10.327),(10.771,10.323),(10.672,9.941),(10.267,9.931),(10.346,8.969)])&(x>37.95)&(x<39.251)
 outer=cut([(13.405,5.847),(14.613,5.843),(14.571,7.309),(14.141,7.951),(13.61,7.608),(13.446,6.944)])&(x>38.32)&(x<40.63)
 crown=cut([(-2.333,24.383),(-.941,24.383),(-.716,24.231),(.875,24.231),(1.053,24.401),(2.272,24.396),(2.225,26.111),(1.786,26.886),(1.061,26.953),(.881,27.892),(.361,28.308),(-.988,28.282),(-1.125,27.134),(-1.564,27.136),(-2.041,26.556),(-2.281,25.672)])&(x>37.452)&(x<40.994)
 annun=cut([(-.947,18.166),(.99,18.159),(1.286,18.659),(1.206,19.842),(.737,20.25),(.474,20.461),(.131,20.48),(-.167,20.216),(-.47,19.523),(-.906,19.374)])&(x>35.368)&(x<38.534)
 return dict(faith_inner_left=left,faith_inner_right=right,faith_seated=seated,faith_outer_right=outer,coronation=crown,annunciation=annun)
def check(name,params,width,height,sel,out):
 q=project(v,params,width,height)
 ids,z,b=raster(q,width,height)
 im=sample_atlas(ids,b)
 rgb=np.stack([im]*3,2)
 a=rgb.copy()
 for n,k in sel.items():
  col=(120,235,151) if n in ('faith_seated','faith_outer_right') else (43,81,255) if 'faith' in n else (69,162,255)
  use=(ids>=0)&k[ids]
  a[use]=col
 overlay=cv2.addWeighted(rgb,.488,a,.512,0)
 drop=np.logical_or.reduce([k for n,k in sel.items() if n not in ('faith_seated','faith_outer_right')])
 face_ids=np.flatnonzero(~drop);face=f[face_ids].copy()
 ids,z,b=raster(q,width,height,faces=face)
 ib=sample_atlas(np.where(ids>=0,face_ids[ids],-1).astype('i'),b)
 blank=(ids<0);out2=np.stack([ib]*3,2);out2[blank]=(25,25,25)
 panel=np.hstack([overlay,out2]);cv2.imwrite(str(out/f'{name}.jpg'),panel,[cv2.IMWRITE_JPEG_QUALITY,92])
def main():
 d=interest();folder=ROOT/'delivery/period';folder.mkdir(exist_ok=True)
 np.savez_compressed(folder/'suggestions.npz',**d)
 xyz=v[f].mean(1);stats=[]
 for n,val in d.items():
  data=xyz[val]
  row=dict(name=n,n=len(data),**{i+j:round(float(u),3) for i,func in [('min',np.min),('max',np.max)] for j,u in zip('XYZ',func(data,axis=0))})
  print(row);stats.append(row)
 with open(folder/'regions.csv','w') as fil:
  cw=csv.DictWriter(fil,list(stats[0]));cw.writeheader();cw.writerows(stats)
 check('faith',np.r_[ray(72.,10.9,5.22,38.,11.1,8.7),lens(147)],819,814,d,folder)
 check('central',np.r_[ray(75.,.3,14.,38.,.04,23.72),lens(94.)],785,1024,d,folder)
 check('faceup',np.r_[ray(55.95,-.2,3.5,38.,.06,22.61),lens(71.)],751,1024,d,folder)
if __name__=='__main__':main()
