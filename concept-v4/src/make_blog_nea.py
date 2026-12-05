#!/usr/bin/env python3
"""The three Nigeria Electrification Atlas articles (Articles 01-03, from the NESP 'Expanded' Word files) as blog
pages, plus their place on the blog index and on the homepage ('From the blog'). Article words are used exactly as written (src/blog_nea.json, converted from
the Word files); only link addresses are pointed at pages on this site. Run after make_blog.py / make_blog_posts.py:
    python3 concept-v4/src/make_blog_nea.py"""
import os, re, sys, json, html, datetime
HERE = os.path.dirname(os.path.abspath(__file__)); V4 = os.path.dirname(HERE); SITE = os.path.join(V4, 'site')
sys.path.insert(0, HERE); from clean_footer import fix
e = lambda x: html.escape(str(x or ''), quote=True)
A = json.load(open(os.path.join(HERE, 'blog_nea.json'), encoding='utf-8'))
D = datetime.date(2026, 12, 5); BY = 'Nigeria Electrification Atlas'
CAT = {'mg': ('Mini-grids', ''), 'ps': ('Power sector', 'ps'), 'shs': ('Solar home systems', 'shs')}
IMG = 'assets/img/blog/'
# screenshots from the site and the Electrification Atlas, placed after the paragraph whose text starts with the key
SHOTS = {
 '01': [('The strengthened datasets', 'nea-01-atlas.jpg', 'Nigeria Electrification Atlas: settlements and the mapped MV grid'),
        ('With the platform under', 'nea-01-state.jpg', 'Nigeria Electrification Atlas: a state profile')],
 '02': [('The expanded MV network', 'nea-02-grid.jpg', 'Nigeria Electrification Atlas: the mapped MV grid'),
        ('The Atlas makes this evidence', 'nea-02-state.jpg', 'Nigeria Electrification Atlas: the grid in a state profile')],
 '03': [('Among communities recorded', 'nea-03-survey.jpg', 'Nigeria Electrification Atlas: national off-grid settlements survey'),
        ('Through the Field Survey explorer', 'nea-03-atlas.jpg', 'Nigeria Electrification Atlas: surveyed settlements on the map')],
}
COVER = {'01': 'nea-01-cover.jpg', '02': 'nea-02-cover.jpg', '03': 'nea-03-cover.jpg'}   # map-only views from the Atlas
has = lambda f: os.path.exists(os.path.join(SITE, IMG, f))
def cover(a): return COVER[a['n']] if has(COVER[a['n']]) else f"nea-article-{a['n']}-chart.png"

tpl = open(os.path.join(SITE, 'about', 'index.html'), encoding='utf-8').read()
def page(R, path, title, desc, body, kind):
    head = tpl[:tpl.index('</head>')].replace('href="../', f'href="{R}')
    head = re.sub(r'<title>[^<]*</title>', f'<title>{e(title)} | Nigeria Electrification Atlas</title>', head)
    head = re.sub(r'<meta name="description"[^>]*>', f'<meta name="description" content="{e(desc)}">', head)
    top = tpl[tpl.index('<body'):tpl.index('<main id="main">')]
    top = re.sub(r'<body[^>]*>', f'<body class="page-{kind}">', top, count=1).replace('href="../', f'href="{R}').replace('src="../', f'src="{R}')
    foot = tpl[tpl.index('<footer'):tpl.index('</footer>') + 9].replace('href="../', f'href="{R}').replace('src="../', f'src="{R}')
    doc = (head.rstrip() + '\n</head>\n' + top + '<main id="main">\n' + body + '\n</main>\n' + foot +
           f'\n<script>window.PAGE={{"root": "{R}", "kind": "{kind}"}};</script>\n<script src="{R}assets/js/v9.js"></script>\n</body>\n</html>\n')
    out = os.path.join(SITE, path); os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(fix(doc))

ARROW = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
plain = lambda t: re.sub(r'<[^>]+>', '', t)
def chips(a): return ''.join(f'<span class="chip sm {CAT[c][1]}"><i></i>{CAT[c][0]}</span>' for c in a['cats'].split())
def card(a, R):
    return (f'<a class="post" href="{R}blog/{a["slug"]}/index.html" data-cat="{a["cats"]}"><div class="img"><img src="{R}{IMG}{cover(a)}" alt="" loading="lazy"></div>'
            f'<div class="b"><div class="tags">{chips(a)}</div><h3>{a["title"]}</h3>'
            f'<span class="by"><span>{BY}</span><time datetime="{D}">{D.strftime("%-d %b %Y")}</time></span></div></a>')

for a in A:
    shots = SHOTS[a['n']]; parts = []
    for kind, t in a['body']:
        if kind == 'chart': parts.append(f'<figure class="bp-chart"><img src="../../{IMG}nea-article-{a["n"]}-chart.png" alt="{e(t)}"><figcaption>{t}</figcaption></figure>')
        elif kind == 'h2': parts.append(f'<h2>{t}</h2>')
        else:
            parts.append(f'<p>{t}</p>')
            for k, f, alt in shots:
                if plain(t).startswith(k) and has(f):
                    parts.append(f'<figure class="bp-shot"><img src="../../{IMG}{f}" alt="{e(alt)}" loading="lazy"></figure>')
    cta = re.sub(r'<a href="([^"]+)"[^>]*>(.*?)</a>', rf'<a class="btn btn-primary" href="\1">\2 {ARROW}</a>', a['cta'])
    more = [x for x in A if x is not a]
    body = f'''<section class="phero bp-hero"><div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><a href="../../index.html">Home</a> <span>/</span> <a href="../index.html">Blog</a> <span>/</span> <span>Article</span></nav>
<div class="eyebrow">{a["eyebrow"]}</div><div class="bp-tags">{chips(a)}</div><h1>{a["title"]}</h1>
<p class="lead">{a["lead"]}</p>
<p class="bp-by"><b>{BY}</b> · <time datetime="{D}">{D.strftime("%-d %B %Y")}</time></p></div></section>
<section class="sec bp-sec"><div class="wrap">
<article class="bp-body bp-nea">
{chr(10).join(parts)}
<p class="bp-cta">{cta}</p>
<p class="bp-sources">{a["sources"]}</p>
</article>
<div class="bp-back"><a class="btn btn-outline" href="../index.html">← All posts</a></div>
</div></section>
<section class="sec field"><div class="wrap"><div class="sec-head"><div><h2>More from this series</h2></div><a class="link" href="../index.html">All posts {ARROW}</a></div>
<div class="posts three">{''.join(card(x, '../../') for x in more)}</div></div></section>'''
    page('../../', f'blog/{a["slug"]}/index.html', plain(a['title']), plain(a['lead']), body, 'blog-post')

# blog index: Article 01 becomes the featured post; Articles 02 and 03 and the old featured post open the grid
p = os.path.join(SITE, 'blog', 'index.html'); s = open(p, encoding='utf-8').read()
if 'data-nea="1"' not in s:
    m = re.search(r'<a class="feature" href="([^"]+)">.*?</a>', s, re.S); old = m.group(0)
    o_img = re.search(r'<img src="([^"]+)"', old).group(1); o_h = re.search(r'<h2>(.*?)</h2>', old, re.S).group(1)
    o_p = re.search(r'<p>(.*?)</p>', old, re.S).group(1); o_by = re.search(r'<span class="by">(.*?) · (<time.*?</time>)</span>', old, re.S)
    o_tags = re.search(r'<div class="tags"[^>]*>(.*?)</div>', old, re.S).group(1)
    o_cat = ' '.join(k for k, (_, c) in CAT.items() if (f'chip sm {c}"' if c else 'chip sm "') in o_tags)
    old_card = (f'<a class="post" href="{m.group(1)}" data-cat="{o_cat}"><div class="img"><img src="{o_img}" alt="" loading="lazy"></div>'
                f'<div class="b"><div class="tags">{o_tags}</div><h3>{o_h}</h3><p class="ex">{o_p}</p>'
                f'<span class="by"><span>{o_by.group(1)}</span>{o_by.group(2)}</span></div></a>')
    a = A[0]
    feat = (f'<a class="feature" data-nea="1" href="{a["slug"]}/index.html"><div class="img"><img src="../{IMG}{cover(a)}" alt=""></div>'
            f'<div class="b"><span class="chip"><i></i>Latest post</span><h2>{a["title"]}</h2><p>{a["lead"]}</p>'
            f'<div class="tags" style="display:flex;gap:6px;flex-wrap:wrap">{chips(a)}</div>'
            f'<span class="by">{BY} · <time datetime="{D}">{D.strftime("%-d %b %Y")}</time></span>'
            f'<span class="link">Read the post {ARROW}</span></div></a>')
    s = s.replace(old, feat, 1)
    s = s.replace('<div class="posts three">', '<div class="posts three">' + ''.join(card(x, '../') for x in A[1:]) + old_card, 1)
    n = len(re.findall(r'<a class="post"', s)) + 1
    s = re.sub(r'<span class="count" aria-live="polite">\d+ posts</span>', f'<span class="count" aria-live="polite">{n} posts</span>', s)
else:   # already placed: refresh the cover images only
    for a in A:
        s = re.sub(rf'(href="{a["slug"]}/index.html"[^>]*>\s*<div class="img"><img src=")[^"]+', rf'\g<1>../{IMG}{cover(a)}', s)
open(p, 'w', encoding='utf-8').write(s)

# homepage 'From the blog': the three articles first, then the first of the earlier posts (4 cards in all)
p = os.path.join(SITE, 'index.html'); s = open(p, encoding='utf-8').read()
i = s.index('<section class="sec field" id="blog">'); j = s.index('</section>', i); sec = s[i:j]
k = sec.index('<div class="posts">') + len('<div class="posts">'); end = sec.rindex('</a>') + 4
old = [c for c in re.findall(r'<a class="post".*?</a>', sec[k:end], re.S) if 'data-nea' not in c]
CH = {'mg': ('Mini-grids', ''), 'ps': ('Power sector', 'ps'), 'shs': ('Solar home systems', 'shs')}
def hcard(a):
    c = CH[a['cats'].split()[0]]
    return (f'\n                <a class="post" data-nea="1" href="blog/{a["slug"]}/index.html"><div class="img"><img src="{IMG}{cover(a)}" alt="{e(plain(a["title"]))}" loading="lazy"></div>'
            f'<div class="b"><span class="chip {c[1]}"><i></i>{c[0]}</span><h3>{a["title"]}</h3><span class="by">{BY} · {D.strftime("%-d %b %Y")}</span></div></a>')
sec = sec[:k] + ''.join(hcard(a) for a in A) + '\n                ' + old[0] + '\n            ' + sec[end:].lstrip(' \n')
open(p, 'w', encoding='utf-8').write(s[:i] + sec + s[j:])
print('wrote', len(A), 'articles; covers:', [cover(a) for a in A], '; shots present:', [f for v in SHOTS.values() for _, f, _ in v if has(f)])
