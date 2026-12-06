#!/usr/bin/env python3
"""Copy the main site's About page (about.html) into concept-v4 as about/index.html,
inside concept-v4's own header, mobile menu and footer.

Run from the repository root:  python3 concept-v4/src/make_about.py"""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SITE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'site')   # this concept folder (concept-v4)
main = open(os.path.join(ROOT, 'about.html'), encoding='utf-8').read()
tpl = open(os.path.join(SITE, 'states', 'index.html'), encoding='utf-8').read()   # a concept-v4 page one folder deep
R = '../'
EMAIL = 'info@rea.gov.ng'

# concept-v4 head with the main page's title and description
head = tpl[:tpl.index('</head>')]
head = re.sub(r'<title>[^<]*</title>', re.search(r'<title>[^<]*</title>', main).group(0), head)
desc = re.search(r'<meta name="description"[^>]*>', main).group(0)
head = re.sub(r'<meta name="description"[^>]*>', desc, head) if '<meta name="description"' in head else head.replace('</title>', '</title>\n    ' + desc, 1)
head = head.replace('family=Source+Serif+4:wght@600;700&family=Source+Sans+3:wght@400;500;600;700', 'family=Inter:wght@400;500;600;700')
head = re.sub(r'\s*<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/leaflet/[^"]*">', '', head)

chrome_top = tpl[tpl.index('<body'):tpl.index('<main id="main">')]
chrome_top = re.sub(r'<body[^>]*>', '<body class="page-about">', chrome_top, count=1)
footer = tpl[tpl.index('<footer'):tpl.index('</footer>') + len('</footer>')]

# the main page's About content, with paths and links adjusted for concept-v4
body = main[main.index('<section class="phero'):main.index('</main>')]
band = main[main.index('<section class="support-band"'):main.index('<footer')] if '<section class="support-band"' in main else ''   # funding partners strip, outside <main> on the main site
body = body.replace('src="assets/', f'src="{R}assets/').replace('href="index.html"', f'href="{R}index.html"')
body = body.replace('href="power-sector.html#targets">See progress on the power sector page', 'href="https://apps.nigeriase4all.gov.ng/power-sector?grid_buffer=3" target="_blank" rel="noopener">See progress on the power sector webmap')
body = re.sub(r'(Find investment opportunities, case studies and market intelligence\.</p><a class="link" )href="#"', r'\1href="https://deepaccrete.github.io/NESP-OSIP-HTML/homepage.html"', body)
body = body.replace('mailto:[contact@rea.gov.ng]', f'mailto:{EMAIL}').replace('[contact@rea.gov.ng]', EMAIL)
# Dec 2026: no "Request or share data" section (replaced by the Contact page) and no "With financial support of" group
body = re.sub(r'\s*<section class="sec field" id="data-requests">.*?</section>', '', body, count=1, flags=re.S)
body = body.replace('<a href="#data-requests">Data requests</a>', '')
band = re.sub(r'\s*<div class="grp"><span class="lbl">With financial support of</span>.*?</div>', '', band, count=1, flags=re.S)
# Dec 2026 (client review): platform history dates
TL_OLD = re.search(r'<li><span class="when">NESP Phase III</span>.*?</li>', body, re.S)
assert TL_OLD, 'timeline item not found'
body = body.replace(TL_OLD.group(0),
    '<li><span class="when">October 2025</span><div><b>NESP Phase III: grid coverage completed</b><p>The medium-voltage grid data survey is completed in the remaining 14 states and the FCT, covering all 36 states and the FCT.</p></div></li>'
    '<li><span class="when">December 2026</span><div><b>Socio-economic survey of 60 settlements</b><p>Field teams survey 60 settlements in Gombe, Kano and Ogun states.</p></div></li>')
# Dec 2026 (client review): NESP text, and the NESP logo beside the heading
m = re.search(r'(<section class="sec field" id="nesp">.*?<div class="prose">)(.*?)(<div class="funders">)', body, re.S)
assert m, 'NESP section not found'
NESP_TEXT = ('<p>The Nigerian Energy Support Programme (NESP) is a technical assistance programme co-funded by the European Union and the German Federal Ministry for Economic Cooperation and Development (BMZ) and implemented by the Deutsche Gesellschaft für Internationale Zusammenarbeit (GIZ) GmbH in collaboration with the Federal Ministry of Power. It aims to foster investments in a domestic renewable energy and energy efficiency sector.</p>\n'
             '<p>Through its Sustainable Energy Planning and Access component, NESP developed the Nigeria Electrification Atlas.</p>\n')
body = body[:m.start(2)] + NESP_TEXT + body[m.end(2):]

# Dec 2026 (client review WP-1, rows 2, 4, 5, 6, 50)
# 2: the first two timeline points become one, dated July 2022
tl = re.search(r'<li><span class="when">2018–2023</span>.*?</li>\s*<li><span class="when">2022</span>.*?</li>', body, re.S)
assert tl, 'first timeline points not found'
body = body.replace(tl.group(0), '<li><span class="when">July 2022</span><div><b>NESP Phase II and version 3 of the platform</b><p>The medium-voltage (11 kV and 33 kV) grid is mapped across 22 states and 700 rural settlements are surveyed on site. The platform is relaunched as a geospatial data repository for the energy sector, with interactive maps and open downloads.</p></div></li>')
# 50: "Why a new name" starts with where the platform came from
wn = re.search(r'(<h3>Why a new name</h3>\s*<p>).*?(</p>)', body, re.S)
assert wn, 'Why a new name not found'
body = body.replace(wn.group(0), wn.group(1) + 'The platform was initially launched as Nigeria SE4ALL, to share the grid and settlement data collected under the Nigerian Energy Support Programme. That name was often confused with the global Sustainable Energy for All (SEforALL) initiative, with which the platform has no institutional link. It now covers the whole electrification picture, from the grid to off-grid settlements and field surveys, so it has become the Nigeria Electrification Atlas, run by the Rural Electrification Agency.' + wn.group(2))
# 4: no "Development partners" block in the NESP section; the NESP text already states who funds and implements it
body = re.sub(r'\s*<div class="funders[^"]*">.*?</div>(?=\s*</div>)', '', body, count=1, flags=re.S)
# 5: no Stakeholders section, hero card or sub-navigation link
body = re.sub(r'\s*<section class="sec" id="stakeholders">.*?</section>', '', body, count=1, flags=re.S)
body = re.sub(r'\s*<a class="[^"]*" href="#stakeholders">.*?</a>', '', body, count=1, flags=re.S)
body = body.replace('<a href="#stakeholders">Stakeholders</a>', '')
# 1: shorter intro (WP-1 row 1, from the old About page's framing)
lead = re.search(r'<p class="lead">Nigeria Electrification Atlas is Nigeria’s government-owned.*?</p>', body, re.S)
assert lead, 'About intro not found'
body = body.replace(lead.group(0), '<p class="lead">The Nigeria Electrification Atlas is Nigeria’s national geospatial platform for electrification planning. It brings the medium-voltage grid, mapped settlements, field surveys and existing mini-grids together, for grid and off-grid options alike. Run by the Rural Electrification Agency, it gives planners, developers and investors one shared evidence base.</p>')
# WP-1 row 3: renewable energy targets without the past 2020 dates
re_old = re.search(r'(Specifically, Nigeria’s renewable energy targets are:</p><ul>).*?(</ul>)', body, re.S)
assert re_old, 'renewable targets not found'
body = body.replace(re_old.group(0), re_old.group(1) + '<li>By 2030, renewable energy is expected to contribute about 30% of the available electricity mix.</li><li>A 19% contribution of hydroelectricity (large and small hydro) to the generation mix by 2030.</li><li>A 2% contribution of wind energy to the generation mix by 2030.</li><li>A 19% contribution of solar energy (PV and solar thermal) to the generation mix by 2030.</li><li>A 3% power generation capacity from biomass by 2030.</li>' + re_old.group(2))
# energy efficiency targets without the past 2015/2016/2020 milestones (Dec 2026)
ee_old = re.search(r'(<h3>Energy efficiency</h3>.*?<div class="tg-b"><ul>).*?(</ul>)', body, re.S)
assert ee_old, 'energy efficiency targets not found'
body = body[:ee_old.start()] + ee_old.group(1) + '<li>Efficient lighting (at least five times more efficient than incandescent lamps) will be used by almost 100% of households by 2030.</li><li>For high-energy-consuming sectors (transport, power and industry), efficient energy technologies will be progressively introduced, along with demand-side management measures such as peak load management where possible. Compared with the 2015 level, energy efficiency will increase by 50% by 2030.</li><li>Energy audits will be compulsory for all high-energy-consuming sectors and public buildings.</li>' + ee_old.group(2) + body[ee_old.end():]
# 6: the funding logos now live in the footer, so no strip at the bottom of this page
band = ''
page = (head.rstrip() + '\n</head>\n' + chrome_top + '<main id="main">\n' + body + '</main>\n' + band.replace('src="assets/', f'src="{R}assets/') + footer + '\n'
        f'<script>window.PAGE={{"root": "{R}", "kind": "about"}};</script>\n<script src="{R}assets/js/v9.js"></script>\n</body>\n</html>\n')
os.makedirs(os.path.join(SITE, 'about'), exist_ok=True)
out = os.path.join(SITE, 'about', 'index.html')
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from clean_footer import fix as _cf; page = _cf(page)
open(out, 'w', encoding='utf-8').write(page)
print('wrote', out, len(page))
