import {createRequire} from 'node:module'
import {A,out} from './arxiu.mjs'
import fs from 'node:fs'
import os from 'node:os'
const req=createRequire(import.meta.url)
const sharp=req('sharp')
const q='qa/mirada/',load=n=>JSON.parse(fs.readFileSync(q+n+'.json')),shots=load('shots')
sharp.cache({memory:100,items:32});sharp.concurrency(3)
for(const s of shots){
  const input=q+s.key+'-clean.png'
  if(!fs.existsSync(input)||!fs.existsSync(q+s.key+'-clean.json'))continue
  if(fs.existsSync(out+s.mask)&&fs.statSync(out+s.mask).mtimeMs>fs.statSync(input).mtimeMs) continue
  let b=load(s.key+'-clean')
  if(b.camera!==s.camera||b.shot['Animation frame']!==s.frame)throw Error(s.title)
  let x=b.cameraFrame.map(v=>v[0]),y=b.cameraFrame.map(v=>v[1])
  const left=Math.round(Math.min(...x)),top=Math.round(Math.min(...y)),width=Math.round(Math.max(...x))-left,height=Math.round(Math.max(...y))-top
  if(width!==3936||height!==2214||left<0||top<0)throw Error(s.title+', invalid shutter')
  let f=sharp(input).extract({left,top,width,height}).resize(3840,2160,{fit:'fill',kernel:'lanczos3'})
  let quality=97,buf
  do{buf=await f.clone().withIccProfile('srgb').jpeg({quality:quality--,chromaSubsampling:'4:4:4'}).toBuffer()}while(buf.length>4950000)
  fs.writeFileSync(out+s.mask+'.tmp',buf)
  fs.renameSync(out+s.mask+'.tmp',out+s.mask)
  console.log(s.idx,s.title,buf.length,quality+1)
}
