#!/usr/bin/env python3
"""V4 website review (NEAWebsite_Review_Suggestions.docx, Dec 2026): wording fixes on the homepage and Data page.
Survey figures are recounted from site/data/atlas-data.js. Safe to run again. Run after make_home_polish.py / make_data_page.py:
    python3 concept-v4/src/make_home_review.py"""
import os, re, json, sys
HERE = os.path.dirname(os.path.abspath(__file__)); SITE = os.path.join(os.path.dirname(HERE), 'site')
sys.path.insert(0, HERE); from clean_footer import fix
_a = open(os.path.join(SITE, 'data', 'atlas-data.js'), encoding='utf-8').read()
A = json.loads(_a[_a.index('{'):_a.rstrip().rstrip(';').rindex('}') + 1]); C = A['communities']
nog = [c for c in C if c['grid'] == 'no']; n_all, n_no = len(C), len(nog)
nev = [c for c in C if c['never_functional']]
nev_con = sum(c['grid'] == 'yes_connected_national_grid' for c in nev); nev_pnc = sum(c['grid'] == 'yes_not_connected_national_grid' for c in nev); nev_no = sum(c['grid'] == 'no' for c in nev)
hl = sum((c['health'] or 0) > 0 for c in nog); hf = int(sum(c['health'] or 0 for c in nog))
states_n = len({c['state'] for c in C}); y0, y1 = min(c['year'] for c in C), max(c['year'] for c in C)
pc = lambda a, b: round(100 * a / b)
done = []
def sub(s, pat, rep, name, flags=re.S):
    t, n = re.subn(pat, rep, s, flags=flags)
    done.append((name, n)); return t

p = os.path.join(SITE, 'index.html'); s = open(p, encoding='utf-8').read()
# hero: mapped inventory and preliminary screening, not exhaustive coverage or feasibility
s = sub(s, r'(<section class="hero hero-c">.*?<p class="lead">).*?(</p>)',
        r'\1Field-mapped electricity infrastructure, community-level survey data and geospatial settlement analysis support electrification planning and the identification of potential project locations across Nigeria.\2', 'hero lead')
# hero video: the YouTube video has no audio track, so the link does not promise sound
s = sub(s, r'(<a class="vid-sound"[^>]*>(?:<svg.*?</svg>)?)Watch with sound(</a>)', r'\1Watch on YouTube\2', 'video link')
# statistics: survey records and data attributes
s = sub(s, r'(<div class="l">)communities surveyed on the ground(</div><div class="s">)About 100 facts each · (\d{4})–(\d{4})(</div>)',
        r'\1community survey records\2Approximately 100 data attributes per community (\3–\4)\5', 'survey statistic')
# survey introduction: survey years and state coverage, past tense
s = sub(s, r'<p class="sub">Survey teams visited (\d+) communities in (\d+) states to record grid access, energy spending and economic activity\. The findings show where demand for power already exists\.</p>',
        rf'<p class="sub">Between {y0} and {y1}, survey teams visited \1 communities in \2 states to record grid access, energy spending and economic activity. The records show where demand for power existed at the time of each survey.</p>', 'survey intro')
# grid status: at the time of survey
s = sub(s, r'<b>Grid status of surveyed communities</b><span>\d+% have no grid</span>',
        f'<b>Grid status at the time of survey</b><span>{pc(n_no, n_all)}% of surveyed communities had no grid infrastructure</span>', 'grid status heading')
s = sub(s, r'<p class="sv-foot">In \d+ communities the grid has never worked\.</p>',
        f'<p class="sv-foot">At the time of survey, {len(nev)} of the {n_all} communities reported grid infrastructure that had never worked: {nev_con} recorded as connected, {nev_pnc} with the grid nearby and {nev_no} with no grid.</p>', 'grid never worked')
# survey cards: findings reported at the time of survey
s = sub(s, r'of communities without grid run half or more of their businesses on generators\.', 'of surveyed communities without a grid ran half or more of their businesses on generators.', 'generator card')
s = sub(s, r'grinding mills and ([\d,]+) oil presses run without grid power\.', r'grinding mills and \1 oil presses were recorded in communities without a grid.', 'mills card')
s = sub(s, r'Health facilities without grid(</)', r'Health facilities in communities without grid infrastructure\1', 'health heading')
s = sub(s, r'of communities without grid have a health facility, [\d,]+ in all\.',
        f'of surveyed communities without a grid had at least one health facility ({hl} of {n_no}).', 'health text')
s = sub(s, rf'(<div class="sv-src">){hl} of {n_no} communities(</div>)', rf'\g<1>{hf:,} health facilities in these {hl} communities\2', 'health source')
# positioning (review Option 2): intro of 'What makes it different'
s = sub(s, r'(<section class="sec" id="why">.*?<h2>What makes it different</h2><p class="sub">).*?(</p>)',
        r'\1More than a geospatial data repository, the Nigeria Electrification Atlas is an integrated platform for evidence-based electrification planning. Its strength lies in combining nationally mapped electricity infrastructure with primary community-level data and built-in analytical capabilities. This integration enables users not only to understand where electrification gaps exist, but also to examine the infrastructure, economic activities and local energy needs that shape potential interventions. By bringing these capabilities together within a publicly accessible platform, the Atlas supports informed planning, project identification and investment assessments across Nigeria.\2', 'positioning')
open(p, 'w', encoding='utf-8').write(fix(s))

# Data page: same terminology for the survey layer
p = os.path.join(SITE, 'data', 'index.html'); s = open(p, encoding='utf-8').read()
s = sub(s, r'with about 100 facts each:', 'with approximately 100 data attributes each:', 'data page survey layer')
open(p, 'w', encoding='utf-8').write(fix(s))
for n, k in done: print(('ok  ' if k else 'same') + ' ' + n)
