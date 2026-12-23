// Optional headless browser checks and PNG snapshots. Set CHROME to override the executable.
import {execFileSync} from 'node:child_process'
import {mkdtempSync,readFileSync,writeFileSync,rmSync,existsSync} from 'node:fs'
import {tmpdir} from 'node:os'
import {join,resolve,dirname,basename} from 'node:path'
import {pathToFileURL} from 'node:url'
import assert from 'node:assert/strict'

const chrome=process.env.CHROME || ['C:/Program Files/Google/Chrome/Application/chrome.exe',
  'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe','/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
  '/usr/bin/google-chrome','/usr/bin/chromium'].find(existsSync)
assert.ok(chrome,'Set CHROME to your Chrome or Edge executable.')
const root=new URL('../',import.meta.url)
const tmp=mkdtempSync(join(tmpdir(),'aeci-render-'))
const html=readFileSync(new URL('AECI_2030.html',root),'utf8')
const test=`
const check=(ok,msg)=>{if(!ok)throw new Error(msg)}
function enter(selector,n){
  const e=$(selector)
  e.value=n
  e.dispatchEvent(new Event('input',{bubbles:true}))
}
const snapshot=()=>exportPNG(true)
async function runChecks(){
  for(const [i,m] of ['Feb 2029','Nov 2028','Jun 2028','Mar 2028','Jan 2028'].entries()){
    enter('#risingWeight',i*25)
    check($('#weightResult').textContent.includes(m),'weight sensitivity '+m)
  }
  enter('#risingWeight',50)
  check(all('#outlook [data-band-id]').length===2,'family bands')
  check($('#ref-extreme .cross-pooled').textContent==='Jun 2028','pooled crossing')
  check($('#ref-extreme .cross-rising').textContent==='Jan 2028','rising crossing')
  check($('#ref-beyond .cross-rising').textContent==='Mar 2028','rising extrapolation')
  check(all('#quarterTable tbody tr')[3].cells[2].textContent==='250.9','pooled quarter')
  check(all('#rawHistory tbody tr').length===21,'observation count')
  check(all('#quarterTable tbody tr').length===16,'quarter count')
  check(all('#levels tbody tr').length===14,'reference count')
  check(all('#chart [data-level]').length===14,'visible references')
  check(all('[data-people]').length===5 && all('[data-people]').every(el=>el.validity.valid),'valid workload inputs')
  check($('#ref-beyond .cross-pooled').textContent==='May 2029','pooled at 450')
  check($('#ref-beyond .cross-constant').textContent==='Not by 2030','constant below 450')
  check(all('#chart [data-forecast]').length===4 && all('#outlook [data-forecast]').length===4,'four forecasts')
  check(all('#quarterTable tbody tr')[15].cells[1].textContent==='650+ *','Dec 2030 projection')
  $('[data-path=rising]').click()
  check(all('#chart [data-forecast]').length===3 && !$('#chart [data-envelope=rising-all]'),'hide one path')
  $('[data-path=rising]').click()
  check($('[data-people="company"]').value==='32' && $('[data-score="company"]').value==='211.3','Census mean workload')
  check($('#ref-company .cross-pooled').textContent==='May 2027','average firm date')
  check($('#chart [data-fit=history]') && !$('#chart [data-fit=extension]'),'historical fit')
  check(all('#chart [data-model]').length>=9,'overview callouts')
  check(all('#paperGraph [data-envelope]').length===4,'both research panels')
  const paperBox=paperEl.getBoundingClientRect()
  function visibleTip(el,container){
    const a=el.getBoundingClientRect(),b=container.getBoundingClientRect()
    return a.width>100 && a.height>20 && a.top>=b.top && a.bottom<=b.bottom && a.left>=b.left && a.right<=b.right
  }
  for(const [idx,expected] of ['236.2','287.4','263.7'].entries()){
    inspectPaper({clientX:paperBox.left+comparison.axes[idx].x(2028),clientY:paperBox.top+comparison.T+80})
    check($('#paperTip').textContent.includes(expected),'panel '+idx+' quarter values')
    check(visibleTip($('#paperTip'),paperEl),'visible range tooltip')
  }
  hidePaperTip()
  check(all('#chart [data-envelope]').length===4,'both main overlays')
  $('[data-band=rising]').click()
  check(all('#chart [data-envelope]').length===2 && $('#chart [data-envelope=constant-all]'),'constant overlay')
  $('[data-band=constant]').click()
  check(!$('#chart [data-envelope]'),'disable ranges')
  $('#reset').click()
  const plotBox=chartEl.getBoundingClientRect()
  inspect({clientX:plotBox.left+chart.x(2028),clientY:plotBox.top+chart.y(250)})
  check($('#tip').textContent.includes('236.2') && $('#tip').textContent.includes('287.4') && $('#tip').textContent.includes('300+'),'quarterly ranges')
  check(visibleTip($('#tip'),chartEl),'visible combined tooltip')
  for(const width of [1000,1306,1450]){
    for(const view of ['full','focus','zoom','history']){
      const g=plot(observations,rows,{...settings,view},width)
      chartEl.innerHTML=g.svg
      const years=all('#chart [data-year]').map(el=>el.textContent).join(' ')
      check(years===(view==='history'?'2023 2024 2025 2026':'2023 2024 2025 2026 2027 2028 2029 2030'),'calendar years '+view)
      for(const group of all('#chart [data-ref]')){
        const [name,score]=[...group.querySelectorAll('text')].map(el=>el.getBBox())
        check(name.x+name.width+8<=score.x,'reference label spacing '+group.dataset.ref+' '+width)
      }
      const labels=all('#chart [data-model]')
      const boxes=labels.map(el=>el.getBBox())
      for(const [i,a] of boxes.entries()){
        check(a.x>=g.L && a.x+a.width<=g.R && a.y>=g.T && a.y+a.height<=g.B,
          'outside plot '+view+' '+width+' '+labels[i].textContent)
        for(let j=0;j<i;j++){
          const b=boxes[j]
          check(a.x+a.width+2<=b.x || b.x+b.width+2<=a.x || a.y+a.height<=b.y || b.y+b.height<=a.y,
            'label collision '+view+' '+width+' '+labels[i].textContent+' / '+labels[j].textContent)
        }
      }
    }
  }
  draw()
  $('#names').click()
  check(!$('#chart [data-model]'),'hidden names')
  $('#names').click()
  enter('[data-score="extreme"]',250)
  check($('#ref-extreme .cross-rising').textContent==='Oct 2027','edited rising month')
  check($('#ref-extreme .cross-pooled').textContent==='Dec 2027','edited pooled month')
  enter('[data-score="extreme"]',400)
  check($('#ref-extreme .cross-pooled').textContent==='Feb 2029','edited above 300')
  check($('#ref-extreme .cross-pace').textContent==='Not by 2030','score change')
  enter('[data-gain="pooled"]',0)
  check($('#ref-extreme .cross-pooled').textContent==='Not by 2030','gain change')
  check($('#annual-pooled .y30').textContent==='300 *' && $('#outlook').textContent.includes('300.0'),'updated end values')
  enter('[data-gain="pooled"]','')
  check($('#ref-extreme .cross-pooled').textContent==='Feb 2029' && $('#annual-pooled .y30').textContent==='650+ *','resume the automatic trajectory')
  enter('[data-people="company"]',2000)
  check($('[data-score="company"]').value==='241.1','company formula')
  enter('[data-score="company"]',215)
  enter('#weeks',2)
  check($('[data-score="usWorkforce"]').value==='328' && $('[data-score="globalWorkforce"]').value==='350','whole-point workforce scores')
  check($('[data-score="civilization"]').value==='375','fixed milestone independent of workload')
  check($('[data-score="company"]').value==='215','company override')
  $('#recalc').click()
  check($('[data-score="company"]').value==='246.1','recalculate')
  $('#lines').click()
  check(all('#chart [data-level]').length===0,'hide all')
  $('#lines').click()
  $('[data-level-id="expert"]').click()
  check(all('#chart [data-level]').length===13,'hide one')
  $('[data-path="openai"]').click()
  check(chart.seen.length===34 && !$('#chart [data-fit=extension]'),'overlays')
  $('[data-view="history"]').click()
  check(chart.x1===2027 && chart.y1===200,'history view')
  $('#reset').click()
  check(chart.seen.length===21 && !$('#chart [data-fit=extension]'),'reset')
  const rect=chartEl.getBoundingClientRect()
  inspect({clientX:rect.left+chart.x(2026.597),clientY:rect.top+chart.y(175.8)})
  check($('#tip').textContent.includes('175.8') && $('#tip').textContent.includes('174.6'),'tied month')
  const full=await snapshot()
  $('[data-view="focus"]').click()
  check(chart.y1===650 && all('#chart [data-level]').length===14,'all lines in detail view')
  check($('[data-score="usWorkforce"]').value==='323' && $('[data-score="globalWorkforce"]').value==='345','workforce reset')
  const focus=await snapshot()
  $('[data-view="zoom"]').click()
  check(chart.y0===100 && chart.y1===450 && all('#chart [data-level]').length===14,'100–450 zoom')
  check(all('#chart [data-forecast]').length===4 && all('#chart [data-exit]').length===2,'zoom trajectories')
  check($('#chart').textContent.includes('Mar 2028') && $('#chart').textContent.includes('May 2029'),'450 crossing dates')
  const zoom=await snapshot()
  const inline=await exportPNG(true,false,1)
  $('[data-view="history"]').click()
  check(all('#chart [data-model]').length===21,'all history labels')
  for(const el of all('#chart [data-model]')){
    const box=el.getBoundingClientRect()
    inspect({clientX:box.left+box.width/2,clientY:box.top+box.height/2,target:el})
    check($('#tip').textContent.includes(anthropic[el.dataset.model].name),'tooltip '+el.textContent)
  }
  const history=await snapshot()
  check(!$('#chart [data-envelope]') && $('#bands').hidden,'hide ranges in history')
  const ranges=await exportPNG(true,true)
  const outlook=await exportPNG(true,'outlook')
  document.body.innerHTML='<pre id="result">'+JSON.stringify({full,focus,zoom,inline,history,ranges,outlook})+'</pre>'
}
runChecks().catch(e=>document.body.textContent='Browser test failure '+e.stack)
`
try {
  const page=join(tmp,'test.html')
  writeFileSync(page,html.replace('</script>',()=>test+'\n</script>'))
  const flags=['--headless','--disable-gpu','--disable-background-networking','--no-first-run',
    '--disable-extensions','--no-default-browser-check','--user-data-dir='+join(tmp,'profile'),
    '--window-size=1440,1060','--virtual-time-budget=4500']
  const run=(args)=>execFileSync(chrome,flags.concat(args),{encoding:'utf8',windowsHide:true,
    timeout:60000,maxBuffer:12*1024*1024,stdio:['ignore','pipe','pipe']})
  const result=run(['--dump-dom',pathToFileURL(page).href])
  const outputs=result.match(/<pre id="result">(\{.+?\})<\/pre>/)
  if(!outputs) throw new Error('Browser checks did not complete. '+result.slice(-550)+' '+result.match(/<h1>.*?<\/h1>/)?.[0]+' '+result.match(/<div id="chart">.{0,160}/)?.[0])
  for(const [view,uri] of Object.entries(JSON.parse(outputs[1]))){
    const png=Buffer.from(uri.split(',')[1],'base64')
    assert.equal(png.readUInt32BE(16),view==='inline'?1450:2900)
    const path={full:'AECI_2030.png',focus:'AECI_2030_detail.png',zoom:'AECI_100-450_four_forecasts.png',inline:'AECI_100-450_curves.png',history:'AECI_history.png',ranges:'AECI_anthropic_ranges.png',outlook:'AECI_outlook.png'}[view]
    writeFileSync(new URL(path,root),png)
    console.log(path,png.length,'bytes')
  }
  if(process.argv.includes('--preview')){
    run(['--screenshot='+join(tmpdir(),'AECI_preview.png'),new URL('AECI_2030.html',root).href])
    const skipTo=selector=>`for(const section of document.querySelector('main').children){if(section.matches('${selector}'))break;section.style.display='none'};`
    const previews={
      tables:skipTo('#references'),
      paper:skipTo('#paperSection'),
      zoom:skipTo('section[aria-label="AECI graph"]')+"$('[data-view=zoom]').click()",
      focus:skipTo('section[aria-label="AECI graph"]')+"$('[data-view=focus]').click()",
      tooltip:skipTo('section[aria-label="AECI graph"]')+"setTimeout(()=>{const b=chartEl.getBoundingClientRect();chartEl.dispatchEvent(new PointerEvent('pointermove',{clientX:b.left+chart.x(2028),clientY:b.top+chart.y(251)}))},500)"
    }
    for(const [view,action] of Object.entries(previews)){
      writeFileSync(page,html.replace('</script>',()=>action+'\n</script>'))
      run(['--screenshot='+join(tmpdir(),'AECI_'+view+'_preview.png'),pathToFileURL(page).href])
    }
    console.log('Preview directory:',tmpdir())
  }
  console.log('Browser checks passed.')
}finally{
  // Remove only the scratch directory just created for this run, including its isolated browser profile.
  if(dirname(resolve(tmp))===resolve(tmpdir()) && /^aeci-render-[a-z0-9]{6}$/i.test(basename(tmp))){
    rmSync(tmp,{recursive:true,maxRetries:6,retryDelay:250})
  }
}
