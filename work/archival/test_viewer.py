"""Apply an updated interface to the previously verified media without duplicating image data."""
import json
from pathlib import Path
import timeline
from gallery import js
from registration import map_fit
dest=Path('gallery.html')
current=dest.read_text()
def data(key):
 s=current.split('<script id="'+key+'" type="application/json">')[1].split('</script>')[0]
 return json.loads(s)
records=data('records-data');images=data('previews')
alignment=map_fit();alignment['csv']=Path('map-controls.csv').read_text()
shell=Path('viewer.html.in').read_text().replace('@CHRONOLOGY@',timeline.make(records,images))
for k,v in dict(ALIGNMENT=alignment,DATA=records,STORY=data('story-data'),SUPPLEMENTARY=data('extra-data'),IMAGES=images).items():
 assert shell.count('@'+k+'@')==1
 shell=shell.replace('@'+k+'@',js(v))
assert abs(len(current)-len(shell))<60000
dest.write_text(shell)
