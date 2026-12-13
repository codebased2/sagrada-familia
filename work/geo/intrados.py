from vitri import *
if __name__=='__main__':
 pp=np.array([.147,-12.994,1.764,-.153,13.26,0.,26.687/36,0.,0.])
 for name,params,wh in [('0932',pp,(992,558)),('175879189',np.load(q/'175879189-params.npy'),(865,474))]:
    im,d,ix,w=render(params,wh)
    print(name,np.round(params,3))
    cv2.imwrite('qa/interior/survey-'+name+'.jpg',im)
    np.save('qa/interior/survey-'+name+'.npy',w)
    for iy in range(45,wh[1]-50,76):
        print(iy,' '.join([str(tuple(float(x) for x in w[iy,ix].round(1))) if w[iy,ix,2]>0 else ' --- ' for ix in range(12,191,32)]))

