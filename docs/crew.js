// A small viewer for the three self-contained files written by tools/pack_workers.py.
// Only the requested pose is fetched. Draw on interaction, never on an idle timer.
const poses = [
  {id:'01', yaw:-.62, pitch:.29, title:'Bending forward'},
  {id:'02', yaw:-.55, pitch:.10, title:'Lifting'},
  {id:'18', yaw:2.49, pitch:.14, title:'Looking up'}
];
const clamp=(v,a,b)=>Math.min(b,Math.max(a,v));
const vertex=`
attribute vec3 position,normal;
attribute float light;
uniform vec4 rotation;
uniform vec2 scale,pan;
uniform vec3 centre;
varying vec3 N;
varying float shade;
vec3 turn(vec3 p){
  vec4 r=rotation;
  vec3 a=vec3(r.x*p.x+r.y*p.z,p.y,-r.y*p.x+r.x*p.z);
  return vec3(a.x,r.z*a.y-r.w*a.z,r.w*a.y+r.z*a.z);
}
void main(){
  vec3 p=turn(position-centre);
  N=turn(normal);
  shade=light;
  gl_Position=vec4(p.xy*scale+pan,-.18*p.z,1.);
}`;
const fragment=`
precision mediump float;
varying vec3 N;
varying float shade;
uniform bool lines;
void main(){
  if(lines){gl_FragColor=vec4(.038,.035,.033,.48);return;}
  vec3 n=normalize(N);
  if(!gl_FrontFacing) n=-n;
  float key=clamp(dot(n,normalize(vec3(-.55,.85,.54)))*.78+.22,0.,1.);
  float fill=clamp(dot(n,normalize(vec3(.8,.14,.44))),0.,1.);
  float rim=pow(1.-clamp(n.z,0.,1.),3.)*max(0.,n.x+.35*n.y);
  float sheen=pow(max(dot(n,normalize(vec3(-.26,.41,.87))),0.),26.);
  vec3 clay=vec3(.22,.218,.211)+vec3(.61,.581,.538)*key+vec3(.165,.182,.205)*fill;
  vec3 colour=clay*shade+vec3(.45,.49,.52)*rim+.08*sheen;
  gl_FragColor=vec4(colour,1.);
}`;

// Use actual polygon neighbours to darken creases in the display material.
function cavities(points,normals,edges){
  const total=new Float32Array(points.length/3), count=new Uint16Array(total.length);
  for(let i=0;i<edges.length;i+=2){
    const a=edges[i],b=edges[i+1],j=3*a,k=3*b;
    const x=points[k]-points[j],y=points[k+1]-points[j+1],z=points[k+2]-points[j+2];
    const inv=1/Math.max(1e-6,Math.sqrt(x*x+y*y+z*z));
    total[a]+=(x*normals[j]+y*normals[j+1]+z*normals[j+2])*inv;
    total[b]-=(x*normals[k]+y*normals[k+1]+z*normals[k+2])*inv;
    count[a]++;count[b]++;
  }
  for(let i=0;i<total.length;i++) total[i]=clamp(.94-1.6*total[i]/Math.max(count[i],1),.46,1.12);
  return total;
}

function decode(data,id){
  const header=new DataView(data);
  if(header.getUint32(0,true)!==0x46546c67||header.getUint32(4,true)!==2||
     header.getUint32(8,true)!==data.byteLength) throw Error('Invalid model header');
  const length=header.getUint32(12,true), offset=28+length;
  const doc=JSON.parse(new TextDecoder().decode(new Uint8Array(data,20,length)));
  if(doc.extras.worker!==id||doc.extras.editFrame!==2314) throw Error('Unexpected pose');
  const part=index=>{
    const a=doc.accessors[index], view=doc.bufferViews[a.bufferView];
    const Type=a.componentType===5126?Float32Array:Uint16Array;
    return new Type(data,offset+view.byteOffset,view.byteLength/Type.BYTES_PER_ELEMENT);
  };
  const low=[Infinity,Infinity,Infinity],high=[-Infinity,-Infinity,-Infinity];
  let vertices=0,faces=0,triangles=0;
  const meshes=doc.meshes.map(mesh=>{
    const p=mesh.primitives[0], index=p.attributes.POSITION;
    const {min,max}=doc.accessors[index];
    for(let j=0;j<3;j++){low[j]=Math.min(low[j],min[j]);high[j]=Math.max(high[j],max[j]);}
    const xyz=part(index), normals=part(p.attributes.NORMAL);
    const tris=part(p.indices), edges=part(p.extras.edgeAccessor);
    vertices+=xyz.length/3;faces+=p.extras.faces;triangles+=tris.length/3;
    return {xyz,normals,tris,edges,light:cavities(xyz,normals,edges)};
  });
  if(meshes.length!==4||vertices!==doc.extras.vertices||faces!==doc.extras.faces||
     triangles!==doc.extras.triangles) throw Error('Mesh audit failed');
  const centre=low.map((a,i)=>(a+high[i])/2);
  return {meshes,centre,height:high[1]-low[1],width:Math.max(high[0]-low[0],high[2]-low[2]),
    faces,triangles,vertices};
}

function makeRenderer(canvas){
  const gl=canvas.getContext('webgl',{alpha:true,antialias:true,depth:true,preserveDrawingBuffer:false});
  if(!gl) throw Error('WebGL unavailable');
  const program=gl.createProgram();
  for(const [type,source] of [[gl.VERTEX_SHADER,vertex],[gl.FRAGMENT_SHADER,fragment]]){
    const shader=gl.createShader(type);
    gl.shaderSource(shader,source);gl.compileShader(shader);
    if(!gl.getShaderParameter(shader,gl.COMPILE_STATUS)) throw Error(gl.getShaderInfoLog(shader));
    gl.attachShader(program,shader);gl.deleteShader(shader);
  }
  gl.linkProgram(program);
  if(!gl.getProgramParameter(program,gl.LINK_STATUS)) throw Error('Shader link');
  gl.useProgram(program);
  const attr=Object.fromEntries(['position','normal','light'].map(k=>[k,gl.getAttribLocation(program,k)]));
  const uniforms=Object.fromEntries(['centre','scale','pan','rotation','lines'].map(k=>[k,gl.getUniformLocation(program,k)]));
  gl.enable(gl.DEPTH_TEST);gl.depthFunc(gl.LEQUAL);
  gl.blendFuncSeparate(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA,gl.ONE,gl.ONE_MINUS_SRC_ALPHA);
  gl.clearColor(0,0,0,0);
  const buffers=[];
  function upload(array,target=gl.ARRAY_BUFFER){
    const buffer=gl.createBuffer();gl.bindBuffer(target,buffer);
    gl.bufferData(target,array,gl.STATIC_DRAW);buffers.push(buffer);return buffer;
  }
  let items=[];
  function clear(){
    for(const buffer of buffers) gl.deleteBuffer(buffer);
    buffers.length=0;items=[];
    gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);
  }
  function load(model){
    clear();
    items=model.meshes.map(m=>({
      position:upload(m.xyz),normal:upload(m.normals),light:upload(m.light),
      surface:upload(m.tris,gl.ELEMENT_ARRAY_BUFFER),wire:upload(m.edges,gl.ELEMENT_ARRAY_BUFFER),
      triangles:m.tris.length,lines:m.edges.length
    }));
  }
  function draw(model,view){
    const ratio=Math.min(devicePixelRatio||1,2.4,3000/Math.max(canvas.clientWidth,canvas.clientHeight,1));
    const w=Math.round(canvas.clientWidth*ratio),h=Math.round(canvas.clientHeight*ratio);
    if(!w||!h||!items.length)return;
    if(canvas.width!==w||canvas.height!==h){canvas.width=w;canvas.height=h;}
    gl.viewport(0,0,w,h);
    gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);
    const {yaw,pitch,zoom,x,y,wires}=view;
    const unit=zoom*Math.min(.88*h/model.height,.74*w/model.width);
    gl.uniform4f(uniforms.rotation,Math.cos(yaw),Math.sin(yaw),Math.cos(pitch),Math.sin(pitch));
    gl.uniform3fv(uniforms.centre,model.centre);
    gl.uniform2f(uniforms.scale,2*unit/w,2*unit/h);
    gl.uniform2f(uniforms.pan,2*x,-2*y);
    function pass(lines){
      gl.uniform1i(uniforms.lines,lines?1:0);
      for(const item of items){
        for(const [name,loc] of Object.entries(attr)){
          gl.bindBuffer(gl.ARRAY_BUFFER,item[name]);
          gl.enableVertexAttribArray(loc);
          gl.vertexAttribPointer(loc,name==='light'?1:3,gl.FLOAT,false,0,0);
        }
        gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,lines?item.wire:item.surface);
        gl.drawElements(lines?gl.LINES:gl.TRIANGLES,lines?item.lines:item.triangles,gl.UNSIGNED_SHORT,0);
      }
    }
    if(wires){gl.enable(gl.POLYGON_OFFSET_FILL);gl.polygonOffset(1,.8);}
    pass(false);
    if(wires){
      gl.disable(gl.POLYGON_OFFSET_FILL);
      gl.enable(gl.BLEND);pass(true);gl.disable(gl.BLEND);
    }
  }
  return {load,draw,clear};
}
export function createView(dialog){
  const $=id=>document.getElementById(id);
  const canvas=$('rigger'), note=$('riggerMessage'), alt=$('riggerStill'), modes=[$('solid'),$('wires')];
  const cache=new Map(),points=new Map();
  let model,renderer,version=0,slot=1,job=null,request;
  const view={wires:false};
  const redraw=()=>{
    if(job===null) job=requestAnimationFrame(()=>{
      job=null;
      if(dialog.open&&model)renderer.draw(model,view);
    });
  };
  function reset(){
    Object.assign(view,{yaw:poses[slot].yaw,pitch:poses[slot].pitch,x:0,y:0,zoom:1});
    redraw();
  }
  function mode(wires){
    view.wires=wires;
    modes.forEach((b,i)=>b.setAttribute('aria-pressed',String(i===Number(wires))));
    redraw();
  }
  function configure(){
    $('less').disabled=view.zoom<=.7;
    $('moreZoom').disabled=view.zoom>=6;
  }
  function zoomAt(factor,x=0,y=0){
    const zoom=clamp(view.zoom*factor,.7,6), ratio=zoom/view.zoom;
    view.x=x+(view.x-x)*ratio;view.y=y+(view.y-y)*ratio;view.zoom=zoom;
    configure();redraw();
  }
  function rotate(dx,dy){
    view.yaw+=dx;
    view.pitch=clamp(view.pitch-dy,-1.54,1.54);
    redraw();
  }
  function pan(dx,dy){
    const limit=view.zoom*.52;
    view.x=clamp(view.x+dx,-limit,limit);view.y=clamp(view.y+dy,-limit,limit);redraw();
  }
  function fallback(){
    model=null;
    canvas.hidden=true;
    dialog.classList.add('unavailable');
    alt.src='assets/'+(slot===1?'worker':'crew')+'.webp';alt.hidden=false;
    note.textContent='3D is unavailable here. Open the Blender file below.';
    note.hidden=false;
  }
  async function choose(number){
    const token=++version;
    request?.abort();request=new AbortController();
    points.clear();
    slot=(number+poses.length)%poses.length;
    const {id,title}=poses[slot];
    $('riggerName').textContent='Worker '+id;
    $('riggerStats').textContent=title+' · Frame 2,314';
    alt.hidden=true;canvas.hidden=false;
    note.textContent='Loading mesh…';note.hidden=false;
    dialog.classList.remove('unavailable');
    model=null;
    reset();configure();
    try{
      renderer??=makeRenderer(canvas);
      renderer.clear();
      if(!cache.has(id)){
        const res=await fetch('assets/worker-'+id+'.glb',{signal:request.signal});
        if(!res.ok) throw Error('Model download failed');
        const bytes=await res.arrayBuffer();
        if(token!==version||!dialog.open)return;
        cache.set(id,decode(bytes,id));
      }
      model=cache.get(id);
      renderer.load(model);
      const fmt=value=>value.toLocaleString('en-US');
      $('riggerStats').textContent=fmt(model.faces)+' faces · '+fmt(model.triangles)+' triangles';
      canvas.setAttribute('aria-label','Worker '+id+', '+title+'. Drag or use arrow keys to rotate. Pinch or use plus and minus to zoom. Home resets the view.');
      renderer.draw(model,view);note.hidden=true;
    }catch(err){
      if(token===version&&dialog.open&&err.name!=='AbortError')fallback();
    }
  }

  const position=event=>{
    const r=canvas.getBoundingClientRect();
    return [(event.clientX-r.left)/r.width-.5,(event.clientY-r.top)/r.height-.5];
  };
  canvas.onpointerdown=e=>{
    if(!model||e.button!==0||points.size>=2)return;
    canvas.setPointerCapture(e.pointerId);
    points.set(e.pointerId,position(e));
  };
  canvas.onpointermove=e=>{
    const from=points.get(e.pointerId);
    if(!from)return;
    const to=position(e);
    points.set(e.pointerId,to);
    if(points.size===2){
      const other=Array.from(points.entries()).find(([id])=>id!==e.pointerId)[1];
      const dist=p=>Math.hypot((p[0]-other[0])*canvas.clientWidth,(p[1]-other[1])*canvas.clientHeight);
      const mid=p=>[(p[0]+other[0])/2,(p[1]+other[1])/2];
      const a=mid(from),b=mid(to);
      zoomAt(dist(to)/Math.max(dist(from),1),...a);
      pan(b[0]-a[0],b[1]-a[1]);
    }else if(e.shiftKey){
      pan(to[0]-from[0],to[1]-from[1]);
    }else{
      const size=Math.min(canvas.clientHeight,canvas.clientWidth);
      rotate((to[0]-from[0])*canvas.clientWidth*4/size,(to[1]-from[1])*canvas.clientHeight*3/size);
    }
  };
  canvas.onlostpointercapture=canvas.onpointerup=canvas.onpointercancel=e=>points.delete(e.pointerId);
  canvas.addEventListener('wheel',e=>{
    if(!model)return;
    e.preventDefault();
    const pixels=e.deltaY*(e.deltaMode===1?16:e.deltaMode===2?canvas.clientHeight:1);
    zoomAt(Math.exp(-clamp(pixels,-200,200)*.0025),...position(e));
  },{passive:false});
  canvas.ondblclick=()=>{reset();configure();};
  dialog.addEventListener('keydown',e=>{
    if(e.ctrlKey||e.metaKey||e.altKey||!model)return;
    if(e.key==='ArrowLeft')rotate(-.18,0);
    else if(e.key==='ArrowRight')rotate(.18,0);
    else if(e.key==='ArrowUp')rotate(0,-.14);
    else if(e.key==='ArrowDown')rotate(0,.14);
    else if(e.key==='='||e.key==='+')zoomAt(1.25);
    else if(e.key==='-')zoomAt(.8);
    else if(e.key==='Home'||e.key==='0'){reset();configure();}
    else if(e.key==='w'||e.key==='W')mode(!view.wires);
    else return;
    e.preventDefault();e.stopPropagation();
  });
  canvas.addEventListener('webglcontextlost',e=>{
    e.preventDefault();renderer=null;
    if(dialog.open)fallback();
  });
  canvas.addEventListener('webglcontextrestored',()=>{if(dialog.open)choose(slot);});
  const resize=new ResizeObserver(redraw);
  $('personBack').onclick=()=>choose(slot-1);
  $('personNext').onclick=()=>choose(slot+1);
  $('solid').onclick=()=>mode(false);
  $('wires').onclick=()=>mode(true);
  $('less').onclick=()=>zoomAt(.8,0,-.29);
  $('moreZoom').onclick=()=>zoomAt(1.25,0,-.29);
  $('resetWorker').onclick=()=>{reset();configure();};
  return {
    open(){
      resize.observe(canvas);
      mode(false);choose(1);
    },
    close(){
      version++;request?.abort();points.clear();
      resize.disconnect();
      if(job!==null)cancelAnimationFrame(job);
      job=null;model=null;renderer?.clear();
    }
  };
}
