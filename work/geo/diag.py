import cv2,numpy as np
a=np.load('guests/interiors/world.npy')
x,y,z=a.T
X=np.abs(x)
for xp,mask,heights in [
    (7.5,(y<-19.)&(y>-48.647),[12,15.5,16.5,17.5,18.6,20.,22.,24.,25.,26.,27.,28.,29.,30.,31.,32.,34.,36.,38.,40.]),
    (15.,(y<-19.)&(y>-48.647),[9.,11.,12.,13.,14.,15.,16.,17.,18.,19.,20.,21.,22.,23.,24.,25.,26.,27.,28.,29.]),
    (7.5,abs(abs(y)-7.5)<3.741,[18.,21.,22.,23.,24.,25.,26.,27.,29.,30.,32.,34.,36.,38.,40.,42.,44.,46.,48.,50.])]:
    dx=X-xp;dy=(y+3.75)%7.5-3.75
    if heights[0]==18.:dy=abs(y)-7.5
    out=np.zeros((740,925,3),np.uint8)
    for j,h in enumerate(heights):
        u=(j%5)*185;v=(j//5)*185
        for i in range(-3,4):
            cv2.line(out,(u+92+i*23,v),(u+92+i*23,v+184),(36,38,35) if i else (79,62,37))
            cv2.line(out,(u,v+92+i*23),(u+184,v+92+i*23),(36,38,35) if i else (79,62,37))
        m=mask&(abs(dx)<3.731)&(abs(z-h)<.532)
        pts=np.c_[dx[m],dy[m]]
        for p,q in pts:
            cv2.circle(out,(u+92+round(p*23.),v+92-round(q*23.)),1,(115,190,247),-1)
        cv2.putText(out,str(h),(u+2,v+14),cv2.FONT_HERSHEY_SIMPLEX,.421,(220,250,250))
    cv2.imwrite(f'qa/coberta/cloud{int(heights[0])}.png',out)
