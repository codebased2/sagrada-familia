from assets import *
if __name__=='__main__':
 p=Path('cache/priority.txt');q=p.read_text().split()
 if len(sys.argv)>2:
  q[int(sys.argv[1]):int(sys.argv[1])]=sys.argv[2:]
 q=list(dict.fromkeys(q));total=sum(info(k)['bytes'] for k in q)
 if total<831e6:
  p.write_text('\n'.join(' '.join(q[i:i+10]) for i in range(0,len(q),10))+'\n')
 print('proposed',len(q),total/1e6)
