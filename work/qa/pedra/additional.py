from projectset import *
import dense,upper_ties
def specupper(n):
 n=str(n)
 if n in direct|study:return spec(n)
 path=source(n);w,h=Image.open(path).size
 a=np.load(ROOT/f'upper/{n}-ties.npz')
 p=a['params'];C,R,K,D=camera(p,w,h)
 t=-R@C
 return dict(n=n,path=os.path.relpath(path,ROOT),w=w,h=h,params=p,C=C,R=R,t=t,K=K,D=D,P=K@np.column_stack((R,t)),quality=.66 if n=='72748304' else .35,description='Auxiliary side lens. Not included in the baked atlas.',adapt=False)
dense.spec=upper_ties.spec=specupper
if __name__=='__main__':
 dense.run(39,['72748304'])
