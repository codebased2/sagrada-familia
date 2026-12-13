'use strict';
const $ = (id) => document.getElementById(id);
const all = (sel) => Array.from(document.querySelectorAll(sel));
const {pairs, studies, records, frames, cuts} = filmIndex;
const repo = 'https://github.com/krishnerkar/sagrada-familia';
const code = repo + '/blob/main/';
const download = repo + '/releases/download/blender-studies/';
const count = n => String(n).padStart(2, '0');
const bound = (n, min, max) => Math.min(max, Math.max(n, min));
const fx = element => {
  if (!matchMedia('(prefers-reduced-motion: reduce)').matches) {
    element.animate([{opacity:.4,transform:'translateY(3px)'},{opacity:1,transform:'none'}],
      {duration:320, easing:'cubic-bezier(.16,1,.3,1)'});
  }
};
function el(tag, text, cls) {
  const element = document.createElement(tag);
  if (text) element.textContent = text;
  if (cls) element.className = cls;
  return element;
}
function icon(name) {
  const svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
  const use = document.createElementNS(svg.namespaceURI, 'use');
  svg.setAttribute('class','icon');
  svg.setAttribute('aria-hidden','true');
  use.setAttribute('href','#i-'+name);
  svg.append(use);
  return svg;
}
function image(file, alt = '') {
  const im = el('img');
  im.loading = 'lazy';
  im.alt = alt;
  im.src = 'assets/'+file;
  return im;
}
function timecode(frame) {
  const t = frame - 1;
  return [Math.floor(t / 1440),Math.floor(t / 24) % 60,t % 24].map(count).join(':');
}
function arrows(key,fn) {
  $(key+'Back').onclick = () => fn(-1);
  $(key+'Next').onclick = () => fn(1);
}
function reveal(dialog) {
  if (!dialog.open) dialog.showModal();
  document.body.classList.add('viewing');
}
function leave(dialog, fromHistory = false) {
  if (dialog.id === 'theatre') $('film').pause();
  if (dialog.classList.contains('closing')) return;
  dialog.classList.add('closing');
  const finish = () => {
    dialog.close();
    dialog.classList.remove('closing');
    if (!document.querySelector('dialog[open]')) document.body.classList.remove('viewing');
    if (dialog.id === 'theatre' && !fromHistory && isScreening()) {
      if (history.state?.fromPoster) history.back();
      else history.replaceState(null, '', '/');
    }
  };
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) finish();
  else setTimeout(finish,180);
}
for (const dialog of all('dialog')) {
  dialog.querySelector('.dismiss').onclick = () => leave(dialog);
  dialog.oncancel = event => { event.preventDefault(); leave(dialog); };
  dialog.onclick = event => { if(event.target === dialog) leave(dialog); };
}

// Camera pairs. Both images use identical object-fit and object-position.
let current = 0, printIndex = 0, imageStep = null, loadStamp = 0;
function setWipe() {
  const percent = Number($('wipe').value) / 10;
  $('swipe').style.setProperty('--wipe',percent+'%');
  $('wipe').setAttribute('aria-valuetext',Math.round(percent)+'% Blender');
  document.querySelector('.side.a').style.opacity = percent < 19 ? 0 : 1;
  document.querySelector('.side.b').style.opacity = percent > 85 ? 0 : 1;
}
$('wipe').oninput = setWipe;
setWipe();
async function changePair(n, animate = true) {
  const id = (n+pairs.length)%pairs.length;
  const pair = pairs[id];
  const study = studies.find(s => s.pair === pair.idx);
  current = id;
  const film = 'assets/'+pair.idx+'-film.jpg', clay = 'assets/'+pair.idx+'-clay.webp';
  const stamp = ++loadStamp;
  if (animate) {
    const pending = [film,clay].map(src => {const im = new Image(); im.src=src;return im.decode();});
    await Promise.allSettled(pending);
    if (stamp !== loadStamp) return;
  }
  $('finished').src = film;
  $('finished').alt = pair.title+', finished frame';
  $('clay').src = clay;
  $('clay').alt = pair.title+', Blender camera';
  $('pairCount').textContent = pair.idx+' / 12';
  $('pairName').textContent = pair.title;
  $('study').href = download+study.file;
  $('study').title = study.mb+' MB · Geometry and camera';
  const buttons = Array.from($('strip').children);
  for(const [i,b] of buttons.entries()){
    if(i === id) b.setAttribute('aria-current','true');
    else b.removeAttribute('aria-current');
  }
  if (animate) {
    fx($('pairName'));
    const rail=$('strip'), selected=buttons[id];
    rail.scrollTo({left:selected.offsetLeft-rail.offsetLeft-(rail.clientWidth-selected.clientWidth)/2,
      behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'});
  }
}
pairs.forEach((pair,i)=>{
  const control=el('button');
  control.append(image(pair.idx+'-thumb.webp'));
  control.setAttribute('aria-label',pair.title);
  control.title=pair.title;
  control.onclick=()=>changePair(i);
  $('strip').append(control);
});
changePair(0,false);
arrows('shot',step=>changePair(current+step));
if ($('printName')) arrows('print',step=>{
  printIndex=(printIndex+step+pairs.length)%pairs.length;
  const item = pairs[printIndex];
  const photo = document.querySelector('.print .heroPhoto');
  photo.src = printIndex ? 'assets/'+item.idx+'-film.jpg' : 'assets/night.jpg';
  photo.alt = item.title;
  $('printName').textContent=item.title;
  fx(photo);fx($('printName'));
});

const frameLink = el('button','','frameLink');
frameLink.hidden = true;
const orbitLink = el('button','Inspect in 3D','frameLink');
orbitLink.hidden = true;
orbitLink.dataset.orbit = '';
orbitLink.setAttribute('aria-haspopup','dialog');
orbitLink.setAttribute('aria-controls','turntable');
$('author').after(frameLink,orbitLink);
function openImage(file, title, note, credit, link, label, step, frame = null) {
  orbitLink.hidden = !$('turntable') || (file!=='worker.webp' && file!=='crew.webp');
  frameLink.hidden = !frame;
  if (frame) {
    frameLink.replaceChildren(icon('play'),document.createTextNode('See frame '+frame.toLocaleString('en-US')));
    frameLink.onclick = () => start(frame,false);
  }
  $('big').src='assets/'+file;
  $('big').alt=title;
  $('itemName').textContent=title;
  $('itemNote').textContent=note;
  $('author').textContent=credit;
  $('sourceLink').textContent=label;
  $('sourceLink').append(icon('up'));
  $('sourceLink').href=link;
  imageStep=step;
  reveal($('viewer'));
  fx($('big'));
}
function viewport(id) {
  id=(id+pairs.length)%pairs.length;
  const pair=pairs[id], study=studies.find(s=>s.pair===pair.idx);
  openImage(pair.idx+'-viewport.webp',pair.title,pair.desc+' · '+study.time+' · '+study.scene,
    'Camera · '+pair.camera+' · '+pair.tris+' triangles',
    code+'work/qa/mirada/'+pair.key+'-cam.json','Camera data',step=>viewport(id+step),study.frame);
}
$('fullView').onclick=()=>viewport(current);
arrows('item',step=>imageStep(step));

// The people and the stone. These screenshots preserve Blender’s own statistics.
const details = [
  ['worker','Worker 02','The head, helmet, body and lanyard total 52,002 triangles. The body began with Mint’s Carpenter Character.','The last lift · 01:36:09'],
  ['crew','The platform crew','Workers 01, 02 and 18, separated and turned for inspection. The 15 riggers share a body mesh and use different heads and motion tracks.','15 workers · 779,201 triangles · 01:36:09'],
  ['basilica','The basilica','The 38 architectural collections include the skylights, walkways and cross. The city, parks, people and school are hidden.','9,280,470 faces · 15,641,914 triangles · 01:52:13']
];
function detail(n) {
  n=(n+details.length)%details.length;
  const [file,name,desc,info]=details[n];
  openImage(file+'.webp',name,desc,info,repo+'/tree/main/evidence/geometry','Mesh counts',step=>detail(n+step),file==='basilica'?2702:2314);
}
all('[data-detail]').forEach(b=>{ b.onclick=()=>detail(Number(b.dataset.detail)); });

// Load the actual posed geometry only when someone requests the inspection view.
const riggers = $('turntable');
let rigView;
async function showRiggers() {
  if (!riggers || riggers.open) return;
  reveal(riggers);
  try {
    const module = await import('./crew.js');
    if (!riggers.open) return;
    rigView ??= module.createView(riggers);
    rigView.open();
  } catch {
    $('riggerMessage').textContent='3D is unavailable here. Download the Blender file below.';
    $('riggerStill').src='assets/worker.webp';
    $('riggerStill').hidden=false;
    $('rigger').hidden=true;
    riggers.classList.add('unavailable');
  }
}
if (riggers) {
  all('[data-orbit]').forEach(button=>button.onclick=showRiggers);
  riggers.addEventListener('close',()=>{
    rigView?.close();
    if(location.hash==='#crew') {
      history.replaceState(history.state,'','#geometry');
      $('geometry').scrollIntoView({behavior:'instant'});
    }
  });
  function crewRoute(){
    if (location.hash==='#crew' && location.pathname!=='/watch') showRiggers();
    else if(riggers.open) leave(riggers);
  }
  window.addEventListener('hashchange',crewRoute);
  crewRoute();
}

// The film. Edit frame 1 is the first exposure at 00:00:00.
const movie=$('film'), theatre=$('theatre');
let edit=1;
function syncFrame(n) {
  edit = bound(n,1,frames.length);
  const [year, roll, take, scene, time, shutter, cap, other, line] = frames[edit-1];
  const cut=cuts.find(c=>edit>=c.start && edit<c.start+c.count);
  $('clock').textContent=timecode(edit);
  $('now').textContent=cut.title+' · '+(year==='Interpretation'?'Epilogue':year);
  $('frameBack').disabled=edit===1;
  $('frameNext').disabled=edit===frames.length;
  if($('log').hidden)return;
  $('take').textContent=['Frame '+edit.toLocaleString('en-US')+' of 2,880',scene+'.blend','Animation frame '+time,
    'Roll '+roll+' / '+take,'Shutter '+shutter,'Sample cap '+cap,other && 'Also '+other].filter(Boolean).join('  ·  ');
  $('log').querySelector('.source').href=code+'work/src/'+cut.source+'.py';
  $('log').querySelector('.record').href=code+'work/render/'+roll+'/frames.jsonl#L'+line;
}
let pendingSeek = null;
function seek(n) {
  n=bound(n,1,2880);
  syncFrame(n);
  if (movie.readyState >= 1) {
    pendingSeek = null;
    movie.currentTime=(n-1+.05)/24;
  } else pendingSeek=n;
}
movie.onloadedmetadata=()=>{if(pendingSeek) seek(pendingSeek);};
const inBrowser = /^https?:$/.test(location.protocol);
const isScreening = () => inBrowser && location.pathname === '/watch';
const screeningPath = frame => '/watch' + (frame>1?'?frame='+frame:'');
function start(n, play=true) {
  reveal(theatre);
  // Keep the first Space press on the film rather than the close button.
  theatre.querySelector('.screen').focus({preventScroll:true});
  if (inBrowser && !isScreening()) history.pushState({fromPoster:true},'',screeningPath(n));
  if(!movie.src) {
    movie.poster='assets/01-film.jpg';
    movie.preload='auto';
    movie.src='assets/screening.mp4';
  }
  seek(n);
  if (play) playMovie();
  else movie.pause();
}
function playMovie() {
  movie.play().catch(()=>{ if(movie.error) $('mediaError').hidden=false; });
}
function onRoute() {
  if (!isScreening()) {
    if (theatre.open) leave(theatre, true);
    return;
  }
  const n=Number(new URLSearchParams(location.search).get('frame'));
  start(Number.isInteger(n) && n>=1 && n<=frames.length ? n : 1,false);
}
window.addEventListener('popstate',onRoute);
let linkTimer;
if ($('copyLink')) {
  $('copyLink').hidden=!inBrowser;
  $('copyLink').onclick=async()=>{
    movie.pause();
    const url=location.origin+screeningPath(edit);
    const button=$('copyLink');
    try {
      await navigator.clipboard.writeText(url);
      button.textContent='Copied';
    } catch {
      history.replaceState(history.state,'',screeningPath(edit));
      button.textContent='Link in address bar';
    }
    clearTimeout(linkTimer);
    linkTimer=setTimeout(()=>{button.textContent='Copy frame link';},2400);
  };
}
function byFrame(step) {
  movie.pause();
  seek(edit+step);
}
$('inspect').onclick=()=>{
  $('log').hidden=!$('log').hidden;
  $('inspect').setAttribute('aria-expanded',String(!$('log').hidden));
  syncFrame(edit);
  if(!$('log').hidden) fx($('log'));
};
movie.onerror=()=>{$('mediaError').hidden=false;};
movie.onseeked=()=>{if(!movie.seeking)syncFrame(Math.floor(movie.currentTime*24+.001)+1);};
movie.onended=()=>syncFrame(2880);
if(movie.requestVideoFrameCallback){
  const update = (_, info)=>{
    if (!movie.seeking && pendingSeek===null && !movie.paused) syncFrame(Math.round(info.mediaTime*24)+1);
    movie.requestVideoFrameCallback(update);
  };
  movie.requestVideoFrameCallback(update);
} else movie.ontimeupdate=()=>{if(!movie.seeking&&!movie.paused)syncFrame(Math.floor(movie.currentTime*24)+1);};
arrows('frame',byFrame);
all('[data-play]').forEach(b=>{b.onclick=()=>start(Number(b.dataset.play));});

const highlights = new Set(['DP01','DR04','DD09','DX13','DH14']);
cuts.forEach(c=>{
  const b=el('button',null,'cut');
  b.dataset.key=c.key;
  b.hidden=!highlights.has(c.key);
  const duration=el('span',c.tc.slice(0,5),'clock digits');
  duration.append(icon('play'));
  b.append(image('cut-'+c.key+'.jpg'),el('span',c.period,'period'),el('strong',c.title),duration);
  b.title=c.note;
  b.onclick=()=>start(c.start);
  $('chapters').append(b);
});
$('allCuts').onclick=()=>{
  const show=$('allCuts').getAttribute('aria-expanded')==='false';
  $('allCuts').setAttribute('aria-expanded',String(show));
  $('allCuts').firstChild.textContent=show?'Show highlights ':'Show all 17 shots ';
  const y=$('timeline').getBoundingClientRect().top;
  for(const node of all('.cut')){
    node.hidden=!show&&!highlights.has(node.dataset.key);
    if(show&&!highlights.has(node.dataset.key)) fx(node);
  }
  if(y<0) $('timeline').scrollIntoView({block:'start'});
};
document.addEventListener('keydown',event=>{
  if (event.ctrlKey || event.altKey || event.metaKey || /INPUT|SELECT|VIDEO/.test(event.target.tagName)) return;
  if (theatre.open && event.target.matches('#theatre .screen') && (event.key===' ' || event.key==='k')) {
    event.preventDefault();
    if (!event.repeat) movie.paused ? playMovie() : movie.pause();
    return;
  }
  const step=event.key==='ArrowLeft'?-1:event.key==='ArrowRight'?1:0;
  if(!step)return;
  if(riggers?.open) return;
  if(theatre.open)byFrame(step);
  else if($('viewer').open)imageStep(step);
  else if(event.target.closest('.comparison'))changePair(current+step);
  else return;
  event.preventDefault();
});

// Public archives. Searches stay in the browser.
const fold=s=>String(s).toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'');
const archive=records.map(item=>{
  const date=Number((item.year.match(/\d{4}/)||[0])[0]);
  const era=!date?5:date<1900?1:date<=1935?2:date<2000?3:4;
  const index=fold([item.year,item.title,item.author,item.notes,item.id].join(' '));
  return {...item,date,era,index};
}).sort((a,b)=>(a.date||Infinity)-(b.date||Infinity));
let visible=[], shown=0;
function titleOf(item) {
  return item.title.replace(/\.(?:jpe?g|tiff?|png)$/i,'').replaceAll('_',' ');
}
function displayRecord(n){
  n=(n+visible.length)%visible.length;
  const item=visible[n];
  openImage('records/'+item.id+'.webp',titleOf(item),item.notes,
    [item.year,item.author,item.license].filter(Boolean).join(' · '),
    item.source_url,'Source record',step=>displayRecord(n+step));
}
function showMore(){
  const end=Math.min(visible.length,shown+(shown===0?8:16));
  const fragment=document.createDocumentFragment();
  for(let index=shown;index<end;index++) {
    const item=visible[index];
    const tile=el('button',null,'plate');
    const frame=el('span',null,'photo');
    frame.append(image('records/'+item.id+'-small.webp'));
    tile.append(frame,el('span',item.year,'digits'),el('span',titleOf(item),'title'));
    tile.title=titleOf(item);
    tile.onclick=()=>displayRecord(index);
    fragment.append(tile);
  }
  $('records').append(fragment);
  shown=end;
  $('more').hidden=shown>=visible.length;
  $('more').textContent='Show more · '+shown+' of '+visible.length;
  $('noResults').hidden=visible.length>0;
}
function filter() {
  const words=fold($('search').value.trim()).split(/\s+/);
  const period=Number($('period').value);
  visible=archive.filter(r=>(!period||period===r.era)&&words.every(word=>r.index.includes(word)));
  $('records').replaceChildren(); shown=0;
  showMore();
}
onRoute();
$('search').oninput=filter;
$('period').onchange=filter;
$('more').onclick=showMore;
$('clear').onclick=()=>{
  $('search').value='';
  $('period').value='0';
  filter();
  $('search').focus();
};
filter();
