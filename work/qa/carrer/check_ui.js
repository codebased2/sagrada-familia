const fs=require('node:fs');
const assert=require('node:assert/strict');
const html=fs.readFileSync('maps/index.html','utf8');
const script=html.split('<script>')[1].split('</script>')[0];
const ids=Array.from(html.matchAll(/ id="([^"]+)"/g)).map(r=>r[1]);
const els=Object.fromEntries(ids.map(id=>[id,{id,style:{},items:[],add(v){this.items.push(v)},setPointerCapture(){},getBoundingClientRect(){return {left:20,top:70,width:1290,height:630}}}]));
const d={getElementById:id=>els[id]};
function Option(name,id){this.name=name;this.value=String(id)}
new Function('document','Option',script)(d,Option);
assert.equal(els.a.items.length,9);assert.equal(els.b.items.length,9);
assert.equal(els.left.src,'ICGC1970-1977-site.jpg');
assert.equal(els.right.src,'ICGC1983-1989-site.jpg');
els.school.onclick();
assert.equal(els.left.src,'ICGC2000-2003-site.jpg');assert.equal(els.right.src,'ICGC2004-2005-site.jpg');
els.reverse.onclick();
assert.equal(els.left.src,'ICGC2004-2005-site.jpg');
els.parks.onclick();
assert.equal(els.left.src,'ICGC1970-1977-site.jpg');
els.picture.onpointerdown({pointerId:1,clientX:665,clientY:385});
assert.equal(els.readout.textContent,'X 0 m · Y 0 m');assert.equal(els.divider.style.left,'50%');
els.picture.onpointermove({buttons:1,clientX:1310,clientY:70});
assert.equal(els.readout.textContent,'X 215 m · Y 105 m');
assert.equal(els.right.style.clipPath,'inset(0 0 0 100%)');
els.swipe.oninput({currentTarget:{value:33}});
assert.equal(els.divider.style.left,'33%');
for(let i=0;i<9;i++){els.a.value=i;els.a.onchange();assert(fs.existsSync('maps/'+els.left.src));assert(fs.existsSync('maps/'+els.left.src.replace('-site','')))}
console.log('Viewer logic, image links, nine date options, presets, slider, pointer and project coordinate conversion verified in a simulated DOM.');
