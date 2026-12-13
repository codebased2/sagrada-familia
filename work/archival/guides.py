"""Archive finding aids and contextual films, separate from source photographs."""
from pathlib import Path
def guides():
 catalogue=[]
 def add(key,y,t,a,u,rights,notes,p=''):
  catalogue.append(dict(id=key,year=y,title=t,author=a,source_url=u,license=rights,local_file=p,notes=notes))
 film='Film reference only. Consult the source for licensing.'
 dist=' · Filmoteca de Catalunya'
 note=' City reference. A view of the church has not been established.'
 add('REEL28','1909','Barcelona en tranvía','Ricardo de Baños'+dist,'https://vimeo.com/803419018',film,'A travelling view from a tram. The footage offers a close view of street surfaces, other vehicles, pedestrians and their reactions to a moving camera.'+note)
 add('REEL29','1912','Barcelone, principale ville de la Catalogne','Segundo de Chomón · Pathé Frères · Garance','https://www.garance-patrimoine.fr/l/4651246',film,'Pathé 5368, a city portrait including workers sorting apples and views of the port and park.'+note)
 add('REEL30','1924-02-28','Nevada Parque Montjuïc Febrero 1924','José Errando Ylario'+dist,'https://vimeo.com/918279633',film,'Snow fell overnight on 27 and 28 February. This 9.5 mm film provides a rare winter reference for Montjuïc. The archive restored it from a reversal positive.'+note)
 add('REEL31','1929–1936','Fets històrics destacats 1929–1936','Joan Ibáñez Macià'+dist,'https://vimeo.com/915116195',film,'A compilation of events including the 1929 International Exhibition and Carnival. Useful for street crowds, formal clothing and public festivities.'+note)
 add('REEL32','1934–1935','Retalls barcelonins','Miquel Iglesias Bonns'+dist,'https://vimeo.com/919103554',film,'Edited as a newsreel, this film presents Barcelona in 1934. The release year is 1935.'+note)
 rights='Reference only. Consult the museum or publisher before reusing individual images.'
 add('GUIDE01','2004','Fonds documentaire Antoni Gaudí i Cornet · ODO 2006 9','Archives Claude L. Prévost and Clovis Prévost · Musée d’Orsay','https://www.musee-orsay.fr/sites/default/files/2022-05/IR_Gaudi_2012.pdf',rights,'Finding aid to the July 2004 collection. Documents 1–30 cover designs, 31–66 construction, 67–151 sculptural techniques and 152–171 collaborators and workshop views. Item 51 describes a 1927 aerial photograph. The inventory does not reproduce the photographs.')
 add('GUIDE02','2015','Sagrada Família desconeguda · Publisher’s excerpt','Daniel Venteo · Editorial Efadós and Ajuntament de Barcelona','https://www.efados.cat/ltw_productextrafields/192/2/view',rights,'The sample pages of this photographic history include an early crypt excavation, pointed arches and workshop images first published on 18 March 1906. Year refers to this edition.')
 p='research/Andruet-2019-filmography.pdf'
 add('GUIDE03','2019','Gaudí and his work in the cinema','Mario Andruet · Fundación Antonio Gaudí','https://fundacionantoniogaudi.org/Publicaciones/gaudi-and-his-work-in-the-cinema.pdf','Study only. CC BY-NC 4.0. https://creativecommons.org/licenses/by-nc/4.0/','A filmography with a comparative essay and reproduced stills. Many titles concern Gaudí’s other buildings. Confirm dates and footage with a film archive before relying on a title.',p if Path(p).is_file() else '')
 return catalogue
