"""Headless offline check in a new, empty local profile. Browser network disabled."""
from pathlib import Path
import sys,os,hashlib
from guio import root
from bs4 import BeautifulSoup
from urllib.parse import urlsplit,unquote
sys.path.insert(0,str(root/'apps/film_player_qa'))
from playwright.sync_api import sync_playwright
base=root.parent/'outputs'
qa=root/'qa'/'sala'
qa.mkdir(exist_ok=True)
master=base/'Casa_de_Llum.html'
trial='trial' in sys.argv
if trial:
    f=qa/'prototype.html'
    f.write_text(master.read_text().replace('<head>','<head><base href="'+base.as_uri()+'/">').replace('src="Casa_de_Llum_X.mp4"','src="'+(root/'qa/mirador_pla/clip.mp4').as_uri()+'"'))
else:f=master
if not trial:
    for page in [master,base/'Credits.html',*(base/'Research').glob('*/README.html'),base/'Research/History/visual-evidence.html']:
        parsed=BeautifulSoup(page.read_bytes(),'html.parser',from_encoding='utf-8')
        missing=set()
        for tag in parsed.select('[src],[href],[poster]'):
            for k in ['src','href','poster']:
                if k not in tag.attrs:continue
                u=urlsplit(tag[k])
                if u.scheme or u.netloc or not u.path:continue
                s=(page.parent/unquote(u.path)).resolve()
                if not s.exists():missing.add(str(s))
        assert not missing,(str(page),missing)
        print('References',page.name,'OK',flush=True)
with sync_playwright() as p:
    browser=p.chromium.launch(channel='chrome',headless=True,args=['--disable-background-networking','--disable-sync','--mute-audio','--disable-component-update','--disable-extensions'])
    for w,h in [(1440,900),(390,844),(320,612)]:
        page=browser.new_page(viewport={'width':w,'height':h},offline=True)
        e=[]
        page.on('pageerror',lambda err:e.append(str(err)))
        page.on('requestfailed',lambda request:e.append(str(request.failure)+str(request.url)[:92]))
        page.goto(f.as_uri(),timeout=20000)
        page.wait_for_function('document.getElementById("film").readyState>=1',timeout=14000)
        page.evaluate('async()=>{await document.fonts.ready;await Promise.all([...document.images].map(x=>{x.loading="eager";return x.decode()}));}')
        page.screenshot(path=str(qa/f'view{w}.jpg'),quality=93,full_page=False)
        facts=page.evaluate('''()=>[document.body.scrollWidth,document.querySelectorAll('figure img').length,document.getElementById('film').duration,document.fonts.check("16px Cinzel")]''')
        assert facts[0]<=w+1 and facts[1]==12 and facts[3],facts
        assert abs(facts[2]-(2011/24 if trial else 120))<.11,facts
        if w==1440:
            page.locator('#curtain').click()
            page.wait_for_function('document.getElementById("film").currentTime>.12',timeout=7500)
            for ind in ([2,4] if trial else [2,4,6,7]):
                b=page.locator('#cues button').nth(ind)
                s=int(b.get_attribute('data-seek'))/24
                b.click()
                page.wait_for_function('a=>{let v=document.getElementById("film");return !v.seeking&&!v.paused&&v.readyState>=2&&Math.abs(v.currentTime-a)<1}',arg=s,timeout=9000)
            page.evaluate('document.getElementById("film").pause()')
        assert page.evaluate('!document.getElementById("film").error')
        # Chrome cancels a pending file range on seek. The decoded target and media error state above are authoritative.
        errors=[x for x in e if not (x.startswith('net::ERR_ABORTEDfile:') and x.endswith('.mp4'))]
        assert not errors,errors
        print(w,facts,'OK',flush=True)
        page.close()
    browser.close()
