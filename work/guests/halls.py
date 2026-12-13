from pathlib import Path
import json,re,sys
ix=Path(__file__).parent
all={t['uid']:t for f in sorted((ix/'candidate').glob('*json')) for t in json.loads(f.read_bytes()) if t['license'] in ('cc0','zero','by')}
def test(t,search,n,skip):
 text=t['name']+' '+t.get('maker','')
 return re.search(search,text,re.I) and t['faceCount']>n and not re.search(skip,text,re.I)
if __name__=='__main__':
 for k,t in all.items():
    if test(t,sys.argv[1],int(sys.argv[2] if len(sys.argv)>2 else 5400),sys.argv[3] if len(sys.argv)>3 else 'zomb|robot|ghost|walk.*cycle|ninja|toilet|ogre|pony|horse|animation test|futur|kid|monster|bear|guy in|#|dog|veget|chr[i]*stmas|cartoon|anime|statu|cat |diver|dragon|pope|skele|sci-fi|cute|angel|knight|demon|space|chibi|hero|spider|titan'):
      print(k[:7],t['animationCount'],int(t['faceCount']/1000),t.get('maker','')[:16],t['name'][:54])

