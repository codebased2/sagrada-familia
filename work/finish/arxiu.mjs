/** Layouts for unaltered historical scans. Each rectangle uses its own aspect-preserving fit. */
import fs from 'node:fs'
import {execFileSync as run} from 'node:child_process'
import os from 'node:os'
import path from 'node:path'
const work='qa/mirada/'
export const out='../outputs/Stills/'
export const A=JSON.parse(fs.readFileSync(work+'research.json'))
const srgb='/System/Library/ColorSync/Profiles/sRGB Profile.icc'
const src=s=>typeof s==='number'?A[s].file:s
const magick=(...args)=>run('/opt/homebrew/bin/magick',['-limit','thread','3','-limit','memory','1400MiB',...args.map(String)],{stdio:['ignore','inherit','inherit']})
export function sheet(name,w,h,places,paper='#efe7d6',score=94,openOnly=true){
  const command=['-size',w+'x'+h,'xc:'+paper]
  for(const [i,x,y,wi,he,anchor='Center'] of places){
    if(openOnly && typeof i==='number' && !A[i].open)throw Error('Study only: '+i)
    let size=wi+'x'+he
    if(x<0||y<0||x+wi>w||y+he>h)throw Error('Bounds: '+i)
    command.push('(','-define','jpeg:size='+wi*2+'x'+he*2,src(i),'-auto-orient','-colorspace','sRGB','-filter','Lanczos','-resize',size+'^','-gravity',anchor,'-extent',size,'+repage',')','-gravity','NorthWest','-geometry','+'+x+'+'+y,'-composite')
  }
  command.push('-strip','-profile',srgb,'-sampling-factor','4:4:4','-quality',score,name)
  magick(...command)
  console.log(name,w,h,fs.statSync(name).size)
}
export const base=[
  [2,0,0,1120,586],
  [0,0,600,668,663],[23,682,600,438,663],
  [55,0,1277,1120,883],
  [192,1134,0,1560,2160],
  [200,2708,0,582,776],[144,3304,0,536,776],
  [210,2708,790,1132,794],
  [250,2708,1598,559,562],[253,3281,1598,559,562,'South']
]
export const album=[
  [0,0,0,739,606],[2,751,0,1171,606],
  [4,0,618,1044,736],[55,1056,618,866,736],
  [192,1934,0,978,1354],[253,2924,0,916,1354,'West'],
  [210,0,1366,1110,794],[324,1122,1366,1122,794],[416,2256,1366,1111,794],[341,3379,1366,461,794]
]
if(process.argv[1]?.endsWith('/arxiu.mjs')){
  sheet(work+'times.jpg',3840,2160,base,'#e8dfd0')
  sheet(work+'journey.jpg',3840,2160,album,'#efe9dd')
}
