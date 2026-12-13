from request_files import *
pages={'madrid':'https://ladigitaldelreina.museoreinasofia.es/search/item/5934-album-record-a-gaudi-i-al-temple-expiatori-de-la-sagrada-familia','upc_canosa':'https://upcommons.upc.edu/entities/publication/7adf9069-70c7-4b1c-a940-00b7dec008f8','upc_faith':'https://upcommons.upc.edu/entities/publication/756b823e-b72c-4ca9-ab81-4d589d6989d3','mnac':'https://www.museunacional.cat/en/topic-guide-gaudi','unt':'https://digital.library.unt.edu/ark:/67531/metadc2309091/','ttu':'https://exhibits.lib.ttu.edu/s/archlib/item/40647','coac':'https://www.arquitecturacatalana.cat/es/obras/temple-expiatori-de-la-sagrada-familia-5470','basilica':'https://sagradafamilia.org/en/photo-gallery/','esb':'https://www.sagradafamiliagaudi.com/Vista%20General/Fachada%20de%20la%20Natividad%20-%201926.html'}
if __name__=='__main__':
 for k,url in pages.items():
  b=getf(url,'meta/'+k+'.html')
  if b:
   s=BeautifulSoup(b,'html.parser')
   rows=sorted(set(str(x.get('src') or x.get('href') or x.get('content') or x.get('data-src')) for x in s.select('img,a,meta,iframe') if any(y in str(x).lower() for y in ['gaudi','naix','sagr','temple','nativ','album','àlbum','imagin','imatge','ref','portal','digital','item','dada','image','foto','pdf','material'])))
   text=s.get_text(' ',strip=True)
   Path('meta/'+k+'.txt').write_text(text+'\n\n'+'\n'.join(rows))
   print(k,len(text),text[:350],len(rows))
