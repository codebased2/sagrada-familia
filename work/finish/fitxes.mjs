import fs from 'node:fs'
import {execFileSync as run} from 'node:child_process'
const base='qa/mirada/'
const ref=JSON.parse(fs.readFileSync(base+'research.json'))
const pick=ref.filter(x=>x.open&&x.i<532)
for(let i=0;i<pick.length;i+=24){
  const tiles=pick.slice(i,i+24).flatMap(r=>['-label',String(r.i)+'   '+r.year,'-define','jpeg:size=540x410',r.file])
  run('magick',['montage','-limit','thread','3','-font','/System/Library/Fonts/Supplemental/Arial.ttf','-pointsize','17','-background','#181818','-fill','white',...tiles,'-tile','6x4','-geometry','215x155+3+6','-quality','90',base+'pick'+i+'.jpg'])
}
