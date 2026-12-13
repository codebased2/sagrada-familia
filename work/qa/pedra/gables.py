from chronology import *
def high():
 xyz=v[f].mean(axis=1)
 x,y,z=xyz.T
 w1=np.interp(z,[15.5,16.4,17.55,18.45],[1.317,1.199,.895,.53])
 w2=np.interp(z,[15.8,17.,18.32,19.63],[1.43,1.34,1.15,.561])
 right=(np.abs(y-11.048)<w1)&(z>15.512)&(z<18.484)&(x>37.312)&(x<40.61)
 left=(np.abs(y+11.341)<w2)&(z>15.91)&(z<19.593)&(x>37.427)&(x<40.49)
 return dict(faith_upper=right,hope_upper=left)
if __name__=='__main__':
 folder=ROOT/'delivery/period';sel=high()
 np.savez_compressed(folder/'side_gables.npz',**sel)
 for y,n in [(-11.34,'hope'),(11.07,'faith')]:
  check(f'{n}-upper',np.r_[ray(72.,y,6.92,38.,y,17.47),lens(205)],718,770,sel,folder)
 print([int(x.sum()) for x in sel.values()])
