import {createRequire} from 'node:module'
import {out} from './arxiu.mjs'
import fs from 'node:fs'
import os from 'node:os'
const req=createRequire(import.meta.url)
const sharp=req('sharp')
const q='qa/mirada/',shots=JSON.parse(fs.readFileSync(q+'shots.json','utf8')),folder=out+'07 Pairs/',joined=out+'08 Paired images/'
sharp.cache({memory:128,items:32});sharp.concurrency(4)
for(let d of [folder,joined])fs.mkdirSync(d,{recursive:true})
const copy=(p,s)=>{if(!fs.existsSync(s))fs.copyFileSync(p,s,fs.constants.COPYFILE_FICLONE)}
for(const s of shots){
 s.a=s.idx+'A - '+s.title+' - Film.jpg'
 s.b=s.idx+'B - '+s.title+' - Blender.jpg'
 s.t=s.idx+' - '+s.title+'.jpg'
 copy(out+s.final,folder+s.a);copy(out+s.blender,folder+s.b)
}
fs.writeFileSync(q+'all-pairs.json',JSON.stringify(shots,null,1))
const thumbs=[],landscape=[]
for(const [n,s] of shots.entries()){
 const filename=joined+s.t
 const w=3200,h1=1800,h2=1728,g=8
 const raw=async(f,wd,ht)=>({input:await sharp(f).resize(wd,ht,{fit:'contain',background:'#131314'}).removeAlpha().raw().toBuffer(),raw:{width:wd,height:ht,channels:3}})
 if(!fs.existsSync(filename)){
 const top=await raw(out+s.final,w,h1)
 const bottom=await raw(q+s.key+'-cam.png',w,h2)
 const doc=sharp({create:{width:w,height:h1+h2+g,channels:3,background:'#151616'}}).composite([{...top,top:0,left:0},{...bottom,top:h1+g,left:0}])
 let buf,quality=95
 do buf=await doc.clone().withIccProfile('srgb').jpeg({quality:quality--,chromaSubsampling:'4:4:4'}).toBuffer();while(buf.length>4930000&&quality>84)
 fs.writeFileSync(filename,buf)
 console.log(s.idx,quality+1,buf.length)
 }
 const thumb=await raw(filename,768,849)
 thumbs.push({...thumb,left:(n%3)*780,top:Math.floor(n/3)*861})
 const a=await raw(out+s.final,640,360),b=await raw(folder+s.b,640,360)
 const tx=(n%2)*1312,ty=Math.floor(n/2)*384
 landscape.push({...a,left:tx,top:ty},{...b,left:tx+644,top:ty})
}
for(const [label,imgs,w,h] of [['All pairs',thumbs,2328,3432],['Overview',landscape,2596,2280]]){
 const doc=sharp({create:{width:w,height:h,channels:3,background:'#101111'}}).composite(imgs)
 await doc.clone().withIccProfile('srgb').jpeg({quality:94,chromaSubsampling:'4:4:4'}).toFile(q+label+'.jpg')
 await sharp(q+label+'.jpg').resize(1260).jpeg({quality:90,chromaSubsampling:'4:4:4'}).toFile(q+label+' small.jpg')
}
copy(q+'Overview.jpg',out+'All 12 pairs.jpg')
copy('../outputs/Credits.html',out+'Film credits.html')

