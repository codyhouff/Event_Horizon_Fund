"""Draw the local figures, build the printable note and package a standalone calculator."""
from pathlib import Path
import re, csv, json
from html import escape
import markdown
from weasyprint import HTML

HOME=Path(__file__).resolve().parents[1]
DATA=HOME/"model"
ART=HOME/"figures"
ART.mkdir(exist_ok=True)


def begin(h):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" width="960" height="{h}" viewBox="0 0 960 {h}" font-family="Segoe UI, Arial, sans-serif">',
            f'<rect width="960" height="{h}" rx="12" fill="#edf4f4"/>']


def rect(x,y,w,h,fill,r=4):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}"/>'


def label(x,y,t,size=16,color="#13334b",anchor="start",weight=500):
    return f'<text x="{x}" y="{y}" fill="{color}" font-weight="{weight}" text-anchor="{anchor}" font-size="{size}">{escape(t)}</text>'


def design():
    s=begin(290)
    s.extend([label(24,30,"One 1 GW campus",22,weight=700),label(935,29,"Concept only   /   10 separately isolatable 100 MW halls",16,anchor="end")])
    for i in range(2):
        x=20+i*744
        s.extend([rect(x,48,175,126,"#163b52"),label(x+87,78,["Electricity","Cooling"][i],19,"#fff","middle",700)])
        for j,t in enumerate([["1.20 GW peak","Dual feeds","Local ride-through"],["Dry coolers","Trim chillers","Closed loops"]][i]):
            s.append(label(x+87,106+24*j,t,16,"#d1f3ec","middle"))
    for x in [195,725]:
        for y in [79,137]:
            s.append(rect(x,y,39,5,"#7096a0"))
    for i in range(10):
        x=234+(i%5)*100
        y=48+i//5*68
        s.extend([rect(x,y,91,58,"#096e66"),label(x+45,y+23,f"HALL {i+1:02d}",15,"#fff","middle",700),
                  label(x+45,y+44,"100 MW",15,"#d6f6ee","middle")])
    s.append(rect(24,190,912,2,"#bcced2"))
    s.append(label(24,223,"100 GW across 20 groups",20,weight=700))
    s.append(label(24,251,"Each square represents 5 × 1 GW campuses.",15))
    for i,(name,n,c) in enumerate([("ERCOT",6,"#08695e"),("SPP",4,"#357b9c"),("MISO",5,"#b46534"),("PJM",5,"#504783")]):
        x=371+i*146
        s.append(label(x,219,f"{name}   {n*5} GW",16,weight=700))
        for j in range(n): s.append(rect(x+21*j,231,17,23,c,2))
    s.append(label(24,278,"Illustrative regional mix. Sites must secure their own generation, fiber, grid access and approvals.",14,"#476274"))
    (ART/"design.svg").write_text("\n".join(s+["</svg>"]),encoding="utf-8")


def load(file):
    with (DATA/file).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def week():
    rows=load("stress_week.csv")
    s=begin(308)
    s.append(label(21,29,"A difficult week for wind, solar and four hours of storage",22,weight=700))
    s.append(label(21,53,"ERCOT shape at 100 GW IT scale    /    25 January, 15:00 to 1 February, 14:00 UTC    /    2025 hourly pattern",15))
    for y in [0,50,100]:
        s.extend([rect(66,240-y*1.48,864,1,"#bfced1"),label(56,245-y*1.48,str(y),15,anchor="end")])
    s.append(label(56,83,"GW",14,anchor="end"))
    for i,r in enumerate(rows):
        y=240
        for v,c in [(min(103.5,float(r["vre_gw"])),"#137b70"),(float(r["discharge_gw"]),"#4d6dba"),(float(r["shortfall_gw"]),"#ce633b")]:
            h=1.48*v
            if h>.001: s.append(rect(66+i*864/168,y-h,5.23,h,c,0))
            y-=h
    s.extend([label(930,79,"103.5 GW load",14,anchor="end",weight=700),rect(66,86,864,1.3,"#132f43",0)])
    for day in range(7):
        s.append(label(66+(day+.5)*864/7,260,"Day "+str(day+1),14,anchor="middle"))
    for x,c,t in [(66,"#137b70","Wind and solar serving load"),(370,"#4d6dba","Battery discharge"),(605,"#ce633b","Unserved   ·   5.09 TWh in 7 days")]:
        s.extend([rect(x,277,17,15,c),label(x+23,291,t,16)])
    (ART/"week.svg").write_text("\n".join(s+["</svg>"]),encoding="utf-8")


CSS="""
@page {size:Letter;margin:.70in .65in .66in;
@top-left{content:"EVENT HORIZON FUND     /     INFRASTRUCTURE";color:#046c63;letter-spacing:1.1px;font:bold 8pt "Segoe UI"}
@top-right{content:"21 DEC 2026";color:#446278;letter-spacing:1px;font:bold 8pt "Segoe UI"}
@bottom-left{content:"100 GW    /    SITE SELECTION AND SYSTEM DESIGN";color:#496575;letter-spacing:1px;font:bold 7.5pt "Segoe UI"}
@bottom-right{content:counter(page) "    /    " counter(pages);font:bold 8pt "Segoe UI";color:#046c63}}
body{margin:0;font:10.45pt/1.4 "Segoe UI",sans-serif;color:#21384c}
article{break-before:page;border-top:2.6pt solid #076e64}
article:first-child{break-before:auto}
h1,h2,h3{font-weight:700;color:#153448;margin:12pt 0;line-height:1.13}
h1{font-size:25pt;letter-spacing:-.7pt;margin-bottom:5pt}h1+p{font-size:9pt;color:#536f83}
h2{font-size:20.8pt;letter-spacing:-.47pt;margin-bottom:14pt}h3{color:#07685c;font-size:12.8pt;margin:12pt 0 6pt}
p,ol{margin:0 0 8pt}ol{padding-left:18pt}li{margin-bottom:6pt}a{color:#006979;text-underline-offset:1.3pt}
blockquote{background:#e6f3ef;border-left:3pt solid #0c7767;margin:9pt 0;padding:10pt 11pt;font-size:10.5pt}
blockquote p{margin:0} strong{color:#113048}
img{width:100%;display:block}table{border-collapse:collapse;width:100%;font-size:9.5pt;line-height:1.27;margin:8pt 0 11pt}
td,th{padding:5.3pt 6pt;vertical-align:top;text-align:left;border-bottom:.5pt solid #d5e3e6}
th{color:#fff;font-weight:600;vertical-align:middle;background:#193f56}
td:first-child{color:#17374e;width:25%;font-weight:600}
tr:nth-child(even) td{background:#eff5f6}
#s1{font-size:10pt;line-height:1.32}#s1 img{width:94%;margin:auto}
#s1 td:first-child,#s3 td:first-child,#s4 td:first-child,#s6 td:first-child,#s12 td:first-child{width:19%}
#s3 td:nth-child(2),#s6 td:nth-child(2){width:37%}
#s5,#s8,#s11,#s12{font-size:10.2pt;line-height:1.36}
#s3 table,#s6 table,#s8 table{font-size:9.4pt}
#s8 td:first-child,#s10 td:first-child{width:39%}
#s8 tr:nth-child(2) td{background:#dcf1ea}
#s9 img{width:95%;margin:auto}
#s12 td:nth-child(2){width:34%}
.files{font-size:8.8pt;color:#486780}
"""
def pdf():
    src=(HOME/"README.md").read_text(encoding="utf-8")
    parts=re.split(r"(?m)(?=^## )",src)
    pages=[]
    for n,section in enumerate(parts,1):
        if n==1:
            section=section.split("[PDF]")[0]+'<p class="files">Companion files  ·  100GW_lab.html  ·  model/README.md  ·  model/power_cases.csv</p>'
        if n==12:
            section=section.split("[Source data and cost")[0]+'<p class="files">See model/README.md for sources, equations, limitations and instructions for rerunning the analysis.</p>'
        section=re.sub(r"(?<!!)\[([^\]]+)\]\((?!https?://)([^)]+)\)",r"\1",section)
        content=markdown.markdown(section,extensions=["tables","sane_lists"])
        pages.append(f'<article id="s{n}">{content}</article>')
    doc=HTML(string='<html lang="en"><meta charset="utf-8"><title>Where to build 100 GW of AI compute</title><style>'+CSS+'</style><body>'+''.join(pages)+'</body></html>',base_url=HOME.as_uri()+"/").render()
    print(len(pages),"chapters",len(doc.pages),"pages")
    doc.write_pdf(HOME/"100GW_study.pdf")


def dashboard():
    cases=[r for r in load("power_cases.csv") if r["test"]=="base"]
    template=(DATA/"dashboard.in").read_text(encoding="utf-8")
    for key,source in (("DESIGN","design.svg"),("WEEK","week.svg")):
        template=template.replace("<!--"+key+"-->",(ART/source).read_text(encoding="utf-8"))
    sweep=[[float(r[key]) for key in ("wind_gw","solar_gw","gas_twh","direct_co2_reduction_pct","low_wind_reduction_pct","usd_mwh")] for r in load("sweep.csv")]
    template=template.replace("/*SEARCH*/null",json.dumps(sweep,separators=(",",":")))
    (HOME/"100GW_lab.html").write_text(template.replace("/*SCENARIOS*/null",json.dumps(cases)),encoding="utf-8")


if __name__=="__main__":
    design()
    week()
    pdf()
    dashboard()
