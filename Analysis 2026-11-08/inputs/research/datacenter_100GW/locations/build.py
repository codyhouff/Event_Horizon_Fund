"""Create the standalone site comparison. All monetary inputs are in 2026 USD."""
from pathlib import Path
from html import escape
import re, csv, json
from math import isclose
from weasyprint import HTML

ROOT = Path(__file__).resolve().parent
URL = {
    "bcg": "https://www.bcg.com/publications/2026/space-based-data-centers-cost-outlook",
    "launch": "https://www.research.google/blog/exploring-a-space-based-scalable-ai-infrastructure-system-design/",
    "heat": "https://arxiv.org/abs/2604.27197",
    "water": "https://english.shanghai.gov.cn/en-Latest-WhatsNew/20260601/89a94ac072f842eeacf82fcf0cce8261.html",
    "barge": "https://www.datacenterdynamics.com/en/news/nautilus-sells-floating-barge-data-center-in-california/",
    "mine": "https://www.lefdalmine.com/data-center/cooling",
    "sh": "https://datacenters.google/intl/da/locations/hamina-finland/",
    "jll": "https://www.jll.com/en-us/insights/market-outlook/global-data-centers",
    "natick": "https://news.microsoft.com/source/features/sustainability/project-natick-underwater-datacenter/",
    "survey": "https://www.datacenterdynamics.com/en/analysis/underwater-data-centers-floating-compute-at-sea-us-china/",
    "oracle": "https://www.oracle.com/data-centers/abilene/",
    "samsung": "https://www.koreawindintel.com/samsung-heavy-industries-100-mw-us-floating-data-center-project-approaches-potential-contract/",
    "off": "https://www.aikidotechnologies.com/news-stories/aikido-announces-first-ai-grade-floating-datacenter",
    "sat": "https://stifelinstitutional.com/wp-content/uploads/2024/06/STIFEL-Satcoms-Muskonomics-Challenge-Industry-Brief.pdf#page=12",
    "sun": "https://blog.google/innovation-and-ai/models-and-research/google-research/project-suncatcher-satellite-response/"
}

# Earth rows price incremental civil works, connections and avoided plant in $M per IT MW.
# Low and high are net sensitivities. Factors measure extra hurdles relative to land.
# Orbit uses USD/kg for launch and for non-IT spacecraft instead.
SITES = [
    # site, group, points, [delivery, power+fiber, cooling, service, permissions], additions, credit, low, high
    ("Conventional campus", "Land", 77, [0,0,0,0,0], 0,0,0,0,0),
    ("Coastal, servers ashore", "Land", 16, [0,0,1,1,1], .8,.4,.7,-.5,2),
    ("Underground / mine", "Land", 3, [2,1,1,1,1], 2.5,1,1.5,-1,6),
    ("Floating in port", "Sea", 2, [2,2,1,2,2], 4,1.5,2.5,-2,8),
    ("Submerged pods", "Sea", 1, [3,3,2,4,3], 6,4,2,-1,18),
    ("Open-ocean platform", "Sea", .5, [3,3,2,3,3], 8,5,2,2,25),
    ("Low Earth orbit", "Space", .5, [4,4,4,4,4], None,None,None,None,None)
]
IT, FACILITY, GENERATION = 2500, 1130, 543.6  # $B
BASE = IT+FACILITY+GENERATION
KG_PER_KW = 40
# Launch and non-IT platform cost per kg of total deployed mass
ORBIT = [(200,500), (1000,1000), (1500,3000)]


def money(x):
    return f"${x/1000:.2f}T"


def cells(seq):
    return "<tr>"+"".join(f"<td>{x}</td>" for x in seq)+"</tr>"


def build():
    rows, table, rating, inputs = [], "", "", []
    for name,group,points,factors,a,b,credit,low,high in SITES:
        orbital=group=="Space"
        if orbital:
            costs = [IT+KG_PER_KW*.1*(up+bus) for up,bus in ORBIT]
        else:
            costs = [BASE+100*net for net in (low,a+b-credit,high)]
        assert costs[0]<=costs[1]<=costs[2] and len(factors)==5 and all(0<=f<=4 for f in factors)
        inc = costs[1]-BASE
        score = sum(factors)
        extra = "Base" if not inc else (f"+${inc:.0f}B" if inc<1000 else "+"+money(inc))
        change = "—" if not inc else f"+{100*inc/BASE:.1f}%"
        table += cells([escape(name),f"<b>{points:g}</b>",money(costs[1]),extra,change,f"+{score}" if score else "0"])
        rating += cells([escape(name),*factors,f"<b>{score}</b>"])
        inputs.append([name,points,*[round(x-IT,4) for x in costs],score])
        for i,total in enumerate(costs):
            rows.append(dict(site=name,group=group,importance_points=points,
                site_case=["favorable","central","adverse"][i],
                IT_USD_bn=IT,facility_USD_bn=round(total-IT-GENERATION,4) if not orbital else "",
                generation_USD_bn=GENERATION if not orbital else "",
                incremental_site_USD_m_per_MW=round((total-BASE)/100,4) if not orbital else "",
                mass_kg_per_kW=KG_PER_KW if orbital else "",
                launch_USD_per_kg=ORBIT[i][0] if orbital else "",
                platform_USD_per_deployed_kg=ORBIT[i][1] if orbital else "",
                total_USD_bn=round(total,4),extra_USD_bn=round(total-BASE,4),
                pct_vs_conventional=round(100*(total/BASE-1),4),
                delivery=factors[0],power_and_fiber=factors[1],cooling=factors[2],
                service=factors[3],permissions=factors[4],extra_difficulty_of_20=score))
    weights=[sum(s[2] for s in SITES if s[1]==g) for g in ("Land","Sea","Space")]
    assert weights==[96,3.5,.5] and sum(weights)==100 and isclose(BASE,4173.6)
    with (ROOT/"locations.csv").open("w",newline="",encoding="utf8") as f:
        out=csv.DictWriter(f,fieldnames=list(rows[0]))
        out.writeheader()
        out.writerows(rows)
    html=(ROOT/"report.in").read_text(encoding="utf8")
    for k,v in dict(URL,table=table,rating=rating,inputs=json.dumps(inputs)).items():
        html=html.replace("@"+k+"@",v)
    assert not re.search(r"@[a-zA-Z0-9]+@",html)
    (ROOT/"100GW_locations.html").write_text(html,encoding="utf8")
    doc=HTML(string=html,base_url=ROOT.as_uri()+"/").render()
    doc.write_pdf(ROOT/"100GW_locations.pdf")
    print(len(doc.pages),"pages",len(rows),"cost cases",weights)


if __name__=="__main__":
    build()
