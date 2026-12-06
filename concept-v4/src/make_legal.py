#!/usr/bin/env python3
"""Terms of service and Privacy policy (site/terms, site/privacy), written for the Nigeria Electrification Atlas as it
works today: no accounts, no tracking cookies or analytics, browser storage for map preferences, third-party map,
search, font, library and video services, open data under per-layer licences, Nigeria Data Protection Act 2023.
Replaces the pages make_blog_posts.py used to copy from the old site. Run: python3 concept-v4/src/make_legal.py"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); SITE = os.path.join(os.path.dirname(HERE), 'site')
sys.path.insert(0, HERE); from clean_footer import fix
UPDATED = '7 December 2026'
EMAIL = 'info@rea.gov.ng'
tpl = open(os.path.join(SITE, 'about', 'index.html'), encoding='utf-8').read()
R = '../'

def page(path, title, desc, lead, summary, sections, kind, other):
    head = tpl[:tpl.index('</head>')]
    head = re.sub(r'<title>[^<]*</title>', f'<title>{title} | Nigeria Electrification Atlas</title>', head)
    head = re.sub(r'<meta name="description"[^>]*>', f'<meta name="description" content="{desc}">', head)
    top = re.sub(r'<body[^>]*>', f'<body class="page-legal page-{kind}">', tpl[tpl.index('<body'):tpl.index('<main id="main">')], count=1)
    footer = tpl[tpl.index('<footer'):tpl.index('</footer>') + len('</footer>')]
    lead = full(lead); summary = [full(x) for x in summary]; sections = [(i, full(h), full(b)) for i, h, b in sections]
    toc = ''.join(f'<li><a href="#{sid}"><span>{i}</span>{h}</a></li>' for i, (sid, h, _) in enumerate(sections, 1))
    secs = ''.join(f'<section class="lg-s" id="{sid}"><h2><span class="lg-n">{i}</span>{h}</h2>{body}</section>' for i, (sid, h, body) in enumerate(sections, 1))
    body = f'''<section class="phero simple compact lg-hero"><div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><a href="{R}index.html">Home</a> <span>/</span> <span>{title}</span></nav>
<div class="eyebrow">Legal</div><h1>{title}</h1><p class="lead">{lead}</p>
<p class="lg-meta"><span>Last updated {UPDATED}</span><span>Rural Electrification Agency, Federal Republic of Nigeria</span></p></div></section>
<section class="sec lg-sec"><div class="wrap lg-wrap">
<aside class="lg-toc" aria-label="On this page"><p class="lg-toc-h">On this page</p><ol>{toc}</ol>
<a class="lg-other" href="{R}{other[0]}">{other[1]} →</a></aside>
<article class="lg-body">
<div class="lg-sum"><h2>In short</h2><ul>{''.join(f'<li>{x}</li>' for x in summary)}</ul></div>
{secs}
<div class="lg-contact"><div><h3>Questions about this page?</h3><p>Write to the Rural Electrification Agency at <a href="mailto:{EMAIL}">{EMAIL}</a>, or use the <a href="{R}contact/index.html">contact page</a>.</p></div><a class="btn btn-primary" href="{R}contact/index.html">Contact REA</a></div>
</article></div></section>'''
    doc = (head.rstrip() + '\n</head>\n' + top + '<main id="main">\n' + body + '\n</main>\n' + footer + '\n'
           f'<script>window.PAGE={{"root": "{R}", "kind": "{kind}"}};</script>\n<script src="{R}assets/js/v9.js"></script>\n'
           '''<script>(function(){var l=[].slice.call(document.querySelectorAll('.lg-toc a[href^="#"]'));if(!('IntersectionObserver' in window)||!l.length)return;
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){l.forEach(function(a){a.classList.toggle('on',a.getAttribute('href')==='#'+e.target.id)})}})},{rootMargin:'-30% 0px -60% 0px'});
document.querySelectorAll('.lg-s').forEach(function(s){io.observe(s)})})();</script>\n</body>\n</html>\n''')
    out = os.path.join(SITE, path); os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(fix(doc))

L = lambda href, t: f'<a href="{R}{href}">{t}</a>'
def full(t):
    """always the full name: 'Nigeria Electrification Atlas', never 'the Atlas' alone"""
    t = t.replace(' (together, “the Atlas”)', '').replace(' (“the Atlas”)', '')
    t = re.sub(r'(?<![A-Za-z>/.-])(?<!Electrification )Atlas\b', 'Nigeria Electrification Atlas', t)
    return re.sub(r'\b(?:the )?Nigeria Electrification Nigeria Electrification Atlas', 'Nigeria Electrification Atlas', t)

# ------------------------------------------------------------------ Terms of service
TERMS = [
 ('about', 'About these terms', f'''<p>These terms apply to the Nigeria Electrification Atlas website, including the Electrification Atlas map, the state profiles, the data downloads and the blog (together, “the Atlas”).</p>
<p>The Atlas is a public information service managed by the Rural Electrification Agency (REA) (“we”, “us”, “our”) on behalf of the Federal Ministry of Power (FMP). It was developed under the Nigerian Energy Support Programme (NESP), co-funded by the European Union and the German Federal Ministry for Economic Cooperation and Development (BMZ) and implemented by GIZ in collaboration with the Federal Ministry of Power.</p>
<p>By using the Atlas, you agree to these terms. If you do not agree, please do not use it.</p>'''),
 ('use', 'Using the Atlas', '''<p>The Atlas is free to use. You do not need an account, and we do not charge for access or downloads.</p>
<p>You may view, search, print and share pages and maps from the Atlas, and use what you find for planning, research, investment, teaching, journalism, public administration or any other lawful purpose, subject to these terms and to the licence of each dataset.</p>'''),
 ('data', 'Open data and licences', f'''<p>Each data layer offered on the {L('data/index.html', 'Data page')} is published under its own licence, set out on the {L('licence/index.html', 'Data licence')} page. Every download includes a <b>copyright.txt</b> file with the licence and attribution for that layer.</p>
<ul><li>Keep the attribution with the data whenever you use, publish or share it.</li>
<li>Where a layer is licensed under the Open Database License (ODbL), a database you publish that is built from it must also be offered under the ODbL.</li>
<li>Data that comes from third parties remains subject to their terms, as shown on the Data licence page.</li></ul>
<p>When you cite the Atlas, please use: <span class="lg-cite">Nigeria Electrification Atlas, Rural Electrification Agency (REA). Accessed [date].</span></p>'''),
 ('content', 'Website content, names and logos', '''<p>Unless stated otherwise, the text, graphics, page design and software of the Atlas are owned by or licensed to REA. You may quote and share the text of the Atlas with a clear credit to the Nigeria Electrification Atlas and a link to the page.</p>
<p>The Coat of Arms of the Federal Republic of Nigeria, and the names and logos of REA, the Federal Ministry of Power, the European Union, German Cooperation and GIZ, may not be copied or used without permission. They may not be used in a way that suggests any of these bodies endorses you, your organisation, your product or your analysis.</p>
<p>Some blog articles include images or quotations from other sources; these remain the property of their owners and are credited where they appear.</p>'''),
 ('accuracy', 'How to read the data', f'''<p>The Atlas brings together field-mapped electricity infrastructure, community survey records and settlement data derived from satellite imagery and other sources. We work to keep it accurate and up to date, but we cannot guarantee that it is complete, current or free of errors.</p>
<ul><li><b>Survey records</b> describe each community as recorded by the field team on the survey date shown. Conditions on the ground may have changed since.</li>
<li><b>Electrification categories, site potential scores, connection estimates and capacity ranges</b> are indicative. They support preliminary screening, planning and the identification of potential project locations.</li>
<li>The Atlas is <b>not</b> a substitute for site visits, engineering design, feasibility studies, legal advice or investment due diligence. Please verify information independently before you make decisions that depend on it.</li></ul>
<p>If you find an error, please tell us through the {L('contact/index.html', 'contact page')}, naming the layer and the place it concerns.</p>'''),
 ('maps', 'Maps and boundaries', '''<p>The maps in the Atlas are for information only. The boundaries, names and designations shown do not imply any official position on the legal status of any territory or the delimitation of any international, state or local government boundary.</p>'''),
 ('acceptable', 'Acceptable use', f'''<p>When you use the Atlas, you agree not to:</p>
<ul><li>disrupt, overload or try to gain unauthorised access to the Atlas, its data service or the systems behind it;</li>
<li>send automated requests at a volume that affects the service for others. If you need regular or bulk access to the data, {L('contact/index.html', 'contact us')} and we will help;</li>
<li>introduce malicious code, or use the Atlas for any unlawful purpose;</li>
<li>alter data and present it as official Atlas data, or remove licence and attribution notices;</li>
<li>use information from the Atlas to harass, discriminate against or cause harm to any community or person.</li></ul>'''),
 ('links', 'Links to other websites', '''<p>The Atlas links to websites run by other organisations, including government agencies, development partners and data providers. We are not responsible for their content, availability or privacy practices. A link does not mean we endorse the website or its owner.</p>'''),
 ('availability', 'Availability and changes to the Atlas', '''<p>We may update, change, suspend or withdraw any part of the Atlas, including datasets, maps and tools, at any time, for example when new surveys are completed. We aim to keep the Atlas available, but we do not guarantee that it will always be available or uninterrupted.</p>'''),
 ('liability', 'Limitation of liability', f'''<p>The Atlas is provided “as is”. To the fullest extent permitted by law, REA, the Federal Ministry of Power and the programme partners — the European Union, the German Federal Ministry for Economic Cooperation and Development (BMZ) and GIZ — are not liable for any loss or damage arising from the use of, or reliance on, the Atlas or its data.</p>
<p>The contents of the Atlas do not necessarily reflect the views of the European Union, the German Government or GIZ. The full programme disclaimer is set out on the {L('licence/index.html', 'Data licence')} page.</p>
<p>Nothing in these terms limits any liability that cannot be limited under the laws of Nigeria.</p>'''),
 ('privacy', 'Privacy', f'''<p>Our {L('privacy/index.html', 'Privacy policy')} explains what information is collected when you use the Atlas and how it is protected under the Nigeria Data Protection Act 2023.</p>'''),
 ('law', 'Governing law', '''<p>These terms are governed by the laws of the Federal Republic of Nigeria. Any dispute arising from them or from the use of the Atlas is subject to the jurisdiction of the competent courts of Nigeria.</p>'''),
 ('changes', 'Changes to these terms', '''<p>We may update these terms from time to time. The date at the top of this page shows when they were last changed. Continuing to use the Atlas after a change means you accept the updated terms.</p>'''),
]
TERMS_SUM = ['The Atlas is a public information service of the Rural Electrification Agency (REA), on behalf of the Federal Ministry of Power.',
             'It is free to use, with no account or sign-up.',
             f'Each data layer has its own open licence. Keep the attribution: see the {L("licence/index.html", "Data licence")}.',
             'Maps, scores and estimates support planning and screening. They do not replace site studies or due diligence.',
             'Nigerian law governs these terms.']

# ------------------------------------------------------------------ Privacy policy
SVC = [('Background maps', 'OpenStreetMap and Esri (satellite imagery)', 'Map tiles for the area you view'),
       ('Place search', 'OpenStreetMap Nominatim', 'The place name you type in the Atlas search box'),
       ('Fonts', 'Google Fonts', 'Font files for the pages'),
       ('Code libraries', 'cdnjs (Cloudflare) and unpkg', 'Map and file-packaging software used by the pages'),
       ('Video', 'YouTube, in privacy-enhanced mode', 'The platform video on the homepage, only when you play it'),
       ('Map data', 'The Atlas data service, operated for REA', 'Grid, settlement and survey layers and your downloads')]
svc_rows = ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td></tr>' for a, b, c in SVC)
PRIV = [
 ('who', 'Who we are', f'''<p>The Nigeria Electrification Atlas (“the Atlas”) is managed by the Rural Electrification Agency (REA) (“we”, “us”, “our”) on behalf of the Federal Ministry of Power. REA is the data controller for personal data processed through the Atlas.</p>
<p>We are committed to protecting your personal data in line with the <b>Nigeria Data Protection Act 2023</b> and the regulations and guidance issued by the Nigeria Data Protection Commission (NDPC).</p>'''),
 ('published', 'The data the Atlas publishes', '''<p>The datasets in the Atlas describe places, settlements and electricity infrastructure: grid lines, substations, settlement locations and sizes, mini-grids, and community-level survey findings. They are not about individual people.</p>
<p>Survey records are published at community level. We do not publish the names, phone numbers or other personal details of the people interviewed. If you believe any published information identifies you or another individual, please contact us and we will review it promptly.</p>'''),
 ('collect', 'Information we collect', f'''<h3>When you browse the Atlas</h3>
<p>You can use every part of the Atlas without creating an account or telling us who you are. Like all websites, the servers that deliver the Atlas record basic technical information with each request: your IP address, browser type, the page or file requested, and the date and time. This is used to run and secure the service.</p>
<h3>When you contact us</h3>
<p>If you write to us by email or through the {L('contact/index.html', 'contact page')}, we receive the details you give us, usually your name, email address and message. We use them only to answer your enquiry and follow it up.</p>
<h3>On your own device</h3>
<p>The Atlas remembers a few preferences in your browser’s local storage, such as your recent map questions, the sites you shortlist and whether a map legend is open. This information stays on your device and is not sent to us. You can remove it at any time by clearing your browser’s site data.</p>
<h3>When you download data</h3>
<p>Downloads need no registration. We do not ask who you are or why you are downloading data.</p>'''),
 ('cookies', 'Cookies and analytics', '''<p>The Atlas does not use advertising cookies, tracking cookies or web analytics, and it does not build profiles of visitors.</p>
<p>The video on the homepage is embedded in YouTube’s privacy-enhanced mode. YouTube may store cookies or similar data on your device only if you choose to play the video.</p>'''),
 ('third', 'Services provided by others', f'''<p>Some features of the Atlas load content from other providers. When your browser requests that content, the provider receives your IP address and the details of the request, and handles them under its own privacy policy.</p>
<div class="lg-tbl"><table><thead><tr><th scope="col">Feature</th><th scope="col">Provider</th><th scope="col">What it receives</th></tr></thead><tbody>{svc_rows}</tbody></table></div>'''),
 ('why', 'Why we use your information', '''<p>We use personal data only where the Nigeria Data Protection Act 2023 allows it:</p>
<ul><li><b>To answer your enquiries and requests</b>, based on your consent and our legitimate interest in responding to the public;</li>
<li><b>To operate, protect and improve the Atlas</b>, including preventing misuse and fixing errors, as part of REA’s public functions and our legitimate interests;</li>
<li><b>To meet legal obligations</b>, where the law requires us to keep or disclose information.</li></ul>
<p>We do not use your personal data for marketing, and we do not sell it.</p>'''),
 ('share', 'Who we share it with', '''<p>We share personal data only when necessary:</p>
<ul><li>with service providers that host or support the Atlas and our email, acting on our instructions;</li>
<li>with the Federal Ministry of Power or programme partners, where this is needed to answer your enquiry, and only with your knowledge;</li>
<li>with authorities, where the law requires it.</li></ul>'''),
 ('transfer', 'Transfers outside Nigeria', '''<p>Some of the providers listed above operate servers outside Nigeria. Where personal data is transferred abroad, we rely on the safeguards permitted under the Nigeria Data Protection Act 2023.</p>'''),
 ('keep', 'How long we keep it', '''<p>We keep enquiries and correspondence only as long as needed to respond and to keep an appropriate record, in line with REA’s records policies. Technical logs are kept for a limited period for security and then deleted.</p>'''),
 ('security', 'How we protect it', '''<p>We use appropriate technical and organisational measures to protect personal data against loss, misuse and unauthorised access. These include encrypted connections (HTTPS) and limiting access to the people who need it. No online service can be completely secure, but we review our measures regularly.</p>'''),
 ('rights', 'Your rights', f'''<p>Under the Nigeria Data Protection Act 2023, you have the right to:</p>
<ul class="lg-rights"><li><b>Access</b> the personal data we hold about you</li><li><b>Correct</b> data that is inaccurate or incomplete</li><li><b>Delete</b> data we no longer have a reason to keep</li>
<li><b>Restrict or object</b> to how we use your data</li><li><b>Receive</b> your data in a portable format</li><li><b>Withdraw consent</b> at any time, where we rely on it</li></ul>
<p>To make a request, email <a href="mailto:{EMAIL}?subject=Data%20protection%20request">{EMAIL}</a> with the subject “Data protection request”. We will respond within the time required by law. If you are not satisfied with our response, you may complain to the <b>Nigeria Data Protection Commission (NDPC)</b>.</p>'''),
 ('children', 'Children', '''<p>The Atlas is intended for professional and public use and is not directed at children. We do not knowingly collect personal data from children.</p>'''),
 ('changes', 'Changes to this policy', '''<p>We may update this policy, for example when we add new features to the Atlas. The date at the top of this page shows when it was last changed.</p>'''),
]
PRIV_SUM = ['You can use the Atlas without an account and without telling us who you are.',
            'We do not use advertising or tracking cookies or analytics, and we never sell personal data.',
            'If you contact us, we use your details only to reply.',
            'Maps, place search, fonts and video come from other providers, who receive your IP address.',
            'You have rights under the Nigeria Data Protection Act 2023, and we will help you use them.']

page('terms/index.html', 'Terms of service', 'Terms of service for the Nigeria Electrification Atlas, managed by the Rural Electrification Agency.',
     'The rules for using the Nigeria Electrification Atlas, its maps and its open data.', TERMS_SUM, TERMS, 'terms', ('privacy/index.html', 'Privacy policy'))
page('privacy/index.html', 'Privacy policy', 'How the Nigeria Electrification Atlas handles personal data under the Nigeria Data Protection Act 2023.',
     'How the Nigeria Electrification Atlas handles information about you, and the rights you have under the Nigeria Data Protection Act 2023.', PRIV_SUM, PRIV, 'privacy', ('terms/index.html', 'Terms of service'))
print('wrote terms/index.html and privacy/index.html')
