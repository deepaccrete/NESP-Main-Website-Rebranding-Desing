#!/usr/bin/env python3
"""Data page (concept-v4/site/data/index.html): five layers to download as Shapefile, GeoJSON or CSV, for all of
Nigeria or one state. Files are fetched in the page and saved under our own file names; visitors never leave the site.
Every download is a .zip that also holds copyright.txt: the layer's licence and attribution (licence_data.py), packed in the browser with JSZip.
Run: python3 concept-v4/src/make_data_page.py"""
import os, re, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); SITE = os.path.join(os.path.dirname(HERE), 'site')
sys.path.insert(0, HERE); from clean_footer import fix; from state_wkt import state_wkt; from licence_data import LIC, DISCLAIMER, LICENCE_URL
tpl = open(os.path.join(SITE, 'about', 'index.html'), encoding='utf-8').read()     # a concept-v4 page one folder deep
R = '../'
head = tpl[:tpl.index('</head>')]
head = re.sub(r'<title>[^<]*</title>', '<title>Data downloads | Nigeria Electrification Atlas</title>', head)
head = re.sub(r'<meta name="description"[^>]*>', '<meta name="description" content="Download the Nigeria Electrification Atlas data: MV distribution lines, the off-grid settlement survey, off-grid settlements, mini-grids and HV transmission lines, as Shapefile, GeoJSON or CSV.">', head)
top = re.sub(r'<body[^>]*>', '<body class="page-data">', tpl[tpl.index('<body'):tpl.index('<main id="main">')], count=1)
footer = tpl[tpl.index('<footer'):tpl.index('</footer>') + len('</footer>')]
WKT = state_wkt()
STATES = sorted(WKT)

# id, colour, geometry, title, national count, unit, description, key fields (plain words), national size note, layer config
LAYERS = [
 ('mv', '#B91008', 'line', 'MV distribution lines', 63240, 'line sections',
  'The medium-voltage distribution grid, mapped by field teams in all 36 states and the FCT: where each line runs, its type and condition, the poles that carry it and the substation it comes from.',
  ['Line name', 'Line type', 'Line condition', 'Pole type', 'Pole condition', 'Substation', 'Voltage', 'Operator'],
  'Large file for all of Nigeria: about 39 MB as a shapefile, 100 MB as GeoJSON. Pick a state for a smaller file.',
  {'ws': 'se4allWS', 'type': 'distribution_line_mv', 'crs': 4326, 'props': 'geom,pline_name,pline_type,pline_cond,pole_type,pole_condi,substation,voltage,voltage_kv,operator', 'file': 'mv-distribution-lines'}),
 ('survey', '#B45309', 'point', 'Surveyed settlements', 769, 'surveyed settlements',
  'Dataset: Off-grid Settlement Survey. Settlements visited by field teams in 20 states, with about 100 facts each: grid and mini-grid status, income sources and crops, schools and health facilities, markets and traders, fuel prices, generators, mobile networks, businesses and road access.',
  ['State, LGA, community', 'Survey date', 'Grid presence and functionality', 'Mini-grid status', 'Schools and health facilities', 'Markets and traders', 'Fuel prices', 'Generators', 'Mobile networks', 'Businesses', 'Road access'],
  '', {'ws': 'se4allWS', 'type': 'cluster_offgrid_survey', 'crs': 3857, 'field': 'state_name', 'file': 'offgrid-settlement-survey'}),
 ('settle', '#065F46', 'point', 'General settlements', 17532, 'settlements',
  'Dataset: Off-grid Settlement. Settlements away from the grid, identified from building footprints, with their size and density, the distance to the MV grid, and the schools, health centres, markets and places of worship in each.',
  ['State', 'Area (km²)', 'Buildings', 'Large buildings', 'Building density', 'Distance to grid (km)', 'Schools', 'Health centres', 'Markets', 'Religious buildings'],
  '', {'ws': 'se4allWS', 'type': 'cluster_offgrid_simple', 'crs': 3857, 'field': 'state_name', 'file': 'offgrid-settlements'}),
 ('mg', '#1E4E79', 'point', 'Mini-grids', 66, 'mini-grids',
  'Mini-grids already built or under way, with their community and LGA, power system, capacity, status, number of connections, funding, project, owner and condition.',
  ['Community and LGA', 'Latitude and longitude', 'Power system', 'Capacity (kW)', 'Status', 'Connections', 'Fund type', 'Project', 'Owner', 'Condition'],
  '', {'ws': 'se4allWS', 'type': 'minigrids', 'crs': 3857, 'file': 'minigrids'}),
 ('hv', '#475569', 'line', 'HV transmission lines', 386, 'line sections',
  'The high-voltage transmission network that feeds the distribution grid, with each line’s name, voltage and length.',
  ['Line name', 'Voltage', 'Length (km)'],
  '', {'ws': 'geonode', 'type': 'existing_lines_high_voltage', 'crs': 4326, 'yx': 1, 'props': 'geom,name,volt,km', 'file': 'hv-transmission-lines'}),
]
GLYPH = {
 'line': lambda c: f'<svg viewBox="0 0 64 64" aria-hidden="true"><rect width="64" height="64" rx="14" fill="{c}" fill-opacity=".09"/><path d="M8 46 C20 40 22 26 34 24 S50 14 56 10" fill="none" stroke="{c}" stroke-width="3" stroke-linecap="round"/><path d="M10 56 C24 52 30 44 42 42 S54 36 58 30" fill="none" stroke="{c}" stroke-width="2" stroke-linecap="round" stroke-opacity=".55"/><circle cx="34" cy="24" r="3.4" fill="#fff" stroke="{c}" stroke-width="2"/></svg>',
 'point': lambda c: f'<svg viewBox="0 0 64 64" aria-hidden="true"><rect width="64" height="64" rx="14" fill="{c}" fill-opacity=".09"/>' + ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" fill-opacity="{o}" stroke="#fff" stroke-width="1.5"/>' for x, y, r, o in [(18, 20, 5, .9), (40, 16, 3.5, .7), (30, 34, 7, .95), (48, 40, 4.5, .8), (16, 46, 3.5, .7), (38, 52, 3, .6), (52, 22, 2.8, .6)]) + '</svg>',
}
DL = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4v11M7 10l5 5 5-5M5 20h14"/></svg>'
FMT = [('shp', 'Shapefile', '.zip', 'For QGIS and ArcGIS'), ('geojson', 'GeoJSON', '.zip', 'For web maps and code'), ('csv', 'CSV', '.zip', 'For Excel and spreadsheets')]

def card(L):
    k, c, g, t, n, unit, desc, fields, note, cfg = L
    btns = ''.join(f'<button type="button" class="dp-btn" data-f="{f}"><span class="dp-btn-ic">{DL}</span><span><b>{name}</b><small>{ext} · {hint}</small></span></button>' for f, name, ext, hint in FMT)
    return f'''<article class="dp-card" id="{k}" data-layer="{k}" style="--c:{c}">
<div class="dp-l"><div class="dp-card-top"><div class="dp-glyph">{GLYPH[g](c)}</div>
<div class="dp-head"><span class="dp-kind">{'Lines' if g == 'line' else 'Points'}</span><h2>{t}</h2>
<p class="dp-count"><b data-count>{n:,}</b> <span data-unit>{unit}</span> <span class="dp-where" data-where>in all of Nigeria</span></p></div></div>
<p class="dp-desc">{desc}</p>
<details class="dp-fields"><summary>What’s in it <small>{len(fields)} key fields</small></summary><ul>{''.join(f'<li>{x}</li>' for x in fields)}</ul></details></div>
<div class="dp-r">{f'<p class="dp-note" data-note>{note}</p>' if note else ''}
<div class="dp-btns">{btns}</div></div>
<div class="dp-status" data-status role="status" aria-live="polite"></div>
</article>'''

opts = ''.join(f'<option value="{s}">{s}</option>' for s in STATES)
ICN = {
 'shp': '<path d="M4 7l8-4 8 4-8 4-8-4z"/><path d="M4 12l8 4 8-4M4 17l8 4 8-4"/>',
 'geo': '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>',
 'csv': '<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M4 9h16M4 15h16M10 3v18"/>',
 'crs': '<circle cx="12" cy="12" r="3"/><path d="M12 2v4M12 18v4M2 12h4M18 12h4"/>',
}
ic = lambda k: f'<span class="dp-ic"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICN[k]}</svg></span>'
body = f'''<section class="phero dp-hero"><div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><a href="{R}index.html">Home</a> <span>/</span> <span>Data</span></nav>
<div class="eyebrow">Open data</div><h1>Download the data</h1>
<p class="lead">The grid, the settlements and the field survey behind the Nigeria Electrification Atlas, ready to use in your own maps, models and spreadsheets. Choose a layer and a format; the file downloads straight to your computer.</p>
<ul class="dp-facts"><li><b>5</b><span>data layers</span></li><li><b>3</b><span>formats: Shapefile, GeoJSON, CSV</span></li><li><b>36 + FCT</b><span>all of Nigeria or one state</span></li><li><b>Free</b><span>no sign-up needed</span></li></ul>
</div></section>
<section class="sec dp-sec"><div class="wrap">
<div class="dp-bar" id="dp-bar"><label for="dp-state"><b>Area</b><span>Download for</span></label>
<select id="dp-state"><option value="">All of Nigeria</option>{opts}</select>
<p class="dp-bar-note" id="dp-bar-note">Every layer below downloads for the whole country. Pick a state to get only the features in that state.</p></div>
<div class="dp-list">{''.join(card(L) for L in LAYERS)}</div>
</div></section>
<section class="sec field dp-info" id="formats"><div class="wrap">
<h2>Using the files</h2><p class="sub">All files use WGS 84 longitude and latitude (EPSG:4326), so they line up with web maps, GPS readings and most GIS projects.</p>
<div class="dp-info-grid">
<div class="dp-i">{ic('shp')}<h3>Shapefile</h3><p>A .zip with the .shp, .shx, .dbf and .prj files and copyright.txt. Open it in QGIS or ArcGIS; QGIS can read the .zip without unpacking it.</p></div>
<div class="dp-i">{ic('geo')}<h3>GeoJSON</h3><p>One text file with the shapes and their attributes, in a .zip with copyright.txt. Works in web maps such as Leaflet and MapLibre, in geojson.io, and in Python or R.</p></div>
<div class="dp-i">{ic('csv')}<h3>CSV</h3><p>One row per feature, with every attribute as a column and the shape as well-known text (WKT), in a .zip with copyright.txt. Opens in Excel, Google Sheets and LibreOffice.</p></div>
<div class="dp-i">{ic('crs')}<h3>State downloads</h3><p>For lines, a state file holds every line that crosses the state boundary, so lines at the edge may also appear in the next state’s file.</p></div>
</div>
<div class="dp-src" id="sources"><h3>Data sources</h3><p><b>Medium-voltage (11 kV and 33 kV) grid line dataset.</b> Data for Jigawa, Kano and Katsina states are from the ESMAP-funded World Bank Nigeria Electricity Access Project (NEAP), collected by the Earth Institute, Sustainable Engineering Lab, in close collaboration with KEDCO (2016). Data for Kaduna, Kebbi, Sokoto and Zamfara states are provided by Kaduna Electricity Distribution Plc (Kaduna Electric). Data for all other states was collected by the Nigerian Energy Support Programme (NESP).</p></div>
<div class="dp-cta"><div><h3>Using the data in your work</h3><p>Each layer has its own licence and attribution: see the <a href="{R}licence/index.html">data licence</a>. Every download includes them in a copyright.txt file. Please also credit <b>Nigeria Electrification Atlas, Rural Electrification Agency (REA)</b> and the date you downloaded it.</p></div>
<div><h3>Need something that is not here?</h3><p>Ask REA for other layers, a live data connection, or to report an error. Name the layer and the place it concerns.</p><a class="btn btn-primary" href="{R}contact/index.html">Contact REA about data</a></div></div>
</div></section>'''

JS = r'''<script>
(function(){
var GS='https://data.nigeriase4all.gov.ng/geoserver/';
var L=__LAYERS__, W=__WKT__, LIC=__LIC__, DISC=__DISC__, LIC_URL=__LICURL__;
var MON=['January','February','March','April','May','June','July','August','September','October','November','December'];
var JZ=null;
function jszip(){if(window.JSZip)return Promise.resolve(window.JSZip);if(JZ)return JZ;JZ=new Promise(function(ok,no){var s=document.createElement('script');s.src='https://cdnjs.cloudflare.com/ajax/libs/jszip/3.10.1/jszip.min.js';s.onload=function(){ok(window.JSZip)};s.onerror=function(){JZ=null;no(new Error('jszip'))};document.head.appendChild(s)});return JZ}
function licTxt(k,st){var c=LIC[k],d=new Date(),line='_______________________________________________________________________________________',
 t=['Nigeria Electrification Atlas: data licence and attribution','','Layer: '+c.title,'Area: '+(st||'All of Nigeria'),'Downloaded: '+d.getDate()+' '+MON[d.getMonth()]+' '+d.getFullYear(),'',
 'Updated copyright information can be found at: '+LIC_URL,'',line,''];
 var dt=d.getDate()+' '+MON[d.getMonth()]+' '+d.getFullYear();if(c.pending)t.push(c.pending,'');else{if(c.intro)t.push(c.intro,'');c.parts.forEach(function(p){t.push(p.text,'','Licensed under: '+p.lic[0]+' ('+p.lic[1]+')','Attribution: '+p.attr.replace('{ACCESSED}',dt),'')})}
 t.push(line,'','Disclaimer','',DISC);return t.join('\r\n')+'\r\n'}
var sel=document.getElementById('dp-state'), note=document.getElementById('dp-bar-note');
function slug(s){return s.toLowerCase().replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'')}
function merc(w){return w.replace(/(-?\d+\.?\d*) (-?\d+\.?\d*)/g,function(_,x,y){x=+x;y=+y;return (x*20037508.34/180).toFixed(0)+' '+(Math.log(Math.tan((90+y)*Math.PI/360))*6378137).toFixed(0)})}
function filter(c,st){if(!st)return '';if(c.field)return c.field+"='"+st.replace(/'/g,"''")+"'";var w=W[st];if(c.yx)w=w.replace(/(-?\d+\.?\d*) (-?\d+\.?\d*)/g,'$2 $1');return 'INTERSECTS(geom,'+(c.crs===3857?merc(w):w)+')'}
function url(c,st,fmt,hits){var q='service=WFS&request=GetFeature&typeName='+c.ws+':'+c.type,f=filter(c,st);
 q+=hits?'&version=1.1.0&resultType=hits':'&version=1.0.0&srsName=EPSG:4326&outputFormat='+encodeURIComponent({shp:'SHAPE-ZIP',geojson:'application/json',csv:'csv'}[fmt]);
 if(c.props&&!hits)q+='&propertyName='+c.props; if(f)q+='&CQL_FILTER='+encodeURIComponent(f); return GS+c.ws+'/ows?'+q}
function mb(n){return n<1e6?Math.max(1,Math.round(n/1e3))+' KB':(n/1e6).toFixed(n<1e7?1:0)+' MB'}
var cards={}; [].forEach.call(document.querySelectorAll('.dp-card'),function(el){cards[el.dataset.layer]=el});
var busy={};
function setCount(k,st){var el=cards[k],c=L[k],b=el.querySelector('[data-count]'),wh=el.querySelector('[data-where]');
 wh.textContent=st?'in '+st:'in all of Nigeria'; var n=el.querySelector('[data-note]'); if(n)n.hidden=!!st;
 if(!st){b.textContent=c.n.toLocaleString('en');el.classList.remove('dp-empty');return}
 b.textContent='…'; fetch(url(c,st,null,true)).then(function(r){return r.text()}).then(function(t){
  if(sel.value!==st)return; var m=t.match(/numberOfFeatures="(\d+)"/); if(!m){b.textContent='–';return}
  var v=+m[1]; b.textContent=v.toLocaleString('en'); el.classList.toggle('dp-empty',v===0);
  if(v===0)el.querySelector('[data-status]').innerHTML='<span class="dp-msg">No '+c.unit+' in '+st+'.'+(k==='survey'?' The survey covered 20 states.':'')+'</span>';
  else if(!busy[k])el.querySelector('[data-status]').innerHTML='';
 }).catch(function(){b.textContent='–'})}
function apply(){var st=sel.value; note.textContent=st?'Files will hold only the features in '+st+'.':'Every layer below downloads for the whole country. Pick a state to get only the features in that state.';
 Object.keys(cards).forEach(function(k){if(!busy[k])cards[k].querySelector('[data-status]').innerHTML='';setCount(k,st)});
 try{history.replaceState(null,'',st?'#state='+encodeURIComponent(st):location.pathname)}catch(e){}}
sel.addEventListener('change',apply);
var h=decodeURIComponent((location.hash.match(/state=([^&]+)/)||[])[1]||''); if(h&&W[h]){sel.value=h;apply()}
document.addEventListener('click',function(e){var b=e.target.closest('.dp-btn');if(!b)return;var el=b.closest('.dp-card'),k=el.dataset.layer;if(busy[k])return;go(k,b.dataset.f,b)});
function go(k,fmt,btn){var c=L[k],st=sel.value,el=cards[k],out=el.querySelector('[data-status]'),ac=new AbortController(),t0=Date.now();
 var base='nea-'+c.file+(st?'-'+slug(st):''),name=base+'.zip';
 busy[k]=1; el.classList.add('dp-busy'); btn.classList.add('on');
 out.innerHTML='<div class="dp-prog"><i></i></div><span class="dp-msg">Preparing '+name+'…</span><button type="button" class="dp-x">Cancel</button>';
 out.querySelector('.dp-x').onclick=function(){ac.abort()};
 var msg=out.querySelector('.dp-msg');
 fetch(url(c,st,fmt),{signal:ac.signal}).then(function(r){
  if(!r.ok)throw new Error('HTTP '+r.status);
  if(!r.body||!r.body.getReader)return r.blob();
  var rd=r.body.getReader(),parts=[],got=0;
  return (function pump(){return rd.read().then(function(x){if(x.done)return new Blob(parts,{type:r.headers.get('content-type')||''});
   parts.push(x.value);got+=x.value.length;msg.textContent='Downloading '+name+' · '+mb(got);return pump()})})();
 }).then(function(blob){
  if(fmt!=='shp'&&blob.size<600){return blob.text().then(function(t){if(/ExceptionReport|ServiceException/.test(t))throw new Error('server');return blob})}
  return blob}).then(function(blob){
  msg.textContent='Adding the licence file (copyright.txt)…';
  return jszip().then(function(Z){return (fmt==='shp'?Z.loadAsync(blob):Promise.resolve(new Z())).then(function(z){
   if(fmt!=='shp')z.file(base+'.'+fmt,blob); z.file('copyright.txt',licTxt(k,st));
   return z.generateAsync({type:'blob',mimeType:'application/zip',compression:'DEFLATE',compressionOptions:{level:6}},function(m){msg.textContent='Adding the licence file · '+Math.round(m.percent)+'%'})})})
  .catch(function(){name=base+'.'+(fmt==='shp'?'zip':fmt);return blob})}).then(function(blob){
  var a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download=name;document.body.appendChild(a);a.click();
  setTimeout(function(){URL.revokeObjectURL(a.href);a.remove()},4000);
  out.innerHTML='<span class="dp-ok">Saved '+name+' · '+mb(blob.size)+' · '+Math.max(1,Math.round((Date.now()-t0)/1000))+' s</span>';
 }).catch(function(err){
  out.innerHTML=err.name==='AbortError'?'<span class="dp-msg">Download cancelled.</span>':'<span class="dp-err">The download did not finish. Please try again in a moment.</span>';
 }).then(function(){busy[k]=0;el.classList.remove('dp-busy');btn.classList.remove('on')})}
})();
</script>'''
cfg = {k: dict(cfg, n=n, unit=unit) for k, c, g, t, n, unit, desc, f, note, cfg in LAYERS}
JS = JS.replace('__LICURL__', json.dumps(LICENCE_URL)).replace('__LIC__', json.dumps(LIC, ensure_ascii=False)).replace('__DISC__', json.dumps(DISCLAIMER, ensure_ascii=False)).replace('__LAYERS__', json.dumps(cfg)).replace('__WKT__', json.dumps(WKT, separators=(',', ':')))
page = (head.rstrip() + '\n</head>\n' + top + '<main id="main">\n' + body + '\n</main>\n' + footer + '\n'
        f'<script>window.PAGE={{"root": "{R}", "kind": "data"}};</script>\n<script src="{R}assets/js/v9.js"></script>\n' + JS + '\n</body>\n</html>\n')
page = fix(page)
os.makedirs(os.path.join(SITE, 'data'), exist_ok=True)
open(os.path.join(SITE, 'data', 'index.html'), 'w', encoding='utf-8').write(page); print('wrote data/index.html', len(page))
