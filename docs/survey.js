// Orthographic view of the aligned ICGC point survey. Units are metres.
(() => {
  'use strict';
  const id = name => document.getElementById(name);
  const canvas = id('points');
  const message = id('surveyMessage');
  const ctx = canvas.getContext('2d', {alpha:false});
  const orientations = [[-35,26],[0,4],[180,4],[-90,90]];
  const views = Array.from(id('poses').querySelectorAll('button'));
  const fingers = new Map();
  const clamp = (v,a,b) => Math.max(a,Math.min(v,b));
  const radians = Math.PI / 180;
  let yaw, tilt, zoom, panX, panY, rgb = false, cut = 161;
  let cloud, pixels, colours, depth, scheduled = false;
  let seen = false;

  // Source records are packed little-endian XYZ floats followed by RGB bytes.
  function decode(raw) {
    const header = new TextDecoder().decode(new Uint8Array(raw,0,Math.min(raw.byteLength,512)));
    const last = header.indexOf('end_header\n');
    const offset = last + 11;
    const n = Number(header.match(/element vertex (\d+)/)?.[1]);
    if (last < 0 || !header.includes('format binary_little_endian') || n !== 468539 ||
        offset + n*15 !== raw.byteLength) throw Error('Invalid survey');
    const data = new DataView(raw,offset);
    const x = new Float32Array(n), y = new Float32Array(n), z = new Float32Array(n);
    const photo = new Uint32Array(n), height = new Uint32Array(n);
    const pack = (r,g,b) => 0xff000000 | (Math.min(255,b)<<16) | (Math.min(255,g)<<8) | Math.min(255,r);
    for (let i=0,j=0; i<n; i++,j+=15) {
      x[i] = data.getFloat32(j,true);
      y[i] = data.getFloat32(j+4,true);
      z[i] = data.getFloat32(j+8,true);
      const r = data.getUint8(j+12), g = data.getUint8(j+13), b = data.getUint8(j+14);
      photo[i] = pack(r,g,b);
      const light = .66 + (r+g+b)/1800;
      const t = clamp((z[i]+3)/63,0,1)**.65;
      const crown = Math.max(z[i]-62,0)/98;
      height[i] = pack((47 + t*199 + 12*crown)*light, (68+t*130+48*crown)*light,
                       (90+t*62+84*crown)*light);
    }
    cloud = {x,y,z,photo,height,n};
    message.hidden=true;
    schedule();
  }

  // A depth buffer keeps the nearest return at each pixel. Draw only on input.
  function paint() {
    scheduled=false;
    if (!cloud || !seen) return;
    const width = canvas.clientWidth, height = canvas.clientHeight;
    if (!width || !height) return;
    const ratio = Math.min(window.devicePixelRatio||1,2,1880/width,1480/height);
    const w = Math.round(width*ratio), h = Math.round(height*ratio);
    if (!pixels || canvas.width!==w || canvas.height!==h) {
      canvas.width=w; canvas.height=h;
      pixels=ctx.createImageData(w,h);
      colours=new Uint32Array(pixels.data.buffer);
      depth=new Float32Array(w*h);
    }
    colours.fill(0xff150f0a);
    depth.fill(-Infinity);
    const a=yaw*radians, e=tilt*radians;
    const ca=Math.cos(a), sa=Math.sin(a), ce=Math.cos(e), se=Math.sin(e);
    const usable=width<=600?h-112*ratio:h*.94;
    const scale=Math.min(w/195,usable/(181+36*Math.sin(2*e)))*zoom;
    const midX=w*(.5+panX), midY=h*(.5+panY)+scale*ce*63;
    const {x,y,z,photo,height:tint,n}=cloud, ink=rgb?photo:tint;
    const large=scale>=5.1, medium=scale>=2.9;
    function point(k,d,c) {
      if (d>depth[k]) {depth[k]=d; colours[k]=c;}
    }
    for (let i=0;i<n;i++) {
      if (z[i]>cut) continue;
      const near=ca*x[i]+sa*y[i];
      const px=Math.floor(midX+scale*(ca*y[i]-sa*x[i]));
      const py=Math.floor(midY+scale*(se*near-ce*z[i]));
      if (px<1 || py<1 || px>=w-1 || py>=h-1) continue;
      const k=py*w+px, d=ce*near+se*z[i], c=ink[i];
      point(k,d,c);
      if (medium) {point(k+1,d,c); point(k+w,d,c); point(k+w+1,d,c);}
      if (large) {point(k-1,d,c); point(k-w,d,c);}
    }
    ctx.putImageData(pixels,0,0);
  }
  function schedule() {
    if (scheduled || !seen || !cloud) return;
    scheduled=true;
    requestAnimationFrame(paint);
  }
  function updatePose(n) {
    views.forEach((v,i)=>v.setAttribute('aria-pressed',String(n===i)));
    schedule();
  }
  function pose(n) {
    [yaw,tilt]=orientations[n];
    zoom=1; panX=0; panY=0;
    updatePose(n);
  }
  function move(dx,dy) {
    yaw -= dx*.35;
    tilt=clamp(tilt+dy*.35,0,90);
    updatePose(-1);
  }
  function pan(dx,dy) {
    panX=clamp(panX+dx,-zoom*.45,zoom*.45);
    panY=clamp(panY+dy,-zoom*.45,zoom*.45);
    schedule();
  }
  function magnify(factor,x=.5,y=.5) {
    const previous=zoom;
    zoom=clamp(zoom*factor,.65,4.5);
    const k=zoom/previous-1;
    pan((.5+panX-x)*k,(.5+panY-y)*k);
  }
  function pointAt(ev){
    const bounds=canvas.getBoundingClientRect();
    return [(ev.clientX-bounds.left)/bounds.width,(ev.clientY-bounds.top)/bounds.height];
  }
  function slice() {
    cut=Number(id('height').value);
    id('level').textContent=cut+' m';
    id('height').setAttribute('aria-valuetext',cut+' metres');
    schedule();
  }
  function reset() {
    id('height').value='161';
    slice();
    rgb=false;
    id('palette').setAttribute('aria-pressed','false');
    pose(0);
  }
  id('height').oninput=slice;
  id('palette').onclick=()=>{
    rgb=!rgb;
    id('palette').setAttribute('aria-pressed',String(rgb));
    schedule();
  };
  views.forEach((button,i)=>{button.onclick=()=>pose(i);});
  id('minus').onclick=()=>magnify(1/1.22);
  id('plus').onclick=()=>magnify(1.22);
  id('reset').onclick=reset;
  canvas.onpointerdown=event=>{
    if(event.button!==0) return;
    canvas.setPointerCapture(event.pointerId);
    fingers.set(event.pointerId,pointAt(event));
  };
  canvas.onpointermove=event=>{
    const old=fingers.get(event.pointerId);
    if (!old) return;
    const [x,y]=pointAt(event);
    fingers.set(event.pointerId,[x,y]);
    const dx=x-old[0], dy=y-old[1];
    if (fingers.size>=2) {
      const [,other]=Array.from(fingers).find(([key])=>key!==event.pointerId);
      const dist=(u,v)=>Math.hypot((u-other[0])*canvas.clientWidth,(v-other[1])*canvas.clientHeight);
      magnify(dist(x,y)/Math.max(1,dist(...old)),(x+other[0])/2,(y+other[1])/2);
      pan(dx/2,dy/2);
    } else if(event.shiftKey) pan(dx,dy);
    else move(dx*canvas.clientWidth,dy*canvas.clientHeight);
  };
  for (const type of ['pointerup','pointercancel','lostpointercapture']) {
    canvas.addEventListener(type,ev=>fingers.delete(ev.pointerId));
  }
  // Ordinary scrolling passes through this large section of the page.
  canvas.addEventListener('wheel',ev=>{
    if (!ev.ctrlKey && !ev.metaKey && document.activeElement!==canvas) return;
    ev.preventDefault();
    magnify(Math.exp(-clamp(ev.deltaY,-100,100)*.004),...pointAt(ev));
  },{passive:false});
  canvas.onkeydown=ev=>{
    const actions={ArrowUp:()=>move(0,18),ArrowDown:()=>move(0,-18),
      ArrowLeft:()=>move(-24,0),ArrowRight:()=>move(24,0),
      '+':()=>magnify(1.2),'=':()=>magnify(1.2),'-':()=>magnify(1/1.2),Home:reset};
    if(Object.hasOwn(actions,ev.key)){actions[ev.key]();ev.preventDefault();}
  };

  function loadSurvey() {
    if(location.protocol!=='file:') return fetch('assets/survey.ply').then(response=>{
      if(!response.ok) throw Error('Unable to load survey');
      return response.arrayBuffer();
    });
    return new Promise((resolve,reject)=>{
      const script=document.createElement('script');
      script.src='survey-local.js';
      script.onerror=reject;
      window.readLidar=data=>{
        delete window.readLidar;
        script.remove();
        resolve(Uint8Array.from(atob(data),v=>v.charCodeAt(0)).buffer);
      };
      document.head.append(script);
    });
  }
  let loading=false;
  async function load() {
    if (loading || cloud) return;
    loading=true;
    message.textContent='Loading survey…';
    try {await loadSurvey().then(decode);}
    catch {
      message.textContent='Survey unavailable. ';
      const button=document.createElement('button');
      button.textContent='Retry';
      button.onclick=load;
      message.append(button);
    } finally {loading=false;}
  }
  reset();
  new ResizeObserver(schedule).observe(canvas);
  new IntersectionObserver(([entry])=>{
    seen=entry.isIntersecting;
    if (seen) {load();schedule();}
  },{rootMargin:'240px 0px'}).observe(canvas);
})();
