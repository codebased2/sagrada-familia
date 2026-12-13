// Only the two public hosts collect analytics. No cookies or browser storage.
(() => {
  'use strict';
  if (!['sagrada.krish.sh','sagrada-film.vercel.app'].includes(location.hostname)
      || navigator.globalPrivacyControl === true || navigator.doNotTrack === '1') return;

  // Vercel Web Analytics for this static site. Keep film frame numbers and
  // arbitrary query strings out of the reports. Retain the public campaign tag.
  window.va = window.va || function(){ (window.vaq = window.vaq || []).push(arguments); };
  window.va('beforeSend', event => {
    const url = new URL(event.url,location.origin);
    const campaign = url.searchParams.get('utm_source');
    url.hash = '';
    url.search = '';
    if (/^(x|github|instagram|linkedin)$/.test(campaign)) url.searchParams.set('utm_source', campaign);
    return {...event, url:url.toString()};
  });
  const script=document.createElement('script');
  script.src='/_vercel/insights/script.js?v=1';
  script.defer=true;
  document.head.append(script);

  // Record a fixed label once per page load. The event endpoint deliberately
  // accepts neither a URL nor any viewer identifiers or search input.
  const sent=new Set();
  function record(event) {
    if(sent.has(event)) return;
    sent.add(event);
    fetch('/api/activity', {
      method:'POST', credentials:'omit', keepalive:true, referrerPolicy:'origin',
      headers:{'Content-Type':'application/json'}, body:JSON.stringify({event})
    }).catch(()=>{});
  }
  function trackCrewLink(){if(location.hash==='#crew')record('mesh');}
  window.addEventListener('hashchange',trackCrewLink);
  trackCrewLink();
  const movie=document.getElementById('film');
  movie.addEventListener('playing',()=>record('film_start'));
  movie.addEventListener('ended',()=>{
    let seconds=0;
    for(let i=0;i<movie.played.length;i++) seconds+=movie.played.end(i)-movie.played.start(i);
    if(seconds>=movie.duration*.95) record('film_complete');
  });
  document.getElementById('wipe').addEventListener('input',()=>record('compare'),{once:true});
  document.getElementById('height').addEventListener('input',()=>record('survey'),{once:true});
  document.getElementById('points').addEventListener('pointerdown',()=>record('survey'),{once:true});
  function interact(e) {
    if(e.type==='auxclick' && e.button!==1) return;
    const button=e.target.closest('button');
    if(button?.closest('#survey')) record('survey');
    if(button?.matches('.plate')) record('archive');
    if(button?.matches('[data-detail],[data-orbit]')) record('mesh');
    const link=e.target.closest('a[href]');
    if(!link) return;
    if(link.hostname==='x.com') {
      record(link.closest('.tweet')?'x_preview':link.closest('header')?'x_poster':'x_credit');
    } else if(link.hostname==='github.com' || link.hostname==='raw.githubusercontent.com') {
      const name=link.pathname.split('/').pop();
      const files={'Casa_de_Llum_4K.mp4':'download_4k','Casa_de_Llum_X.mp4':'download_hd',
        'Casa_de_Llum_Edit.zip':'download_edit','Film_and_Blender_12_pairs.zip':'download_pairs'};
      record(files[name] || (name.endsWith('.blend')?'download_blend':'github'));
    }
  }
  document.addEventListener('click',interact,true);
  document.addEventListener('auxclick',interact,true);
})();
