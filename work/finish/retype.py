import sys,json,os,time
from llevant import Lab,cuts,old,out,timeline,revised,reuse,root
if __name__=='__main__':
    lab=Lab()
    for key in sys.argv[1:]:
        assert key in timeline
        t=time.time()
        lab.letters.face=os.environ.get("TYPECAST","F")
        lab.letters.last=None
        if key in cuts:revised(lab,key)
        else:
            lab.render(key,old)
            reuse(key)
        path=out/(key+'.json')
        m=json.loads(path.read_text())
        m['face']=lab.letters.face
        if m['face']=='F':m['supporting_type']=77
        path.write_text(json.dumps(m,indent=2))
        print('FINISHED',time.strftime('%H:%M:%S'),key,lab.letters.face,int(time.time()-t),flush=True)
