#!/usr/bin/env python3
"""Blog page for concept-v4 (site/blog/index.html): the main site's blog.html layout inside concept-v4's
header, mobile menu and footer. Each post opens the published article on nigeriase4all.gov.ng.
Run: python3 concept-v4/src/make_blog.py"""
import os, re, sys, shutil
HERE = os.path.dirname(os.path.abspath(__file__)); V4 = os.path.dirname(HERE); ROOT = os.path.dirname(V4)
SITE = os.path.join(V4, 'site'); sys.path.insert(0, HERE); from clean_footer import fix
main = open(os.path.join(ROOT, 'blog.html'), encoding='utf-8').read()
tpl = open(os.path.join(SITE, 'about', 'index.html'), encoding='utf-8').read()     # a concept-v4 page one folder deep
R = '../'
BASE = 'https://nigeriase4all.gov.ng/blog-post/'
import json
SLUGS = json.load(open(os.path.join(ROOT, '_backup', 'blog-export', 'x', 'slugs.json')))   # old article address -> page on this site (written by make_blog_posts.py)
POSTS = {   # title on the blog page -> published article (checked on nigeriase4all.gov.ng/blog, 4 Dec 2026)
 'The Nigeria SE4ALL off-grid settlements survey': '2022/10/26/the-nigeria-se-4-all-off-grid-settlements-survey',
 'Innovative geospatial data collection on electrical infrastructure with mobile mapping technology': '2022/08/18/innovative-geospatial-data-collection-on-electrical-infrastructure-with-mobile-mapping-technology',
 'Power sector analytics explorer': '2022/08/16/power-sector-analytics-explorer',
 'Exploring mini-grid potential and selecting potential sites for off-grid mini-grids in Nigeria': '2022/08/16/off-grid-mini-grids-explorer',
 'Nigeria SE4ALL Mapathon: mapping for improved access to electricity': '2022/08/02/nigeria-se4-all-mapathon',
 'Exploring the potential for interconnected mini-grids with the Nigeria SE4ALL web map': '2022/07/04/interconnected-minigrids-webmap-intro',
 'Assessing solar home system potential through access to marketplaces with the Nigeria SE4ALL web map': '2022/07/04/solar-home-system-webmap-intro',
 'Training available on the Central Data Management System (CDMS) of the Nigeria SE4ALL platform': '2022/07/04/training-se4all-platform',
 'GIS for the rest of us': '2022/06/27/this-is-a-test-article-about-something-going-on-in-the-minigrid-sector',
 'Introducing the Nigeria SE4ALL platform V2': '2022/06/10/introducing-the-nigeria-se-4-all-platform-v2',
}
# images the blog uses: copy any the concept-v4 site does not have yet
for img in set(re.findall(r'src="assets/img/(blog-[^"]+)"', main)):
    src, dst = os.path.join(ROOT, 'assets', 'img', img), os.path.join(SITE, 'assets', 'img', img)
    if os.path.exists(src) and not os.path.exists(dst): shutil.copy(src, dst)

head = tpl[:tpl.index('</head>')]
head = re.sub(r'<title>[^<]*</title>', '<title>Blog | Nigeria Electrification Atlas</title>', head)
head = re.sub(r'<meta name="description"[^>]*>', '<meta name="description" content="Methods, walkthroughs and field notes from the team behind the Nigeria Electrification Atlas.">', head)
top = re.sub(r'<body[^>]*>', '<body class="page-blog">', tpl[tpl.index('<body'):tpl.index('<main id="main">')], count=1)
footer = tpl[tpl.index('<footer'):tpl.index('</footer>') + len('</footer>')]

body = main[main.index('<main id="main">') + len('<main id="main">'):main.index('</main>')]
body = body.replace('src="assets/', f'src="{R}assets/').replace('href="index.html"', f'href="{R}index.html"')
body = body.replace('how to use the webmaps', 'how to use the maps')
def link(mo):
    a = mo.group(0); t = re.search(r'<h[23]>(.*?)</h[23]>', a, re.S); t = re.sub(r'<[^>]+>', '', t.group(1)).strip() if t else ''
    k = next((k for k in POSTS if k.lower() == t.lower()), None)
    if not k: raise SystemExit('no article address for: ' + t)
    return re.sub(r'href="[^"]*"', f'href="{SLUGS[POSTS[k].split("/")[-1]]}/index.html"', a, count=1)
body, n = re.subn(r'<a class="(?:post|feature)"[^>]*>.*?</a>', link, body, flags=re.S)
body = re.sub(r'<section[^>]*>(?:(?!</section>).)*learning\.nigeriase4all\.gov\.ng.*?</section>', '', body, flags=re.S)   # no learning-platform call-out
# the main page's own scripts (topic filters)
scripts = """<script>(function () {   /* topic filters (same behaviour as the main site's blog) */
  var f = document.querySelector('.filters'); if (!f) return;
  var btns = [].slice.call(f.querySelectorAll('button')), cards = [].slice.call(document.querySelectorAll('[data-cat]')), cnt = f.querySelector('.count');
  var apply = function (cat) { var n = 0; cards.forEach(function (c) { var on = cat === 'all' || c.dataset.cat.split(' ').indexOf(cat) > -1; c.classList.toggle('hide', !on); c.hidden = !on; if (on) n++; });
    btns.forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.f === cat); }); if (cnt) cnt.textContent = n + (n === 1 ? ' post' : ' posts'); };
  btns.forEach(function (b) { b.addEventListener('click', function () { apply(b.dataset.f); }); });
  var q = (location.hash || '').replace('#', ''); apply(['mg', 'ps', 'shs'].indexOf(q) > -1 ? q : 'all');
})();</script>"""
page = (head.rstrip() + '\n</head>\n' + top + '<main id="main">\n' + body + '\n</main>\n' + footer + '\n'
        f'<script>window.PAGE={{"root": "{R}", "kind": "blog"}};</script>\n<script src="{R}assets/js/v9.js"></script>\n' + scripts + '\n</body>\n</html>\n')
page = fix(page)
os.makedirs(os.path.join(SITE, 'blog'), exist_ok=True)
open(os.path.join(SITE, 'blog', 'index.html'), 'w', encoding='utf-8').write(page)
print('wrote blog/index.html with', n, 'posts;', 'filter script' if scripts else 'no filter script found')
