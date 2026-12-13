"""Index rights, provenance and findings for study material. No production assets."""
from compare import db,grids,ids
from pathlib import Path
import csv,hashlib
findings={
'6031':('Date uncertain','Furnace stack and lettering on a low foundry roof, bare ground outside the Nativity façade, no pond. The catalogue year is 1912. Check against the 1917 Ibérica gantry before assigning a year to a construction state.'),
'16614':('Site','Height comparison with new housing, large areas of bare party wall and hillward gaps. A temporary high street of timber spans tips.'),
'16615':('Site','Foundry chimney, open industrial yards behind Marina, five gables opposite Mallorca and through views between houses. Aircraft struts are in the photograph.'),
'16616':('Site','Urban patchwork behind the site. Open areas and small roof spans near the towers against a denser downtown.'),
'4709':('Site','Ground-level west garden before major Passion work. Pruned street trees, cypresses, benches, children, a globe lamp, low wire hoops and a pale walk.'),
'grafic':('Exclude','Locator for a larger historical photoplan set. This index dates from 2009 and is not a 1947 view of the site.'),
'19502':('Site','Broad west garden, low Passion works and colour cast.'),
'23534':('Site','Garden paths and crowds. Red-yellow tram by the Sardenya end of Mallorca. Good source for park colour with a warm cast.'),
'23553':('Site','Very high resolution. Apse side, roofs, industry and view toward the railway.'),
'3749':('Site','Very high resolution black and white district context, diagonal roadway, temple and gardens.'),
'18857':('Site','Near plan view of the industrial block opposite Nativity. Locate the long skewed roof, stacks and open yard.'),
'18764':('Site','Broad plot of mature west garden, path node and buildings behind.'),
'18941':('Site','Strong red cast. Location of the factory tract relative to Nativity.'),
'1007':('Site','Branches of the pale walk and circular feature within the west park. Dark cypress mass. Low Passion works.'),
'1008':('Site','Five gable roofs across Mallorca, pruned trees, light stone piles, original school and northern corner of site.'),
'19461':('Site','Cars, people and scale at the apse on a bright summer day.'),
'1973':('Peripheral','Industrial fabric beyond the temple. No assertion about the identity of a specific factory.'),
'1976':('Site','Low Passion profile, grid, avenue axis and irregular stone storage.'),
'14882':('Priority','April 1966. Very close OestA angle. Unfinished Passion bases, gabled shop lit through roof, old school, northwest annex, palm, pollards, taxis, parked traffic and exposed party walls.'),
'14883':('Site','Opposite axis to Mediterranean. Narrow developed industrial strip and low work yards.'),
'19521':('Site','October comparison with April 1966, crane, exposed work front and copper cast.'),
'19522':('Site','Second October 1966 view. Check tower base and yard occlusion.'),
'19523':('Site','Wider companion to October views, useful to estimate relative masses.'),
'19629':('Site','Single crane, dense roofscape and sea horizon.'),
'2441':('Priority','December 1968, east. Long oblique shed and open yards with stacked material in front of Nativity. No park or pond yet.'),
'11166':('Site','January 1970. Traffic alignment on the diagonal and mature west garden from above.'),
'15648':('Site','June 1971. Broad view with industrial yard foreground and strong green cast.'),
'12255':('Site','December 1971. Crane lies between shafts. Long shop still present.'),
'12256':('Priority','January 1972. Direct west comparison. Four open shafts and temporary framing, long pale gable with skylights by Mallorca, school, annex and palm.'),
'12257':('Site','January 1972. Companion panorama to the mountains.'),
'13766':('Priority','June 1976. Hospital Sant Pau to Sagrada Família down the pre-pedestrian Avinguda Gaudí, then Montjuïc.'),
'13768':('Priority','June 1976. Crown scaffolds, ochre construction site and temporary structure in the west park.'),
'13772':('Peripheral','Catalogued with the basilica but the view chiefly shows a large office building. Avoid identifying specific sites.'),
'13773':('Peripheral','Roofs and urban block. The caption alone provides insufficient evidence for its exact location.'),
'14033':('Priority','February 1977. Bright Passion tips, crane and huge work deck at the canopy. Surviving industrial roofs east, large terrace south and dense nose-in parking.'),
'14036':('Exclude','Appears to show terraced ground or a quarry. Caption does not identify a usable neighbourhood view.'),
'14037':('Exclude','Terraced rural ground. No identifiable basilica or local urban clue.'),
}
used=set()
with open('evidence/guide.csv','w') as f:
 w=csv.writer(f)
 w.writerow(['date_as_catalogued','reference','scope','what_to_study','file_relative_to_guide','catalogue','photographer','source','rights','permitted_use'])
 for folder in ('ICGC-early-study','ICGC-study'):
  for r in csv.DictReader(open(f'evidence/{folder}/sources.csv')):
   key=r['collection_id'].split('.')[-1]
   assert key not in used
   used.add(key)
   w.writerow([r['date'],r['collection_id'],*findings[key],folder+'/'+r['filename'],r['record'],r['author'],r['digital_publisher']+' (ICGC)',r['rights'],r['permission']])
assert set(findings)==used
with open(grids/'sources.csv','w') as f:
 w=csv.writer(f)
 w.writerow(['study_filename','source_id','year','title','author','catalogue_or_wms','source_license','rights_link','study_processing','source_notes','study_sha256'])
 for p in sorted(grids.glob('*.jpg')):
  k=p.stem.split('-site')[0] if p.stem.startswith('ICGC') else p.stem.split('-')[0]
  if k.isdigit():k='CAT'+k
  v=db[k]
  if k in ids:t='Plan or aerial. Rotated to project axes at 3 px per metre and cropped. '+('Clean comparison crop.' if '-site' in p.stem else 'Axis ticks and 50 m crosses added.')
  elif '-index' in p.stem:t='Whole-frame reference resized for private study.'
  elif '-key' in p.stem:t='Cropped map legend enlarged for inspection.'
  else:t='District detail cropped for study. Native plan orientation. Some views resized.'
  z=v['license']
  lic='https://creativecommons.org/licenses/by/4.0/' if z=='CC BY 4.0' else 'https://creativecommons.org/publicdomain/mark/1.0/' if z.startswith('Public Domain Mark') else 'https://creativecommons.org/licenses/by-nc-nd/3.0/' if 'BY-NC-ND' in z else 'https://creativecommons.org/licenses/by-sa/3.0/' if 'CC BY-SA 3.0' in z else v['source_url']
  w.writerow([p.name, k,v['year'], v['title'],v['author'],v['source_url'],z,lic,t,v['notes'],hashlib.sha256(p.read_bytes()).hexdigest()])
