from pathlib import Path
from bs4 import BeautifulSoup
import re
def more_films():
 rows=[]
 def push(yy,title,credit,url,note):
  key='REEL'+str(len(rows)+13).zfill(2)
  rows.append(dict(id=key,year=yy,title=title,author=credit,source_url=url,license='Film reference only. Follow the source link for viewing and licensing.',local_file='',notes='Catalogue record. '+note))
 source=BeautifulSoup(Path('private/footage1.html').read_bytes(),'html.parser')
 URLs={a['href'].split('.com/')[1].strip('/'):a['href'] for a in source.select('article h2 a')}
 for yy,title,code,note in [
 ('1949','Plaça d’Espanya and the old port','1949-archive-footage','Barcelona street reference for pedestrians, clothes and the square. No view of the temple is confirmed.'),
 ('c. 1954','Trams, taxis and pedestrians','1954-archive-footage','Black and yellow taxis near Plaça de Catalunya. Useful for comparing traffic and street dress with the early Passion campaign. The filming date is uncertain.'),
 ('1960','Tilting up the construction site','1960-archive-footage-2','A camera tilt up the church, plus a view from Montjuïc.'),
 ('1963','At the Passion construction site','1963-archive-footage-2','The site near the end of the campaign to build the ground storey. The reel also includes buses in the port area.'),
 ('1968','The unfinished church and the old city','1968-archive-footage','Amateur reel including the church under construction, the Gothic Quarter and the cable railway.'),
 ('1969','Airport and building site','1969','Film of a visit to Catalonia. Aircraft, the airport terminal, traffic and the building works.'),
 ('1969','The city from Montjuïc','1969-archive-footage','A separate amateur reel with the basilica, the port and neighbourhood panoramas.'),
 ('1970','A Swiss visitor in Barcelona','1970-archive-footage','Otto Wolf’s views of the old port, the city centre and the church.'),
 ('1973','Street traffic through the windscreen','1973-archive-footage','A driver’s view of Barcelona and the harbour. City and transport reference. No view of the temple is confirmed.'),
 ('c. 1987','Traffic outside the building site','1987-archive-footage-2','Cars passing the basilica and panoramas from Tibidabo. The filming date is approximate.')]:
  link=URLs['barcelona-'+code]
  push(yy,title,('Otto Wolf' if yy=='1970' else 'Unidentified filmmaker')+' · Footageforpro',link,note)
 push('1960s','Barcelona, city traffic and the church skyline','Kinolibrary · CHX1382','https://www.kinolibrary.com/clip/1960s-Barcelona-la-Sagrada-Familia/1663','Colour 35 mm film without sound. Kinolibrary clip 2205233707. A city-centre roundabout and the Sagrada Família on the skyline.')
 push('1959','Gaudí, Catalunya, 1959','Hiroshi Teshigahara · Criterion','https://www.criterionchannel.com/supplements/6JKNSC7F/gaudi-catalunya-1959','The filmmaker’s first visit to Barcelona and Catalonia on 16 mm. City reference. The catalogue does not confirm a view of the temple. Streaming access may require a subscription.')
 push('1961','Antoni Gaudí · Monitor','Ken Russell · BBC','https://www.film-documentaire.fr/4DACTION/w_fiche_film/79278_0','Black and white television study of Gaudí’s buildings, with narration by Huw Wheldon. Includes the unfinished church.')
 push('1984','Antonio Gaudí','Hiroshi Teshigahara · Criterion','https://www.criterion.com/films/536-antonio-gaudi','A 72-minute colour film of Gaudí’s works, including the unfinished basilica. Study of architectural scale and camera movement.')
 push('2017','Sagrada Família, compte enrere · 30 minuts','Roser Oliver and Carles Señalada · TV3 / 3Cat','https://www.3cat.cat/3cat/sagrada-familia-compte-enrere/video/5674059/','Documentary on accelerated construction techniques. A claim about the identity of a man in a separate 1925 wedding sequence was disputed, so that footage is excluded as a portrait reference.')
 return rows
def museum():
 parent='https://www.museunacional.cat/sites/default/files/peus_foto_gaudi.pdf'
 m=[
 ('MNAC212858','c. 1898','La catedral dels pobres · oil on canvas','Joaquim Mir i Trinxet · Museu Nacional d’Art de Catalunya','https://www.museunacional.cat/ca/colleccio/la-catedral-dels-pobres/joaquim-mir/212858-000','Oil painting, 209.3 × 253 cm, depicting the unfinished church behind the crowd. Compare the related study on paper, inventory number 220124-000.'),
 ('MNACF20','1936-07','Incendi del taller de la Sagrada Família','Unknown photographer · Càtedra Gaudí, ETSAB, UPC',parent+'#page=8','Exhibition image list, entry 20, dated July 1936. The fire affected the architect’s studio. The already standing Nativity towers survived.'),
 ('MNACF21','c. 1926','Taller de Gaudí a la Sagrada Família','Ferran · Arxiu Històric del COAC','https://www.museunacional.cat/sites/default/files/dossier_premsa_gaudi_cast_0.pdf#page=11','Interior of the workshop showing the accumulation of plaster casts and models. See also image 21 of the exhibition list.'),
 ('MNACF02','1920-09','Antoni Gaudí davant de la Sagrada Família','Unknown photographer · Centre de Documentació de l’Orfeó Català',parent+'#page=1','Exhibition image list, entry 2. Original dated September 1920.'),
 ('AFB1914','1914','Antoni Gaudí visita la Sagrada Família','Arxiu Municipal de Barcelona · Generalitat de Catalunya','https://patrimoni.gencat.cat/ca/catalunyapaisdarxius/recurs-digital/recurs/document/antoni-gaudi-visita-la-sagrada-familia/','A municipal photograph of the architect on site. Compare the date with the similar view in the Commons collection.')]
 return [dict(id=i,year=y,title=t,author=a,source_url=u,license='Reference only. Consult the original institution for reuse rights.',local_file='',notes=n) for i,y,t,a,u,n in m]
