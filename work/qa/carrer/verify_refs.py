import requests,subprocess,concurrent.futures
items=[
('https://www.avvsagradafamilia.net/wp-content/uploads/2024/04/2024-ABRIL-NUM.127.pdf','1981|Mumbrú|Gelabert|Uralita|1978'),
('https://ajuntament.barcelona.cat/eixample/sites/default/files/documentacio/pla_estrategic_comerc_sagrada_familia.pdf','1927|1929|bòbiles'),
('https://upcommons.upc.edu/server/api/core/bitstreams/825b4ca2-3ca1-475f-b99c-a936729f0eb6/content','Aragó|1882|1960'),
('https://www.arquitectes.cat/ca/system/files/users/8107/27_XXVIICurset%20-%20Dossier.pdf','1909|2002|1936|1939'),
('https://upcommons.upc.edu/server/api/core/bitstreams/a56dd780-2bcc-4b99-b633-c67d2e3c21af/content','1927|1976|1985'),
('https://bcnroc.ajuntament.barcelona.cat/jspui/bitstream/11703/113682/1/Marc%20estrat%C3%A8gic%20dels%20jardins%20hist%C3%B2rics%20de%20Barcelona.pdf','Sagrada Família|Gaudí'),
('https://ajuntament.barcelona.cat/eixample/sites/default/files/plenari/fitxers/mppgm_capella_assumpta_sagrada_familia_ai_20181111_0.pdf','taller|obrador|rectoria|1936')]
def check(entry):
 import re
 url,reg=entry
 try:
  r=requests.get(url,timeout=16)
  if not r.content.startswith(b'%PDF'):return url+' '+str(r.status_code)+' '+str(r.content[:90])
  t=subprocess.run(['pdftotext','-','-'],input=r.content,capture_output=True).stdout.decode(errors='replace').split('\f')
  return url+' '+str(len(t)-1)+' pages\n'+'\n'.join([f'{p+1} {line.strip()}' for p,page in enumerate(t)for line in page.splitlines() if re.search(reg,line,re.I)][:30])
 except Exception as e:return str(e)
for v in concurrent.futures.ThreadPoolExecutor(3).map(check,items):print(v,flush=True)
