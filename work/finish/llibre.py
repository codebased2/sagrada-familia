"""Generate the local reading room and a standalone attribution sheet from the asset records."""
from pathlib import Path
import json,csv,subprocess as sp,shutil,re,html,collections
from guio import root
out=root.parent/'outputs'
def read(p):return p.read_text(encoding='utf-8')
def rows(name):return list(csv.DictReader(open(root/name,encoding='utf-8-sig')))
def data(p):return json.loads(read(p))
def mdtext(s):return str(s).replace('|','&#124;').replace('[','&#91;').replace(']','&#93;').replace('\n',' ').strip()
def link(txt,url):return '['+mdtext(txt)+'](<'+url+'>)'
def table(head,body):
    def tr(a):return '| '+' | '.join(a)+' |'
    return '\n'+'\n'.join(map(tr,[head,['---']*len(head),*body]))+'\n\n'
def credits():
    content="""# Sagrada Família

**Casa de Llum** · Barcelona · 1882–2026 and a vision of completion  
A two-minute animated reconstruction in 17 shots. Made in Blender with Cycles. No spoken narration.

## Music

[“The Miracle of Flight”](https://www.scottbuckley.com.au/library/the-miracle-of-flight/) by [Scott Buckley](https://www.scottbuckley.com.au/) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Edited, timed, equalised and mixed with field recordings for this film. The composer’s [credit instructions](https://www.scottbuckley.com.au/library/using-this-music/) accompany the licence.

## The building and the city

Francisco de Paula del Villar drew the first scheme. Antoni Gaudí took charge in 1883. Successive architects, artists and generations of builders have continued the work. This is an independent interpretation. It is unaffiliated with the Basílica or its construction board.

The first stone was laid on 19 March 1882. The 1936 scene depicts the loss of models and drawings. The 2010 interior marks the dedication. The star above Mary dates to 2021. The upper arm of the central cross reached 172.5 metres on 20 February 2026. The tower was blessed and illuminated on 10 June. The [construction chronology](https://sagradafamilia.org/en/history-of-the-temple), [installation sequence](https://blog.sagradafamilia.org/en/phases-construction-jesus-tower/) and [3Cat account of the June festivities](https://www.3cat.cat/3catinfo/aixi-ha-estat-lespectacle-de-llum-musica-i-drons-que-ha-tancat-la-benediccio-de-la-torre-de-jesus/noticia/3414528/) informed the sequence.

The intervening dates describe eras of construction. Individual placements, the timing of scaffold changes, the workers and visitors, weather and street activity are dramatised. The park celebration compresses the public event. From the caption “A vision of completion”, the Glory façade and the finished skyline are an architectural interpretation. No completion date is asserted.

### Architectural references

Fundació Junta Constructora del Temple Expiatori de la Sagrada Família, information booklets. The Spanish, Catalan and English historical sources are catalogued separately in the project archive.

"""
    names={'SF02':'A brief history of construction','SF05':'Crypt, apse and Chapel of the Assumption','SF06':'Nativity façade, cloister and portal of the Rosary','SF08':'Glory façade, Baptistery and Chapel of Penitence','SF09':'L’interior de la Basílica','SF10':'Bell towers, lanterns and sacristies'}
    refs=dict(x.split()[:2] for x in read(root/'qa/guies/register.txt').splitlines() if x.strip())
    content+=''.join('* '+link(k[-2:]+' · '+v,refs[k])+'\n' for k,v in names.items())
    content+="""

### Survey and mapping

* © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), street and plan data under ODbL. Street alignment and population have been adapted by period.
* Dirección General del Catastro, [Barcelona INSPIRE building data](https://www.catastro.hacienda.gob.es/INSPIRE/Buildings/08/08900-BARCELONA/A.ES.SDGC.BU.08900.zip). Parcels, heights and roof lines were simplified for the view from the towers. The historical streets are estimates.
* Institut Cartogràfic i Geològic de Catalunya, [territorial LiDAR](https://www.icgc.cat/en/Geoinformation-and-Maps/Data-and-products/Elevations/Territorial-elevations/Territorial-LiDAR) and [Vissir](https://visors.icgc.cat/vissir3/). Two adjoining strips from 1 June 2022 provided 468,539 aligned returns. Changes include translation, rotation, cropping, filtering and surface fitting. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
* [Tilezen elevation sources and attribution](https://github.com/tilezen/joerd/blob/master/docs/attribution.md), terrain at the distant edge of Barcelona.

"""
    nat=read(root/'qa/pedra/delivery/CREDITS.md').replace('# Nativity façade surface credits','## Nativity façade surface credits',1)
    content+=nat.strip()+'\n\n'
    content+="""## Survey models and figures

The interior study uses the work of 9of9. The production library includes the following models and animation studies from Sketchfab via Objaverse, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes include registration, retopology, material replacement, cutting for different dates and retargeting of movement where applicable. The list includes studies used while designing the cast.

"""
    tagged=[]
    for p in sorted((root/'guests').glob('*.json')):
        a=data(p)
        if isinstance(a,dict) and a.get('license')=='by' and p.stem!='natal':
            tagged.append((link(a['name'],a['viewerUrl']),mdtext(a['user'])))
    content+=table(['Work','Artist'],tagged)
    content+="""The data used in this project was obtained from [mocap.cs.cmu.edu](https://mocap.cs.cmu.edu/). The database was created with funding from NSF EIA-0196217. Movement was retimed and adapted to the characters, stone and tools.

The visitor study includes Vivian 30017 from [3DPEOPLE](https://3dpeople.com/en/free-3dpeople/), used as rendered imagery under the [asset terms](https://3dpeople.com/en/terms-and-conditions/). The film package does not include the source mesh.

### Vehicles, portraits and additional people

These [Mint](https://mint.gg/) assets belong to the production library under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). Materials, poses, clothing, scale and animation vary by shot.

"""
    mint={}
    for catalog in ('cast/index.csv','cast/additions.csv','guests/portraits/credits.csv'):
        for o in rows(catalog):
            assert 'CC0' in o['license']
            mint[o['source_url']]=o.get('title',o.get('name'))
    content+=' · '.join(link(t,k) for k,t in sorted(mint.items()))+'\n\n'
    content+="""## Surfaces and skies

[Poly Haven](https://polyhaven.com/) materials and full-sphere skies, [CC0](https://polyhaven.com/license). Maps were tiled, combined, recoloured, relit or reprojected. The collection includes alternate weather studies.

"""
    sky={o['source_url'].rstrip('/').split('/')[-1]:(link(o['title'],o['source_url']),mdtext(o['author'])) for o in rows('surf/index.csv')}
    for k in data(root/'surf/nuvols/data.json'):
        if k.endswith('_4k'):
            key=k[:-3]
            sky.setdefault(key,(link(key.replace('_',' ').title(),'https://polyhaven.com/a/'+key),'Poly Haven'))
    content+=table(['Material or environment','Credit'],[sky[k] for k in sorted(sky)])
    content+="""## Field recordings and sound design

The mix combines original synthesised impacts, location sound, visitors, wind, bells and construction recordings. Two ambiences were recorded at the Sagrada Família. The room response is a synthesis informed by [acoustic measurements of the basilica](https://www.acoustics.asn.au/conference_proceedings/AASNZ2016/papers/p165.pdf#page=5). The Freesound excerpts listed here were cut, filtered, panned and retimed under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/).

"""
    events=data(root/'audio/mixJ/fx.json')
    ids=sorted({e['source'] for e in events if type(e['source']) is int})
    sources=[]
    for k in ids:
        a=data(root/'audio/fields'/(str(k)+'.json'))
        assert '/zero/1.0/' in a['license']
        t=a['title'].removeprefix('Freesound - ').removesuffix(' by '+a['author'])
        sources.append((link(t,a['page']),mdtext(a['author'])))
    content+=table(['Recording','Recordist'],sources)
    content+="""## Typography

The title and years use DIN Condensed Bold. The supporting captions use Berkeley Mono Medium.\n\nThe local screening page uses [Cinzel](https://github.com/NDISCOVER/Cinzel), copyright 2020 The Cinzel Project Authors, [SIL Open Font License 1.1](https://openfontlicense.org/).

## Source notes

Credit identifies the underlying work and any permitted changes. Each licence applies to its respective source. The historical scans, footage, location photographs and reference catalogues in the local research archive retain their own rights. No endorsement by the artists, photographers, musicians or institutions is implied.
"""
    (out/'Credits.md').write_text(content)
    print('Library',len(tagged),len(mint),len(sky),'sounds',len(ids),'events',len(events))
    page(out/'Credits.md',out/'Credits.html','Credits · Casa de Llum')
    for folder,f in [('History','visual-evidence'),('History','README'),('Modern','README'),('Survey','README')]:
        p=out/'Research'/folder/(f+'.md')
        page(p,p.with_suffix('.html'),folder+' · Casa de Llum')
def page(path,target,title):
    main=sp.check_output(['pandoc','--from=gfm','--to=html5','--section-divs',str(path)],text=True)
    css="""html{color-scheme:dark}body{margin:auto;max-width:62rem;padding:5vw 6vw 12vh;color:#ece7df;background:#13181b;font:17px/1.67 system-ui,sans-serif}h1,h2,h3{font:400 2.25em/1.09 Georgia,serif;letter-spacing:-.025em;text-wrap:balance}h1{font-size:clamp(3rem,7vw,6rem);margin-top:0}h2{border-top:1px solid #445054;padding-top:1.2em;margin-top:1.7em}h3{font-size:1.52em}a{color:#e4bc84;text-decoration-thickness:1px;text-underline-offset:4px}a:hover{color:white}td,th{text-align:left;vertical-align:top;padding:.64em .9em .64em 0;border-bottom:1px solid #333f42}td:first-child{min-width:4em}table{border-collapse:collapse;width:100%;font-size:.88em}li+li{margin-top:.8em}img{max-width:100%}p,li,td,code{overflow-wrap:anywhere}strong,th{color:#faf8f2}@media(max-width:660px){body{font-size:15px;padding:8vw 5vw}table{display:block;overflow-x:auto}h2{font-size:1.8em}}"""
    target.write_text('<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>'+html.escape(title)+'</title><style>'+css+'</style><main>'+main+'</main></html>')
if __name__=='__main__':credits()
