// Shared by the offline dashboard and the CSV builder. All dates use chart coordinates.
export const sources = {
  history: 'https://www.anthropic.com/research/measuring-capabilities-pacing-frontier#loss-and-eci-trends-over-time',
  paper: 'https://www.anthropic.com/research/working-papers/2026-04/recursive-self-improvement-and-the-pace-of-ai-progress.pdf',
  microsoft: 'https://www.microsoft.com/investor/reports/ar26/index.html',
  census: 'https://www.census.gov/data/experimental-data-products/bds-high-tech.html',
  bls: 'https://www.bls.gov/opub/ted/2026/serving-up-employment-data-on-pi-day.htm',
  ilo: 'https://www.ilo.org/sites/default/files/2026-01/9789220430569_WOW-Trends_2026.pdf',
  industry: 'https://www.prnewswire.com/news-releases/modest-job-growth-signs-of-future-hiring-intent-highlight-latest-tech-employment-data-comptia-analysis-reveals-302706904.html'
}
const monthNames = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split(' ')
const ends = ['03-31','06-30','09-30','12-31']
const groups = {ant:'Top released',oth:'Other released',int:'Internal',oai:'OpenAI comparator'}
export const round1 = value => Math.round((value + 1e-10)*10)/10
export const format = value => Number.isInteger(value) ? String(value) : value.toFixed(1)
export const prettyMonth = iso => monthNames[Number(iso.slice(5))-1]+' '+iso.slice(0,4)
export const hyperbola = x => 57.8 + 379/(2029.825-x)
export function workload(people,weeks=1,whole=false) {
  const score=186.3+5*Math.log2(people*weeks)
  return whole ? Math.round(score) : round1(score)
}

export function historyData(raw) {
  let high = -Infinity
  return raw.map(row=>{
    const [month,year] = row.xLabel.split(' ')
    const iso = year+'-'+String(monthNames.indexOf(month)+1).padStart(2,'0')
    return {x:+row.x, score:+row.y, name:row.label, group:groups[row.series], month:iso,
      lab:row.series==='oai' ? 'OpenAI' : 'Anthropic',
      basis:row.series==='oai' ? 'Figure 2 comparator' : row.label==='Claude 2' ? 'Public release' : 'Internal release',
      note:row.label==='Fable 5.1' ? 'Earlier internal version' : ''}
  }).sort((a,b)=>a.x-b.x || a.score-b.score).map(p=>{
    if(p.lab==='OpenAI') return p
    p.record = p.score > high
    p.high = high = Math.max(high,p.score)
    return p
  })
}

export function initial(paper) {
  // Census BDS-HT, economy-wide 2023 High Tech row. Use firms, not establishments.
  const meanTechJobs = Math.round(7769229 / 243414)
  const labor = (id,label,people,whole=false) => [id,label,workload(people,1,whole),'Workload',people,whole]
  return {
    levels:[
      ['average','Average human',120,'Human'],
      ['expert','Human expert',170,'Human'],
      ['agi','AGI',195,'Milestone'],
      labor('company','Average tech company (US)',meanTechJobs),
      ['strong','Strong AGI',220,'Milestone'],
      ['asi','ASI',250,'Milestone'],
      labor('top','Top tech company',121000),
      labor('us','All U.S. tech companies',5200000),
      ['extreme','Extreme ASI',300,'Milestone'],
      labor('usWorkforce','Entire U.S. workforce',163493000,true),
      labor('globalWorkforce','Entire global workforce',3600000000,true),
      ['civilization','Civilization-scale intelligence',375,'Milestone'],
      ['posthuman','Post-human intelligence',400,'Milestone'],
      ['beyond','Beyond human comprehension',450,'Milestone']
    ].map(([id,label,score,group,people,whole])=>({id,label,score,group,people,whole,show:true,manual:false})),
    gains:defaultGains(paper),
    weeks:1,visible:{rising:true,pooled:true,constant:true,pace:true,openai:false},
    view:'full',names:true,paper,bands:{constant:true,rising:true}
  }
}

export const paperCases=[
  {id:'constant',title:'Constant compute elasticity',short:'Constant',color:'#bc4c18',fill:'#e6783e',stat:'44%',date:'Feb 2029'},
  {id:'rising',title:'Rising compute elasticity',short:'Rising',color:'#155eaa',fill:'#268ae1',stat:'94%',date:'Jan 2028'}
]

// Only the rising and constant paths are digitized family medians.
// The pooled line comes from the separate reconstruction of Figure 2.
export const outlookCases=[
  {...paperCases[1],label:'Rising elasticity'},
  {id:'pooled',short:'Pooled',label:'Pooled median',color:'#007564'},
  {...paperCases[0],label:'Constant elasticity'},
  {id:'pace',short:'2026 pace',label:'Steady 2026 pace',color:'#586979'}
]
export const outlookCurve=(paper,id)=>id==='pace'?paper.pace[1]:paper[id].median
// Quarter boundaries use decimal years. 2031.0 denotes the close of Dec 2030.
export const horizon=2031
// An empty entry keeps the fitted trajectory. Numeric values are optional
// user overrides in AECI points per year, including zero for a flat scenario.
export function defaultGains(){
  return Object.fromEntries(outlookCases.map(({id})=>[id,null]))
}
export const forecastLimit=650
export function extension(paper,id,gains){
  const points=outlookCurve(paper,id)
  const start=points.at(-1)
  if(gains[id]!=null || id==='pace'){
    const slope=gains[id]??((start[1]-points[0][1])/(start[0]-points[0][0]))
    return [start,[horizon,300+(horizon-start[0])*slope]]
  }
  const curve=paper.continuations[id]
  const idx=curve.findIndex(([t])=>t>=horizon)
  if(idx<0)return curve
  const [t0,v0]=curve[idx-1],[t1,v1]=curve[idx]
  return [...curve.slice(0,idx),[horizon,v0+(horizon-t0)*(v1-v0)/(t1-t0)]]
}
// All drawing, tooltips and crossings use the same time/score vertices.
export function throughScore(points,ceiling){
  const i=points.findIndex(([,v])=>v>ceiling)
  if(i<0)return points
  const [t0,v0]=points[i-1], [t1,v1]=points[i]
  const clip=points.slice(0,i)
  if(v0<ceiling)clip.push([t0+(ceiling-v0)*(t1-t0)/(v1-v0),ceiling])
  return clip
}
export function endValue(points){
  const [time,score]=points.at(-1)
  return time<horizon?score+'+':round1(score)
}
export function forecastValue(paper,id,gains,t){
  const path=outlookCurve(paper,id)
  if(t<=path.at(-1)[0])return paperValue(path,t)
  const tail=extension(paper,id,gains)
  return t>tail.at(-1)[0]?endValue(tail):paperValue(tail,t)
}
export function quarters({paper,gains}){
  return Array.from({length:16},(_,i)=>{
    const y=2027+Math.floor(i/4),q=i%4,x=y+(q+1)/4
    const row={x,end:y+'-'+ends[q],quarter:'Q'+(q+1)+' '+y,extended:[]}
    for(const {id} of outlookCases){
      row[id]=forecastValue(paper,id,gains,x)
      if(x>outlookCurve(paper,id).at(-1)[0])row.extended.push(id)
    }
    return row
  })
}
export function monthAt(t){
  const start=Date.UTC(Math.floor(t),0,1), next=Date.UTC(Math.floor(t)+1,0,1)
  const d=new Date(start+(next-start)*(t-Math.floor(t)))
  return monthNames[d.getUTCMonth()]+' '+d.getUTCFullYear()
}
export function outlookHit(history,score,id,paper,gains=defaultGains(paper)){
  const obs=history.find(p=>p.lab==='Anthropic' && p.score>=score)
  if(obs)return {when:prettyMonth(obs.month), basis:'Observed', name:obs.name, point:obs}
  const points=score>300?extension(paper,id,gains):outlookCurve(paper,id)
  const i=points.findIndex(([t,v])=>v>=score)
  if(i<0)return points.at(-1)[0]<horizon
    ?{when:'Outside range',basis:'Extrapolation stops at '+forecastLimit}
    :{when:'Not by 2030',basis:'Below this threshold at the end of 2030'}
  const [t,v]=points[i], [t0,v0]=points[i-1]||points[i]
  const x=i?t0+(t-t0)*(score-v0)/(v-v0):t
  const method=gains[id]!=null?'Manual gain of '+gains[id]+' points per year':id==='pace'?'Steady 2026 pace':'Continued scenario median'
  return {when:x>=horizon?'Dec 2030':monthAt(x),basis:score>300?method:'Approximate crossing on the continuous curve',point:{x,score}}
}

export const bandKeys=['min','q25','median','q75','max']
export const unevenCases=[
  {id:'slow2',label:'2% slow'}, {id:'slow10',label:'10% slow'}, {id:'hardest2',label:'2% hardest'}
]
// Read a polyline only within the published plot. Past its last vertex the value is censored.
export function paperValue(points,t){
  if(t<points[0][0])return null
  const i=points.findIndex(([year])=>year>=t)
  if(i<0)return '300+'
  if(i===0)return round1(points[0][1])
  const [x0,y0]=points[i-1], [x1,y1]=points[i]
  return round1(y0+(y1-y0)*(t-x0)/(x1-x0))
}
export function rangesCsv(rows,paper){
  const headers=paperCases.flatMap(s=>bandKeys.map(k=>s.id+'_'+k))
  return csv([['Quarter_end',...headers,...unevenCases.map(s=>'uneven_'+s.id),'Basis','Source'],
    ...rows.map(r=>[r.end,...paperCases.flatMap(s=>bandKeys.map(k=>paperValue(paper[s.id][k],r.x))),
      ...unevenCases.map(s=>paperValue(paper.uneven[s.id],r.x)),
      'Approximate from Figure 2. 300+ means past the visible ceiling.',sources.paper+'#page=5'])])
}

function csv(rows) {
  const quote = cell => {
    const s=String(cell ?? '')
    return /[,"\r\n]/.test(s) ? '"'+s.replaceAll('"','""')+'"' : s
  }
  return rows.map(row=>row.map(quote).join(',')).join('\r\n')+'\r\n'
}
export function tables(history,rows,settings,archive=null) {
  const main=history.filter(p=>p.lab==='Anthropic')
  const header=['Month','Decimal_year','Model','AECI','Figure_2_group','Date_basis','New_high','Running_max_AECI','Note','Source']
  const historyCSV=csv([header,...main.map(p=>[p.month,p.x,p.name,p.score.toFixed(1),p.group,p.basis,
    p.record?'Yes':'No',p.high.toFixed(1),p.note,sources.history])])
  // Build-only compatibility fields keep earlier training reports reproducible.
  // Interactive downloads have no archive and contain the four active paths only.
  const forecasts=csv([['Quarter_end','Quarter',...outlookCases.map(s=>s.label),
    'Extended_after_300',...outlookCases.map(s=>s.id+'_post_300_method_or_manual_gain_per_year'),...(archive?.headers||[])],
    ...rows.map((r,i)=>[r.end,r.quarter,...outlookCases.map(s=>r[s.id]),r.extended.join(' / '),
      ...outlookCases.map(s=>settings.gains[s.id]??(s.id==='pace'?'Steady 2026 pace':'Continued median')),...(archive?.quarterly[i]||[])])])
  const levels=csv([['Reference','Illustration_type','AECI','People_input','Weeks_input','Score_basis',
    'First_observed_model','Plotted',...outlookCases.map(s=>s.id+'_month'),'Date_basis',...(archive?.hitHeaders||[])],
    ...settings.levels.map(l=>{
      const hits=outlookCases.map(s=>outlookHit(main,l.score,s.id,settings.paper,settings.gains))
      const computed=l.people && !l.manual
      return [l.label,l.group,l.score,computed?l.people:'',computed?settings.weeks:'',
        computed?'186.3 + 5 * log2(people * weeks)'+(l.whole?' (nearest whole point)':''):'Assumption',
        hits[0].name,l.show?'Yes':'No',...hits.map(h=>h.when),
        hits[0].name?'Observed':l.score>300?'Extrapolation after 300':'Estimated from curves',
        ...(archive?.crossings(l.score,hits[0].name?hits[0].when:null)||[])]
    })])
  return {history:historyCSV,quarterly:forecasts,crossings:levels}
}
