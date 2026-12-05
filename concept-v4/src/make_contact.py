#!/usr/bin/env python3
"""Contact page (concept-v4/site/contact/index.html) with the Rural Electrification Agency's details,
inside concept-v4's own header, mobile menu and footer. Details as published on rea.gov.ng (checked 4 Dec 2026).
Run: python3 concept-v4/src/make_contact.py"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); SITE = os.path.join(os.path.dirname(HERE), 'site')
sys.path.insert(0, HERE); from clean_footer import fix
tpl = open(os.path.join(SITE, 'about', 'index.html'), encoding='utf-8').read()     # a concept-v4 page one folder deep
R = '../'
head = tpl[:tpl.index('</head>')]
head = re.sub(r'<title>[^<]*</title>', '<title>Contact | Nigeria Electrification Atlas</title>', head)
head = re.sub(r'<meta name="description"[^>]*>', '<meta name="description" content="Contact the Rural Electrification Agency (REA), which manages the Nigeria Electrification Atlas.">', head)
top = re.sub(r'<body[^>]*>', '<body>', tpl[tpl.index('<body'):tpl.index('<main id="main">')], count=1)
footer = tpl[tpl.index('<footer'):tpl.index('</footer>') + len('</footer>')]
I = {  # small line icons
 'pin': '<path d="M12 21s-7-6.2-7-11a7 7 0 1 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
 'phone': '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
 'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
 'web': '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>',
}
ic = lambda k: f'<span class="ct-ic"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{I[k]}</svg></span>'
ADDR = '22, Freetown Street, Wuse 2, Abuja'
body = f'''<section class="phero"><div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><a href="{R}index.html">Home</a> <span>/</span> <span>Contact</span></nav>
<div class="eyebrow">Contact us</div><h1>Get in touch with REA</h1>
<p class="lead">The Nigeria Electrification Atlas is managed by the Rural Electrification Agency (REA), on behalf of the Federal Ministry of Power. Contact REA for data questions, data requests and contributions.</p></div></section>
<section class="sec"><div class="wrap"><div class="ct-grid">
<div class="ct-card"><img class="ct-logo" src="{R}assets/img/rea-logo.png" alt="Rural Electrification Agency"><h2>Rural Electrification Agency</h2><p>Headquarters, Abuja</p>
<ul class="ct-rows">
<li>{ic('pin')}<div><b>Address</b><span>{ADDR}</span><br><a href="https://www.openstreetmap.org/search?query=22%20Freetown%20Street%2C%20Wuse%202%2C%20Abuja" target="_blank" rel="noopener" style="font-size:14.5px;color:var(--green);font-weight:600">View on the map</a></div></li>
<li>{ic('phone')}<div><b>Phone</b><a href="tel:+2348112494040">+234 811 249 4040</a><br><a href="tel:+2348107829134">+234 810 782 9134</a></div></li>
<li>{ic('mail')}<div><b>Email</b><span>info@rea.gov.ng</span></div></li>
<li>{ic('web')}<div><b>Website</b><a href="https://rea.gov.ng/" target="_blank" rel="noopener">rea.gov.ng</a></div></li>
</ul></div>
<div class="ct-card ct-formcard" id="message"><h2>Send us a message</h2><p>Questions about the platform or its data, requests for data that is not here yet, or errors to report.</p>
<form class="ct-form" id="ct-form" novalidate>
<div class="ct-row"><label for="ct-name">Name</label><input id="ct-name" name="name" type="text" autocomplete="name" required></div>
<div class="ct-row"><label for="ct-email">Email</label><input id="ct-email" name="email" type="email" autocomplete="email" required></div>
<div class="ct-row ct-full"><label for="ct-subject">Subject</label><input id="ct-subject" name="subject" type="text" required></div>
<div class="ct-row ct-full"><label for="ct-msg">Message</label><textarea id="ct-msg" name="message" rows="6" required></textarea></div>
<div class="ct-full"><button class="btn btn-primary" type="submit">Send</button></div>
</form></div>
</div>
<div class="ct-side ct-row3">
<div class="ct-card"><h3>Offices across Nigeria</h3><p>Besides the Abuja headquarters, REA has six zonal offices and liaison offices in Lagos and Kano. Their addresses are on the REA website.</p><a class="a-go" href="https://rea.gov.ng/" target="_blank" rel="noopener">Visit rea.gov.ng</a></div>
<div class="ct-card"><h3>Data on this platform</h3><p>For questions about a dataset, to ask for data that is not here yet, or to report an error, send a message with the form above and name the layer or place it concerns.</p><a class="a-go" href="#message">Send a message</a></div>
<div class="ct-card"><h3>About the platform</h3><p>How the platform began as Nigeria SE4ALL, and the institutions behind it.</p><a class="a-go" href="{R}about/index.html">Read about the platform</a></div>
</div>
</div></section>'''
page = (head.rstrip() + '\n</head>\n' + top + '<main id="main">\n' + body + '\n</main>\n' + footer + '\n'
        f'<script>window.PAGE={{"root": "{R}", "kind": "contact"}};</script>\n<script>document.getElementById("ct-form").addEventListener("submit",function(e){{e.preventDefault();}});</script>\n<script src="{R}assets/js/v9.js"></script>\n</body>\n</html>\n')
page = fix(page)
os.makedirs(os.path.join(SITE, 'contact'), exist_ok=True)
open(os.path.join(SITE, 'contact', 'index.html'), 'w', encoding='utf-8').write(page); print('wrote contact/index.html', len(page))
