from refit import *
np.set_printoptions(precision=4,suppress=True)
def pose():
    adjust()
    # Face the incoming sling and take its swing at the corners, then lower it and draw away.
    H=1.758
    frames=np.arange(392,419)
    def table(t):return np.interp(frames,*np.array(t).T)
    times=table([(392,502),(394,463),(397,434),(400,415),(403,393),(404,380),(405,363),(406,343),(407,327),(408,312),(409,305),(410,301),(411,298),(412,302),(414,323),(416,372),(418,411)]).astype(int)
    v0=solve('carpenter-character','26_11',times)
    # Targets in the receiver's local frame. The lower side of the load arrives square to the two palms.
    def touch(q):
        for i,sg in [('l',1.),('r',-1.)]:
            xr=sg*table([(392,.24),(400,.258),(405,.252),(408,.267),(411,.267),(414,.398),(418,.429)])-table([(392,.036),(397,.195),(400,.21),(404,.176),(405,.102),(406,.032),(407,.0)])
            yr=table([(391,-.23),(397,-.297),(400,-.41),(403,-.527),(405,-.55),(406,-.515),(411,-.495),(414,-.349),(418,-.206)])
            zr=table([(392,.884),(397,.945),(400,1.157),(403,1.258),(404,1.235),(405,1.089),(406,.855),(407,.612),(408,.467),(409,.441),(411,.527),(414,.603),(418,.818)])
            # Stagger the boots, the back heel taking the last kick of the sling.
            push=table([(392,.0),(399,.004),(405,.061),(408,.078),(413,.052),(417,0.)])
            for joint in ['ankle','toe','knee']:
                k=q[i+joint]
                kk=.49 if joint=='knee' else 1.
                k[:,1]+=((.118*sg+.011-push*(1.5 if joint=='knee' else .0))*kk)/H
                k[:,0]+=.023*sg*kk/H
                if joint=='ankle' and i=='l':k[:,2]+=.28*push/H
            if i=='r':
                xr=table([(392,-.266),(398,-.393),(402,-.461),(404,-.47),(405,-.378),(408,-.317),(410,-.316),(412,-.382),(413,-.411),(414,-.474),(415,-.511),(416,-.516),(418,-.398)])
                yr=table([(392,-.213),(398,-.361),(402,-.472),(404,-.51),(405,-.534),(408,-.524),(410,-.511),(412,-.581),(413,-.634),(414,-.568),(415,-.454),(416,-.359),(418,-.201)])
                zr=table([(392,.896),(398,.966),(401,1.223),(403,1.341),(404,1.288),(405,1.102),(406,.833),(408,.495),(409,.445),(411,.626),(412,.794),(413,.953),(414,1.079),(415,1.162),(416,1.078),(418,.843)])
            z1=zr/H+q[i+'hand'][:,2]-v0[i+'hand'][:,2]
            delta=np.stack([xr/H,yr/H,z1],-1)-q[i+'hand']
            q[i+'hand']+=delta
            q[i+'wrist']+=delta*.946
            q[i+'elbow']+=delta*.502
            if i=='r':
                # Constrain the wrist and elbow on the pull cord, preserving humerus length.
                for j,f in enumerate(frames):
                    if f<410:continue
                    v=q[i+'hand'][j]*H;root=q[i+'shoulder'][j]*H
                    axis=unitv(v-root); wrist=v-.078*axis
                    if np.linalg.norm(wrist-root)>.623:wrist=root+.623*axis
                    d=np.linalg.norm(wrist-root)
                    out=np.array([-.894,.126,-.671])
                    out=unitv(out-np.dot(out,axis)*axis)
                    u=(d*d+.34**2-.292**2)/(2*d)
                    elbow=root+u*axis+out*np.sqrt(max(0.,.34**2-u**2))
                    a=np.clip((f-409)/3,0,1)
                    q[i+'elbow'][j]=q[i+'elbow'][j]*(1-a)+a*elbow/H
                    q[i+'wrist'][j]=q[i+'wrist'][j]*(1-a)+a*wrist/H
                    q[i+'hand'][j]=q[i+'hand'][j]*(1-a)+a*(wrist+.081*axis)/H
    A=solve('carpenter-character','26_11',times,constraint=touch)
    out=output/'cseat.npz';np.savez(out,**A)
    print('last contact',A['rhand'][13:19]*H)
if __name__=='__main__':pose()
