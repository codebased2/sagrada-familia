from scipy.signal import correlate,butter,sosfiltfilt
import numpy as np
x=np.fromfile('scratch/stereo.bin',dtype='float32').reshape(-1,2)[:441*2000]
sr=48000
y=x.mean(axis=1).astype(float)
def check(y,left,right,start,end):
 a=y[round(sr*left):round(sr*right)]
 b=y[round(sr*start):round(sr*end)]
 c=correlate(b,a,'valid')
 pref=np.r_[0,np.cumsum(b**2)]
 c=c/np.sqrt((pref[len(a):]-pref[:-len(a)])*np.sum(a*a))
 print('start',left,'closest',start+np.argmax(c)/sr, 'correlation',c.max().round(3))
for f,t in [(20,115),(40,400),(400,1600),(1600,16000),(20,16000)]:
 print(f,t)
 z=sosfiltfilt(butter(3,[f,t],fs=sr,btype='bandpass',output='sos'),y)
 check(z,6.22,7.45,12,14.5)
 check(z,6.22,6.48,12,14.5)
 check(z,3.25,3.48,4.8,6.2)
