# -*- coding: utf-8 -*-
"""State profiles index (site/states/index.html): NEA data wording, no NERC reference, no clinic/grid-failure/build-ready columns.
Safe to run again.  Run: python3 concept-v4/src/make_states_index.py"""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__)); P = os.path.join(os.path.dirname(HERE), 'site', 'states', 'index.html')
s = open(P, encoding='utf-8').read()
NEA = 'Nigeria Electrification Atlas (NEA) data'
s = re.sub(r'<p class="lead">Under the Electricity Act 2023.*?</p>', '<p class="lead">Each profile sets out a state\'s electrification picture: where its settlements are, how far they are from the grid, and where the opportunities for new supply lie.</p>', s, count=1, flags=re.S)
s = s.replace("<p class=\"a-stamp\">Calculated from the platform's public data on 23 November 2026.", f'<p class="a-stamp">Calculated from {NEA}.')
s = s.replace('<i></i> MV grid (live from GeoServer)</div>', '<i></i> MV grid</div>')
s = s.replace('<li>MV grid: <code>distribution_line_mv</code>, clipped to state boundaries. Clinics, grid condition and build-ready sites: field-survey layer.</li>',
              '<li>MV grid: <code>distribution_line_mv</code>, clipped to state boundaries. Surveyed settlements: field-survey layer.</li>')
s = s.replace('<li>Calculated from the public data portal on 23 November 2026; planned refresh: nightly.</li>', f'<li>Calculated from {NEA}, on 23 November 2026. The data is managed by the Rural Electrification Agency.</li>')
s = s.replace("Settlement and building figures: the platform's settlement and off-grid layers", 'Settlement and building figures: the NEA settlement and off-grid layers')
# table: drop the Clinics without grid, Grid never worked and Build-ready columns (positions 7-9)
H = '<th class="n">Clinics without grid</th><th class="n">Grid never worked</th><th class="n">Build-ready</th>'
if H in s:
    s = s.replace(H, '')
    def row(m):
        tds = re.findall(r'<td.*?</td>', m.group(1), re.S)
        return '<tr>' + ''.join(tds[:6] + tds[9:]) + '</tr>'
    i = s.index('<tbody>'); j = s.index('</tbody>', i)
    s = s[:i] + re.sub(r'<tr>(.*?)</tr>', row, s[i:j], flags=re.S) + s[j:]
open(P, 'w', encoding='utf-8').write(s)
print('states index updated')
