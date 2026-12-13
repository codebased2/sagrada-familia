import {createRequire} from 'node:module'
import {execFileSync as run} from 'node:child_process'
import {A,out} from './arxiu.mjs'
import fs from 'node:fs'
import os from 'node:os'
import path from 'node:path'
const req=createRequire(import.meta.url)
const sharp=req('sharp')
const q='qa/mirada/'
const c=[
['DH14.214','Barcelona at night','A vision of completion'],
['DE13.108','Fire over the pond','The 2026 celebration'],
['DD09.130','The nave','The dedication'],
['DD09.7','Looking up','Above the crossing'],
['DH14.320','First light','A vision of completion'],
['DA03.105','The apse','Fields beyond the Eixample'],
['DR04.119','Timber and stone','The Nativity façade'],
['DT05.189','The bell towers','Barcelona grows around the works'],
['DG06.12','The workshop','A model on the drafting table'],
['DN08.265','Open to the sky','Building the vaults'],
['DS11.186','The star','The tower of the Virgin Mary'],
['DX13.158','The last lift','The cross on the central tower']
]
const write=async(pipeline,file,qual=96,limit=4950000)=>{
 let buf
 do buf=await pipeline.clone().withIccProfile('srgb').jpeg({quality:qual--,chromaSubsampling:'4:4:4',optimiseCoding:true}).toBuffer()
 while(qual>79&&buf.length>limit)
 fs.writeFileSync(file,buf)
 return buf.length
}
const copy=(a,b)=>fs.copyFileSync(a,b,fs.constants.COPYFILE_FICLONE)
sharp.concurrency(4);sharp.cache({memory:100,items:32})
const assets=[]
for(let j=0;j<c.length;j++){
 const [key,title,desc]=c[j],s=q+key,idx=String(j+1).padStart(2,'0'),name=idx+' - '+title+'.jpg'
 const dest='02 Film/'+name, blender='03 Blender/'+name,mask='06 Camera views/'+name
 fs.mkdirSync(out+'06 Camera views',{recursive:true})
 const meta=JSON.parse(fs.readFileSync(s+'-cam.json'))
 const align=JSON.parse(fs.readFileSync(s+'-cam-plate.json'))
 const box=align.cameraFrame
 const x=box.map(r=>r[0]),y=box.map(r=>r[1])
 const left=Math.round(Math.min(...x)),top=Math.round(Math.min(...y)),width=Math.round(Math.max(...x))-left,height=Math.round(Math.max(...y))-top
 if(left<0 || top<0 || width<3840 || height<2160 || Math.abs(width/height-16/9)>.002)throw Error('camera frame')
 if(JSON.stringify(meta.shot)!=JSON.stringify(align.shot)||Math.max(...meta.cameraFrame.flat().map((v,i)=>Math.abs(v-box.flat()[i])))>1)throw Error('alignment')
 if(!fs.existsSync(out+dest))copy(s+'.jpg',out+dest)
 if(!fs.existsSync(out+blender))await write(sharp(s+'-cam.png'),out+blender)
 if(!fs.existsSync(out+mask))await write(sharp(s+'-cam-plate.png').extract({left,top,width,height}).resize(3840,2160,{fit:'fill',kernel:'lanczos3'}),out+mask,96)
 const sizes=[dest,blender,mask].map(v=>fs.statSync(out+v).size)
 const {shot:r,meshStats:stats,camera}=meta
 console.log(idx,key,name,sizes.join(' / '),left,top,width,height)
 assets.push({idx,key,title,desc,final:dest,blender,mask,time:r['MM SS FF'],year:r.Calendar==='Interpretation'?'Epilogue':r.Calendar,scene:r.Scene,edit:r['Edit frame'],frame:r['Animation frame'],camera,tris:stats.match(/Tris:([0-9,]+)/)[1],verts:stats.match(/Verts:([0-9,]+)/)[1],faces:stats.match(/Faces:([0-9,]+)/)[1]})
}
fs.writeFileSync(q+'shots.json',JSON.stringify(assets,null,1))
for (let [v,dest] of [[assets[0].final,'01 - Night.jpg'],[assets[0].blender,'02 - Blender.jpg'],[assets[3].final,'03 - Vaults.jpg'],['04 Archive/01 - From the crypt to the bell towers.jpg','04 - Archive.jpg']]) {
 const to=out+'01 Post/'+dest
 if(!fs.existsSync(to))copy(out+v,to)
}
