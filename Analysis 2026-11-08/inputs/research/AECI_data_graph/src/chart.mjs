import {format, hyperbola, defaultGains, extension, throughScore, endValue, forecastLimit, horizon, round1, outlookHit, outlookCases, outlookCurve, monthAt, paperValue, paperCases, unevenCases} from './analysis.mjs'

// No external fonts, images or libraries. The exact same SVG draws the page and image export.
export const levelColors={Human:'#58687d',Milestone:'#704ca1',Workload:'#965236'}
const ink='#152c3b', muted='#526678', rule='#dce4e6'
const released='#1574b5', internal='#de651c', fitColor='#cd3645'
const groupDashes={Human:'2 4',Milestone:'7 5',Workload:'10 4 2 4'}
const num = n => Number(n.toFixed(2))
const xml = v => String(v).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;')
const text = (x,y,s,size=13,color=ink,weight=400,extra='') =>
  `<text x="${num(x)}" y="${num(y)}" font-size="${size}" fill="${color}" font-weight="${weight}" ${extra}>${xml(s)}</text>`
const line = (x,y,X,Y,c=rule,w=1,extra='') =>
  `<path d="M${num(x)},${num(y)} L${num(X)},${num(Y)}" stroke="${c}" stroke-width="${w}" ${extra}/>`
const dot = (x,y,r,fill,stroke='white',w=1.5) =>
  `<circle cx="${num(x)}" cy="${num(y)}" r="${r}" fill="${fill}" stroke="${stroke}" stroke-width="${w}"/>`
const diamond = (x,y,r,color) =>
  `<path d="M${num(x)},${num(y-r)} l${r},${r} -${r},${r} -${r},-${r}Z" fill="${color}" stroke="white" stroke-width="1"/>`
const end='text-anchor="end"', middle='text-anchor="middle"'
const labelStyle='letter-spacing="1.35"'

// The red fit ends at the last historical observation.
function fitPath(x,y,start,stop){
  const points=[]
  for(let i=0;i<=200;i++){
    const year=start+(stop-start)*i/200
    points.push(num(x(year))+','+num(y(hyperbola(year))))
  }
  return `<path data-fit="history" d="M${points.join(' L')}" stroke="${fitColor}" stroke-width="2.7" stroke-linejoin="round" stroke-linecap="round" fill="none"/>`
}

// The two August observations share a date. Route their names to opposite sides of the fit.
function modelNames(main,x,y,R,B,hist,focus){
  const lines=[],names=[]
  const size=hist?12:11.5
  function label(name,dx,dy,caption=name,anchor=middle){
    const i=main.findIndex(p=>p.name===name)
    if(i<0)return
    const p=main[i],X=x(p.x),Y=y(p.score)
    const tx=X+dx,ty=Y+dy
    const destX=anchor===end?tx+5:anchor===middle?tx:tx-5, destY=anchor===middle?ty-Math.sign(dy)*9:ty
    const distance=Math.hypot(destX-X,destY)
    if(distance>9)lines.push(line(X+(destX-X)*7/distance,Y+(destY-Y)*7/distance,destX,destY,'#718695',1))
    const color=p.group==='Internal'?'#a23e0d':ink
    names.push(text(tx,ty+4,caption,size,color,600,anchor+
      ` data-model="${i}" stroke="white" stroke-width="3.8" stroke-linejoin="round" paint-order="stroke"`))
  }
  if(hist){
    label('Claude 2',0,-22)
    label('Claude 3 Opus',-18,-25)
    label('3.5 Sonnet',-17,-32)
    label('3.6 Sonnet',12,25)
    label('3.7 Sonnet',-27,-27)
    label('Opus 4',-10,-36)
    label('Opus 4.1 (no thinking)',10,32)
    label('Sonnet 4.5',-30,-40)
    label('Opus 4.5',-24,-45)
    label('Opus 4.6',-30,-46)
    const upper=['Mythos Preview','Fable 5','Internal model Aug 2026','Fable 5.2','Internal model Sep 2026','Internal model Nov 2026']
    upper.forEach((name,i)=>{
      const p=main.find(p=>p.name===name)
      if(!p)return
      const caption=name.replace('Internal model ','Int. ').replace(' 2026','')
      label(name,x(2026.246)-23-x(p.x),y(168)-20-i*22-y(p.score),caption,end)
    })
    const lower=['Opus 4.7','Opus 4.8','Opus 5','Fable 5.1','Opus 5.5']
    lower.forEach((name,i)=>{
      const p=main.find(p=>p.name===name)
      if(!p)return
      const dx=i<2?[12,38][i]:R-55-x(p.x)
      label(name,dx,y(161)+79-i*22-y(p.score),name,i<2?middle:'text-anchor="start"')
    })
  }else{
    // Stagger callouts to keep the forecast lines and the tightly spaced 2026 points clear.
    label('Claude 2',12,-25)
    label('Claude 3 Opus',-15,-58)
    label('3.5 Sonnet',6,-25)
    label('3.7 Sonnet',-14,-60)
    label('Opus 4',1,-24)
    const cluster=y(168)
    label('Opus 4.5',-31,cluster-68-y(151.8))
    label('Mythos Preview',-4,-42)
    label('Fable 5.2',-22,cluster-79-y(179.4))
    label('Internal model Nov 2026',5,cluster-109-y(186.3),'Int. Nov · 186.3')
    if(B-y(170)>42) label('Opus 5',35,32)
    if(focus && B-y(140)>53){
      label('3.6 Sonnet',5,29)
      label('Opus 4.1 (no thinking)',0,42,'Opus 4.1')
      label('Opus 4.7',-5,61)
    }
  }
  return lines.join('')+names.join('')
}

function pack(labels,top,bottom) {
  const space=Math.min(23,(bottom-top)/Math.max(1,labels.length-1))
  labels.sort((a,b)=>a.y-b.y)
  let start=top
  for(const l of labels) {l.at=Math.max(start,l.y); start=l.at+space}
  let stop=bottom
  for(const l of [...labels].reverse()){l.at=Math.min(stop,l.at); stop=l.at-space}
  // Move each crowded cluster toward the center of its real positions.
  let first=0
  for(let i=0;i<labels.length;i++){
    if(i+1<labels.length && labels[i+1].at-labels[i].at<=space+.01) continue
    const mid=(labels[first].y+labels[i].y)/2, extent=(i-first)*space
    const min=first?labels[first-1].at+space:top
    const start=Math.max(min,Math.min(mid-extent/2,bottom-extent))
    for(let j=first;j<=i;j++) labels[j].at=start+(j-first)*space
    first=i+1
  }
}

// Fill between the two visible paths. The closing edge follows the chart ceiling at 300.
function pathPoints(points,x,y){
  return points.map(([t,v])=>num(x(t))+','+num(y(v))).join(' L')
}
function ribbons(panel,s,x,y,overlay=false){
  const region=(lo,hi,kind,opacity)=>{
    const xy=pathPoints([...panel[lo],...panel[hi].slice().reverse()],x,y)
    return `<path data-envelope="${s.id}-${kind}" d="M${xy}Z" fill="${s.fill}" fill-opacity="${opacity}"/>`
  }
  return region('min','max','all',overlay ? .16 : .18)+region('q25','q75','middle',overlay ? .24 : .30)
}
function trace(points,x,y,color,width,dash=''){
  return `<path d="M${pathPoints(points,x,y)}" stroke="${color}" stroke-width="${width}" fill="none" stroke-linejoin="round" ${dash?'stroke-dasharray="'+dash+'"':''}/>`
}
function rangeKey(start,baseline,selected,overlay){
  let pos=start
  const marks=[]
  for(const s of selected){
    const label=s.short+' elasticity'
    marks.push(line(pos,baseline-4,pos+22,baseline-4,s.color,2.5,overlay?'stroke-dasharray="6 3"':''))
    marks.push(text(pos+29,baseline,label,13,s.color,600))
    pos+=s.id==='constant'?169:150
  }
  for(const [title,opacity] of [['Middle 50%',.45],['All 108 cases',.17]]){
    marks.push(`<rect x="${pos}" y="${baseline-15}" width="19" height="17" rx="3" fill="#405b79" fill-opacity="${opacity}"/>`)
    marks.push(text(pos+26,baseline,title,13,ink,500))
    pos+=130
  }
  return marks.join('')
}

// Side-by-side panels keep the source paper's axes, observations and cases separate from fund scenarios.
export function paperPlot(paper,width=1320,exporting=false){
  const W=Math.max(1110,Math.round(width)), H=exporting?634:498
  const header=exporting?88:0, gap=26, side=24, pw=(W-2*side-2*gap)/3
  const T=header+114,B=header+408, y=v=>B-(v-120)*(B-T)/180
  const elements=[],axes=[]
  const put=el=>elements.push(el)
  const green='#00755d'
  const halo='stroke="white" paint-order="stroke" stroke-width="3" stroke-linejoin="round"'
  if(exporting){
    put(text(26,30,'EVENT HORIZON FUND   /   AI RESEARCH   ·   23 DEC 2026',12,'#146c60',700,labelStyle))
    put(text(25,68,'Anthropic’s paths to 300 AECI',32,ink,700))
  }
  const panels=[...paperCases,{id:'uneven',title:'Uneven progress',color:green,stat:'1 of 3'}]
  panels.forEach((s,i)=>{
    const left=side+(pw+gap)*i,L=left+34,R=left+pw-4
    const x=t=>L+(t-2024)*(R-L)/7
    axes.push({L,R,x})
    const cases=paper[s.id]
    const uneven=s.id==='uneven'
    const c=s.color
    put(text(left+2,header+23,s.title,18,c,700))
    put(text(left+2,header+66,s.stat,30,c,700))
    const offset=left+(uneven?94:80)
    put(text(offset,header+49,uneven?'examples reach 300':'of 108 cases reach 300',13,muted,500))
    put(text(offset,header+67,'by the end of 2028',13,muted,500))
    if(i)put(line(left-gap/2,header+4,left-gap/2,B+34,'#e2e9ea'))
    for(const value of [150,200,250,300]){
      put(line(L,y(value),R,y(value)))
      put(text(L-9,y(value)+4,value,12,muted,500,end))
    }
    put(line(L,T,L,B,'#9aaab3'))
    put(line(L,B,R,B,'#9aaab3'))
    for(let year=2024;year<=2030;year++){
      put(line(x(year),B,x(year),B+5,'#9aaab3'))
      put(text(x(year+.5),B+23,year,12,muted,500,middle))
    }
    if(!uneven)put(ribbons(cases,s,x,y))
    for(const pace of paper.pace)put(trace(pace,x,y,'#808c94',1.5,'2 4'))
    put(line(x(2029),T,x(2029),B,'#596e7a',1.35,'stroke-dasharray="5 5"'))
    put(text(x(2029)-6,B-9,'End 2028',11,muted,600,end+' '+halo))
    if(uneven){
      unevenCases.forEach(({id,label},j)=>{
        const p=cases[id],X=x(p.at(-1)[0])
        put(trace(p,x,y,green,2.45,j===2?'5 3':''))
        const tx=[X-10,X+12,R-1][j],ty=j===2?T+56:T-11
        put(text(tx,ty,label,11.5,green,700,(j===2?end:middle)+' '+halo))
        put(dot(X,T,3.3,green,'white',1))
      })
    }else{
      const X=x(cases.median.at(-1)[0])
      put(trace(cases.median,x,y,c,2.75))
      put(dot(X,T,4,c,'white',1))
      put(text(X,T-11,'Median · '+s.date,13,c,700,middle))
    }
    for(const [t,v] of paper.dots)put(dot(x(t),y(v),4.1,ink,'white',1.1))
  })
  const baseline=B+65
  put(dot(34,baseline-4,4.5,ink))
  put(text(46,baseline,'Claude models',13,ink,500))
  put(line(183,baseline-4,210,baseline-4,ink,2.7))
  put(text(220,baseline,'Median',13,ink,500))
  put(rangeKey(312,baseline,[],false))
  put(line(591,baseline-4,620,baseline-4,'#808c94',1.75,'stroke-dasharray="2 4"'))
  put(text(630,baseline,'2025 pace (lower) and 2026 pace (upper)',13,ink,500))
  put(line(904,baseline-4,931,baseline-4,green,2.65))
  put(text(942,baseline,'Uneven progress',13,ink,500))
  if(exporting){
    put(line(25,H-66,W-25,H-66))
    put(text(25,H-42,'Shading shows the spread of modeled cases without deliberate pacing. The case shares do not measure probabilities.',14,ink,600))
    put(text(25,H-18,'Approximate paths from Jones et al., Recursive Self-Improvement and the Pace of AI Progress, Figure 2, p. 5 (Anthropic, December 2026). The figure stops at 300.',13,muted))
  }
  const svg=`<svg xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Anthropic forecast ranges under constant and rising compute elasticity, and three uneven progress paths" viewBox="0 0 ${W} ${H}" width="${W}" height="${H}" font-family="Segoe UI, Arial, sans-serif"><rect width="100%" height="100%" fill="white"/>${elements.join('')}</svg>`
  return {svg,W,H,axes,T,B}
}

export function plot(history,rows,settings,width=1380,exporting=false) {
  const W=Math.max(1000,Math.round(width)), hist=settings.view==='history', focus=settings.view==='focus', zoom=settings.view==='zoom'
  const H=hist?Math.round(Math.max(540,Math.min(720,W*.465))):zoom?Math.round(Math.max(800,Math.min(925,W*.61))):focus?Math.round(Math.max(1080,Math.min(1240,W*.82))):Math.round(Math.max(690,Math.min(810,W*.55)))
  const L=58,R=W-(hist?263:290),T=hist?44:59,B=H-49
  const main=history.filter(p=>p.lab==='Anthropic'), last=main.at(-1)
  const seen=history.filter(p=>p.lab==='Anthropic'||settings.visible.openai)
  const active=outlookCases.filter(s=>settings.visible[s.id] && !hist)
  const levels=settings.levels.filter(l=>l.show)
  const tails=active.map(s=>extension(settings.paper,s.id,settings.gains))
  const cap=Math.max(300,...levels.map(l=>l.score),...tails.map(c=>c.at(-1)[1]))
  const capped=tails.some(c=>c.at(-1)[0]<horizon)
  const step=hist?10:focus||zoom?25:cap>700?100:cap>400?50:25
  const y1=hist?200:zoom?450:capped && cap===forecastLimit?forecastLimit:Math.ceil((cap+12)/step)*step
  const y0=hist?110:zoom?100:Math.min(100,...levels.map(l=>Math.floor(l.score/25)*25))
  const x0=2023.35,x1=hist?2027:horizon
  const x=v=>L+(v-x0)/(x1-x0)*(R-L)
  const y=v=>B-(v-y0)/(y1-y0)*(B-T)
  const labels=[], layers=[]
  const selected=hist?[]:paperCases.filter(s=>settings.bands[s.id]&&settings.visible[s.id])
  const header=exporting?(hist?78:105):0, footer=exporting?82:0
  const push=v=>layers.push(v)
  const band=(a,b,name,fill,color)=>{
    const left=x(a),right=x(b)
    push(`<rect x="${left}" y="${T}" width="${right-left}" height="${B-T}" fill="${fill}"/>`)
    push(text((left+right)/2,23,name,11,color,700,middle+' '+labelStyle))
  }
  if(hist) band(x0,x1,'MODEL HISTORY   /   JUL 2023 – NOV 2026','#fbfcfd',muted)
  else {
    band(x0,last.x,'MODEL HISTORY','#fbfcfd',muted)
    band(last.x,x1,'FORECAST THROUGH DECEMBER 2030','#f4f9f9','#1a7164')
    push(`<rect x="${x(last.x)}" y="${T}" width="${R-x(last.x)}" height="${y(300)-T}" fill="#f3f5fb"/>`)
  }
  push(text(L-13,23,'AECI',11,muted,700,end))
  push(text(R+33,23,hist?'REFERENCE LINES':'LINES & END VALUES',11,muted,700,labelStyle))
  for(let val=y0;val<=y1;val+=step) {
    push(line(L,y(val),R,y(val),val===y0||val===300?'#a6b4bc':rule))
    push(text(L-13,y(val)+4,val,12,muted,500,end))
  }
  if((y1-y0)%step) push(line(L,T,R,T))
  // Grid lines mark January 1. Center each year on its visible interval, including partial 2023.
  for(let year=Math.floor(x0);year<x1;year++) {
    const start=x(Math.max(year,x0)), stop=x(year+1)
    if(year>=x0) push(line(start,T,start,B,'#dbe4e9',1,'opacity=".7"'))
    push(line(start,B,start,B+5,'#9fb1bb'))
    push(text((start+stop)/2,B+24,year,13,muted,600,middle+' data-year="'+year+'"'))
  }
  push(line(R,B,R,B+5,'#9fb1bb'))
  if(!hist) {
    push(line(x(last.x),T,x(last.x),B,'#9fb5bc',1.25,'stroke-dasharray="4 4"'))
  }
  for(const s of selected)push(ribbons(settings.paper[s.id],s,x,y,true))
  for(const l of levels) {
    if(l.score<y0||l.score>y1) continue
    const c=levelColors[l.group], Y=y(l.score)
    push(line(L,Y,R,Y,c,1.25,`opacity=".72" stroke-dasharray="${groupDashes[l.group]}" data-level="${l.id}"`))
    labels.push({...l,y:Y,color:c})
  }
  push(fitPath(x,y,main[0].x,last.x))
  const scenarioPaths=active
  const exits=[]
  for(const s of scenarioPaths){
    const points=outlookCurve(settings.paper,s.id)
    const tail=extension(settings.paper,s.id,settings.gains)
    const w=s.id==='pooled'?4.1:3.1
    push(`<g data-forecast="${s.id}">`)
    push(trace(points,x,y,s.color,w))
    const visible=throughScore(tail,y1)
    const [exit,exitScore]=visible.at(-1)
    const offscreen=exit<horizon
    push(trace(visible,x,y,s.color,w,'9 5'))
    if(offscreen){
      const X=x(exit),Y=y(exitScore)
      exits.push({X,Y,s,when:monthAt(exit)})
      push(`<path data-exit="${s.id}" d="M${X},${Y-6} l-6,12 h12 Z" fill="${s.color}" stroke="#fff" stroke-width="1"/>`)
    }
    push(dot(x(tail[0][0]),y(300),4.6,s.color))
    for(const row of rows){
      if(row.x>exit)continue
      if(row.x===horizon || (row.x%1===0 && Math.abs(row[s.id]-300)>5))
        push(dot(x(row.x),y(row[s.id]),4.2,'white',s.color,2.1))
    }
    push('</g>')
    if(!offscreen)labels.push({...s,y:y(exitScore),score:round1(exitScore),series:true})
  }
  // Keep close or coincident crossings legible when annual gains are edited.
  exits.sort((a,b)=>a.X-b.X)
  let rightEdge=-Infinity
  for(const {X,Y,s,when} of exits){
    const center=Math.min(X,R-27)
    if(center-32<=rightEdge)continue
    push(text(center,Y-13,when,12,s.color,700,middle+' stroke="white" stroke-width="3" paint-order="stroke"'))
    rightEdge=center+32
  }
  const radius=hist?5:4.2
  for(const p of seen) {
    const X=x(p.x),Y=y(p.score)
    if(p.lab==='OpenAI') push(`<path d="M${X},${Y-radius} l${radius},${radius*1.9} h-${radius*2} Z" fill="#b07c00" stroke="white" stroke-width="1"/>`)
    else if(p.group==='Internal') push(diamond(X,Y,radius+1.5,internal))
    else push(dot(X,Y,radius,p.record?released:'white',p.record?'white':released,p.record?1.1:1.7))
  }
  const halo='stroke="white" stroke-width="4" paint-order="stroke"'
  if(hist) {
    labels.push({id:'high',y:y(last.score),score:last.score,color:ink,label:'Latest internal',series:true})
  }
  if(settings.names)push(modelNames(main,x,y,R,B,hist,focus||zoom))
  else if(!hist){
    push(text(x(last.x)-14,y(last.score)-12,'186.3',16,ink,700,end+' '+halo))
    push(text(x(main[0].x)+1,y(main[0].score)-16,'117',12,ink,700,halo))
  }
  // Only use empty chart space. Hide the summary if it would cover a path or reference.
  const milestones=levels.filter(l=>['agi','asi','extreme'].includes(l.id))
  const left=L+17, top=T+18, boxW=165+88*scenarioPaths.length, boxH=72+27*milestones.length
  const occupied=Math.max(190,...levels.map(l=>l.score),
    ...rows.filter(r=>x(r.x-.4)<left+boxW).flatMap(r=>active.map(s=>typeof r[s.id]==='number'?r[s.id]:forecastLimit)))
  if(!hist && milestones.length && scenarioPaths.length && y(occupied)>top+boxH+10){
    push(`<rect x="${left}" y="${top}" width="${boxW}" height="${boxH}" rx="8" fill="#fff" stroke="#d7e1e4"/>`)
    push(text(left+15,top+25,'ESTIMATED MONTH AT EACH LEVEL',10,muted,700,'letter-spacing=".85"'))
    push(text(left+15,top+49,'Assumed AECI',12,muted,600))
    const col=i=>left+200+88*i
    scenarioPaths.forEach((s,i)=>push(text(col(i),top+49,s.short,12,s.color,700,middle)))
    push(line(left+15,top+58,left+boxW-15,top+58))
    milestones.forEach((l,i)=>{
      const pos=top+78+i*27
      push(text(left+15,pos,l.label,13,levelColors.Milestone,600))
      push(text(left+141,pos,format(l.score),13,levelColors.Milestone,600,end))
      scenarioPaths.forEach((s,j)=>{
        const hit=outlookHit(main,l.score,s.id,settings.paper,settings.gains)
        push(text(col(j),pos,hit.when,12,ink,500,middle))
      })
    })
  }
  pack(labels,T+3,B-4)
  for(const l of labels) {
    const c=l.color
    push(`<g data-ref="${l.id}">`)
    if(l.series && hist) push(line(x(last.x)+9,l.y,R,l.y,c,1.1,'stroke-dasharray="2 3"'))
    push(`<path d="M${R+2},${l.y} h5 L${R+24},${l.at} h4" stroke="${c}" stroke-width="${l.series?1.9:1}" fill="none" opacity=".8"/>`)
    push(text(R+34,l.at+4,l.label,13,c,l.series?700:500))
    push(text(W-9,l.at+4,format(l.score),13,c,700,end))
    push('</g>')
  }

  const total=H+header+footer
  let frame=''
  if(exporting){
    const title=hist?'AECI model history, 2023–26':zoom?'AECI through 2030   /   100–450 detail':focus?'AECI through 2030   /   Model and threshold detail':'AECI through 2030'
    frame+=text(28,34,title,27,ink,700)
    frame+=text(W-28,31,'EVENT HORIZON FUND   /   23 DEC 2026',11,muted,600,end+' '+labelStyle)
    // One small key for forecasts and observations, independent of the vertical zoom.
    let pos=31
    for(const [style,label] of [...active.map(s=>[s.color,s.label]),[fitColor,'Historical fit'],['dot','Released high'],['open','Below prior high'],['diamond','Internal'],...(settings.visible.openai?[['triangle','OpenAI']]:[])]){
      if(style==='diamond')frame+=diamond(pos+5,61,5.8,internal)
      else if(style==='dot'||style==='open')frame+=dot(pos+5,61,4.3,style==='dot'?released:'white',released)
      else if(style==='triangle')frame+=`<path d="M${pos+5},55 l6,11 h-12 Z" fill="#b07c00"/>`
      else frame+=line(pos-2,61,pos+15,61,style,3.1)
      frame+=text(pos+22,65,label,13,ink,550)
      pos+=label.length*7.3+43
    }
    if(!hist){
      frame+=line(29,89,51,89,muted,2.5,'stroke-dasharray="6 3"')
      frame+=text(60,93,'Extrapolation above 300',12.5,muted,500)
      if(selected.length){
        frame+=rangeKey(247,93,[],false)
        frame+=text(523,93,'Shading ends at 300',12.5,muted,500)
      }
      if(exits.length)frame+=text(W-29,93,'Arrows show when a curve leaves the plotted range.',12.5,muted,500,end)
    }
    frame+=line(30,total-73,W-30,total-73)
    frame+=text(30,total-49,'Horizontal lines are illustrative. Crossing a score does not establish the named capability or the ability to replace a workforce.',13,ink,600)
    const overrides=active.filter(s=>settings.gains[s.id]!=null).map(s=>s.short+' +'+settings.gains[s.id]).join('   /   ')
    frame+=text(30,total-23,hist?'Anthropic, Measuring model capabilities for pacing the frontier, Figure 2. Internal availability dates except for Claude 2.':
      'Jones et al., Figure 2 (Dec 2026). Dashed curves use the fund’s extrapolations.'+(overrides?'   Manual points per year   ·   '+overrides:' The steady pace stays linear.'),13,muted)
  }
  const svg=`<svg xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Anthropic AECI, model history${hist?'':' and quarterly scenarios through 2030'}" viewBox="0 0 ${W} ${total}" width="${W}" height="${total}" font-family="Segoe UI, Arial, sans-serif" style="font-variant-numeric:tabular-nums"><rect width="100%" height="100%" fill="white"/>${frame}<g transform="translate(0 ${header})">${layers.join('')}</g></svg>`
  return {svg,W,H:total,L,R,T,B,x,y,x0,x1,y0,y1,seen,labels}
}


// Summary, threshold views and exports share the same model vertices.
export function outlookPlot(paper,gains=defaultGains(paper)){
  const W=1450,H=720,L=74,R=871,T=152,B=583
  const tails=outlookCases.map(s=>extension(paper,s.id,gains))
  const highest=Math.max(...tails.map(p=>p.at(-1)[1]))
  const cap=highest===forecastLimit?forecastLimit:Math.max(400,Math.ceil((highest+10)/50)*50)
  const x=t=>L+(t-2026)*(R-L)/5,y=v=>B-(v-150)*(B-T)/(cap-150)
  const rows=[],put=v=>rows.push(v)
  put(text(33,36,'EVENT HORIZON FUND   /   AECI OUTLOOK   ·   23 DEC 2026',14,muted,650,labelStyle))
  put(text(32,81,'Four paths to the end of 2030',35,ink,700))
  put(text(33,115,'Solid lines run to 300 AECI. Dashed lines continue the forecasts beyond the published chart.',18,muted))
  put(text(1410,74,'Jun 2028',32,'#007564',700,end))
  put(text(1410,104,'Pooled median date at 300 AECI',17,muted,500,end))
  put(`<rect x="${L}" y="${T}" width="${R-L}" height="${y(300)-T}" fill="#f4f6fb"/>`)
  const step=cap>1200?250:cap>700?100:50
  const ticks=[...new Set([150,300,cap,...Array.from({length:Math.floor(cap/step)},(_,i)=>(i+1)*step).filter(v=>v>150)])]
  for(const v of ticks){
    put(line(L,y(v),R,y(v),v===300?'#869aa9':rule,v===300?1.7:1))
    put(text(L-13,y(v)+5,v,15,ink,v===300?700:500,end))
  }
  for(let t=2026;t<=2031;t++){
    put(line(x(t),T,x(t),B,rule))
    if(t<2031)put(text(x(t+.5),B+28,t,16,muted,600,middle))
  }
  put(text(L+16,T+28,'AECI  /  EXTRAPOLATION ABOVE 300',13,muted,650,labelStyle))
  for(const s of paperCases){
    const panel=paper[s.id]
    const xy=pathPoints([...panel.q25,...panel.q75.slice().reverse()],x,y)
    put(`<path data-band-id="${s.id}" d="M${xy} Z" fill="${s.fill}" fill-opacity=".28"/>`)
  }
  for(const s of [...outlookCases].reverse()){
    const points=outlookCurve(paper,s.id),tail=extension(paper,s.id,gains)
    const w=s.id==='pooled'?4.8:3.5
    put(`<g data-forecast="${s.id}">`)
    put(trace(points,x,y,s.color,w))
    put(trace(tail,x,y,s.color,w,'10 6'))
    put(dot(x(tail[0][0]),y(300),5,s.color))
    const [t,v]=tail.at(-1)
    if(t>=horizon)put(dot(R,y(v),5.8,s.color))
    else{
      put(`<path d="M${x(t)},${y(v)-6} l-7,13 h14 Z" fill="${s.color}"/>`)
      put(text(x(t),y(v)-12,monthAt(t),13,s.color,700,middle))
    }
    put('</g>')
  }
  for(const [t,v] of paper.dots)if(t>=2026)put(dot(x(t),y(v),4.2,ink,'white',1.1))
  put(text(L+16,y(208),'Claude models',15,ink,600))
  put(line(899,146,899,604,rule))
  for(const [pos,label] of [[925,'FORECAST'],[1203,'DEC 2027'],[1307,'AT 300'],[1418,'DEC 2030']])
    put(text(pos,165,label,13,muted,650,(pos===925?'':end+' ')+labelStyle))
  for(const [i,s] of outlookCases.entries()){
    const v=212+i*57,points=outlookCurve(paper,s.id),heavy=s.id==='pooled'
    if(heavy)put(`<rect x="914" y="${v-29}" width="516" height="49" rx="7" fill="#e5f5f0"/>`)
    put(line(925,v-5,949,v-5,s.color,heavy?5:3.4))
    put(text(960,v,s.label,17,s.color,heavy?700:600))
    put(text(1203,v,paperValue(points,2028).toFixed(1),18,ink,heavy?700:500,end))
    put(text(1307,v,monthAt(points.at(-1)[0]),17,ink,heavy?700:500,end))
    put(text(1418,v,typeof endValue(tails[i])==='number'?endValue(tails[i]).toFixed(1):endValue(tails[i]),19,s.color,700,end))
  }
  put(line(920,420,1418,420))
  put(text(925,462,'How to read the curves',20,ink,650))
  put(text(925,501,'Blue and orange bands show the middle half of',17,muted))
  put(text(925,527,'each family’s cases. The pooled median gives all',17,muted))
  put(text(925,553,'216 cases equal weight. The arrows mark when',17,muted))
  put(text(925,579,'a forecast passes the 650-point reporting limit.',17,muted))
  put(line(34,640,1415,640))
  put(text(34,668,Object.values(gains).some(g=>g!=null)?'Manual gain overrides are active. Clear the override fields to restore the modeled curves.':'650+ means that the path has passed the reporting limit. The underlying model can diverge before 2030.',16,ink,600))
  put(text(34,698,'Jones et al. (10 Dec 2026), Figure 2. The fund reconstructed the pooled median. Dashed extensions are illustrative. Case shares do not measure probabilities.',15,muted))
  return {W,H,svg:`<svg xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Rising elasticity, pooled median, constant elasticity and steady 2026 pace through December 2030" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}" font-family="Segoe UI, Arial, sans-serif"><rect width="100%" height="100%" fill="white"/>${rows.join('')}</svg>`}
}
