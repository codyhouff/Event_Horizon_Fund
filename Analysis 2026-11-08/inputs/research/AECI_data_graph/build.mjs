// Run with Node 18+ from any folder. No runtime dependencies or network requests.
import {readFileSync,writeFileSync} from 'node:fs'
import assert from 'node:assert/strict'
import {initial,quarters,historyData,tables,extension,endValue,throughScore,horizon,paperCases,bandKeys,outlookCases,outlookCurve,outlookHit,paperValue,rangesCsv} from './src/analysis.mjs'
import {plot,paperPlot,outlookPlot} from './src/chart.mjs'
const local=path=>new URL(path,import.meta.url)
const read=path=>readFileSync(local(path),'utf8')
const write=(path,content)=>writeFileSync(local(path),content)
// Both input files are plain, unquoted CSV with no commas inside fields.
function readCsv(path){
  const [header,...rows]=read(path).trim().split(/\r?\n/)
  const keys=header.split(',')
  return rows.map(line=>{
    const values=line.split(',')
    assert.equal(values.length,keys.length,'Invalid row: '+line)
    return Object.fromEntries(keys.map((key,i)=>[key,values[i]]))
  })
}
const data={figure:readCsv('data/figure2.csv'),paper:JSON.parse(read('data/anthropic_figure2.json'))}
const {pooled,sensitivity,continuations}=JSON.parse(read('data/forecast_review.json'))
Object.assign(data.paper,{pooled,sensitivity,continuations})
const settings=initial(data.paper), history=historyData(data.figure), rows=quarters(settings)
assert.doesNotMatch(outlookPlot(data.paper).svg,/NaN|undefined|Infinity/)
assert.deepEqual(outlookCases.map(s=>outlookHit(history,300,s.id,data.paper).when),
  ['Jan 2028','Jun 2028','Feb 2029','Jun 2030'])
assert.deepEqual(outlookCases.map(s=>paperValue(outlookCurve(data.paper,s.id),2028)),
  [287.4,250.9,236.2,221.5])
for(const s of outlookCases){
  assert.equal(outlookHit(history,301,s.id,data.paper).when.startsWith('Not'),false)
  const tail=extension(data.paper,s.id,settings.gains)
  assert.deepEqual(tail[0],outlookCurve(data.paper,s.id).at(-1))
  assert.ok(tail.at(-1)[0]===horizon || tail.at(-1)[1]===650)
  assert.equal(endValue(tail),rows.at(-1)[s.id])
  assert.ok(tail.every(([x,v],i)=>!i || (x>tail[i-1][0] && v>tail[i-1][1])))
  const slope=([x0,v0],[x1,v1])=>(v1-v0)/(x1-x0)
  const before=outlookCurve(data.paper,s.id).slice(-2)
  assert.ok(Math.abs(slope(...before)/slope(tail[0],tail[1])-1)<.00002,'Slope mismatch at 300 for '+s.id)
  const clipped=throughScore(tail,450)
  assert.ok(clipped.every(([,v])=>v<=450))
  if(clipped.at(-1)[1]===450){
    assert.equal(clipped.at(-1)[0],outlookHit(history,450,s.id,data.paper).point.x)
  }
  assert.equal(outlookHit(history,301,s.id,data.paper,{[s.id]:0}).when,'Not by 2030')
  assert.ok(rows.every((row,i)=>!i || row[s.id]==='650+' || rows[i-1][s.id]<row[s.id]))
  assert.equal(outlookHit(history,170,s.id,data.paper).when,'Jul 2026')
  const curve=outlookCurve(data.paper,s.id)
  assert.ok(curve.every(([x,v],i)=>v<=300 && (!i || (x>curve[i-1][0] && v>curve[i-1][1]))))
}
for(const s of paperCases){
  const panel=data.paper[s.id]
  for(const key of bandKeys){
    const points=panel[key]
    assert.equal(points.at(-1)[1],300)
    assert.ok(points.every(([t,v],i)=>!i || (t>points[i-1][0] && v>points[i-1][1])))
  }
  const date=panel.median.at(-1)[0]
  assert.equal(Math.floor(date*12),s.id==='constant'?2029*12+1:2028*12)
  for(const row of rows){
    const scores=bandKeys.map(k=>paperValue(panel[k],row.x)).map(v=>v==='300+'?300:v)
    assert.ok(scores.every((v,i)=>v!=null && (!i || v>=scores[i-1])))
  }
}
assert.equal(Object.values(data.paper.uneven).filter(p=>p.at(-1)[0]<2029).length,1)
assert.doesNotMatch(paperPlot(data.paper,1450,true).svg,/NaN|undefined|Infinity/)
const main=history.filter(p=>p.lab==='Anthropic')
assert.equal(main.length,21)
assert.equal(main.filter(p=>p.record).length,18)
assert.equal(main.at(-1).high,186.3)
assert.equal(history.length,34)
assert.equal(rows.length,16)
assert.ok(Object.values(settings.gains).every(gain=>gain===null))
assert.deepEqual(outlookCases.map(s=>rows.at(-1)[s.id]),['650+','650+',420.1,318.3])
assert.deepEqual(outlookCases.map(s=>outlookHit(history,450,s.id,data.paper).when),
  ['Mar 2028','May 2029','Not by 2030','Not by 2030'])
assert.deepEqual(settings.levels.map(l=>l.score),[120,170,195,211.3,220,250,270.7,297.9,300,323,345,375,400,450])
assert.doesNotMatch(tables(history,rows,settings).quarterly,/Combined|Moderate|Linear|300\+/)
for(const view of ['full','focus','zoom','history']){
  const chart=plot(history,rows,{...settings,view},1450,true)
  if(view!=='history'){
    assert.equal(chart.labels.filter(l=>l.series).length,2)
    assert.doesNotMatch(chart.svg,/DEC 2030 AECI/)
    assert.equal(chart.svg.match(/data-exit=/g).length,2)
    if(view==='zoom'){
      assert.deepEqual([chart.y0,chart.y1],[100,450])
      for(const value of ['Mar 2028','May 2029','420.1','318.3'])assert.ok(chart.svg.includes('>'+value+'</text>'))
    }
    for(const s of outlookCases){
      assert.ok(chart.svg.includes('data-forecast="'+s.id+'"'))
      if(view!=='zoom')assert.equal(chart.y1,650)
    }
    for(const level of settings.levels){
      assert.ok(chart.svg.includes('data-level="'+level.id+'"') && chart.svg.includes('>'+level.label+'</text>'))
    }
  }
  assert.doesNotMatch(chart.svg,/NaN|undefined|Infinity/)
  assert.match(chart.svg,/data-fit="history" d="M[\d.,]+( L[\d.,]+){200}"/)
  assert.doesNotMatch(chart.svg,/data-fit="extension"/)
  assert.equal(chart.svg.match(/data-envelope=/g)?.length||0,view==='history'?0:4)
  if(view==='history')assert.equal(chart.svg.match(/data-model=/g).length,main.length)
  chart.labels.forEach((l,i)=>{
    if(i)assert.ok(l.at-chart.labels[i-1].at>=20)
    assert.ok(l.at>=chart.T && l.at<=chart.B)
  })
}
const code=read('src/dashboard.html')
  .replace('/* ANALYSIS */',()=>read('src/analysis.mjs'))
  .replace('/* CHART */',()=>read('src/chart.mjs').replace(/^import .*\n/,''))
  .replace('/* DATA */',()=>JSON.stringify(data).replaceAll('<','\\u003c')+';')
  .replace('/* CONTROLS */',()=>read('src/controls.js'))
write('AECI_2030.html',code)
write('AECI_anthropic_ranges.csv','\ufeff'+rangesCsv(rows,data.paper))
// The historical 100 GW reports read these six columns by name. Keep them at
// the far right of the on-disk files only. No legacy series enters the dashboard.
const seed=readCsv('data/seed.csv')
const names=['Combined','Moderate','Linear']
const quarterly=rows.map((r,i)=>names.map(name=>{
  const id=name.toLowerCase()
  return i<8?Number(seed[i][id]):Number(seed[7][id])+(i-7)*(seed[7][id]-seed[3][id])/4
}))
const archive={
  headers:['Legacy_training_report_only',...names],
  quarterly:quarterly.map(row=>['Archived columns follow',...row]),
  hitHeaders:['Legacy_training_report_only',...names.map(k=>k.toLowerCase()+'_first_month_or_quarter')],
  crossings:(score,observed)=>['Archived columns follow',...names.map((_,j)=>
    observed || rows[quarterly.findIndex(r=>r[j]>=score)]?.quarter || 'Not by 2030')]
}
assert.deepEqual(archive.crossings(300).slice(1),['Q2 2028','Q1 2029','Q2 2030'])
for(const [key,content] of Object.entries(tables(history,rows,settings,archive))){
  write('AECI_'+key+'.csv','\ufeff'+content)
}
console.log('Built standalone dashboard and CSVs. Model and chart checks passed.')
