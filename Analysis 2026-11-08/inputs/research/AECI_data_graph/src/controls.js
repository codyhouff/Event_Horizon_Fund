const $=selector=>document.querySelector(selector)
const all=selector=>[...document.querySelectorAll(selector)]
const observations=historyData(data.figure)
const anthropic=observations.filter(p=>p.lab==='Anthropic')
let settings=initial(data.paper),rows,chart
const chartEl=$('#chart')
const paperEl=$('#paperGraph')
for(const a of all('[data-source]')) {
  a.href=a.dataset.source==='figure'?sources.paper+'#page=5':sources[a.dataset.source]
  a.target='_blank'
  a.rel='noopener'
}
$('#latest').textContent=anthropic.at(-1).score
$('#released').textContent=Math.max(...anthropic.filter(p=>p.group!=='Internal').map(p=>p.score))
$('#rawHistory tbody').innerHTML=anthropic.map(p=>`<tr><td>${prettyMonth(p.month)}</td><td>${xml(p.name)}${p.note?' *':''}</td><td>${p.group}</td><td><b>${p.score.toFixed(1)}</b></td><td>${p.high.toFixed(1)}</td><td>${p.basis}${p.note?' · early version':''}</td></tr>`).join('')

function weightCheck(){
  const weight=$('#risingWeight')
  const [share,year]=data.paper.sensitivity.find(([p])=>p===Number(weight.value))
  weight.setAttribute('aria-valuetext',share+' percent')
  $('#weightResult').textContent=share+'% rising  ·  '+(100-share)+'% constant  →  300 AECI in '+monthAt(year)
}
$('#risingWeight').oninput=weightCheck
function setup(){
  $('#risingWeight').value=50
  weightCheck()
  $('#switches').innerHTML=[...outlookCases,{id:'openai',label:'OpenAI',color:'#b07c00'}].map(s=>
    `<label class="check" style="--c:${s.color};color:${s.color}"><input type="checkbox" data-path="${s.id}" ${settings.visible[s.id]?'checked':''}>${s.label}</label>`).join('')+
    '<label class="check"><input type="checkbox" id="names" checked>Model names</label>'
  $('#levels tbody').innerHTML=settings.levels.map(l=>`<tr id="ref-${l.id}">
    <td><label class="check" style="--c:${levelColors[l.group]};color:${levelColors[l.group]}"><input type="checkbox" data-level-id="${l.id}" checked>${l.label}</label></td>
    <td class="small">${l.people?`<input type="number" data-people="${l.id}" aria-label="${l.label} headcount" min="1" max="10000000000" class="number people" value="${l.people}"> people <small class="basis"></small>`:'Assumption'}</td>
    <td><input type="number" aria-label="${l.label} AECI" data-score="${l.id}" class="number" min="0" max="1500" step="0.1" value="${l.score}"></td>
    ${outlookCases.map(s=>`<td class="cross-${s.id}"></td>`).join('')}</tr>`).join('')
  $('#weeks').value=settings.weeks
  $('#annual tbody').innerHTML=outlookCases.map(s=>`<tr id="annual-${s.id}"><td style="color:${s.color}"><b>${s.label}</b></td>
    <td class="y27"></td><td class="y28"></td>
    <td><input class="number" data-gain="${s.id}" aria-label="${s.label} annual gain" type="number" min="0" max="500" step="0.1" placeholder="Auto" value="${settings.gains[s.id]??''}"></td>
    <td class="y29"></td><td class="y30"></td></tr>`).join('')
  refresh()
}
function refresh(){
  rows=quarters(settings)
  $('#outlook').innerHTML=outlookPlot(data.paper,settings.gains).svg
  for(const l of settings.levels){
    const tr=$('#ref-'+l.id)
    if(l.people) tr.querySelector('.basis').textContent=l.manual?'· override':''
    for(const s of outlookCases){
      const {id}=s
      const c=outlookHit(anthropic,l.score,id,data.paper,settings.gains)
      const cell=tr.querySelector('.cross-'+id)
      cell.classList.toggle('observed',!!c.name || !c.point)
      cell.title=c.name?c.name+' · '+c.point.score:c.basis
      cell.textContent=c.when
    }
  }
  $('#lines').textContent=settings.levels.some(l=>l.show)?'Hide lines':'Show lines'
  const scoreCell=(r,id)=>r[id]+(r.extended.includes(id)?' *':'')
  for(const {id} of outlookCases){
    for(let j=0;j<4;j++)$('#annual-'+id+' .y'+(27+j)).textContent=scoreCell(rows[4*j+3],id)
  }
  $('#quarterTable tbody').innerHTML=rows.map(r=>`<tr><td>${r.end}</td>${outlookCases.map(s=>`<td>${scoreCell(r,s.id)}</td>`).join('')}</tr>`).join('')
  draw()
}
function draw(){
  chart=plot(observations,rows,settings,chartEl.clientWidth)
  $('#bands').hidden=settings.view==='history'
  $('#bandNote').hidden=settings.view==='history'||!Object.values(settings.bands).some(Boolean)
  for(const el of all('[data-band]')){
    el.checked=settings.bands[el.dataset.band] && settings.visible[el.dataset.band]
    el.disabled=!settings.visible[el.dataset.band]
  }
  chartEl.innerHTML=chart.svg+'<div id="guide"></div><div id="tip" role="tooltip"></div>'
  for(const button of all('[data-view]')) button.setAttribute('aria-pressed',button.dataset.view===settings.view)
  for(const input of all('[data-path]')) input.disabled=settings.view==='history' && input.dataset.path!=='openai'
  $('#oaiKey').style.display=settings.visible.openai?'inline-flex':'none'
  const tips={zoom:'Arrows show when each path exceeds 450. Use Full range to see up to 650.',history:'Dates use internal releases except Claude 2.',focus:'Dashed lines show extrapolations above 300.',full:'History shows all 21 models.'}
  $('#hint').textContent=(chartEl.clientWidth>$('#plotArea').clientWidth?'Scroll across the graph. ':'')+'Hover or tap to inspect. '+tips[settings.view]
}
function updateLevel(l){
  l.score=workload(l.people,settings.weeks,l.whole)
  l.manual=false
  $('input[data-score="'+l.id+'"]').value=l.score
}
function updateInputs(el,restore=false){
  if(el.type!=='number')return
  const {score,people,gain}=el.dataset
  const l=settings.levels.find(l=>l.id===(score||people))
  if(gain && el.validity.valid && el.value===''){
    settings.gains[gain]=null
    refresh()
    return
  }
  if(!el.validity.valid || el.value===''){
    if(restore)el.value=score?l.score:people?l.people:gain?(settings.gains[gain]??''):settings.weeks
    return
  }
  const n=el.valueAsNumber
  if(score){l.score=n;l.manual=true}
  if(people){l.people=n;updateLevel(l)}
  if(gain)settings.gains[gain]=n
  if(el.id==='weeks'){
    settings.weeks=n
    settings.levels.filter(l=>l.people&&!l.manual).forEach(updateLevel)
  }
  refresh()
}
document.addEventListener('input',e=>{
  const el=e.target
  if(el.dataset.path){settings.visible[el.dataset.path]=el.checked;draw()}
  if(el.dataset.band){settings.bands[el.dataset.band]=el.checked;draw()}
  if(el.id==='names'){settings.names=el.checked;draw()}
  if(el.dataset.levelId){
    settings.levels.find(l=>l.id===el.dataset.levelId).show=el.checked
    refresh()
  }
  updateInputs(el)
})
document.addEventListener('focusout',e=>updateInputs(e.target,true))
$('#reset').onclick=()=>{settings=initial(data.paper);setup()}
$('#recalc').onclick=()=>{settings.levels.filter(l=>l.people).forEach(updateLevel);refresh()}
$('#lines').onclick=()=>{
  const show=!settings.levels.some(l=>l.show)
  settings.levels.forEach(l=>l.show=show)
  for(const el of all('[data-level-id]')) el.checked=show
  refresh()
}
for(const b of all('[data-view]')) b.onclick=()=>{settings.view=b.dataset.view;draw()}
chartEl.addEventListener('click',e=>{
  const id=e.target.closest('[data-ref]')?.dataset.ref
  const el=id && $('input[data-score="'+id+'"]')
  if(el){el.focus();el.select()}
})
function hideTip(){
  $('#tip').style.display='none'
  $('#guide').style.display='none'
}
function bandTooltip(t,selected=paperCases.filter(s=>settings.bands[s.id] && settings.visible[s.id])){
  return selected.map(s=>{
    const [lo,q1,mid,q3,hi]=bandKeys.map(k=>paperValue(data.paper[s.id][k],t))
    if(lo===null)return ''
    const interval=(a,b)=>a===b?a:a+' – '+b
    const color=s.id==='constant'?'#ffae7d':'#8ecbff'
    return `<p class="paperTitle" style="color:${color}">${s.short} · median<b>${mid}</b></p>`+
      (lo==='300+'?'':`<p>Middle 50%<b>${interval(q1,q3)}</b></p><p>All cases<b>${interval(lo,hi)}</b></p>`)
  }).join('')
}
function inspect(event){
  const rect=chartEl.getBoundingClientRect()
  const X=event.clientX-rect.left,Y=event.clientY-rect.top
  const {L,R,T,B,x,x0,x1,seen}=chart
  if(X<L-5||X>R+7||Y<T-9||Y>B+8)return hideTip()
  const time=x0+(X-L)/(R-L)*(x1-x0)
  const distance=p=>Math.abs(p.x-time)
  const nearest=list=>list.reduce((a,b)=>distance(a)<distance(b)?a:b)
  const model=anthropic[event.target?.dataset?.model]
  const past=model??nearest(seen),next=nearest(rows)
  const historical=model||settings.view==='history'||distance(past)<=distance(next)
  const ref=historical?past:next
  let items,title,note,extra=''
  if(historical){
    title=prettyMonth(past.month)
    items=(model?[model]:seen.filter(p=>p.month===past.month)).map(p=>[p.name,p.score.toFixed(1)])
    note=past.lab==='OpenAI'?'OpenAI · public settings':past.basis+(past.note?' · '+past.note:'')
  }else{
    title=next.quarter+' · '+next.end
    items=outlookCases.filter(s=>settings.visible[s.id]).map(s=>[s.label,next[s.id]+(next.extended.includes(s.id)?' *':'')])
    extra=bandTooltip(next.x)
    if(!items.length && !extra)return hideTip()
    note=(next.extended.some(id=>settings.visible[id])?'* Extrapolated above 300. ':'')+(extra?'Figure 2 ranges stop at 300.':'')
  }
  const tip=$('#tip'),guide=$('#guide')
  tip.innerHTML=`<strong>${title}</strong>`+items.map(([a,v])=>`<p>${xml(a)}<b>${v}</b></p>`).join('')+extra+`<span>${xml(note)}</span>`
  const gx=x(ref.x)
  Object.assign(guide.style,{display:'block',top:T+'px',height:(B-T)+'px',left:gx+'px'})
  tip.style.display='block'
  const w=tip.offsetWidth,h=tip.offsetHeight
  const panel=$('#plotArea'),min=panel.scrollLeft+4,max=min+panel.clientWidth-30
  const pos=gx+w+19>max?gx-w-17:gx+17
  tip.style.left=Math.max(min,Math.min(max-w,pos))+'px'
  tip.style.top=Math.min(B-h,Math.max(T,Y-h/2))+'px'
}
chartEl.addEventListener('pointermove',inspect)
chartEl.addEventListener('pointerdown',inspect)
chartEl.addEventListener('pointerleave',e=>{if(e.pointerType==='mouse')hideTip()})
document.addEventListener('pointerdown',e=>{if(!chartEl.contains(e.target))hideTip()})

function saveFile(blob,name){
  const link=document.createElement('a')
  link.href=URL.createObjectURL(blob)
  link.download='AECI_'+name
  link.click()
  setTimeout(()=>URL.revokeObjectURL(link.href),10000)
}
for(const button of all('[data-csv]')) button.onclick=()=>{
  const key=button.dataset.csv
  saveFile(new Blob(['\ufeff',tables(observations,rows,settings)[key]],{type:'text/csv;charset=utf-8'}),key+'.csv')
}
async function exportPNG(asURL=false,comparison=false,scale=2){
  const graphic=comparison==='outlook'?outlookPlot(data.paper,settings.gains):comparison?paperPlot(data.paper,1450,true):plot(observations,rows,settings,1450,true)
  const img=new Image()
  img.src=URL.createObjectURL(new Blob([graphic.svg],{type:'image/svg+xml;charset=utf-8'}))
  try{
    await img.decode()
    const canvas=document.createElement('canvas')
    canvas.width=graphic.W*scale; canvas.height=graphic.H*scale
    canvas.getContext('2d').drawImage(img,0,0,canvas.width,canvas.height)
    if(asURL)return canvas.toDataURL('image/png')
    return await new Promise(resolve=>canvas.toBlob(resolve,'image/png'))
  }finally{ URL.revokeObjectURL(img.src) }
}
$('#outlookSave').onclick=async()=>{
  try{saveFile(await exportPNG(false,'outlook'),'outlook.png')}
  catch(e){console.error(e);alert('Unable to export the outlook. Try Chrome or Edge.')}
}
$('#save').onclick=async()=>{
  try{saveFile(await exportPNG(),'2030_'+settings.view+'.png')}
  catch(e){console.error(e);alert('PNG export failed. Try opening the HTML in Chrome or Edge.')}
}
$('#paperCsv').onclick=()=>saveFile(new Blob(['\ufeff',rangesCsv(rows,data.paper)],{type:'text/csv;charset=utf-8'}),'anthropic_ranges.csv')
$('#paperSave').onclick=async()=>{
  try{saveFile(await exportPNG(false,true),'anthropic_ranges.png')}
  catch(e){console.error(e);alert('Unable to export the comparison. Try Chrome or Edge.')}
}
let comparison
function drawPaper(){
  comparison=paperPlot(data.paper,paperEl.clientWidth)
  paperEl.innerHTML=comparison.svg+'<div id="paperTip" role="tooltip"></div>'+
    comparison.axes.map(()=>'<div class="paperGuide"></div>').join('')
}
function hidePaperTip(){
  $('#paperTip').style.display='none'
  for(const el of all('.paperGuide'))el.style.display='none'
}
function inspectPaper(e){
  const rect=paperEl.getBoundingClientRect(), X=e.clientX-rect.left, Y=e.clientY-rect.top
  const {axes,T,B}=comparison
  const i=axes.findIndex(a=>X>=a.x(data.paper.dots.at(-1)[0]) && X<=a.R)
  if(i<0 || Y<T-5 || Y>B)return hidePaperTip()
  const {x}=axes[i]
  const near=rows.reduce((a,b)=>Math.abs(x(a.x)-X)<Math.abs(x(b.x)-X)?a:b)
  const contents=i<2?bandTooltip(near.x,[paperCases[i]]):unevenCases.map(({id,label})=>
    `<p>${label}<b>${paperValue(data.paper.uneven[id],near.x)}</b></p>`).join('')
  const tip=$('#paperTip')
  tip.innerHTML=`<strong>${near.quarter} · AECI</strong>${contents}<span>${contents.includes('300+')?'300+ reached plot limit':'Approximate · Figure 2'}</span>`
  tip.style.display='block'
  const panel=paperEl.parentElement,left=panel.scrollLeft+5,right=left+panel.clientWidth-12
  const gx=x(near.x), w=tip.offsetWidth
  const pos=gx-w-12>=Math.max(left,axes[i].L-10)?gx-w-12:gx+12
  tip.style.left=Math.max(left,Math.min(right-w,pos))+'px'
  tip.style.top=Math.max(T,Math.min(Y-tip.offsetHeight/2,B-tip.offsetHeight))+'px'
  all('.paperGuide').forEach((el,j)=>Object.assign(el.style,{
    display:'block',top:T+'px',height:(B-T)+'px',left:axes[j].x(near.x)+'px'
  }))
}
paperEl.addEventListener('pointermove',inspectPaper)
paperEl.addEventListener('pointerdown',inspectPaper)
paperEl.addEventListener('pointerleave',e=>{if(e.pointerType==='mouse')hidePaperTip()})
document.addEventListener('pointerdown',e=>{if(!paperEl.contains(e.target))hidePaperTip()})
setup()
drawPaper()
new ResizeObserver(()=>{if(paperEl.clientWidth!==Number(paperEl.firstElementChild.getAttribute('width')))drawPaper()}).observe(paperEl)
new ResizeObserver(()=>{if(chart.W!==chartEl.clientWidth)draw()}).observe(chartEl)
