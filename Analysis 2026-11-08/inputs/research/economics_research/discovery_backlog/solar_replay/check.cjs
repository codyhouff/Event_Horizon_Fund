// Offline checks for every control combination, without a network or browser.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const html=fs.readFileSync(__dirname+'/Solar_explorer.html','utf8');
const script=html.split('<script>')[1].split('</script>')[0];
const presets=[...html.matchAll(/data-case="([0-9-]+)"/g)].map(m=>({dataset:{case:m[1]}}));
const nodes={cost:{value:30}};
const dom={getElementById:k=>nodes[k]??={},querySelectorAll:()=>presets};
const ctx=vm.createContext({document:dom});
vm.runInContext(script,ctx);
const grid=JSON.parse(fs.readFileSync(__dirname+'/grid.json','utf8'));
assert.equal(Object.keys(grid.results).length,312);
assert.match(nodes.kpis.innerHTML,/Pays 0.075/);
assert.match(nodes.invest.textContent,/Build the line/);
nodes.cost.value=40;nodes.cost.oninput();
assert.match(nodes.invest.textContent,/Keep the current/);
for(const b of presets)b.onclick();
for(const key of Object.keys(grid.results)){
  ctx.preset(key);
  for(const id of ['read','compare','chart','kpis','displace','invest']){
    const s=nodes[id].innerHTML||nodes[id].textContent;
    assert.ok(s&&!/NaN|undefined|Infinity/.test(s),id+' '+key);
  }
  const r=grid.results[key];
  assert.equal(r.available.length,20);
  assert.equal(r.available[19],155);
  assert.ok(r.available.every((n,j)=>n>=grid.history[j]&&n<=155));
  assert.ok(Math.abs(r.total_slots_used-r.rival_slots-r.outside)<.00001);
  assert.ok(r.mean_years_early<=Number(key.split('-')[0]));
  if(key.endsWith('-1')) assert.ok(r.cash>=-.000001);
}
ctx.preset('20-0-1-60-0-1');
assert.ok(nodes.rivals.disabled&&nodes.limit.disabled);
assert.match(nodes.kpis.innerHTML,/No deals/);
console.log('All 312 selections, preset buttons, annual totals and build threshold passed.');
