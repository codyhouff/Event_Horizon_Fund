// Offline smoke tests of practice decisions, arithmetic and CSV export.
const fs = require('node:fs'), path=require('node:path'), vm=require('node:vm');
const assert=require('node:assert/strict');
const page=fs.readFileSync(path.join(__dirname,'..','Pilot.html'),'utf8');
const js=page.split('<script>')[1].split('</script>')[0];
const nodes={stage:{},time:{},alt:{},fee:{},terms:{}};
let snapshot;
const document={getElementById:id=>nodes[id],createElement:()=>({click(){}})};
const context=vm.createContext({document,Blob,URL:{createObjectURL(b){snapshot=b},revokeObjectURL(){}},setTimeout(){}});
vm.runInContext(js,context);
const get=expression=>vm.runInContext(expression,context);
assert.equal(get('bank.length'),56);
assert(get('bank.every(t=>t.scores.length===6 && t.scores[0][1]===Math.min(...t.scores.map(x=>x[1])))'));
assert.equal(context.quality([5,5],0),6);
assert.equal(context.quality([6,5,4],2),12);
assert.equal(context.quality([6,5,4],0),0);
assert.equal(context.settle(null,0,0).posting_cost,0);
assert.equal(context.settle(0,0,0).delivered,1);
assert.equal(context.settle(0,0,0).sponsored,0);
assert.equal(context.settle(-1,3,0).sponsored,1);
assert.equal(context.settle(-1,3,1.5).sponsored,0);
assert.equal(context.settle(1,0,0).transfer,1);
for (const time of ['early','late']) for(const l of [0,1.5]){
  nodes.time.value=time;nodes.alt.value=String(l);
  context.begin();
  assert.equal(get('new Set(tasks.map(t=>t.area+t.block)).size'),8);
  for(let j=0;j<8;j++){
    nodes.fee.value=String([-4,0,2,-2][j%4]);
    context.price();context.post(j%4!==3);
    const shown=get("decision.delivered?6:early?2:0");
    assert.equal((nodes.stage.innerHTML.match(/<td>—<\/td>/g)||[]).length,6-shown);
    context.choose(j%6);
  }
  assert(get('records.every(r=>r.quality>=0&&r.quality<=12&&r.payoff>=.89&&r.payoff<=19.91)'));
  assert.equal(get('records.length'),8);
  assert(nodes.stage.innerHTML.includes('Eight decisions completed'));
  context.download();
  assert(snapshot && snapshot.type==='text/csv');
  snapshot.text().then(t=>{
    const lines=t.trim().split('\n');
    assert.equal(lines.length,9);
    const columns=lines[0].split(',').length;
    assert(lines.every(l=>l.split(',').length===columns));
    assert(lines.slice(1).every(l=>l.split(',')[3]===time && +l.split(',')[4]===lmb));
    console.log(time,lmb,'8 rounds and CSV passed');
  });
  const lmb=l;
}
assert(!page.includes('__BANK__') && !page.includes('fetch('));
