#!/usr/bin/env python3
"""Data licence page (concept-v4/site/licence/index.html): the licence and attribution for each downloadable layer,
how to credit the data, and the programme disclaimer. Every download from the Data page carries the same terms in a
copyright.txt file (see licence_data.py). Run: python3 concept-v4/src/make_licence_page.py"""
import os, re, sys, html
HERE = os.path.dirname(os.path.abspath(__file__)); SITE = os.path.join(os.path.dirname(HERE), 'site')
sys.path.insert(0, HERE); from clean_footer import fix; from licence_data import LIC, ABOUT, DISCLAIMER
e = lambda x: html.escape(x, quote=False)
tpl = open(os.path.join(SITE, 'about', 'index.html'), encoding='utf-8').read()
R = '../'
head = tpl[:tpl.index('</head>')]
head = re.sub(r'<title>[^<]*</title>', '<title>Data licence | Nigeria Electrification Atlas</title>', head)
head = re.sub(r'<meta name="description"[^>]*>', '<meta name="description" content="Licences and attribution for the Nigeria Electrification Atlas data layers, and how to credit the data.">', head)
top = re.sub(r'<body[^>]*>', '<body class="page-licence">', tpl[tpl.index('<body'):tpl.index('<main id="main">')], count=1)
footer = tpl[tpl.index('<footer'):tpl.index('</footer>') + len('</footer>')]

IC = {'lic': '<path d="M12 3 4 6v6c0 4.5 3.4 8.3 8 9 4.6-.7 8-4.5 8-9V6l-8-3z"/><path d="m9 12 2 2 4-4"/>',
      'attr': '<circle cx="12" cy="8" r="3.5"/><path d="M5 20c1.2-3.6 3.8-5.5 7-5.5s5.8 1.9 7 5.5"/>',
      'wait': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>'}
ic = lambda k: f'<span class="lic-ic"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{IC[k]}</svg></span>'
COL = {'mv': '#B91008', 'survey': '#B45309', 'settle': '#065F46', 'mg': '#1E4E79', 'hv': '#475569'}
MORE = {'settle': ('How settlements were mapped', [('Mapping Nigeria’s settlements', f'{R}blog/mapping-nigerias-settlements/index.html'),
                                                 ('Mapping for improved access to electricity', f'{R}blog/nigeria-se4all-mapathon-mapping-for-improved-access-to/index.html')]),
        'survey': ('How the survey was carried out', [('Understanding community energy demand', f'{R}blog/understanding-community-energy-demand/index.html'),
                                                    ('The off-grid settlements survey', f'{R}blog/the-nigeria-se4all-off-grid-settlements-survey/index.html')]),
        'mv': ('How the grid was mapped', [('Mapping Nigeria’s electricity distribution network', f'{R}blog/mapping-nigerias-electricity-distribution-network/index.html'),
                                        ('Geospatial data collection with mobile mapping', f'{R}blog/innovative-geospatial-data-collection-on-electrical/index.html')])}

def layer(k, L):
    if 'pending' in L:
        inner = f'<div class="lic-src lic-pending">{ic("wait")}<p>{e(L["pending"])}</p></div>'
    else:
        inner = (f'<p class="lic-intro">{e(L["intro"])}</p>' if L.get('intro') else '') + ''.join(
            f'''<div class="lic-src"><p class="lic-t">{e(p["text"])}</p>
<dl><div><dt>{ic("lic")}Licensed under</dt><dd><a href="{p["lic"][1]}" target="_blank" rel="noopener">{e(p["lic"][0])}</a></dd></div>
<div><dt>{ic("attr")}Attribution</dt><dd>{e(p["attr"].replace('{ACCESSED}', '[date of download]'))}</dd></div></dl></div>''' for p in L['parts'])
    more = ''
    if k in MORE:
        t, links = MORE[k]; more = f'<p class="lic-more"><b>{t}:</b> ' + ' · '.join(f'<a href="{u}">{x}</a>' for x, u in links) + '</p>'
    return f'<article class="lic-card" id="lic-{k}" style="--c:{COL[k]}"><h3><i></i>{e(L["title"])}</h3>{inner}{more}</article>'

body = f'''<section class="phero simple compact"><div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><a href="{R}index.html">Home</a> <span>/</span> <a href="{R}data/index.html">Data</a> <span>/</span> <span>Data licence</span></nav>
<div class="eyebrow">Open data</div><h1>Data licence</h1>
<p class="lead">The data in the Nigeria Electrification Atlas is free to download. Each layer is published under its own licence and attribution, set out below. Keep the attribution with the data whenever you use or share it.</p></div></section>
<section class="sec lic-sec"><div class="wrap lic-wrap">
<div class="lic-main">
<h2>Data licences</h2><p class="sub">The data available to download is licensed under the following terms.</p>
{''.join(layer(k, L) for k, L in LIC.items())}
</div>
<aside class="lic-side">
<div class="lic-box"><h3>In every download</h3><p>Each file you download from the <a href="{R}data/index.html">Data page</a> comes as a .zip with a <b>copyright.txt</b> file. It holds the licence and attribution for that layer, the area and the date of download, and a link back to this page for the latest terms.</p></div>
<div class="lic-box"><h3>How to credit the data</h3><p>Give the attribution shown for the layer, then:</p><p class="lic-cite">Nigeria Electrification Atlas, Rural Electrification Agency (REA). Downloaded [date].</p><p>Under the Open Database License, a database you share that is built from ODbL data must also be offered under the ODbL.</p></div>
<div class="lic-box"><h3>Questions about reuse?</h3><p>For permissions, corrections or a licence not listed here, contact REA.</p><a class="btn btn-primary" href="{R}contact/index.html">Contact REA</a></div>
</aside>
</div></section>
<section class="sec field lic-disc"><div class="wrap"><div class="lic-dgrid">
<div><h2>About the data</h2><p>{e(ABOUT)}</p></div>
<div><h2>Disclaimer</h2><p>{e(DISCLAIMER)}</p></div>
</div></div></section>'''

page = (head.rstrip() + '\n</head>\n' + top + '<main id="main">\n' + body + '\n</main>\n' + footer + '\n'
        f'<script>window.PAGE={{"root": "{R}", "kind": "licence"}};</script>\n<script src="{R}assets/js/v9.js"></script>\n</body>\n</html>\n')
os.makedirs(os.path.join(SITE, 'licence'), exist_ok=True)
open(os.path.join(SITE, 'licence', 'index.html'), 'w', encoding='utf-8').write(fix(page)); print('wrote licence/index.html')
