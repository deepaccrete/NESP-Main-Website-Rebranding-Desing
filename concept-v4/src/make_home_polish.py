# -*- coding: utf-8 -*-
"""Homepage polish (Dec 2026): each headline figure appears once, every figure checked against the data files
(data/atlas-data.js, data/mg-data.js, GeoServer) or a cited source, duplicate sections removed.
Figures (checked 4 Dec 2026):
  98,517 km MV grid = sum of states.mv_km; 11 and 33 kV = voltage values on distribution_line_mv
  769 surveyed, years 2019-2026 = national.survey; 454,267 settlements / 23.1M buildings = finder.national (all distances)
  3.1M buildings (13.6%) in 110,552 settlements >5 km from MV = finder.national row 5 km
  17,532 off-grid settlements, 3.7M buildings = states.offgrid_clusters / offgrid_buildings (= GeoServer count)
  17,043 km HV, 214 substations = states.hv_km / substations
  312 mini-grids, 22.3 MW, 205,610 connections, 33 states, 10,530 = mg-data.js
  DARES: $750m IDA credit, 17.5 million people = World Bank press release, 15 Dec 2023
Run: python3 concept-v4/src/make_home_polish.py  (safe to run again)"""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__)); P = os.path.join(os.path.dirname(HERE), 'site', 'index.html')
s = open(P, encoding='utf-8').read()
ARROW = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
done = []
def sub(pat, rep, flags=re.S, name=''):
    global s
    s2, n = re.subn(pat, rep, s, count=1, flags=flags)
    done.append((name or pat[:40], n)); s = s2
def section(sid): return r'\s*<section class="[^"]*" id="%s"[^>]*>.*?</section>' % sid

# ---------- hero: no figures in the lead (they sit in the strip just below), clearer actions ----------
sub(r'<p class="lead">769 communities surveyed.*?</p>',
    '<p class="lead">Grid lines mapped on the ground, communities surveyed one by one, and every settlement in Nigeria measured against the grid. See where mini-grids and solar home systems fit, state by state, and take the data with you.</p>', name='hero lead')
sub(r'<div class="hero-cta"><a class="btn btn-leaf" href="#survey">Inside the field survey (<svg.*?</svg>)</a><a class="btn btn-ghost" href="#briefings">Who are you\?</a></div>',
    r'<div class="hero-cta"><a class="btn btn-leaf" href="for/developers/index.html">Electrification Explorer \1</a><a class="btn btn-ghost" href="#survey">Inside the field survey</a></div>', name='hero buttons')
sub(r'<div><svg([^>]*)>(.*?)</svg>Map the country</div>\s*<div><svg([^>]*)>(.*?)</svg>Plan electrification</div>\s*<div><svg([^>]*)>(.*?)</svg>Download open data</div>',
    r'<a href="#explore"><svg\1>\2</svg>Map the country</a>\n                    <a href="for/developers/index.html"><svg\3>\4</svg>Plan electrification</a>\n                    <a href="data/index.html"><svg\5>\6</svg>Download open data</a>', name='pillars')
sub(r'<a class="fc fc2" href="for/developers/index.html"><i></i><span><b>Electrification Explorer</b><small>Every option on one map</small></span>',
    '<a class="fc fc2" href="states/index.html"><i></i><span><b>State profiles</b><small>36 states and the FCT</small></span>', name='floating card')
s = s.replace('alt="Volunteers mapping buildings at the Nigeria SE4ALL mapathon in Abuja"', 'alt="Volunteers mapping buildings at a mapathon in Abuja"')

# ---------- KPI strip: the one place for the headline figures ----------
KPIS = '''<div class="kpis">
        <div class="wrap">
            <div class="kpi">
                <div class="n"><span data-count="98517">98,517</span><sup>km</sup></div>
                <div class="l">of medium-voltage grid mapped</div><div class="s">11 and 33 kV lines · 36 states and the FCT</div>
            </div>
            <div class="kpi">
                <div class="n"><span data-count="769">769</span></div><div class="l">communities surveyed on the ground</div><div class="s">About 100 facts each · 2019–2026</div>
            </div>
            <div class="kpi">
                <div class="n"><span data-count="454267">454,267</span></div><div class="l">settlements mapped across Nigeria</div><div class="s">23.1 million buildings, each with its distance to the grid</div>
            </div>
            <div class="kpi">
                <div class="n"><span data-count="3.1" data-dec="1">3.1</span><sup>M</sup></div><div class="l">buildings more than 5 km from the grid</div><div class="s">13.6% of all buildings · 110,552 settlements</div>
            </div>
        </div>
    </div>'''
sub(r'<div class="kpis">\s*<div class="wrap">.*?</div>\s*</div>\s*</div>\s*</div>(?=\s*</div>\s*</div>)', KPIS, name='kpis')

# ---------- why: no repeated numbers, four short reasons ----------
WHY_IC = re.findall(r'<span class="a-usp-ic">(<svg.*?</svg>)</span>', s[s.find('id="why"'):s.find('id="why"') + 12000], re.S)[:4]
if len(WHY_IC) == 4: WHY_IC = [WHY_IC[0], WHY_IC[2], WHY_IC[3]]      # first build: survey, state and download icons
if len(WHY_IC) >= 3:
    # three qualities of the platform, not previews of the sections below; only the platform's own data
    cards = [
     ('Verified on the ground', 'Field teams mapped the medium-voltage grid line by line and visited communities to record how they use energy and what they already pay for power.'),
     ('Official data, ready for decisions', 'The platform’s own grid, settlement and survey data is turned into answers: an indicative approach for every settlement, its distance to the grid and the nearest substation.'),
     ('Open to everyone', 'Free to explore and download, with no sign-up, for developers, government, investors and researchers alike.'),
    ]
    html = '<div class="a-usps a-usps4 a-why a-why3">' + ''.join(f'\n<div class="a-usp{" a-usp-hero" if k == 0 else ""}"><span class="a-usp-ic">{WHY_IC[k]}</span><h3>{t}</h3><p>{p}</p></div>' for k, (t, p) in enumerate(cards)) + '\n</div>'
    sub(r'<div class="a-usps a-usps4[^"]*">.*?\n</div>(?=</div></section>)', html, name='why cards')

# ---------- field survey ----------
s = s.replace('<h2>What 769 communities told our field teams</h2>', '<h2>What communities told our field teams</h2>')
sub(r'<h3 class="a-h3" style="margin-top:34px">Build-ready communities with the largest markets</h3>',
    '<div class="a-h3row"><div><h3 class="a-h3">61 build-ready communities</h3><p class="sm">No grid, 200+ buildings, businesses already paying for generators, year-round road access, and mobile money or 3G/4G. The three largest:</p></div><a class="link" href="for/developers/index.html">See the surveyed communities in the Electrification Explorer ' + ARROW + '</a></div>', name='build-ready head')

# ---------- remove sections that repeat others ----------
sub(section('briefings'), '', name='remove briefings')      # role cards repeated the Explorer and the state picker
sub(section('finder'), '', name='remove finder')            # a second, smaller Explorer

# ---------- explore by state: figures not shown elsewhere ----------
sub(r'<div class="a-figs">.*?</div></div>(?=\s*<form class="a-pick")',
    '<div class="a-figs"><div><b>17,532</b><span>off-grid settlements</span></div><div><b>3.7M</b><span>buildings in them</span></div>\n<div><b>17,043 km</b><span>of high-voltage lines</span></div><div><b>214</b><span>substations mapped</span></div></div>', name='explore figs')
sub(r'(<p class="sm">Hover a state for its figures; click for the full profile\. Calculated from <a class="a-go" href="data/index.html">the open data</a> on 23 November 2026\.)</p>',
    r'\1 <a class="a-go" href="states/index.html">Compare all states</a></p>', name='compare link')
s = s.replace('<i></i> MV grid (live from GeoServer)</div>', '<i></i> MV grid</div>')

# ---------- mini-grids ----------
s = s.replace('<p class="sub">Three public sources matched site by site, with 17,574 off-grid settlements to compare them against. Free to filter and download.</p>',
              '<p class="sub">Three public sources matched site by site: the platform’s own mini-grid layer, REA data through the Energy Access Explorer, and the NEP project map.</p>')
sub(r'<div class="a-pcell"><b>1,225</b><span>new mini-grids targeted</span><small>by DARES, \$750 million \(REA\)</small></div>',
    '<a class="a-pcell" href="https://www.worldbank.org/en/news/press-release/2023/12/15/nigeria-to-expand-access-to-clean-energy-for-17-5-million-people" target="_blank" rel="noopener"><b>$750M</b><span>DARES programme</span><small>World Bank credit for new or better power for 17.5 million Nigerians, run by REA</small></a>', name='dares')
s = s.replace('<p class="a-next">Find sites near or far from these mini-grids in the <a class="a-go" href="for/developers/index.html">Electrification Explorer</a>.</p>', '')

# ---------- data ----------
sub(r'<div class="facts">.*?</div>\s*</div>(?=\s*<div class="hero-cta")',
    '<div class="facts">\n                    <div><b>SHP · GeoJSON · CSV</b><span>Download formats</span></div><div><b>Nigeria or one state</b><span>Choose the area</span></div>\n                    <div><b>Free</b><span>No sign-up</span></div>\n                </div>', name='data facts')
sub(r'\s*<div class="by-sector">.*?</div>', '', name='by-sector')
s = s.replace('<a href="mailto:info@rea.gov.ng?subject=Data%20request">Request or contribute data</a>', '<a href="contact/index.html">Contact REA about data</a>')
LEG = [('#B45309', 'Off-grid settlement survey', 'Grid, economy, services, access'), ('#475569', 'HV transmission lines', 'Name, voltage, length'),
       ('#B91008', 'MV distribution lines', 'Type, condition, poles, substation'), ('#1E4E79', 'Mini-grids', 'Location, capacity, status'),
       ('#065F46', 'Off-grid settlements', 'Size, distance to grid, services')]
sub(r'<ul class="lv-legend">.*?</ul>', '<ul class="lv-legend">' + ''.join(f'<li><i style="background:{c}"></i><b>{t}</b><span>{d}</span></li>' for c, t, d in LEG) + '</ul>', name='legend')
s = s.replace('aria-label="Five open data layers stacked over a map of Nigeria: power plants and DisCo areas, HV transmission, MV distribution grid, mini-grids, and settlements and buildings"',
              'aria-label="Five open data layers stacked over a map of Nigeria: MV distribution lines, the off-grid settlement survey, off-grid settlements, mini-grids and HV transmission lines"')
SVGT = [('Power plants &amp; DisCos', '11 distribution companies', 'Off-grid settlement survey', 'Grid, economy, services, access'),
        ('HV transmission', 'Transmission network', 'HV transmission lines', 'Name, voltage, length'),
        ('MV distribution grid', 'Field-verified MV lines', 'MV distribution lines', 'Type, condition, poles, substation'),
        ('Mini-grids', 'Existing & planned', 'Mini-grids', 'Location, capacity, status'),
        ('Settlements &amp; buildings', '3.2M+ off-grid buildings', 'Off-grid settlements', 'Size, distance to grid, services')]
for a1, a2, b1, b2 in SVGT + [('MV distribution lines', 'Field-mapped, 11 and 33 kV', 'MV distribution lines', 'Type, condition, poles, substation'), ('Off-grid settlement survey', 'About 100 facts per community', 'Off-grid settlement survey', 'Grid, economy, services, access')]:
    s = s.replace(f'>{a1}</text>', f'>{b1}</text>').replace(f'>{a2}</text>', f'>{b2}</text>')
for a, b in [('aria-label="Power plants &amp; DisCo areas"', 'aria-label="Off-grid settlement survey"'), ('aria-label="Power plants & DisCo areas"', 'aria-label="Off-grid settlement survey"'),
             ('aria-label="HV transmission"', 'aria-label="HV transmission lines"'),
             ('aria-label="Settlements & buildings"', 'aria-label="Off-grid settlements"'), ('aria-label="MV distribution grid"', 'aria-label="MV distribution lines"')]:
    s = s.replace(a, b)
s = s.replace('off-grid settlements, the survey of 769 off-grid communities and existing mini-grids', 'off-grid settlements, the off-grid settlement survey and existing mini-grids')
# ---------- voices ----------
s = s.replace('<div><b>280+</b><span>mapathon participants</span></div>', '<div><b>280+</b><span>mapathon participants (2022)</span></div>')

open(P, 'w', encoding='utf-8').write(s)
for n, k in done: print(('ok  ' if k else 'skip') + ' ' + n)

# figures said once: no repeat of coverage in the data section
s2 = re.sub(r'the off-grid settlement survey and existing mini-grids,\s+across all 36 states and the\s+FCT\.', 'the off-grid settlement survey and existing mini-grids.', s)
if s2 != s: open(P, 'w', encoding='utf-8').write(s2)
s3 = s2.replace('Each surveyed community has a full record of about 100 facts, with its nearest grid line and substation.', 'Each surveyed community has a full record across four themes, with its nearest grid line and substation.')
if s3 != s2: open(P, 'w', encoding='utf-8').write(s3)
# labels inside the stacked-layers drawing: short enough to fit its 640-wide frame
s4 = open(P, encoding='utf-8').read(); s5 = s4
for a, b in [('>Off-grid settlement survey</text>', '>Settlement survey</text>'), ('>Grid, economy, services, access</text>', '>Grid, economy, services</text>'),
             ('>Type, condition, poles, substation</text>', '>Type, condition, substation</text>'), ('>Size, distance to grid, services</text>', '>Size, grid distance, services</text>')]:
    s5 = s5.replace(a, b)
if s5 != s4: open(P, 'w', encoding='utf-8').write(s5)

# ====================== Dec 2026 (2): richer field survey section; no separate mini-grid section ======================
import json, math, sys
sys.path.insert(0, HERE); from state_wkt import dp
SITE = os.path.dirname(P)
_a = open(os.path.join(SITE, 'data', 'atlas-data.js'), encoding='utf-8').read()
A = json.loads(_a[_a.index('{'):_a.rstrip().rstrip(';').rindex('}') + 1])
C = A['communities']; NS = A['national']['survey']
nog = [c for c in C if c['grid'] == 'no']
n_all, n_no = len(C), len(nog)
n_con = sum(c['grid'] == 'yes_connected_national_grid' for c in C); n_pnc = sum(c['grid'] == 'yes_not_connected_national_grid' for c in C)
assert (n_all, n_no, n_con, n_pnc) == (NS['total'], NS['no_grid'], NS['connected'], NS['present_not_connected'])
n_never = sum(bool(c['never_functional']) for c in C)
gen50 = sum((c['bz_gen'] or 0) >= 50 for c in nog); mills = int(sum(c['mills'] or 0 for c in nog)); presses = int(sum(c['presses'] or 0 for c in nog))
hl = sum((c['health'] or 0) > 0 for c in nog); hf = int(sum(c['health'] or 0 for c in nog))
mm = sum(bool(c['mobile_money']) for c in nog); d34 = sum(bool(c['data_3g4g']) for c in nog)
F = NS and A['national']['developer']['fuel']; p22, p26 = int(F['2022']['petrol']), int(F['2026']['petrol']); n26 = F['2026']['n']; st26 = F['2026']['states']
yrs = NS['by_year']; states_n = len({c['state'] for c in C})
pc = lambda a, b: round(100 * a / b)

# small national map: state outlines + every surveyed community
k, X0, Y0 = 40, 2.55, 14.05
pj = lambda x, y: ((x - X0) * k, (Y0 - y) * k)
paths = []
for f in A['geo']['features']:
    g = f['geometry']; polys = g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
    for poly in polys:
        r = poly[0]
        if len(r) < 8: continue
        m = max(range(len(r)), key=lambda i: (r[i][0] - r[0][0]) ** 2 + (r[i][1] - r[0][1]) ** 2)
        rr = dp([tuple(p) for p in r[:m + 1]], .02)[:-1] + dp([tuple(p) for p in r[m:]], .02)
        paths.append('M' + 'L'.join('%.1f,%.1f' % pj(x, y) for x, y in rr) + 'Z')
W, H = (14.75 - X0) * k, (Y0 - 4.2) * k
COL = {'no': '#E8A317', 'yes_not_connected_national_grid': '#B91C1C', 'yes_connected_national_grid': '#065F46'}
dots = ''.join('<circle cx="%.1f" cy="%.1f" r="3.4" fill="%s"/>' % (*pj(c['lon'], c['lat']), COL[c['grid']]) for c in sorted(C, key=lambda c: c['grid'] != 'no'))
SVG = (f'<svg viewBox="0 0 {W:.0f} {H:.0f}" role="img" aria-label="Map of Nigeria with the {n_all} surveyed communities, coloured by grid status">'
       f'<path d="{" ".join(paths)}" fill="#fff" stroke="#C9D6CE" stroke-width="1"/><g stroke="#fff" stroke-width=".8" fill-opacity=".92">{dots}</g></svg>')

ICS = {
 'energy': '<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>',
 'econ': '<path d="M3 21h18M5 21V10l7-5 7 5v11"/><path d="M9 21v-6h6v6"/>',
 'serv': '<path d="M12 3v18M3 12h18"/><rect x="3" y="3" width="18" height="18" rx="4"/>',
 'access': '<path d="M4 20 10 4M20 20 14 4M12 6v2M12 11v2M12 16v2"/>',
 'gen': '<rect x="3" y="7" width="18" height="11" rx="2"/><path d="M7 7V5h4v2M8 12h3l-1 3"/>',
 'fuel': '<path d="M4 21V5a2 2 0 0 1 2-2h6a2 2 0 0 1 2 2v16M3 21h12M14 9h2a2 2 0 0 1 2 2v5a1.5 1.5 0 0 0 3 0V8l-3-3"/><path d="M7 7h4"/>',
 'mill': '<circle cx="12" cy="12" r="3"/><path d="M12 2v4M12 18v4M2 12h4M18 12h4M4.9 4.9l2.8 2.8M16.3 16.3l2.8 2.8M4.9 19.1l2.8-2.8M16.3 7.7l2.8-2.8"/>',
 'health': '<path d="M12 21s-8-5-8-11a4.5 4.5 0 0 1 8-2.8A4.5 4.5 0 0 1 20 10c0 6-8 11-8 11z"/><path d="M12 9v5M9.5 11.5h5"/>',
}
ic = lambda key, cls='sv-ic': f'<span class="{cls}"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICS[key]}</svg></span>'
THEMES = [('energy', 'Energy today', 'Grid status, generators, fuel prices'), ('econ', 'Economy', 'Income, mills, oil presses, shops, crafts, markets'),
          ('serv', 'Services', 'Health facilities, schools, banks, mobile money'), ('access', 'Access', 'Roads by vehicle and season, mobile networks')]
bar = lambda v: f'<span class="sv-bar"><i style="width:{v}%"></i></span>'
CARDS = [
 ('gen', 'Generator dependence', f'{pc(gen50, n_no)}%', 'of communities without grid run half or more of their businesses on generators.', bar(pc(gen50, n_no)), f'{gen50} of {n_no} communities'),
 ('fuel', 'Cost of fuel', f'₦{p26:,}', f'for a litre of petrol in 2026, up from ₦{p22:,} in 2022.',
  f'<span class="sv-pair"><span><small>2022</small>{bar(round(100 * p22 / p26))}<b>₦{p22:,}</b></span><span><small>2026</small>{bar(100)}<b>₦{p26:,}</b></span></span>', f'2026: {n26} communities in {", ".join(st26[:-1])} and {st26[-1]}'),
 ('mill', 'Productive demand', f'{mills:,}', f'grinding mills and {presses:,} oil presses run without grid power.', '', f'{n_no} communities without grid'),
 ('health', 'Health facilities without grid', f'{pc(hl, n_no)}%', f'of communities without grid have a health facility, {hf:,} in all.', bar(pc(hl, n_no)), f'{hl} of {n_no} communities'),
]
seg = lambda n, c, t: f'<span class="sv-seg" style="flex:{n};background:{c}" title="{t}: {n}"></span>'
yr_txt = ', '.join(f'{v} in {y}' for y, v in sorted(yrs.items()))
SURVEY = f'''<section class="sec field sv2" id="survey"><div class="wrap">
<div class="sv-top">
<div class="sv-copy">
<span class="a-kick">National off-grid settlements survey</span><h2>Field evidence to guide national electrification</h2>
<p class="sub">Survey teams visited {n_all} communities in {states_n} states to record grid access, energy spending and economic activity. The findings show where demand for power already exists.</p>
<div class="sv-status"><div class="sv-status-h"><b>Grid status of surveyed communities</b><span>{pc(n_no, n_all)}% have no grid</span></div>
<div class="sv-stack">{seg(n_no, COL['no'], 'No grid')}{seg(n_pnc, COL['yes_not_connected_national_grid'], 'Grid nearby, not connected')}{seg(n_con, COL['yes_connected_national_grid'], 'Connected')}</div>
<ul class="sv-key"><li><i style="background:{COL['no']}"></i><b>{n_no}</b> no grid</li><li><i style="background:{COL['yes_not_connected_national_grid']}"></i><b>{n_pnc}</b> grid nearby, not connected</li><li><i style="background:{COL['yes_connected_national_grid']}"></i><b>{n_con}</b> connected</li></ul>
<p class="sv-foot">In {n_never} communities the grid has never worked.</p></div>
<p class="sv-rec"><span>Recorded in each:</span>{''.join(f'<span class="sv-chip" title="{d}">{ic(k2, "sv-ic sv-ic-s")}{t}</span>' for k2, t, d in THEMES)}</p>
</div>
<figure class="sv-map">{SVG}<figcaption><span><i style="background:{COL['no']}"></i>No grid</span><span><i style="background:{COL['yes_not_connected_national_grid']}"></i>Grid nearby</span><span><i style="background:{COL['yes_connected_national_grid']}"></i>Connected</span><em>Surveys: {yr_txt}</em></figcaption></figure>
</div>
<div class="sv-cards">{''.join(f'<div class="sv-card"><div class="sv-k">{ic(k2)}{t}</div><div class="sv-big">{big}</div><p>{p}</p>{extra}<div class="sv-src">{src}</div></div>' for k2, t, big, p, extra, src in CARDS)}</div>
'''
s = open(P, encoding='utf-8').read()
i = s.index('id="survey"'); i = s.rfind('<section', 0, i)
j = s.index('</section>', i)                               # replace the whole survey section (no build-ready list)
s = s[:i] + SURVEY + '</div></section>' + s[j + len('</section>'):]
s = re.sub(r'\s*<section class="sec" id="projects">.*?</section>', '', s, count=1, flags=re.S)
open(P, 'w', encoding='utf-8').write(s)
print('survey section rebuilt; projects removed:', 'id="projects"' not in s)

# hero: no buttons (Dec 2026)
_h = open(P, encoding='utf-8').read()
_h2 = re.sub(r'\s*<div class="hero-cta"><a class="btn btn-leaf" href="for/developers/index.html">.*?</div>', '', _h, count=1, flags=re.S)
if _h2 != _h: open(P, 'w', encoding='utf-8').write(_h2)

# hero: state comparison lives only in "Explore by state" (Dec 2026)
_h = open(P, encoding='utf-8').read()
_h2 = re.sub(r'\s*<a class="fc fc2" href="states/index.html">.*?</a>', '', _h, count=1, flags=re.S)
_h2 = _h2.replace('See where mini-grids and solar home systems fit, state by state, and take the data with you.', 'See where mini-grids and solar home systems fit, and take the data with you.')
if _h2 != _h: open(P, 'w', encoding='utf-8').write(_h2)

# explore section: no kicker or heading (Dec 2026)
_h = open(P, encoding='utf-8').read()
_h2 = _h.replace('<div class="a-copy"><span class="a-kick">Explore by state</span><h2>Where Nigeria\'s settlements are, and how far they are from the grid</h2>', '<div class="a-copy">')
if _h2 != _h: open(P, 'w', encoding='utf-8').write(_h2)

# no "Explore by state" section on the homepage (Dec 2026); the pillar link goes to the state profiles page
_h = open(P, encoding='utf-8').read()
_h2 = re.sub(r'\s*<section class="sec field" id="explore">.*?</section>', '', _h, count=1, flags=re.S)
_h2 = _h2.replace('<a href="#explore"><svg', '<a href="states/index.html"><svg', 1)
if _h2 != _h: open(P, 'w', encoding='utf-8').write(_h2)

# "Voices from the community": kept, without naming the mapathon (Dec 2026). Quotes: 2022 mapathon feedback (blog post), lightly
# edited only where the event is named; figures removed at the client's request.
_h = open(P, encoding='utf-8').read()
SHOW_VOICES = False   # WP-1 row 46: hidden until an exact, approved quote is received; set True to bring the section back
if SHOW_VOICES and 'id="testimonials"' not in _h:
    sec = open(os.path.join(HERE, 'home-voices-section.html'), encoding='utf-8').read()
    sec = sec.replace('<blockquote>The mapathon went beyond my expectation', '<blockquote>[The event] went beyond my expectation')
    sec = sec.replace('<b>Mapathon participant</b><small>Mapathon</small>', '<b>Participant</b><small>Community mapping event</small>')
    sec = sec.replace('<small>Mapathon participant</small>', '<small>Participant</small>')
    sec = re.sub(r'\s*<div class="tm-stats">.*?</div>\s*</div>', '', sec, count=1, flags=re.S)
    sec = re.sub(r'\s*<!-- Template for named testimonials.*?-->', '', sec, count=1, flags=re.S)
    sec = re.sub(r'<a class="btn btn-primary" href="mailto:[^"]*">Share your story', '<a class="btn btn-primary" href="contact/index.html">Share your story', sec)
    assert 'apathon' not in sec, 'mapathon still named'
    _h = _h.replace('<section class="sec field" id="partners"', sec + '\n\n<section class="sec field" id="partners"', 1)
    scr = open(os.path.join(HERE, 'home-voices-script.html'), encoding='utf-8').read()
    if 'Testimonials carousel' not in _h: _h = _h.replace('<script>window.PAGE=', scr + '\n<script>window.PAGE=', 1)
    open(P, 'w', encoding='utf-8').write(_h)

_h = open(P, encoding='utf-8').read()
_h2 = _h.replace('<figure class="ph ph3"><img src="assets/img/photo-solar-home-system.jpg" alt="Solar panel mounted beside a rural home"></figure>', '<figure class="ph ph3"><img src="assets/img/blog-mapathon.jpg" alt="Volunteers mapping buildings in Abuja"></figure>')
_h2 = _h2.replace('alt="Volunteers mapping buildings at a mapathon in Abuja"', 'alt="Volunteers mapping buildings in Abuja"')
if _h2 != _h: open(P, 'w', encoding='utf-8').write(_h2)

# no "Share your story" call-out in the voices section (Dec 2026)
_h = open(P, encoding='utf-8').read()
_h2 = re.sub(r'\s*<div class="tm-foot">.*?</a>\s*</div>', '', _h, count=1, flags=re.S)
if _h2 != _h: open(P, 'w', encoding='utf-8').write(_h2)

# WP-1 row 46: testimonials hidden for now
if not SHOW_VOICES:
    _h = open(P, encoding='utf-8').read()
    _h2 = re.sub(r'\s*<section class="sec tm" id="testimonials".*?</section>', '', _h, count=1, flags=re.S)
    _h2 = re.sub(r'\s*<script>\s*/\* Testimonials carousel.*?</script>', '', _h2, count=1, flags=re.S)
    if _h2 != _h: open(P, 'w', encoding='utf-8').write(_h2)

# hero: the three pillars are labels, not links (Dec 2026)
_h = open(P, encoding='utf-8').read()
_m = re.search(r'<div class="pillars">.*?</div>\s*</div>', _h, re.S)
if _m and '<a ' in _m.group(0):
    blk = re.sub(r'<a href="[^"]*">(.*?)</a>', r'<div>\1</div>', _m.group(0), flags=re.S)
    _h = _h.replace(_m.group(0), blk); open(P, 'w', encoding='utf-8').write(_h)
