"use strict";
// All hypothetical inputs are unitless factors or in the units stated in the note.
// Used by the offline page and by the export script. No network or market feeds.
const siteBase = {chips:100000, use:0.80, gpuHours:3, review:0.2, pue:1.2,
  usdMwh:70, idleKw:0.4, busyKw:1.4, installedUsd:40000, life:4, rate:0.10,
  otherUsdPerChipYear:4000};
const fleetBase = {jobs:10, software:4, speed:2, price:0.8, share:0.75,
  margin:0.40, startMargin:0.60, retire:0.25, years:4};

function site(params={}) {
  const s={...siteBase,...params};
  const annualHours=s.chips*s.use*8760;
  const accepted=annualHours/s.gpuHours;
  const net=accepted*(1-s.review);
  const avgKw=s.idleKw+(s.busyKw-s.idleKw)*s.use;
  const mw=s.chips*avgKw*s.pue/1000;
  const twh=mw*8760/1e6;
  const energy=twh*1e6*s.usdMwh;
  const annuity=s.rate===0 ? 1/s.life : s.rate/(1-Math.pow(1+s.rate,-s.life));
  const capital=s.installedUsd*s.chips*annuity;
  const other=s.otherUsdPerChipYear*s.chips;
  const cost=capital+other+energy;
  return {...s,annualGpuHours:annualHours, acceptedHours:accepted, netHours:net,
    grossWorkweeks:accepted*168/8760/40, netWorkweeks:net*168/8760/40,
    avgMw:mw, fullMw:s.chips*s.busyKw*s.pue/1000, annualTwh:twh,
    energyUsd:energy, capitalUsd:capital, otherUsd:other, annualCostUsd:cost,
    energyShare:energy/cost, usdPerNetHour:cost/net, kwhPerNetHour:twh*1e9/net,
    maxGpuHoursAt121k:s.chips*s.use*168*(1-s.review)/(121000*40)};
}

function fleet(params={}) {
  const f={...fleetBase,...params};
  // One installed unit initially, with steady annual replacement demand r.
  // Annual retirements apply proportionally to installed units, including idle stock.
  let installed=1;
  const sequence=[];
  for(let year=0;year<=f.years;year++){
    const fraction=year/f.years;
    const jobIndex=f.jobs**fraction;
    const needed=jobIndex/(f.software*f.speed)**fraction;
    const survivors=installed*(1-f.retire);
    const purchases=Math.max(0,needed-survivors);
    installed=survivors+purchases;
    const unitPrice=f.price**fraction;
    const relativeShare=f.share**fraction;
    const grossMargin=f.startMargin+(f.margin-f.startMargin)*fraction;
    const orderIndex=purchases/f.retire;
    const sales=orderIndex*unitPrice*relativeShare;
    sequence.push({year,jobIndex,activeUnits:needed,installedUnits:installed,
      idleUnits:installed-needed,unitPrice,relativeShare,grossMargin,
      activeFleetValue:needed*unitPrice,shipmentIndex:orderIndex,
      supplierSales:sales,supplierGrossProfit:sales*grossMargin/f.startMargin});
  }
  return sequence;
}

const cases={
  "Efficiency wins":{jobs:3},
  "Flat fleet value":{jobs:10},
  "Strong rebound":{jobs:30},
  "Extreme rebound":{jobs:100},
  "Supplier holds share and margin":{jobs:10,share:1,margin:.6},
  "Demand grows but economics weaken":{jobs:30,share:.4,margin:.2},
  "Faster software":{jobs:30,software:16}
};
if(typeof module!=="undefined" && module.exports){
  module.exports={site,fleet,siteBase,fleetBase,cases};
  if(require.main===module){
    const sites=[{},{gpuHours:100},{gpuHours:10},{gpuHours:1},{gpuHours:0.1},
      {gpuHours:0.01},{usdMwh:140},{use:.4},{life:2},{review:.5},{review:0}].map(p=>site(p));
    const series=Object.entries(cases).flatMap(([scenario,p])=>
      fleet(p).map(row=>({scenario,...fleetBase,...p,...row})));
    process.stdout.write(JSON.stringify({sites,series}));
  }
}
