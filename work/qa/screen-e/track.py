def step(src,dst,x,y,radius=30,m=18):
 x,y=round(x),round(y)
 a=radius
 tpl=src[y-a:y+a+1,x-a:x+a+1].copy()
 crop=dst[y-a-m:y+a+m+1,x-a-m:x+a+m+1]
 tpl-=tpl.mean()
 size=2*a+1
 xc=fftconvolve(crop,tpl[::-1,::-1],mode='valid')
 var=uniform_filter(crop**2,size)-uniform_filter(crop,size)**2
 norms=np.sqrt(np.maximum(1,var[a:-a,a:-a])*np.sum(tpl**2))*size
 cost=xc/norms
 iy,ix=np.unravel_index(np.argmax(cost),cost.shape)
 def vertex(line,j):
  if j==0 or j>=len(line)-1:return 0
  return (line[j-1]-line[j+1]) / (2*(line[j-1]-2*line[j]+line[j+1]))
 return np.array((ix-m+vertex(cost[iy],ix),iy-m+vertex(cost[:,ix],iy))), cost[iy,ix]
mat=[np.asarray(im.convert('L'),dtype=np.float32) for im in ims]
