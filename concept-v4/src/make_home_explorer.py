# -*- coding: utf-8 -*-
"""Homepage (concept-v4): replace the "Interactive webmaps" section with an Electrification Explorer section,
and point the other webmap call-outs on the homepage to the Explorer. Safe to run again.
Run: python3 concept-v4/src/make_home_explorer.py"""
import os, re, random, math

HERE = os.path.dirname(os.path.abspath(__file__)); SITE = os.path.join(os.path.dirname(HERE), 'site')
P = os.path.join(SITE, 'index.html'); s = open(P, encoding='utf-8').read()
XP = 'for/developers/index.html'

# ---------- illustrative map for the section (drawn, not a screenshot) ----------
rnd = random.Random(7)
W, H = 560, 380
grid = []   # MV lines as gentle polylines
for y0 in (70, 150, 250, 330):
    pts = [(x, y0 + 18 * math.sin(x / 70 + y0)) for x in range(-10, W + 20, 40)]
    grid.append('M' + ' L'.join(f'{x:.0f},{y:.0f}' for x, y in pts))
for x0 in (120, 300, 450):
    pts = [(x0 + 22 * math.sin(y / 60 + x0), y) for y in range(-10, H + 20, 40)]
    grid.append('M' + ' L'.join(f'{x:.0f},{y:.0f}' for x, y in pts))
dots = []
for _ in range(150):
    x, y = rnd.uniform(10, W - 10), rnd.uniform(10, H - 10)
    d = min(min(abs(y - (y0 + 18 * math.sin(x / 70 + y0))) for y0 in (70, 150, 250, 330)), min(abs(x - (x0 + 22 * math.sin(y / 60 + x0))) for x0 in (120, 300, 450)))
    r = rnd.choice([2.6, 3, 3.4, 4, 5, 6.5])
    c = '#E8A317' if r < 3.5 else ('#1E4E79' if d < 26 else '#065F46')
    dots.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{c}" fill-opacity=".9" stroke="#fff" stroke-width="1"/>')
MAP = (f'<svg viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice" aria-hidden="true">'
       f'<rect width="{W}" height="{H}" fill="#EEF2EF"/>'
       '<path d="M0,300 C90,260 160,330 260,290 S420,240 560,280" fill="none" stroke="#C9DDF0" stroke-width="9"/>'
       + ''.join(f'<path d="{g}" fill="none" stroke="#2B3FD9" stroke-width="1.6" stroke-opacity=".75"/>' for g in grid) + ''.join(dots) +
       '<circle cx="372" cy="196" r="78" fill="#065F46" fill-opacity=".07" stroke="#065F46" stroke-width="2" stroke-dasharray="6 5"/>'
       '<path d="M372,196 L300,150" stroke="#0F172A" stroke-width="1.4" stroke-dasharray="3 3"/><path d="M372,196 L452,172" stroke="#0F172A" stroke-width="1.4" stroke-dasharray="3 3"/>'
       '<circle cx="372" cy="196" r="9" fill="#065F46" stroke="#fff" stroke-width="3"/><circle cx="372" cy="196" r="15" fill="none" stroke="#0F172A" stroke-width="2"/>'
       '<rect x="292" y="142" width="16" height="16" rx="3" fill="#1E4E79" stroke="#fff" stroke-width="2"/>'
       '<circle cx="452" cy="172" r="8" fill="#047857" stroke="#fff" stroke-width="2"/></svg>')

IC = {
 'ask': '<path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"/><path d="M9 10h6M9 14h4"/>',
 'area': '<circle cx="12" cy="12" r="8" stroke-dasharray="3 3"/><circle cx="12" cy="12" r="2.5"/>',
 'near': '<circle cx="12" cy="12" r="2.5"/><path d="M12 9.5V4M14.2 13.3l4.6 2.7M9.8 13.3 5.2 16"/><circle cx="12" cy="3.5" r="1.5"/><circle cx="19.5" cy="16.5" r="1.5"/><circle cx="4.5" cy="16.5" r="1.5"/>',
 'search': '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>',
 'score': '<path d="M4 19h16M7 16V10M12 16V6M17 16v-3"/>',
 'export': '<path d="M12 4v11M7 10l5 5 5-5M5 20h14"/>',
}
icon = lambda k: f'<span class="xph-ic"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{IC[k]}</svg></span>'
FEATS = [
 ('ask', 'Ask the map', 'Type a question in plain words, such as “off-grid sites over 500 buildings in Kano with a health facility”. Suggestions appear as you type and the map filters itself.'),
 ('area', 'Analyse an area', 'Draw a circle of 5, 10, 25 or 50 km anywhere and see the settlements and buildings within it, the mix of approaches, and the substations, mini-grids and markets inside.'),
 ('near', 'What is nearby', 'For any settlement or asset: the nearest MV line, substation, mini-grid, market, surveyed community and town, with distances.'),
 ('search', 'Find any place', 'Search by community, LGA, ward, town or substation, then keep only the sites inside that LGA or ward.'),
 ('score', 'Readiness and potential', 'Each site gets an indicative approach, a readiness score and an estimate of likely connections and generation capacity.'),
 ('export', 'Shortlist and share', 'Save sites to a shortlist, export any record as CSV, print a one-page brief, or share a link that reopens the same view.'),
]
APPR = [('#065F46', 'Off-grid mini-grid', '100+ buildings, more than 5 km from the grid'),
        ('#1E4E79', 'Interconnected mini-grid', '100+ buildings, within 5 km of the grid'),
        ('#E8A317', 'Solar home systems', 'Smaller settlements, under 100 buildings')]
ARROW = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'

FEATS_SHORT = [
 ('ask', 'Ask the map', 'Plain-language questions filter the map'),
 ('area', 'Analyse an area', 'Draw 5 to 50 km and see what is inside'),
 ('near', 'What is nearby', 'Nearest grid, substation, mini-grid, market'),
 ('search', 'Find any place', 'Community, LGA, ward, town or substation'),
 ('score', 'Site potential score', 'Project category, score, connections, capacity'),
 ('export', 'Shortlist and share', 'Export CSV, print a brief, share a link'),
]
SECTION = f'''<section class="sec xph xph-sm" id="electrification-explorer">
<div class="wrap">
<div class="xph-top">
<div class="xph-copy">
<span class="a-kick">Electrification Explorer</span>
<h2>Every electrification option, on one map</h2>
<p class="sub">Off-grid mini-grid, interconnected mini-grid or solar home systems: see what fits each settlement in Nigeria, next to the grid, power plants, existing mini-grids and the field survey.</p>
<ul class="xph-fl">{''.join(f'<li>{icon(k)}<span><b>{t}</b><small>{d}</small></span></li>' for k, t, d in FEATS_SHORT)}</ul>
<div class="xph-cta"><a class="btn btn-primary" href="{XP}">Open the Electrification Explorer {ARROW}</a></div>
</div>
<figure class="xph-shot2"><a href="{XP}#state=Kano" aria-label="Open the Electrification Explorer for Kano">
<div class="xph-bar"><i></i><i></i><i></i><span>Electrification Explorer · Kano</span></div>
<img src="assets/img/explorer-screenshot.jpg" width="800" height="455" loading="lazy" alt="The Electrification Explorer showing Kano: settlements coloured by indicative approach over the map, with Ask the map and filters in the side panel"></a>
<figcaption class="xph-ap2">{''.join(f'<span><i style="background:{c}"></i>{t}</span>' for c, t, d in APPR)}</figcaption>
</figure>
</div>
</div>
</section>'''

# 1. drop the webmaps section; 2. put the Explorer section right after "Why this platform"
s = re.sub(r'\s*<section class="sec field" id="tools">.*?</section>', '', s, count=1, flags=re.S)
s = re.sub(r'\s*<section class="sec xph[^"]*" id="electrification-explorer">.*?</section>', '', s, flags=re.S)
i = s.index('<section class="sec" id="why">'); j = s.index('</section>', i) + len('</section>')
s = s[:j] + '\n\n' + SECTION + s[j:]
# 3. hero floating card, data sentence, sticky button
s = re.sub(r'<a class="fc fc2" href="https://apps\.nigeriase4all\.gov\.ng/[^"]*" target="_blank" rel="noopener"><i></i><span><b>Off-grid mini-grid locator</b><small>Open the live webmap</small></span>',
           f'<a class="fc fc2" href="{XP}"><i></i><span><b>Electrification Explorer</b><small>Every option on one map</small></span>', s)
s = s.replace('Everything on the webmaps is published on the geodata portal:', 'Everything in the Electrification Explorer is published on the geodata portal:')
s = s.replace('<div class="sticky-cta"><a class="btn btn-primary" href="#tools">Explore webmaps</a></div>', f'<div class="sticky-cta"><a class="btn btn-primary" href="{XP}">Electrification Explorer</a></div>')
open(P, 'w', encoding='utf-8').write(s)
print('homepage updated', 'tools' in s and 'id="tools"' in s, s.count('id="electrification-explorer"'))
