from mdc_collect import *
ids=['Flickr-3642718780','18494-to-catch-a-dream-vwr','videosagradafamilia_202112','videosagradafamilia','bcn07','Flickr-8602289231']
for i in ids:
 try:
  dat=cached('https://archive.org/metadata/'+i,'private/ia_'+i+'.json')
  if dat:
   a=json.loads(dat);b=a['metadata'];print(i,b.get('creator'),b.get('title'),b.get('licenseurl'),b.get('date'),b.get('source'),flush=True)
   print(str(b.get('description',''))[:700],flush=True)
   print([(c['name'],c.get('source'),c.get('size'),c.get('length')) for c in a['files'] if c['name'].lower().endswith(('.mp4','.mpg','.ogv','.mov','.m4v','.webm'))],flush=True)
 except Exception as e:print(e)
