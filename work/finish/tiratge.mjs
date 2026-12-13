import fs from 'node:fs'
import os from 'node:os'
import {execFileSync as run} from 'node:child_process'
import {createRequire} from 'node:module'
import {A,out} from './arxiu.mjs'
const require=createRequire(import.meta.url)
const sharp=require('sharp')
sharp.concurrency(3);sharp.cache({memory:128,files:32,items:30})
const q='qa/mirada/',save=(x,f)=>fs.writeFileSync(f,JSON.stringify(x,null,1))
const years=x=>x.i===531?0:+(x.year.match(/\d{4}/)?.[0]||9999)
const order=(a,b)=>years(a)-years(b)||a.i-b.i
function special(ref){
 const src=ref.file, tmp=q+'doc'+ref.i
 if(src.endsWith('.mp4')){
    const at={273:642,498:11,525:56}[ref.i]
    run('ffmpeg',['-y','-v','error','-threads','2','-ss',String(at),'-i',src,'-frames:v','1','-q:v','1',tmp+'.jpg'])
    ref.excerpt='Frame at '+Math.floor(at/60)+':'+String(at%60).padStart(2,'0')
    return tmp+'.jpg'
 }else if(src.endsWith('.pdf')){
    const p={433:2,434:2,435:2,436:4,522:1}[ref.i]
    run('pdftoppm',['-singlefile','-f',String(p),'-l',String(p),'-scale-to','1024','-jpeg','-jpegopt','quality=93',src,tmp])
    ref.excerpt='PDF page '+p
    return tmp+'.jpg'
 }
 return src
}
const groups=[['historic','04 Archive/03 - Historical contact sheet',A.slice(0,532).filter(r=>r.open),3840,2160,9,92],
['open','04 Archive/04 - Plans to present day',A.filter(r=>r.open).sort(order),3840,2160,7,92],
['archive','05 Study sheets/01 - Historical archive - 532 records',A.slice(0,532),7680,4800,6,89],
['modern','05 Study sheets/02 - Modern photography - 137 records',A.slice(532).sort(order),4320,2700,6,91],
['complete','05 Study sheets/03 - Complete reference wall - 669 records',[...A].sort(order),8192,5120,5,90]]
const extra=JSON.parse(fs.readFileSync(q+'pedra.json'))
groups.push(['nativity','05 Study sheets/04 - Nativity facade - 131 references',extra.slice(0,131),4096,2560,6,89],
['surfaces','05 Study sheets/05 - Stone detail - 16 source photographs',extra.slice(0,16),3150,2900,9,92],
['survey','05 Study sheets/06 - LiDAR - 15 study drawings',extra.slice(131),4320,2880,9,93])
const jobs=process.argv.length>2?groups.filter(x=>process.argv.includes(x[0])):groups
for(let r of new Set(jobs.flatMap(job=>job[2]))){
 r.use=special(r)
 const info=await sharp(r.use,{limitInputPixels:false}).metadata()
 const [a,b]=(info.orientation||1)>4?[info.height,info.width]:[info.width,info.height]
 r.ratio=a/b
}
const padding='#171719'
for(const [code,title,refs,w,h,gap,quality] of jobs){
 const total=refs.reduce((a,i)=>a+i.ratio,0)
 const n=Math.round(Math.sqrt(h*total/w))
 let acc=0,row=0,rows=Array.from({length:n},()=>[])
 for(const r of refs){
   if(row<n-1 && acc+r.ratio/2>=(row+1)*total/n)row++
   rows[row].push(r);acc+=r.ratio
 }
 const heights=rows.map(row=>(w-gap*(row.length+1))/row.reduce((a,r)=>a+r.ratio,0))
 const k=(h-gap*(n+1))/heights.reduce((a,b)=>a+b,0)
 let y=gap,dy=gap,rect=[],bands=[]
 for(let j=0;j<n;j++){
   const items=rows[j],strip=[]
   const h0=heights[j]
   let hh=Math.round(dy+k*h0)-y,dx=gap,x=gap
   for(let a=0;a<items.length;a++){
     const r=items[a]
     const ww=Math.round(dx+h0*r.ratio)-x
     if(ww<=0||hh<=0)throw Error('bad dimension')
     const part=await sharp(r.use,{limitInputPixels:false}).rotate().resize({width:ww,height:hh,fit:'cover',position:'centre'}).removeAlpha().png({compressionLevel:1}).toBuffer()
     strip.push({input:part,left:x,top:0})
     rect.push({i:r.i,year:r.year,id:r.id,extra:r.excerpt||'',row:j+1,column:a+1,x,y,w:ww,h:hh})
     x+=ww+gap;dx+=h0*r.ratio+gap
   }
   if(x!==w)throw Error('width '+x)
   const line=await sharp({create:{width:w,height:hh,channels:3,background:padding}}).composite(strip).png({compressionLevel:2}).toBuffer()
   bands.push({input:line,left:0,top:y})
   dy+=h0*k+gap;y+=hh+gap
 }
 if(y!==h||rect.length!==refs.length)throw Error('wrong size')
 const file=out+title+'.jpg'
 const report=await sharp({create:{width:w,height:h,channels:3,background:padding}}).composite(bands).withIccProfile('srgb').jpeg({quality,chromaSubsampling:'4:4:4'}).toFile(file)
 save({w,h,title,file,rect},q+code+'.json')
 console.log(title,rect.length,n,report.size)
}
