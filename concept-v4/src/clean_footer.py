# -*- coding: utf-8 -*-
"""Footer/link clean-up for the v3 site (Nov 2026): drop the World Bank and compare site-finder links,
the duplicate "Site-finder" link, Accreditation, Data health and the Projects page. Safe to run repeatedly.
Run: python3 concept-v4/src/clean_footer.py"""
import os, re, json
PATS = [
    r'<a href="[^"]*for/developers/world-bank/index\.html">Site finder \(World Bank DRE data\)</a>',
    r'<a href="[^"]*for/developers/compare/index\.html">Compare the site finders</a>',
    r'<a href="[^"]*for/developers/index\.html">Site-finder</a>',
    r'<a href="[^"]*#finder">Site-finder</a>',
    r'<a href="https://nigeriase4all\.gov\.ng/accreditation">Accreditation</a>',
    r'<a href="[^"]*data-health/index\.html">Data health</a>',
    r' · <a class="a-go" href="[^"]*data-health/index\.html">Data health</a>',
    # Projects page removed (Dec 2026)
    r'<a href="[^"]*projects/index\.html">Projects</a>',
    r'<a href="[^"]*projects/index\.html">Electrification projects</a>',
    r'<a class="a-go" href="[^"]*projects/index\.html">All electrification projects</a> · ',
    r' Programme projects \(health, universities, solar home systems\) are on the <a class="a-go" href="[^"]*projects/index\.html">projects page</a>\.',
    r'<a class="a-stepl" href="[^"]*projects/index\.html"><b>Programme projects</b><span>[^<]*</span></a>',
    # Learning platform / learners briefing removed (Dec 2026)
    r'<a role="menuitem" href="[^"]*for/learners/index\.html">.*?</a>',
    r'<a href="[^"]*for/learners/index\.html">Students and GIS careers</a>',
    r'<a href="https://learning\.nigeriase4all\.gov\.ng/" target="_blank" rel="noopener">Learning platform</a>',
    r'\s*<a class="a-usp " href="[^"]*for/learners/index\.html">.*?</a>',
    r'\s*<a class="a-role a-role-wide a-role-learn" href="[^"]*for/learners/index\.html">.*?</a>',
    r'\s*<section class="sec" id="learn">.*?</section>',
    r'<a class="a-stepl" href="https://learning\.nigeriase4all\.gov\.ng/[^"]*"[^>]*><b>QGIS training</b>.*?</a>',
    # "Request or share data" footer link (replaced by the Contact page)
    r'<a href="mailto:contact\.nigeriase4all@gmail\.com\?subject=Data%20request">Request or share data</a>',
]
TEXT = [  # small wording changes that follow from the removals
    # Dec 2026: the old name only stays in the About page's history section and in the 2022 blog articles
    ('<div class="formerly">Formerly Nigeria SE4ALL</div>', ''),
    ('<h2>From Nigeria SE4ALL to a new name</h2>', '<h2>A new name for the platform</h2>'),
    ('<small>Nigeria SE4ALL Mapathon</small>', '<small>Mapathon</small>'),
    ('Off-grid settlements<small>SE4ALL</small>', 'Off-grid settlements<small>off-grid list</small>'),
    ('from the Nigeria SE4ALL public data portal', 'from the platform\'s public data portal'),
    ('SE4ALL settlement and off-grid layers', 'the platform\'s settlement and off-grid layers'),
    ('How the platform began as Nigeria SE4ALL, and the institutions behind it.', 'How the platform began, and the institutions behind it.'),
    ('Welcome to the Nigeria SE4All Website (“We”, Our” or “Us”) Privacy Policy.', 'Welcome to the Privacy Policy of the Nigeria Electrification Atlas (NEA) website, run by the Rural Electrification Agency (REA) (“We”, “Our” or “Us”).'),
    # the Site finder is now called the Electrification Explorer
    ('Shortlist sites in the Site finder →', 'Shortlist sites in the Electrification Explorer →'),
    ('Open in the Site finder', 'Open in the Electrification Explorer'),
    ('<span class="a-go">Open the developer briefing</span>', '<span class="a-go">Open the Electrification Explorer</span>'),
    ('The Site finder opens with the same state', 'The Electrification Explorer opens with the same state'),
    ('<span class="a-kick">Site-finder</span>', '<span class="a-kick">Electrification Explorer</span>'),
    ('<span class="a-usp-n">5</span><h3>Answers for your role</h3><p>Briefings for developers, investors, state governments, researchers and learners, and a profile for every state.</p>',
     '<span class="a-usp-n">4</span><h3>Answers for your role</h3><p>Briefings for developers, investors, state governments and researchers, and a profile for every state.</p>'),
    ('Students, young professionals and mappers who have learned with us and helped build the open data behind the platform.',
     'Students, young professionals and mappers who have helped build the open data behind the platform.'),
    ('<span class="a-go">See the data health check</span>', '<span class="a-go">See the data downloads</span>'),
    ('<div class="a-usps">', '<div class="a-usps a-usps4">'),
    ('<a class="a-role a-role-wide" href="for/researchers/index.html">', '<a class="a-role a-role-full" href="for/researchers/index.html">'),
    ('<a class="a-stepl" href="mailto:info@rea.gov.ng?subject=Data%20request"><b>Request or share data</b><span>Ask the data team for data that is not here.</span></a>',
     '<a class="a-stepl" href="../../contact/index.html"><b>Contact REA</b><span>Ask about data that is not here, or report an error.</span></a>'),
]
def fix(s):
    s = re.sub(r'\s*<p class="formerly-note">.*?</p>', '', s, count=1, flags=re.S)   # About hero: rename note (the history section explains it)
    for p in PATS[::-1]: s = re.sub(p, "", s, flags=re.S)
    for a, b in TEXT: s = s.replace(a, b)
    # footer "Contact" goes to the Contact page (path prefix taken from the page's own About link)
    m = re.search(r'href="((?:\.\./)*)about/index\.html"', s)
    if m: s = s.replace('<a href="mailto:info@rea.gov.ng">Contact</a>', f'<a href="{m.group(1)}contact/index.html">Contact</a>')
    # header: "Explore webmaps" menu becomes one "Electrification Explorer" button (desktop and mobile); footer renamed to match
    if m:
        R = m.group(1)
        s = re.sub(r'<div class="dd a-dd2" id="dd2">.*?</div></div>', f'<a class="btn btn-primary a-dd2-btn" href="{R}for/developers/index.html">Electrification Explorer</a>', s, count=1, flags=re.S)
        s = re.sub(r'<div class="mnav-group"><div class="mnav-h">Explore webmaps</div>(?:<a [^>]*>[^<]*</a>)*</div>', f'<a class="btn btn-primary" href="{R}for/developers/index.html" style="margin-top:12px;justify-content:center">Electrification Explorer</a>', s, count=1)
        s = s.replace(f'<a href="{R}index.html#tools">Webmaps</a>', '')
        s = s.replace(f'<a href="{R}for/developers/index.html">Site finder</a>', f'<a href="{R}for/developers/index.html">Electrification Explorer</a>')
    # partner logos: one combined banner (EU Global Gateway, German Cooperation, Federal Ministry of Power, GIZ) instead of separate logos
    if m:
        BAN = f'<figure class="partner-banner"><figcaption class="pb-cap"><b>Development partners</b><span>Co-funded by the European Union and German Cooperation, with the Federal Ministry of Power. Implemented by GIZ.</span></figcaption><img src="{R}assets/img/partners-banner.png" width="941" height="115" alt="Co-funded by the European Union (Global Gateway), German Cooperation, Federal Ministry of Power, implemented by GIZ"></figure>'
        s = re.sub(r'<div class="support">\s*<span class="sm"[^>]*>Developed with support from</span>(?:\s*<div class="plogo real"><img[^>]*></div>)+\s*</div>', '<div class="support support-banner">' + BAN + '</div>', s, count=1)
        s = re.sub(r'<div class="funders">.*?</div>', '<div class="funders funders-banner">' + BAN + '</div>', s, count=1, flags=re.S)
        s = re.sub(r'<section class="support-band"[^>]*>.*?</section>', '<section class="support-band support-band-banner" aria-label="Funding and implementation partners"><div class="wrap">' + BAN + '</div></section>', s, count=1, flags=re.S)
    # homepage: no "Implementing partners" heading or partner-name row; only the partner banner stays
    s = re.sub(r'(<section class="sec field" id="partners">\s*<div class="wrap">)\s*<h2>Implementing partners</h2>\s*<p class="sub">.*?</p>\s*<div class="logos">.*?</div>\s*</div>(?=\s*<div class="support)', r'\1', s, count=1, flags=re.S)
    s = s.replace('<section class="sec field" id="partners">', '<section class="sec field" id="partners" aria-label="Funding and implementation partners">', 1) if 'id="partners" aria-label' not in s else s
    # Dec 2026 restructure: no Field survey, Mini-grids, Investors or Researchers pages; header = State profiles · Data · Blog · About · Contact us
    if m:
        NAV = f'<a href="{R}states/index.html">State profiles</a><a href="{R}data/index.html">Data</a><a href="{R}blog/index.html">Blog</a><a href="{R}about/index.html">About</a><a href="{R}contact/index.html">Contact us</a>'
        s = re.sub(r'(<nav class="main" aria-label="Main">).*?(</nav>)', lambda x: x.group(1) + NAV + x.group(2), s, count=1, flags=re.S)
        s = re.sub(r'(<div class="mnav" id="mnav" hidden>).*?(<a class="btn btn-primary" href="[^"]*for/developers/index\.html" style="margin-top:12px;justify-content:center">Electrification Explorer</a>)', lambda x: x.group(1) + NAV + ' ' + x.group(2), s, count=1, flags=re.S)
        s = re.sub(r'<div class="fcol"><h4>Briefings</h4>.*?</div>', '', s, count=1, flags=re.S)
        s = re.sub(r'(<div class="fcol"><h4>Platform</h4>).*?(</div>)', lambda x: x.group(1) + f'<a href="{R}for/developers/index.html">Electrification Explorer</a><a href="{R}states/index.html">State profiles</a><a href="{R}data/index.html">Data downloads</a>' + x.group(2), s, count=1, flags=re.S)
        s = s.replace('<a href="https://nigeriase4all.gov.ng/blog">Blog</a>', f'<a href="{R}blog/index.html">Blog</a>')
        s = s.replace('<a class="link" href="https://nigeriase4all.gov.ng/blog">View the blog', f'<a class="link" href="{R}blog/index.html">View the blog')
        # Dec 2026: Data page on our own site; no links to the old data portal
        s = s.replace('<a href="https://data.nigeriase4all.gov.ng/documents/29/download">How to download data</a><a href="https://data.nigeriase4all.gov.ng/documents/28/download">How to use WMS/WFS</a>', f'<a href="{R}data/index.html#formats">Using the data files</a>')
        s = s.replace('(<a class="a-go" href="https://data.nigeriase4all.gov.ng/">data.nigeriase4all.gov.ng</a>)', f'(<a class="a-go" href="{R}data/index.html">Data downloads</a>)')
        s = s.replace("from the platform's public data portal (", "from the platform's open data (")
        _st = re.search(r'<title>(.+?) state profile \|', s)
        s = s.replace('<a class="a-go" href="https://data.nigeriase4all.gov.ng/">Download from the data portal</a>', f'<a class="a-go" href="{R}data/index.html' + ('#state=' + _st.group(1).replace(' ', '%20') if _st else '') + '">Download this data' + (' for ' + _st.group(1) if _st else '') + '</a>')
        s = s.replace('Calculated from <a class="a-go" href="https://data.nigeriase4all.gov.ng/">the data portal</a>', f'Calculated from <a class="a-go" href="{R}data/index.html">the open data</a>')
        s = s.replace('Live from the <a href="https://data.nigeriase4all.gov.ng/" target="_blank" rel="noopener">Atlas data portal</a>.', f'Live from the Atlas <a href="{R}data/index.html">open data</a>.')
        s = s.replace(' Guides: <a class="a-go" href="https://data.nigeriase4all.gov.ng/documents/29/download">how to download geodata</a> · <a class="a-go" href="https://data.nigeriase4all.gov.ng/documents/28/download">how to use WMS/WFS</a>.', '')
        s = s.replace('Download each layer as a shapefile, GeoJSON, CSV or Excel file, or stream it into QGIS and your own tools through WMS and WFS.', 'Download each layer as a shapefile, GeoJSON or CSV file, for the whole country or a single state, straight from this site.')
        s = s.replace('Everything in the Electrification Explorer is published on the geodata portal:', 'The data behind the Electrification Explorer is open:')
        s = s.replace('<div><b>28 layers</b><span>On the open portal</span></div>', '<div><b>5 layers</b><span>Ready to download</span></div>')
        s = s.replace('<a class="btn btn-primary" href="https://data.nigeriase4all.gov.ng" target="_blank" rel="noopener">Open the data portal </a>', f'<a class="btn btn-primary" href="{R}data/index.html">Go to data downloads</a>')
        s = s.replace(f'href="{R}index.html#data"', f'href="{R}data/index.html"')
        s = re.sub(r'<a class="btn btn-primary" href="https://data\.nigeriase4all\.gov\.ng/?"\s+target="_blank"\s+rel="noopener">Open the data portal\s*(?:<svg.*?</svg>)?\s*</a>', f'<a class="btn btn-primary" href="{R}data/index.html">Go to data downloads <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a>', s, flags=re.S)
        s = re.sub(r'The data behind the Electrification Explorer is open:\s+mapped settlements and buildings,\s+field-verified MV and HV grid lines,\s+distribution\s+company coverage,\s+existing and planned mini-grids,\s+and power plants\s+across all 36 states and the\s+FCT\.', 'The data behind the Electrification Explorer is open: the field-verified MV distribution grid, HV transmission lines, off-grid settlements, the survey of 769 off-grid communities and existing mini-grids, across all 36 states and the FCT.', s)
        s = s.replace('<div class="n"><span data-count="28">28</span></div><div class="l">data layers on the open portal</div><div class="s">Download, WMS and WFS</div>', '<div class="n"><span data-count="5">5</span></div><div class="l">data layers ready to download</div><div class="s">Shapefile, GeoJSON and CSV</div>')
        s = s.replace('<span class="a-usp-n">28</span><h3>Open, and honest about quality</h3><p>Every layer free through download, WMS and WFS, with notes on known gaps in each dataset.</p>', '<span class="a-usp-n">5</span><h3>Open, and free to download</h3><p>Five core layers as Shapefile, GeoJSON or CSV, for all of Nigeria or a single state, with no sign-up.</p>')
    # homepage: keep the field-survey and mini-grid content, without links to the removed pages
    s = s.replace('<div class="hero-cta" style="opacity:1;animation:none;margin-top:22px"><a class="btn btn-primary" href="communities/index.html">Browse all 769 communities</a></div>', '')
    s = s.replace('Every surveyed community has its own page with the full record, its nearest grid line and substation, and a printable site brief.', 'Each surveyed community has a full record of about 100 facts, with its nearest grid line and substation.')
    s = s.replace('<a class="a-usp a-usp-hero" href="communities/index.html">', '<a class="a-usp a-usp-hero" href="#survey">')
    s = s.replace('<a class="link" href="minigrids/index.html">Open the mini-grid map', '<a class="link" href="for/developers/index.html">See them in the Electrification Explorer')
    s = s.replace('<a class="a-pcell" href="minigrids/index.html">', '<a class="a-pcell" href="for/developers/index.html">')
    s = re.sub(r'<a class="a-pcell" href="for/investors/index\.html">(.*?)</a>', r'<div class="a-pcell">\1</div>', s, flags=re.S)
    s = s.replace('<p class="a-next">Build an indicative portfolio in the <a class="a-go" href="for/investors/index.html">investor workspace</a>, or find sites in the <a class="a-go" href="for/developers/index.html">developer workspace</a>.</p>', '<p class="a-next">Find sites near or far from these mini-grids in the <a class="a-go" href="for/developers/index.html">Electrification Explorer</a>.</p>')
    s = re.sub(r'\s*<a class="a-role[^"]*" href="for/(?:investors|researchers)/index\.html">.*?</a>', '', s, flags=re.S)
    s = s.replace('<div class="a-roles a-roles5">', '<div class="a-roles a-roles2">')
    s = s.replace('<span class="a-usp-n">4</span><h3>Answers for your role</h3><p>Briefings for developers, investors, state governments and researchers, and a profile for every state.</p>', '<span class="a-usp-n">37</span><h3>Answers for every state</h3><p>The Electrification Explorer for developers, and a profile for each of the 36 states and the FCT.</p>')
    # any other link to a removed page: keep the text, drop the link
    s = re.sub(r'<a ([^>]*?)href="(?:\.\./)*(?:communities|minigrids|for/investors|for/researchers)/[^"]*"([^>]*)>(.*?)</a>', lambda x: '<span ' + re.sub(r'\s*(target|rel)="[^"]*"', '', x.group(1) + x.group(2)).strip() + '>' + x.group(3) + '</span>', s, flags=re.S)
    # Dec 2026: no links to the old nigeriase4all.gov.ng site
    if m:
        s = s.replace('<a href="https://nigeriase4all.gov.ng/terms-of-service">Terms of service</a>', f'<a href="{R}terms/index.html">Terms of service</a>')
        s = s.replace('<a href="https://nigeriase4all.gov.ng/privacy-policy">Privacy</a>', f'<a href="{R}privacy/index.html">Privacy</a>')
        try:
            SL = json.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), '_backup', 'blog-export', 'x', 'slugs.json')))
            s = re.sub(r'href="https://nigeriase4all\.gov\.ng/blog-post/\d{4}/\d\d/\d\d/([^"/?#]+)"', lambda x: f'href="{R}blog/{SL[x.group(1)]}/index.html"' if x.group(1) in SL else x.group(0), s)
        except FileNotFoundError: pass
    s = re.sub(r'\s*(?:·\s*)?<a class="a-go" href="https://minigridmonitor\.nigeriase4all\.gov\.ng/?">Mini-grid monitor</a>', '', s)
    s = re.sub(r'<a class="a-go" href="https://apps\.nigeriase4all\.gov\.ng/power-sector[^"]*"[^>]*>Power sector webmap</a>', lambda x: f'<a class="a-go" href="{R if m else ""}for/developers/index.html">See the grid in the Electrification Explorer</a>', s)
    s = re.sub(r'<a ([^>]*)href="https://apps\.nigeriase4all\.gov\.ng/[^"]*"[^>]*>(.*?)</a>', lambda x: f'<a href="{R if m else ""}for/developers/index.html">' + re.sub(r'(?i)power sector webmap', 'grid in the Electrification Explorer', x.group(2)) + '</a>', s, flags=re.S)
    s = s.replace('<title>Site finder | Nigeria Electrification Atlas</title>', '<title>Electrification Explorer | Nigeria Electrification Atlas</title>')
    # header (desktop nav and mobile menu): "Contact us" after "About"
    s = re.sub(r'(<a href="((?:\.\./)*)about/index\.html">About</a>)(?!<a href="(?:\.\./)*contact/index\.html">)', r'\1<a href="\2contact/index.html">Contact us</a>', s)
    # homepage card that pointed to the data-health page: point it at data downloads instead
    s = s.replace('<a class="a-usp " href="data-health/index.html">', '<a class="a-usp " href="index.html#data">')
    s = s.replace(", with a public data-health check that reports duplicates, missing licences and broken links.", ", with notes on known gaps in each dataset.")
    # the header "Who are you?" menu is gone: keep the homepage script running without it
    s = s.replace("const dd = document.getElementById('dd'), ddBtn = dd.querySelector('.dd-btn');", "const dd = document.getElementById('dd') || document.createElement('div'), ddBtn = dd.querySelector('.dd-btn') || document.createElement('button');")
    # Dec 2026: REA-NEA logo. Header: the mark without the wordmark line; footer: the full logo
    s = re.sub(r'<div class="mark"><img\s+src="((?:\.\./)*)assets/img/rea-mark\.png"\s+alt="[^"]*"></div>', r'<div class="mark mark-nea"><img src="\1assets/img/nea-mark.png" width="71" height="48" alt="REA-NEA, Nigeria Electrification Atlas"></div>', s)
    s = re.sub(r'<img class="flogo"\s+src="((?:\.\./)*)assets/img/rea-logo\.png"\s+alt="[^"]*">', r'<img class="flogo flogo-nea" src="\1assets/img/nea-logo.png" width="900" height="572" alt="REA-NEA, Nigeria Electrification Atlas">', s)
    s = re.sub(r'(<img class="flogo flogo-nea"[^>]*>)\s*<div style="font-weight:700;margin-top:18px">Nigeria Electrification Atlas</div>', r'\1', s)
    s = re.sub(r'<link rel="icon" href="((?:\.\./)*)assets/img/rea-mark\.png">', r'<link rel="icon" href="\1assets/img/nea-icon.png">', s)
    s = re.sub(r'<figure class="partner-banner">(<img )', r'<figure class="partner-banner"><figcaption class="pb-cap"><b>Development partners</b><span>Co-funded by the European Union and German Cooperation, with the Federal Ministry of Power. Implemented by GIZ.</span></figcaption>\1', s)
    s = s.replace('mailto:info@power.gov.ng', 'mailto:info@rea.gov.ng').replace('info@power.gov.ng', 'info@rea.gov.ng')
    # Dec 2026 (client review WP-1, row 6): "With the financial assistance of" and the partner logos sit in the footer, once, on every page
    s = re.sub(r'\s*<section class="support-band[^"]*"[^>]*>.*?</section>', '', s, flags=re.S)
    s = re.sub(r'\s*<section class="sec field" id="partners"[^>]*>.*?</section>', '', s, count=1, flags=re.S)
    s = re.sub(r'\s*<div class="funders[^"]*">.*?</div>(?=\s*</div>)', '', s, count=1, flags=re.S) if '<div class="funders funders-banner">' in s else s
    if m and 'class="ffund"' not in s and '<div class="fbot">' in s:
        s = s.replace('<div class="fbot">', f'<div class="ffund"><span>With the financial assistance of</span><img src="{R}assets/img/partners-banner.png" width="941" height="115" alt="Co-funded by the European Union (Global Gateway) and German Cooperation, with the Federal Ministry of Power, implemented by GIZ" loading="lazy"></div>\n            <div class="fbot">', 1)
    # WP-1 row 43: the planning tool is called the Electrification Atlas everywhere
    if 'bp-nea' in s:   # NEA article pages keep the article's own words: rename only outside the article body
        i, j = s.index('<article class="bp-body bp-nea">'), s.index('</article>', s.index('<article class="bp-body bp-nea">'))
        s = s[:i].replace('Electrification Explorer', 'Electrification Atlas') + s[i:j] + s[j:].replace('Electrification Explorer', 'Electrification Atlas')
    else:
        s = s.replace('Electrification Explorer', 'Electrification Atlas').replace('electrification explorer', 'Electrification Atlas')
    s = s.replace(f'Live from the Atlas <a href="{R}data/index.html">open data</a>.', f'Live from the Atlas <a href="{R}data/index.html">open data</a> (<a href="{R}data/index.html#sources">data sources</a>).') if m else s
    # footer: the funding line sits under the Platform / Resources / About columns, not in a row of its own
    if 'class="fright"' not in s:
        _fm = re.search(r'(<div class="fcol"><h4>Platform</h4>.*?</div><div class="fcol"><h4>Resources</h4>.*?</div><div class="fcol"><h4>About</h4>.*?</div>)(\s*</div>\s*)(<div class="ffund">.*?</div>)\s*(?=<div class="fbot">)', s, re.S)
        if _fm:
            s = s[:_fm.start()] + '<div class="fright"><div class="fcols">' + _fm.group(1) + '</div>' + _fm.group(3) + '</div>' + _fm.group(2) + s[_fm.end():]
    s = s.replace('Live from the <a href="https://data.nigeriase4all.gov.ng/" target="_blank" rel="noopener">Nigeria Electrification Atlas data portal</a>.', f'Live from the Nigeria Electrification Atlas <a href="{R}data/index.html">open data</a> (<a href="{R}data/index.html#sources">data sources</a>).') if m else s
    # Dec 2026: the funders line reads "Supported by"; the logo strip is redrawn at its true proportions
    s = s.replace('<span>With the financial assistance of</span>', '<span>Supported by</span>')
    s = s.replace('assets/img/partners-banner.png" width="941" height="115"', 'assets/img/partners-banner-2026.png" width="618" height="99"')
    # Data licence page, linked under Resources
    if 'licence/index.html">Data licence</a>' not in s:
        s = re.sub(r'(<a href="([./]*)data/index.html#formats">Using the data files</a>)', r'\1<a href="\2licence/index.html">Data licence</a>', s, count=1)
    # cache-busting: browsers fetch the new v9 stylesheet and script whenever either changes
    _h = __import__('hashlib').md5(b''.join(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets', x), 'rb').read() for x in ('css/v9.css', 'js/v9.js'))).hexdigest()[:8]
    s = re.sub(r'(assets/(?:css/v9\.css|js/v9\.js))(?:\?v=[0-9a-f]+)?"', lambda x: x.group(1) + '?v=' + _h + '"', s)
    return s
if __name__ == "__main__":
    HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
    dirs = [os.path.join(ROOT, "site"), os.path.join(os.path.dirname(ROOT), "_backup", "concept-v4-state-templates")]
    n = 0
    for d in dirs:
        for r, _, fs in os.walk(d):
            for f in fs:
                if f.endswith(".html"):
                    p = os.path.join(r, f); s = open(p, encoding="utf-8").read(); t = fix(s)
                    if t != s: open(p, "w", encoding="utf-8").write(t); n += 1
    print("cleaned", n, "files")
