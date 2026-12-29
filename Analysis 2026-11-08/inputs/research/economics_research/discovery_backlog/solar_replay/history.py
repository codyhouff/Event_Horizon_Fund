"""Read only cached values in NLR workbooks. Rebuild twenty-year panel with Python 3.10+."""
from pathlib import Path
from collections import defaultdict, Counter
import csv
import hashlib

BASE=Path(__file__).resolve().parent
START,END=2006,2025
HASHES={'cells':'f081754bbba7fe30d9797596ba5ddcacdb5b859078a44c0406e7aa241c433b2e',
        'modules':'8da7cb3ff94bf6387575262248d0f2b04b8631790377f485bcd918246e832d14'}

def save(name,data):
    with (BASE/name).open('w',encoding='utf-8',newline='') as out:
        w=csv.DictWriter(out,fieldnames=list(data[0]),lineterminator='\n')
        w.writeheader()
        for r in data:
            w.writerow({k:round(v,7) if isinstance(v,float) else v for k,v in r.items()})

from zipfile import ZipFile
from xml.etree import ElementTree as ET
import re
def rows(kind):
    path=BASE/f'nlr_{kind}.xlsx'
    assert hashlib.sha256(path.read_bytes()).hexdigest()==HASHES[kind]
    with ZipFile(path) as z:
        text=ET.fromstring(z.read('xl/sharedStrings.xml'))
        shared=[''.join(s.itertext()).strip() for s in text]
        root=ET.fromstring(z.read('xl/worksheets/sheet1.xml'))
        for row in root.findall('.//{*}row'):
            r={}
            for c in row.findall('{*}c'):
                v=c.findtext('{*}v')
                if v:
                    r[re.sub('[0-9]','',c.get('r'))]=shared[int(v)] if c.get('t')=='s' else v
            yield int(row.get('r')), r

def clean(kind):
    data=[]
    cells=kind=='cells'
    for i,r in rows(kind):
        if i==1:
            assert r['D' if cells else 'C']=='Year'
            continue
        year=int(r['D' if cells else 'C'])
        if year>END:
            continue
        col='M' if cells else ('L' if 'L' in r else 'K')
        val=float(r[col])
        mult=100 if col=='K' and val<1 else 1
        val=round(val*mult,5)
        assert 0<val<60
        data.append(dict(row=i,year=year,group=r['G' if cells else 'F'],technology=r['H' if cells else 'G'],
                         organization=r.get('J' if cells else 'I',''),efficiency_pct=val,
                         value_column=col,multiplier=mult))
    save(kind+'_through_2025.csv',data)
    return data

def frontier(cells):
    best=defaultdict(dict)
    for r in cells:
        if r['technology']=='(not on chart)':
            continue
        key=(r['group'],r['technology'])
        if r['efficiency_pct']>best[key].get(r['year'],{}).get('efficiency_pct',0):
            best[key][r['year']]=r
    panel=[]
    for (group,tech),ann in sorted(best.items()):
        prev=None
        n=0
        for y,r in sorted(ann.items()):
            val=r['efficiency_pct']
            if prev is not None and val<=prev: continue
            if y>=START:
                n+=1
                panel.append(dict(**r,step=n,prior_pct=prev,
                                  delta_pp=round(val-prev,5) if prev is not None else None))
            prev=val
    save('milestones.csv',panel)
    return panel

# Selected readily aligned labels. A threshold comparison does not link individual devices.
PAIRS={'CdTe':['CdTe'],'CIGS':['CI(G)S','CIGSS'],'Multicrystalline':['Si - multi'],
       'Organic cells':['OPV'],'Perovskite cells':['Perovskite'],'Perovskite/Si':['Perovskite/Si'],
       'Dye-sensitized cells':['Dye sensitized','Dye Sensitized','Dye sensitised','Nanocrystalline dye']}

def crosscheck(cells,modules):
    hits=[]
    for tech,names in PAIRS.items():
        for pct in (10,15,20,25,30,35):
            def first(data,labels):
                matches=[r for r in data if r['technology'] in labels and r['efficiency_pct']>=pct]
                return min(matches,key=lambda r:(r['year'],r['row']),default={})
            c=first(cells,[tech])
            m=first(modules,names)
            if c.get('year',0)<START: continue
            hits.append(dict(technology=tech,threshold_pct=pct,cell_row=c['row'],cell_year=c['year'],
                             module_row=m.get('row'),module_year=m.get('year'),
                             gap_if_observed=m['year']-c['year'] if m else None,
                             years_observable=END-c['year']))
    save('thresholds.csv',hits)
    for r in hits:print(r['technology'],r['threshold_pct'],r['cell_year'],r['module_year'])
    eligible=[r for r in hits if r['years_observable']>=5]
    print('At least five years of follow-up:',len(eligible),'matched in 0-5y:',
          sum(0<=r['gap_if_observed']<=5 for r in eligible if r['gap_if_observed'] is not None))

def main():
    cells=clean('cells')
    modules=clean('modules')
    for data in [cells,modules]:
        print('Window measurements',sum(r['year']>=START for r in data))
    panel=frontier(cells)
    assert len(panel)==155 and len({(r['group'],r['technology']) for r in panel})==25
    print('Milestones',len(panel),'existing categories',sum(r['prior_pct'] is not None and r['step']==1 for r in panel))
    print('By year',sorted(Counter(r['year'] for r in panel).items()))
    crosscheck(cells,modules)

if __name__=='__main__':
    main()
