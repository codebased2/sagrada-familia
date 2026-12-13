import json
from pathlib import Path
def sources():
 src=[
 ('1930s','Pathé 9.5 mm films recovered by the family','Ramon Sarsanedes · betevé','https://beteve.cat/historia/imatges-inedites-anys-30-barcelona-sagrada-familia/','Report describing workers concreting foundations in an amateur film from the years of the Second Republic.'),
 ('1951-01-08','NO-DO 418 A','Filmoteca Española · RTVE','https://www.rtve.es/play/videos/no-do/not-418/1487458/','Visitors on site before the Passion façade campaign. Full reel 10 min 10 s.'),
 ('1957-04-01','NO-DO 743 B','Filmoteca Española · RTVE','https://www.rtve.es/play/videos/no-do/not-743/1486086/','Mass and commemoration at the temple. Full reel 10 min 15 s.'),
 ('1969-03-31','NO-DO 1369 A','Filmoteca Española · RTVE','https://www.rtve.es/play/videos/no-do/not-1369/1487059/','On-site account of the church in 1969. Full reel 9 min 57 s.'),
 ('1972-11-20','NO-DO 1559 B','Filmoteca Española · RTVE','https://www.rtve.es/play/videos/no-do/not-1559/1469787/','A visit to the architects’ technical office. Full reel 10 min 59 s.'),
 ('1978','Gaudí, 50 anys després · excerpts','Arxiu TVE Catalunya · Temps enrere','https://www.rtve.es/play/noticies/20261020/intellectuals-frenar-construccio-sagrada-familia-atemptat-cultural/17274346.shtml','1978 footage with Oriol Bohigas. Article and later retrospective from 2026.'),
 ('1991-01-07','Subirachs · enterrament de Crist a la Sagrada Família','Arxiu TVE Catalunya','https://www.rtve.es/play/videos/arxiu-tve-catalunya/subirachs-facana-passio-sagrada-familia/2500387/','Sculptor finishing stone from a lift on Carrer de Sardenya after setting the group. 7 min 6 s.'),
 ('1996-09-07','Paisatges de Gaudí','Miquel Fortuny · TVE Catalunya','https://www.rtve.es/play/videos/arxiu-tve-catalunya/arxiucat-paisatgesdegaudi-1/1495447/','Architecture documentary including the basilica. Full programme 32 min 29 s.'),
 ('2006','Sagrada Familia · Barcelona video guide','Internet Archive · BCN 07','https://archive.org/details/bcn07','40 s visit to the site.'),
 ('2010-11-02','Construcción de la Sagrada Familia','RTVE','https://www.rtve.es/play/videos/programa/construccion-sagrada-familia/918769/','1 min 29 s retrospective on the model fragments and building process.'),
 ('2026','Cronología de la Sagrada Familia','RTVE / Junta Constructora','https://www.rtve.es/play/videos/sagrada-familia-100-anos-despues-de-gaudi/cronologia-sagrada-familia-historia/17086584/','Historical retrospective.'),
 ('2026','Las torres de la Sagrada Familia','RTVE / Junta Constructora','https://www.rtve.es/play/videos/sagrada-familia-100-anos-despues-de-gaudi/torres-sagrada-familia-tocar-cielo/17090010/','Structure and symbolism of the central group.')]
 return [dict(id=f'REEL{i+1:02}',year=yr,title=title,author=by,source_url=url,license='Film reference only. Follow the source link for viewing and licensing.',local_file='',notes='Catalogue record. '+note) for i,(yr,title,by,url,note) in enumerate(src)]
if __name__=='__main__':Path('private/reels.json').write_text(json.dumps(sources(),ensure_ascii=False,indent=1))
