from mdc_collect import *
from pathlib import Path
from bs4 import BeautifulSoup
from urllib.parse import urljoin,unquote
base="https://www.sagradafamiliagaudi.com/"
def soup(uri,fn):
 d=cached(urljoin(base,uri),'private/'+fn,3.0)
 if d:return BeautifulSoup(d,'html.parser')
def info():
 for uri,fn in [('AcercaDe.html','about.html'),('FotoCronologia.html','photo-chrono.html')]:
  h=soup(uri,fn)
  if h:
   print(h.get_text(' ',strip=True)[:1450])
   print([(a.get('href'),a.get('src')) for a in h.select('a,iframe,frame')][:36])
if __name__=='__main__':info()
