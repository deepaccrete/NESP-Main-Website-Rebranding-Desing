#!/usr/bin/env python3
"""Blog article pages for concept-v4 (site/blog/<slug>/index.html), plus Terms of service and Privacy pages,
from the export of the old site (_backup/blog-export/x: articles.json, legal.json, img/).
No page links to any nigeriase4all.gov.ng address; article images are served from this site.
Run: python3 concept-v4/src/make_blog_posts.py"""
import os, re, sys, json, html, shutil, datetime, markdown
HERE = os.path.dirname(os.path.abspath(__file__)); V4 = os.path.dirname(HERE); ROOT = os.path.dirname(V4)
SITE = os.path.join(V4, 'site'); EXP = os.path.join(ROOT, '_backup', 'blog-export', 'x')
sys.path.insert(0, HERE); from clean_footer import fix
e = lambda x: html.escape(str(x or ''), quote=True)
A = json.load(open(os.path.join(EXP, 'articles.json'), encoding='utf-8'))
LEGAL = json.load(open(os.path.join(EXP, 'legal.json'), encoding='utf-8'))
IMGDIR = os.path.join(SITE, 'assets', 'img', 'blog'); os.makedirs(IMGDIR, exist_ok=True)
for f in os.listdir(os.path.join(EXP, 'img')): shutil.copy(os.path.join(EXP, 'img', f), os.path.join(IMGDIR, f))

def slug(t):
    s = re.sub(r'-+', '-', re.sub(r'[^a-z0-9]+', '-', t.lower())).strip('-')
    return s if len(s) <= 64 else s[:64][:s[:64].rfind('-')]
TITLE_FIX = {'NIGERIA SE4ALL': 'Nigeria SE4ALL'}
def nice(t):
    for a, b in TITLE_FIX.items(): t = t.replace(a, b)
    return t.strip()
CAT = {'Minigrid Sector': ('Mini-grids', ''), 'Power Sector': ('Power sector', 'ps'), 'Solar Home System Sector': ('Solar home systems', 'shs')}
for a in A:
    a['title'] = nice(a['title']); a['slug'] = slug(a['title']); a['d'] = datetime.date.fromisoformat(a['date'][:10])
A.sort(key=lambda a: a['d'], reverse=True)
SLUGS = {a['url']: a['slug'] for a in A}                      # old address -> new page
json.dump(SLUGS, open(os.path.join(EXP, 'slugs.json'), 'w'), indent=1)

def local_img(u):
    name = u.split('/')[-1].split('?')[0]
    return f'../../assets/img/blog/{name}' if os.path.exists(os.path.join(IMGDIR, name)) else u
def body_html(md):
    md = re.sub(r'\(https?://(?:www\.)?nigeriase4all\.gov\.ng/(?:strapi/)?uploads/([^)\s]+)\)', lambda m: f'({local_img(m.group(1))})', md)
    h = markdown.markdown(md, extensions=['extra', 'sane_lists'])
    # links: other blog posts stay on this site; every other nigeriase4all address keeps its words but loses the link
    def a_tag(m):
        attrs, txt = m.group(1), m.group(2); href = re.search(r'href="([^"]*)"', attrs); href = href.group(1) if href else ''
        bp = re.search(r'nigeriase4all\.gov\.ng/blog-post/\d{4}/\d\d/\d\d/([^/?#"]+)', href)
        if bp and bp.group(1) in SLUGS: return f'<a href="../{SLUGS[bp.group(1)]}/index.html">{txt}</a>'
        if 'nigeriase4all.gov.ng' in href: return txt
        if href.startswith('http'): return f'<a href="{href}" target="_blank" rel="noopener">{txt}</a>'
        return m.group(0)
    h = re.sub(r'<a ([^>]*)>(.*?)</a>', a_tag, h, flags=re.S)
    h = re.sub(r'(?<![">/])(https?://[^\s<]+)', lambda m: m.group(1) if 'nigeriase4all' in m.group(1) else f'<a href="{m.group(1)}" target="_blank" rel="noopener">{m.group(1)}</a>', h)
    h = re.sub(r'<img ', '<img loading="lazy" ', h)
    # an image followed by an italic line is a figure with a caption
    h = re.sub(r'<p>(<img [^>]+>)\s*(?:<br\s*/?>\s*)*</p>\s*<p><em>(.*?)</em></p>', r'<figure>\1<figcaption>\2</figcaption></figure>', h, flags=re.S)
    h = re.sub(r'<p>((?:<br\s*/?>\s*)+)</p>', '', h)
    return h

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
def chips(a): return ''.join(f'<span class="chip sm {CAT.get(c, (c, ""))[1]}"><i></i>{e(CAT.get(c, (c, ""))[0])}</span>' for c in a['cats'])
def card(a, R):
    cover = local_img(a['image'] or '').replace('../../', R)
    return (f'<a class="post" href="{R}blog/{a["slug"]}/index.html"><div class="img"><img src="{e(cover)}" alt="" loading="lazy"></div>'
            f'<div class="b"><div class="tags">{chips(a)}</div><h3>{e(a["title"])}</h3><span class="by"><span>{e(a["author"])}</span><time datetime="{a["d"]}">{a["d"].strftime("%-d %b %Y")}</time></span></div></a>')
for i, a in enumerate(A):
    cover = local_img(a['image'] or '')
    has_cover_inline = os.path.basename(cover) in a['content']
    more = [x for x in A if x is not a][:3]
    body = f'''<section class="phero bp-hero"><div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><a href="../../index.html">Home</a> <span>/</span> <a href="../index.html">Blog</a> <span>/</span> <span>Article</span></nav>
<div class="bp-tags">{chips(a)}</div><h1>{e(a["title"])}</h1>
<p class="lead">{e((a.get("summary") or "").strip())}</p>
<p class="bp-by"><b>{e(a["author"])}</b> · <time datetime="{a["d"]}">{a["d"].strftime("%-d %B %Y")}</time></p></div></section>
<section class="sec bp-sec"><div class="wrap">
<article class="bp-body">{'' if has_cover_inline or not a['image'] else f'<figure class="bp-cover"><img src="{e(cover)}" alt=""></figure>'}
{body_html(a["content"])}
</article>
<div class="bp-back"><a class="btn btn-outline" href="../index.html">← All posts</a></div>
</div></section>
<section class="sec field"><div class="wrap"><div class="sec-head"><div><h2>More from the blog</h2></div><a class="link" href="../index.html">All posts {ARROW}</a></div>
<div class="posts three">{''.join(card(x, '../../') for x in more)}</div></div></section>'''
    page('../../', f'blog/{a["slug"]}/index.html', a['title'], (a.get('summary') or a['title']).strip(), body, 'blog-post')

# Terms of service and Privacy: the old site's text, cleaned of its own markup
def clean(h):
    h = re.sub(r'<!--.*?-->', '', h, flags=re.S); h = re.sub(r'<(script|style|svg|img|button)[^>]*>.*?</\1>|<(img|input)[^>]*>', '', h, flags=re.S)
    h = re.sub(r'<(/?)(h[1-6]|p|ul|ol|li|strong|b|em|i|br|table|thead|tbody|tr|td|th)\b[^>]*>', r'<\1\2>', h)
    h = re.sub(r'<a\b[^>]*href="([^"]*)"[^>]*>(.*?)</a>', lambda m: m.group(2) if 'nigeriase4all' in m.group(1) or not m.group(1).startswith(('http', 'mailto')) else f'<a href="{m.group(1)}">{m.group(2)}</a>', h, flags=re.S)
    h = re.sub(r'</?(?!/?(?:h[1-6]|p|ul|ol|li|strong|b|em|i|br|table|thead|tbody|tr|td|th|a)\b)[a-z][a-z0-9-]*\b[^>]*>', '', h)
    h = re.sub(r'<h1>.*?</h1>', '', h, count=1, flags=re.S)
    h = re.sub(r'<(p|li)>\s*</\1>', '', h); h = re.sub(r'\n\s*\n+', '\n', h)
    h = re.sub(r'^\s*<h[1-4]>\s*(?:Privacy Policy|Terms and Conditions of Service)\s*</h[1-4]>', '', h, flags=re.I)
    return h.strip()
for key, path, title in (('terms', 'terms/index.html', 'Terms of service'), ('privacy', 'privacy/index.html', 'Privacy policy')):
    body = (f'<section class="phero simple compact"><div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><a href="../index.html">Home</a> <span>/</span> <span>{title}</span></nav><div class="eyebrow">Legal</div><h1>{title}</h1></div></section>'
            f'<section class="sec"><div class="wrap"><article class="bp-body legal">{clean(LEGAL[key]["html"])}</article></div></section>')
    page('../', path, title, f'{title} of the Nigeria Electrification Atlas.', body, 'legal')
print('wrote', len(A), 'articles + terms + privacy;', len(os.listdir(IMGDIR)), 'images')
