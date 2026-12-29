"""Draw the two figures as vector graphics. Run after model.py."""
from html import escape
from model import ROOT, load, ALLOCATED, REQUESTED

NAVY, TEAL, RUST, GREY, GRID = '#12304b','#00776f','#b54d23','#476276','#d7e3e7'
def start(h,desc):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" width="880" height="{h}" viewBox="0 0 880 {h}" role="img" aria-label="{escape(desc)}">',
            f'<rect width="880" height="{h}" fill="white"/>']

def label(x,y,s,size=16,color=NAVY,weight=400,align='start'):
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" '
            f'font-family="Segoe UI, sans-serif" fill="{color}" text-anchor="{align}">{escape(str(s))}</text>')

def line(x1,y1,x2,y2,stroke=GRID,width=1,dash=''):
    extra = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{width}"{extra}/>'

def point(x,y,c,r=4):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="white" stroke-width="1.4"/>'

def save(name,parts):
    (ROOT/(name+'.svg')).write_text('\n'.join(parts+['</svg>']),encoding='utf-8')

def main():
    data=load('figure_1.csv')
    a=start(657,'Illustrative contracts. When the lab alone is congested, fees fall and deals rise. Shared scarcity reverses the rise in deals.')
    X=lambda t:84+float(t)*37.7
    Y=lambda f:183-f*32
    P=lambda p:545-p*400
    a += [label(14,24,'MODEL   /   ILLUSTRATIVE PAYOFFS',14,GREY,700),
          line(355,19,400,19,TEAL,4),label(412,24,'Lab delay alone',16,TEAL,600),
          line(580,19,625,19,RUST,4,'9 5'),label(637,24,'Both sides congested',16,RUST,600),
          label(14,65,'A    Who pays whom?   ',22,NAVY,700),
          label(257,65,'Net fee per contract offered, in payoff units',16,GREY),
          label(14,354,'B    How many projects reach a partner?',22,NAVY,700),
          label(470,354,'Share of all eligible candidates',16,GREY)]
    a.append(f'<rect x="{X(0)}" y="{Y(2.75)}" width="754" height="88" fill="#e9f6f3"/>')
    a.append(f'<rect x="{X(0)}" y="{Y(0)}" width="754" height="128" fill="#fff5ef"/>')
    for z in [2,1,0,-1,-2,-3,-4]:
        a+=[line(84,Y(z),838,Y(z),GREY if z==0 else GRID,1.5 if z==0 else 1),
            label(70,Y(z)+5,('+' if z>0 else '')+str(z).replace('-','−'),16,GREY,500,'end')]
    for t in [0,5,10,15,20]:
        a+=[line(X(t),Y(2.75),X(t),Y(-4),GRID,1,'3 4'),
            line(X(t),P(.4),X(t),P(0),GRID,1,'3 4'),label(X(t),572,str(t),17,GREY,500,'middle')]
    for z in [0,10,20,30,40]:
        a+=[line(84,P(z/100),838,P(z/100)),label(70,P(z/100)+5,str(z)+'%',16,GREY,500,'end')]
    for case,color,ls in [('independent',TEAL,''),('shared',RUST,' stroke-dasharray="10 6"')]:
        rows=[r for r in data if r['case']==case]
        for key,transform in [('fee',Y),('deal_rate',P)]:
            coords=' '.join(f"{X(r['delay']):.2f},{transform(float(r[key])):.2f}" for r in rows if r[key]!='')
            a.append(f'<polyline points="{coords}" fill="none" stroke="{color}" stroke-width="4" stroke-linejoin="round"{ls}/>')
    a+=[label(97,119,'Partner pays lab',16,TEAL,600),
        label(97,287,'Lab pays partner',16,RUST,600),
        point(X(10),Y(0),TEAL,6),label(X(10)+12,Y(0)-12,'Fee crosses zero',16,TEAL,600),
        point(X(20),Y(-.75),TEAL,5),label(821,Y(-.75)+23,'−0.75',16,TEAL,700,'end'),
        point(X(12.35),P(.156455),RUST,5),label(X(12.35)+6,P(.156455)-15,'15.6% peak',16,RUST,700,'middle'),
        point(X(20),P(.375),TEAL,5),label(820,P(.375)+24,'37.5%',16,TEAL,700,'end'),
        label(460,604,'Delay until the lab can test this candidate itself (years)',18,NAVY,600,'middle'),
        label(14,639,'Gaps in A mean no offer. In B those projects count as zero deals. Outside cost rises by 0.30 per year only in the dashed case.',14,GREY)]
    save('who_pays',a)


def evidence():
    rows=sorted(load('als_2027_1.csv'),key=lambda r:float(r['allocated_pct_of_requested']))
    a=start(433,'Allocated shifts as a share of requested shifts at 19 ALS beamlines, January–June 2027 allocation cycle.')
    a+=[label(10,22,'OBSERVED   /   BERKELEY LAB ADVANCED LIGHT SOURCE',14,GREY,700),
        label(10,62,'How much requested equipment time was allocated?',24,NAVY,700),
        label(10,93,f'{ALLOCATED:,} of {REQUESTED:,} requested shifts across 19 beamlines   ·   January–June 2027 allocation cycle',17,GREY)]
    Y=lambda rate:335-2.07*rate
    for z in [0,25,50,75,100]:
        a+=[line(63,Y(z),861,Y(z)),label(52,Y(z)+5,str(z)+'%',15,GREY,500,'end')]
    for i,r in enumerate(rows):
        x=82+i*42
        v=int(r['allocated_pct_of_requested'])
        special=r['partial_tie_flagged']=='yes'
        c=RUST if special else TEAL
        a+=[f'<rect x="{x-14}" y="{Y(v)}" width="28" height="{335-Y(v)}" fill="{c}"/>',
            label(x,Y(v)-7,str(v),15,c,700,'middle'),
            f'<g transform="translate({x+3},347) rotate(-47)">'+label(0,0,r['beamline'],14,c if special else GREY,600,'end')+'</g>']
    a += [label(10,418,'Orange marks beamline 8.3.2, where only some proposals tied at the cutoff received time. Each bar is one beamline.',15,GREY)]
    save('equipment_time',a)


if __name__=='__main__':
    main()
    evidence()

