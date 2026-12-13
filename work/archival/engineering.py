"""Figure-level research index. Page links appear in the viewer, scans stay with the source."""
from pathlib import Path
import hashlib,json
from thesis import docids,base
AUTHOR='Rosa Grima López · Universitat Politècnica de Catalunya'
SOURCE='Arxiu del Temple Expiatori de la Sagrada Família'
BOOK='El hormigón en el Templo de la Sagrada Familia'
TERMS='Open access for study. Consult the original rights holder for reuse of individual illustrations.'
CHAPTERS={
2:('El Templo de la Sagrada Familia','Measured plans, a section through the building and a proposed silhouette.'),
3:('Primer periodo, 1882–1936','The Nativity façade, including stone and glass cladding, early structural experiments and the scaffolding around the belfries.'),
4:('Segundo periodo, 1939–1983','The Passion foundations, the storeys built below the towers, the inclined columns and the manufacture of the pinnacles.'),
5:('Tercer periodo','The nave, casting the columns, the assembly of the vaults and the position of the cranes at the time of the 2004 study.')}
# Figure reference, chapter PDF page, represented period or publication year, D/P, descriptive title, note, optional credit
FIGS=[
('2.1',2,'2004','D','The dimensions of the five aisles','Dimensioned plan. The date is the study’s publication year.'),
('2.2',3,'2004','D','The envisioned silhouette in 2004','Side view based on the design at the time of the study. Check the modern tower drawings for subsequent changes.'),
('2.3',8,'2004','D','The branching structure in section','Proposed section through the crossing, from the footings to the central tower.'),
('3.1',2,'1882–1936','D','What stood before the Civil War','Green indicates the work completed in the first period. The rest of the footprint is shown for context.'),
('3.5',13,'before 1926','D','Study for the nave in the workshop','The photographed scale model was among the studies that occupied Gaudí in his final years.'),
('3.6',14,'1925','P','Saint Barnabas with and without its scaffolding','A pair of views shows the finished pinnacle and the wooden staging used to reach it.'),
('3.7',15,'2004','D','The upper stages of Saint Barnabas','Elevation, section and details of the crown. The drawing compares a lower outer tower with a taller inner one. Publication year shown.'),
('3.8',16,'Undated','P','Above the city on a pinnacle','Workers on the upper scaffold give scale to the individual pieces of the finial.'),
('3.9',17,'1926','P','Mosaic surfaces before lifting','Photographs by Kenji Imai of prefabricated pieces for the Nativity pinnacles. The closely spaced tesserae run over compound curves.','Kenji Imai · Casa Asia'),
('3.10',18,'1918','P','Lifting a section of the tower inscription','A heavy chain passes through the timber frame. The piece being lifted is highlighted by an arrow. The city beyond the scaffold still contains large undeveloped areas.'),
('3.11',25,'2004','P','Reinforcing the crossing piers','Modern photograph in a chapter on Gaudí’s early studies. The green formwork and steel cages belong to a later campaign. Publication year shown.'),
('3.12',26,'1921','P','Reinforcement at the Tarragona column base','Radial bars at the base of the column. The photograph appeared in the December 1921 issue of El Propagador de la Devoción de San José.','El Propagador de la Devoción de San José'),
('3.13',28,'2004','P','Dense reinforcement in the nave foundation','Modern construction photograph used as a comparison in the first-period chapter. Publication year shown.'),
('4.1',2,'1939–1983','D','The second construction period in plan','The colour overlay locates the Passion campaign and work on the adjacent wall and supports.'),
('4.2',7,'1960','P','Mixing concrete for the lower Passion levels','A small drum mixer overlooks the lower-level vaults. The earlier Nativity work is visible across the open yard. Labelled Tabla 4.2 in the source.'),
('4.3',10,'1950s','P','Concrete and large stones in the substructure','Temporary timber forms and stone blockwork in a deep excavation. Period approximate.'),
('4.4',11,'2001','P','The Passion façade before the upper colonnade','A colour photograph shows the porch, the four bell towers, the open upper terrace and tower cranes.'),
('4.5–4.6',12,'1950s','P','A casting sequence below the Passion façade','Two views show different stages of work, with mixing equipment, heaps of material and open wall forms. Period approximate.'),
('4.7–4.8',14,'1955','P','Stacked railway rails and the Barcelona column','The rails in the upper photograph were reused in the foundation. The lower photograph of the inner façade belongs to a later stage.'),
('4.9A',15,'1954–1958','D','Plan of the Passion foundation slab','The two halves of the slab are separated by a joint. The date range refers to the foundation campaign.'),
('4.9B',16,'1954–1958','D','Section through the lower levels','The slab section identifies steel bars and railway rails. The date range refers to the foundation campaign.'),
('4.10–4.11',17,'1954–1958','P','Placing the Passion foundation','Two photographs show the lower reinforcement, the work platforms and the distribution of concrete.'),
('4.12',18,'1960s','P','The first storeys below the bell towers','Site photograph paired with a sectional drawing. A tower crane stands behind the emerging structure.'),
('4.13',19,'1960–1969','D','A decade of work on the lower Passion façade','Annotated section dating the ground and four upper storeys individually, before the free-standing portions of the towers.'),
('4.14',20,'1960–1963','D','Ground floor vaults below the Passion towers','Plan and elevation of the first tier of interlocking curved surfaces.'),
('4.15',21,'1964–1965','D','The second floor under the bell towers','Section and plan of the linked vaults on either side of the taller central opening.'),
('4.16–4.17',22,'1968','P','The inside of the Passion façade in 1968','A single tower crane stands between two scaffolded masses. An arch rises in the gap, and a mould sits at ground level. The lower detail illustrates the earlier balcony.'),
('4.18',23,'1960s','P','The inclined supports of the Passion portico','Temporary staging encloses a rising inclined column. The adjoining support has already been stripped. Period approximate.'),
('4.19–4.20',25,'1970s','D','Building a tower crown','Section and worksite photographs of the reinforcement, exterior pieces, timber forms and platform at the top of a stair.'),
('4.21',26,'1970s','D','A bell tower and its changing sections','The exposed shafts rise above the shared lower structure. The drawing shows sections through different levels and the steelwork in the crown.'),
('4.23',29,'1978','P','Assembling a terminal element at ground level','This photograph is captioned 1978 in the study. The basilica dates completion of the four Passion bell towers to 1976. The two dates describe different records.'),
('4.24',30,'1970s','P','The crane lift at the top of the Passion façade','A scaffold surrounds the work platform in two photographs showing the lifting and setting of the crown.'),
('4.25',31,'1970s','P','Applying the mosaic on a terminal element','Craft workers and the piece in the yard show the scale of the glass-encrusted forms. Period approximate.'),
('5.1',4,'2004','D','The nave enclosure and the work still in progress','Blue marks work in progress and green indicates components already built at the time of the study.'),
('5.2',7,'2004','D','The different column families','A colour key locates the principal stone types and the sections of the supports on plan.','Rosa Grima López'),
('5.3',8,'2004','P','The capitals at the crossing','A worm’s-eye view shows the transition from coloured shafts to branching supports. Publication year shown.'),
('5.4',13,'1996','P','The reinforcement cage for a nave column','An upright steel cage rises from a circular base amid horizontal scaffold members.'),
('5.5',18,'2004','P','Fresh and hardened concrete at the site','The material at the mixer and the surfaces of specimens cast the previous day. Publication year shown.','Rosa Grima López'),
('5.6',19,'2003-07-04','P','Fresh material in a crossing pier','Close view of concrete being placed around reinforcement.','Rosa Grima López'),
('5.7',23,'2004','D','Where the five tower cranes stood','Jib lengths and base elevations appear beside the plan. The photograph shows a yellow mast supported on the concrete deck between the Passion towers.','Rosa Grima López'),
('5.8',24,'2004','P','Filling the tall crossing columns','A concrete skip and a flexible delivery tube seen among the workers and the scaffolding. Publication year shown.','Rosa Grima López'),
('5.9–5.10',25,'2004','P','The apse from above as the choir took shape','Aerial photograph below a diagram of the high-strength concrete elements. The lower choir level is 15 m above the floor and the capitals are 30 m above it. Publication year shown.'),
('5.11',26,'2004','P','The apse stair and the emerging Glory front','Two colour photographs show new white structure between existing stone supports and a wall of steel scaffolding. Publication year shown.'),
('5.12–5.13',27,'1999','P','How the nave vaults were made','Workers apply a brick surface to the curved steel frame in the dated image above. The lower view shows aisle vaults prepared for a pour.'),
('5.14',28,'1990s','P','Platforms and moulds for the aisle vaults','Aerial views show broad working platforms, moulds and the first white concrete layer. Period approximate.'),
('5.15–5.16',29,'2000–2001','P','The nave vaults from above and below','In 2000 the upper surface is still a work deck. In 2001 the view from below reveals the perforated ceiling, with scaffolding in the adjoining bay.'),
('5.17',30,'2004','P','Precast components of an aisle and a window','Paired views of the finished branching structure and a scaffolded stone window frame. Publication year shown.')]
def figure_id(chap,page):
 return 'UPCF'+str(chap)+str(page).zfill(2)
DESIGN_IDS={figure_id(ref[0],pg) for ref,pg,yr,kind,*other in FIGS if kind=='D'}
def engineering():
 records=[]
 for ch,(title,notes) in CHAPTERS.items():
  url=base+docids[ch-2]+'/content'
  fp=Path('research')/('UPC-Grima-2004-chapter-'+str(ch)+'.pdf')
  if not fp.is_file():
   source=Path('tmp/pdfs')/('chapter'+str(ch)+'.pdf')
   if source.exists():fp.write_bytes(source.read_bytes())
  if fp.is_file():
   h=json.loads(Path('private/thesis'+str(ch)+'.json').read_text())['checkSum']['value']
   assert hashlib.md5(fp.read_bytes()).hexdigest()==h
  records.append(dict(id='UPCGRIMA'+str(ch),year='2004',title=BOOK+' · '+str(ch)+' · '+title,author=AUTHOR,source_url=url,license=TERMS,local_file=str(fp) if fp.is_file() else '',notes=notes+' Chapter from the 2004 engineering study, UPCommons record 2099.1/3335.'))
 for ref,pg,year,kind,title,note,*credit in FIGS:
  chapter=int(ref[0]);url=base+docids[chapter-2]+'/content#page='+str(pg)
  creator=credit[0] if credit else SOURCE
  line=AUTHOR if creator=='Rosa Grima López' else creator+' · reproduced by '+AUTHOR
  records.append(dict(id=figure_id(chapter,pg),year=year,title=title,author=line,source_url=url,license=TERMS,local_file='',notes=note+' See '+BOOK+' (2004), chapter '+str(chapter)+', PDF page '+str(pg)+', '+('figures ' if '–' in ref else 'figure ')+ref+'.'))
 return records
