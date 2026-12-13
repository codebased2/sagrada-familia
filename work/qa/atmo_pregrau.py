import cv2 as c,numpy as np,json
m=json.load(open("surf/light.json"))
s=[]
for name,(median,mx,az,al) in m.items():
 if 'misty' in name:continue
 x=c.imread("surf/"+name+".hdr",c.IMREAD_UNCHANGED);q=c.resize(x,(890,445),interpolation=c.INTER_AREA)
 q=np.roll(q,round((az+54)*890/360),axis=1)
 q=q[109:226]/median*.418
 q=(255*(q/(1+q))**.456).clip(0,255).astype('uint8')
 c.putText(q,name,(5,101),0,.52,(0,0,0),1)
 s.append(q)
c.imwrite('qa/cel_real.jpg',np.concatenate(s,axis=0))
