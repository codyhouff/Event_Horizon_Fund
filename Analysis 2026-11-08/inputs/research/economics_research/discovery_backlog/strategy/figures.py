"""Rebuild the three illustrative figures with Python 3.10+ and the standard library.
The two CSVs contain scenario assumptions in percent. The timing calculation uses
a separate hypothetical battery project with its own product launch dates.
"""
from pathlib import Path
from math import exp, log, isclose
from xml.etree.ElementTree import Element, SubElement, ElementTree
import csv

ROOT = Path(__file__).resolve().parent
INK, TEAL, GOLD, GREY = '#153750', '#00766c', '#a4531b', '#4b6574'


def chart(width, height, title, desc):
    root = Element('svg', xmlns='http://www.w3.org/2000/svg', width=str(width),
                   height=str(height), viewBox=f'0 0 {width} {height}', role='img')
    SubElement(root, 'title').text = title
    SubElement(root, 'desc').text = desc
    return root


def rect(root, x, y, w, h, fill):
    SubElement(root, 'rect', x=str(x), y=str(y), width=str(w), height=str(h), fill=fill)


def label(root, x, y, text, size=19, color=INK, weight=400, anchor='start'):
    attrs = {'font-family': 'Segoe UI, Arial, sans-serif', 'font-weight': str(weight),
             'font-size': str(size), 'text-anchor': anchor}
    SubElement(root, 'text', x=str(x), y=str(y), fill=color, **attrs).text = text


def save(root, file):
    ElementTree(root).write(ROOT / file, encoding='utf-8', xml_declaration=True)


def portfolio():
    with (ROOT / 'portfolio_shares.csv').open(encoding='utf-8-sig', newline='') as f:
        title, *rows = csv.reader(f)
    numbers = [[int(x) for x in row[1:]] for row in rows]
    assert len(rows) == 7 and title[1:] == ['12 months', '1–3 months', 'Same time']
    assert all(len(row) == len(title) for row in rows)
    central = title[1:].index('1–3 months')
    assert all(sum(column) == 100 for column in zip(*numbers))
    assert all(0 <= n <= 50 for row in numbers for n in row)
    fig = chart(980, 525, 'Illustrative allocation by expected ASI lead',
                'Each column sums to 100 percent of projects. The one-to-three-month case is shaded. '
                'Shares are assumed. Within each cell a full bar represents 50 percent.')
    left, col = 320, 220
    rect(fig, 0, 0, 980, 58, INK)
    rect(fig, left+central*col, 0, col, 58, TEAL)
    label(fig, 13, 36, title[0], 20, 'white', 600)
    for i, name in enumerate(title[1:]):
        label(fig, left+col*(i+.5), 36, name, 20, 'white', 600, 'middle')
    for j, (row, data) in enumerate(zip(rows, numbers)):
        y = 58 + j*60
        rect(fig, 0, y, 980, 60, '#f2f6f7' if j % 2 else 'white')
        rect(fig, left+central*col, y, col, 60, '#ddf1ec' if j % 2 else '#e8f6f2')
        label(fig, 13, y+36, row[0], 20, INK, 600)
        for i, pct in enumerate(data):
            x = left + i*col
            label(fig, x+col/2, y+26, f'{pct}%', 21, TEAL if i==central else INK, 700 if i==central else 600, 'middle')
            rect(fig, x+24, y+37, 172, 7, '#d6e2e5')
            rect(fig, x+24, y+37, 172*pct/50, 7, TEAL if i==central else '#396581')
        rect(fig, 0, y+59, 980, 1, '#d1dfe4')
    rect(fig, 0, 478, 980, 47, '#e7eef2')
    label(fig, 13, 508, 'Total projects', 19, INK, 700)
    for i in range(len(title)-1):
        label(fig, left+col*(i+.5), 508, '100%', 19, INK, 700, 'middle')
    save(fig, 'portfolio_shares.svg')


def development_budget():
    """Illustrative annual expenditure shares, distinct from counts of projects."""
    with (ROOT / 'development_budget.csv').open(encoding='utf-8-sig', newline='') as f:
        header, *rows = csv.reader(f)
    palette = [INK, '#366b8f', TEAL, '#71b7ac', '#badcd5', '#f1c18c']
    assert len(header) == len(palette)+1
    assert [int(r[0]) for r in rows] == [1, 3, 5, 10]
    fig = chart(980, 340, 'Hypothetical shares of annual development spending',
                'Each bar sums to 100 percent. The first five areas support the lab’s own AI. '
                'The sixth covers products for other industries. Shares are assumptions.')
    label(fig, 4, 23, 'Share of the lab’s annual development budget', 22, INK, 600)
    label(fig, 972, 22, 'Illustrative scenario', 19, GREY, 400, 'end')
    for i, name in enumerate(header[1:]):
        x = (4, 320, 632)[i % 3]
        y = 48 + 34*(i//3)
        rect(fig, x, y, 23, 20, palette[i])
        label(fig, x+33, y+17, name, 20, INK, 500)
    for i, (year, *values) in enumerate(rows):
        shares = [int(value) for value in values]
        assert len(shares) == len(palette) and sum(shares) == 100
        assert min(shares) >= 5, 'A smaller share requires an external label.'
        x, y = 112, 125+i*55
        label(fig, 4, y+28, f'Year {year}', 21, INK, 600)
        for j, pct in enumerate(shares):
            width = 8.6*pct
            rect(fig, x, y, width, 43, palette[j])
            label(fig, x+width/2, y+28, f'{pct}%', 19 if pct < 10 else 20,
                  'white' if j < 3 else '#102b40', 600, 'middle')
            x += width
    save(fig, 'development_budget.svg')


# Years to first sale, present value in $bn if first, and chart color.
OPTIONS = {'License': (.5, 1.5, GOLD), 'Partner': (1.5, 4, TEAL), 'Build': (5, 10, INK)}
LATE = .2


def value(route, mean_years):
    years, first, _ = OPTIONS[route]
    return LATE + (first-LATE)*exp(-years/mean_years)


def crossover(a, b):
    ta, va, _ = OPTIONS[a]
    tb, vb, _ = OPTIONS[b]
    m = (ta-tb)/log((va-LATE)/(vb-LATE))
    assert isclose(value(a, m), value(b, m))
    assert all(value(c, m) <= value(a, m)+1e-9 for c in OPTIONS)
    return m


def battery():
    p = crossover('License', 'Partner')
    q = crossover('Partner', 'Build')
    print('Switch points, mean years to first competing product:', p, q)
    for m in (.5, 1, 2, 5):
        print('Mean years:', m, {route: f'{value(route,m):.2f}' for route in OPTIONS})
    fig = chart(980, 398, 'When does each battery strategy pay most?',
                'Illustrative expected present values. Licensing leads below 0.93 years, '
                'partnership leads up to 3.69 years, and internal development leads thereafter.')
    def x(m):
        return 70+886*(m-.25)/5.75
    def y(v):
        return 323-48*v
    label(fig, 4, 24, 'Expected value to the lab ($ billions)', 19, INK, 600)
    for (route, (_, _, color)), x0 in zip(OPTIONS.items(), [505, 682, 846]):
        rect(fig, x0, 13, 35, 5, color)
        label(fig, x0+45, 23, route, 19, color, 600)
    for a, b, name, color, pale in [(.25,p,'License',GOLD,'#faefe2'),
                                    (p,q,'Partner',TEAL,'#e1f4ed'),
                                    (q,6,'Build',INK,'#e8eff4')]:
        rect(fig, x(a), 44, x(b)-x(a), 33, pale)
        label(fig, (x(a)+x(b))/2, 67, name, 18, color, 700, 'middle')
    for v in range(6):
        rect(fig, 70, y(v), 886, 1.2, '#cedce2' if v else '#728b99')
        label(fig, 53, y(v)+6, str(v), 17, GREY, 400, 'end')
    for m in (.25,1,2,3,4,5,6):
        rect(fig, x(m), 323, 1, 6, '#728b99')
        label(fig, x(m), 350, str(m), 17, GREY, 400, 'middle')
    for m in (p,q):
        SubElement(fig,'path',d=f'M{x(m)} 77 V323',stroke='#8398a3',
                   **{'stroke-width':'1.7','stroke-dasharray':'5 5'})
    for name, (_, _, color) in reversed(list(OPTIONS.items())):
        points = [(.25 + 5.75*i/575) for i in range(576)]
        path = 'M'+' L'.join(f'{x(m):.2f},{y(value(name,m)):.2f}' for m in points)
        SubElement(fig,'path',d=path,fill='none',stroke=color,**{'stroke-width':'4.5'})
    for m in (p,q):
        cy=y(value('Partner',m))
        SubElement(fig,'circle',cx=str(x(m)),cy=str(cy),r='6',fill='white',stroke=INK,
                   **{'stroke-width':'3'})
        label(fig, x(m)+12, cy-34, f'{m:.2f} yr', 18, INK, 700)
    label(fig, 513, 387, 'Mean time until the first competing product launches (years)', 20, INK, 600, 'middle')
    save(fig, 'battery_choice.svg')


if __name__ == '__main__':
    portfolio()
    development_budget()
    battery()
