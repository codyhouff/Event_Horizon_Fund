// Run node src/technology.mjs to rebuild the separate, undated technology comparison.
import {readFileSync,writeFileSync} from 'node:fs'
import assert from 'node:assert/strict'
import {workload} from './analysis.mjs'
const file=p=>new URL('../'+p,import.meta.url)
const read=p=>readFileSync(file(p),'utf8')
const tiers=[
  [180,'Lower sensitivity endpoint'],
  [195,'Complete a well-defined task to a professional standard.'],
  [220,'Lead a project in one field with available methods.'],
  [250,'Integrate several specialties and resolve unexpected failures.'],
  [275,'Invent and validate a critical missing technique.'],
  [300,'Resolve several interacting research problems.'],
  [325,'Sustain complex feedback over many independent systems or experiments.'],
  [350,'Design a self-maintaining industrial or planetary system.'],
  [375,'Account for extreme physical constraints across a large system.'],
  [400,'Reconcile several speculative physical systems in one design.'],
  [450,'Upper sensitivity endpoint']
]
const items=read('data/technology_benchmarks.tsv').trim().split(/\r?\n/).slice(1).map(line=>{
  const cells=line.split('\t')
  assert.ok(cells.length===5 && cells.every(Boolean),line)
  const [rating,field,name,test,limit]=cells
  if(rating==='NA') return {field,name,test,limit,target:null,lo:null,hi:null}
  const i=tiers.findIndex(([t])=>t===Number(rating))
  assert.ok(i>0 && i<tiers.length-1,line)
  return {field,name,test,limit,target:tiers[i][0],lo:tiers[i-1][0],hi:tiers[i+1][0]}
}).sort((a,b)=>(a.target??Infinity)-(b.target??Infinity))
assert.equal(items.length,new Set(items.map(t=>t.name)).size)
const csvCell=x=>'"'+String(x??'').replaceAll('"','""')+'"'
const table=[['Technology','Field','Illustrative_AECI','One_tier_lower','One_tier_higher','Research_test','Limitation','Basis'],
  ...items.map(t=>[t.name,t.field,t.target,t.lo,t.hi,t.test,t.limit,
    t.target?'Subjective research lead scenario. Neighboring tiers show sensitivity, not confidence limits.':'Unscored. No defensible mapping.'])]
const csv=table.map(row=>row.map(csvCell).join(',')).join('\r\n')+'\r\n'
const scale=[1,100,10000,1000000].map(years=>[years,workload(52*years)])
const payload=JSON.stringify({items,tiers,scale}).replaceAll('<','\\u003c')
const html=read('src/technology.html').replace('/* BENCHMARKS */',()=>payload)
assert.ok(html.includes(payload))
writeFileSync(file('AECI_technology_benchmarks.csv'),'\ufeff'+csv)
writeFileSync(file('AECI_technology_benchmarks.html'),html)
console.log('Rebuilt technology estimates:',items.length,'rows,',items.filter(t=>t.target===null).length,'unscored.')
