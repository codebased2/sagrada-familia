from playwright.sync_api import sync_playwright,expect
from pathlib import Path
import json,csv
rows=list(csv.DictReader(open('index.csv')))
with sync_playwright() as p:
 browser=p.chromium.launch(channel='chrome',headless=True)
 for w,h,name in [(1320,840,'desktop'),(390,844,'mobile'),(765,860,'tablet'),(320,580,'small')]:
  context=browser.new_context(viewport={'width':w,'height':h},accept_downloads=True,reduced_motion='reduce')
  page=context.new_page()
  errors=[]
  page.on('pageerror',lambda err:errors.append(str(err)))
  page.on('console',lambda msg:errors.append(msg.text) if msg.type=='error' else None)
  page.on('request',lambda r:errors.append(r.url) if r.url.startswith('http') else None)
  page.set_default_timeout(5000)
  page.goto(Path('gallery.html').resolve().as_uri(),wait_until='load')
  print(name,'Loaded',page.title(),errors[:3],flush=True)
  assert page.locator('#heading').inner_text()=='The crypt takes shape'
  def shot(label):
   if name not in ('desktop','mobile'):return
   page.screenshot(path='private/proofs/gallery-'+name+label+'.jpg',quality=87)
  def check():
   assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),(name,page.evaluate('document.documentElement.scrollWidth'))
  check();shot('')
  page.evaluate('''()=>{
   const initial=selected
   for(let i=0;i<highlights.length;i++){
    showStory(i,false)
    if(document.documentElement.scrollWidth>innerWidth)throw Error('Overflow on '+highlights[i].id)
    const box=$('heading').getBoundingClientRect(), holder=document.querySelector('.chapter').getBoundingClientRect()
    if(box.right>holder.right+4)throw Error('Heading off column '+highlights[i].id)
   }
   showStory(initial,false)
  }''')
  page.locator('#next-story').click()
  assert page.locator('#year').inner_text() not in ('1883','1882')
  page.keyboard.press('ArrowLeft')
  page.locator('#hero').click()
  assert page.locator('dialog').is_visible()
  shot('-record')
  page.locator('#full').click()
  assert page.locator('#full').get_attribute('aria-pressed')=='true'
  page.keyboard.press('ArrowRight')
  assert page.locator('#full').get_attribute('aria-pressed')=='false'
  page.keyboard.press('Escape')
  assert not page.locator('dialog').is_visible()
  page.locator('nav [data-panel="timeline"]').click()
  page.locator('#timeline').wait_for(state='visible')
  assert page.locator('#chronology .age').count()==15
  assert page.locator('#chronology .after').count()==3
  assert page.locator('#chronology .age-photo').count()==14
  check();shot('-timeline')
  page.locator('#chronology .age-photo').first.click()
  assert page.locator('#modal').is_visible() and 'W109758727' in page.locator('#item-number').inner_text()
  page.keyboard.press('Escape')
  page.locator('#chronology a[data-record="SF447C4E20A"]').first.click()
  assert page.locator('#modal.linkonly').is_visible()
  page.keyboard.press('Escape')
  assert page.locator('#timeline').is_visible()
  if name=='desktop':
   with page.expect_download() as control_test:
    page.locator('#timeline button.controls-csv').first.click()
   with open(control_test.value.path()) as cp:assert len(list(csv.DictReader(cp)))==20
  page.locator('nav [data-panel="aerial"]').click()
  page.locator('#aerial').wait_for(state='visible')
  check();shot('-air')
  assert page.locator('#left-year option').count()==21
  assert page.locator('#tagL').inner_text()=='1946'
  page.locator('#left-year').select_option('1933')
  page.locator('#right-year').select_option('1946')
  page.locator('#airL').evaluate('(im)=>im.decode()')
  assert page.locator('#airL').evaluate('(im)=>im.naturalWidth')>4000
  assert page.locator('#airL').evaluate('(im)=>im.style.transform.includes("matrix")')
  assert page.locator('#tagL').inner_text()=='1933–36'
  check();shot('-plan')
  page.locator('#swap-days').click()
  assert page.locator('#airR').evaluate('(im)=>im.style.transform.includes("matrix")')
  assert page.locator('#airL').evaluate('(im)=>im.style.transform')==''
  page.locator('#left-year').select_option('1975')
  page.locator('#right-year').select_option('1986')
  page.locator('#swap-days').click()
  assert page.locator('#tagL').inner_text()=='1986'
  page.locator('#wipe').focus()
  page.keyboard.press('ArrowRight')
  assert page.locator('#wipe').input_value()=='51'
  page.locator('nav [data-panel="catalogue"]').click()
  page.locator('#catalogue').wait_for(state='visible')
  check();shot('-catalogue')
  page.locator('#kind').select_option('Film')
  assert page.locator('.row').count()==min(28,sum(t['id'].startswith(('V','REEL')) for t in rows)),page.locator('.row').count()
  page.locator('.row').first.click()
  assert page.locator('#modal.linkonly').is_visible()
  page.locator('#close').click()
  page.locator('#reset').click()
  page.locator('#search').fill('salvany 1926')
  assert page.locator('.row').count()>=1
  page.locator('#preview').click()
  assert page.locator('.row').count()==1
  page.locator('#search').fill('NO-RESULT-123456')
  assert page.locator('.empty').is_visible()
  page.locator('#reset').click()
  page.locator('#next-page').click()
  assert page.locator('#pages').inner_text().startswith('Page 2 ')
  page.locator('#period').select_option('0,0')
  assert page.locator('.row').count()>0
  if name=='desktop':
   for b,n in (('download',len(rows)),('leads',len(list(csv.DictReader(open('further-sources.csv')))))):
    with page.expect_download() as test:page.locator('#'+b).click()
    d=test.value
    assert len(list(csv.DictReader(open(d.path(),encoding='utf-8-sig'))))==n
   ok=page.evaluate('''async ()=>{for (const [id,url] of Object.entries(preview)){let i=new Image();i.src=url;await i.decode();if(!i.naturalWidth)return id}return true}''')
   assert ok==True,ok
   n=page.evaluate('Object.keys(preview).length')
   assert n==sum(i['preview_in_gallery']=='yes' for i in csv.DictReader(open('inventory.csv')))
   page.evaluate("location.hash='aerial/1975/1986'")
   expect(page.locator('#left-year')).to_have_value('1975')
   assert page.locator('#tagR').inner_text()=='1986'
   page.evaluate("location.hash='timeline'")
   page.locator('#timeline').wait_for(state='visible')
   assert page.locator('#timeline h2').inner_text()=='The changing worksite'
   page.locator('#timeline a[href="#aerial/1933/1946"]').first.click()
   expect(page.locator('#left-year')).to_have_value('1933')
   assert page.locator('#tagR').inner_text()=='1946'
   page.evaluate("location.hash='item/UPCF322'")
   page.locator('#catalogue').wait_for(state='visible')
   page.evaluate("location.hash='item/UPCF318'")
   page.locator('#modal').wait_for(state='visible')
   assert 'UPCF318' in page.locator('#item-number').inner_text()
   page.evaluate("location.hash='story/W109758732'")
   expect(page.locator('#year')).to_have_text('1890')
   assert not page.locator('#modal').is_visible()

  print(name,'successful, errors',errors[:2],flush=True)
  assert not errors,errors[:2]
  context.close()
 browser.close()
