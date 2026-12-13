from scipy.signal import find_peaks,stft
import numpy as np
x=np.fromfile('scratch/stereo.bin',dtype='float32').reshape(-1,2)[:441*2000]
sr=48000
y=x.mean(axis=1)
f,t,s=stft(y,fs=sr,nperseg=2400,noverlap=2160)
db=lambda a:20*np.log10(a+1e-12)
print(len(y)/sr, np.corrcoef(x.T)[0,1],db(np.mean(y**2)**0.5),db(np.mean((x[:,0]-y)**2)**0.5))
for l,r in [(20,120),(120,400),(400,1600),(1600,5000),(5000,15000)]:
 E=db(np.sum(abs(s[(l<=f)&(f<r)])**2,axis=0)**.5)
 p,_=find_peaks(E,distance=25,prominence=4)
 p=sorted(sorted(p,key=lambda i:-E[i])[:18])
 print(l,r,'median',round(float(np.median(E)),1), 'peaks dB time', [(round(float(t[i]),3),round(float(E[i]),1)) for i in p])
for start in np.arange(0,18.375,0.375):
 a=y[int(sr*start):int(sr*(start+.375))]
 g=abs(np.fft.rfft(a*np.hanning(len(a)),n=sr))/len(a)
 peaks,_=find_peaks(g,distance=10)
 top=sorted(peaks,key=lambda i:-g[i])[:7]
 print(f'{start:.3f}',round(float(db(np.mean(a**2)**.5)),2),','.join(map(str,top)))
print('tail', [(i,round(float(db(np.sqrt(np.mean(y[-i*48:]**2)))),2)) for i in [1000,500,100,50,20,10,5]])
print('last',x[-1])
