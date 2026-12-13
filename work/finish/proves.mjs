import fs from 'node:fs'
import os from 'node:os'
import {createRequire} from 'node:module'
import {A,base,out} from './arxiu.mjs'
import {folio} from './album.mjs'
const req=createRequire(import.meta.url)
const sharp=req('sharp')
const q='qa/mirada/',load=n=>JSON.parse(fs.readFileSync(q+n+'.json')),shots=load('shots'),html=o=>JSON.stringify(o).replace(/</g,'\\u003c')
const template=x=>fs.readFileSync('finish/'+x+'-base.html','utf8')
const emit=(x,text)=>fs.writeFileSync(out+x+'.html',text)
for (let s of shots) {
  let thumb=await sharp(out+s.final).resize(256,144).jpeg({quality:83}).toBuffer()
  s.thumb='data:image/jpeg;base64,'+thumb.toString('base64')
}
emit('Compare',template('compare').replace('__SHOTS__',()=>html(shots)))
function make(name,file,w,h,list){return {name,file:'04 Archive/'+file+'.jpg',w,h,rect:list.map(([i,x,y,w,h])=>({i,x,y,w,h}))}}
const entries=[
 make('Early years','01 - From the crypt to the bell towers',3840,2160,base),
 make('1882–2026','02 - From plans to the present - portrait',2880,3600,folio),
 ...['historic','open','archive','modern','complete','nativity','surfaces','survey'].map((k,j)=>{let x=load(k);return {...x,name:['Historical · 84','Plans to today · 132','History · 532','Modern · 137','History + modern · 669','Nativity · 131','Surface detail · 16','Survey · 15'][j],file:x.title+'.jpg',private:j>=2}})
]
const rec=A.concat(load('pedra')).map(r=>({year:r.year,name:r.title,author:r.author,catalog:r.id,url:r.source_url,terms:r.license,notes:r.notes}))
const escapeCSV=x=>'"'+(''+x).replace(/"/g,'""')+'"'
function publish(file,l){const items=[['Sheet','Position from top left','Row','Column','ID','Date','Title','Photographer or source','Catalogue terms','Original record','Excerpt','Notes']]
for(let e of l)for(let [j,t] of e.rect.entries()){let r=rec[t.i];items.push([e.name,j+1,t.row||'',t.column||'',r.catalog,r.year,r.name,r.author,r.terms,r.url,t.extra||'',r.notes])}
fs.writeFileSync(out+file,'\uFEFF'+items.map(row=>row.map(escapeCSV).join(',')).join('\r\n')+'\r\n')}
publish('04 Archive/Source credits.csv',entries.slice(0,4))
publish('05 Study sheets/Source credits.csv',entries.slice(4))
if(fs.existsSync('finish/source-base.html'))emit('Sources',template('source').replace('__DATA__',()=>html({entries,rec})))
console.log('Sheets',entries.map(e=>[e.name,e.rect.length]),'shots',shots.length)

