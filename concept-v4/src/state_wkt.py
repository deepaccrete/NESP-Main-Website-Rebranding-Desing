"""Simplified state outlines (lon/lat WKT; the MV layer is stored in EPSG:4326) for server-side state filters on the Data page."""
import json, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
def merc(x, y): return (x * 20037508.34 / 180, math.log(math.tan((90 + y) * math.pi / 360)) * 6378137)
def dp(pts, tol):
    if len(pts) < 3: return pts
    a, b = pts[0], pts[-1]; dx, dy = b[0]-a[0], b[1]-a[1]; L = math.hypot(dx, dy) or 1e-9
    i, dm = 0, 0
    for k in range(1, len(pts)-1):
        d = abs(dy*(pts[k][0]-a[0]) - dx*(pts[k][1]-a[1])) / L
        if d > dm: i, dm = k, d
    if dm <= tol: return [a, b]
    return dp(pts[:i+1], tol)[:-1] + dp(pts[i:], tol)
def area(r): return abs(sum(r[i][0]*r[i-1][1]-r[i-1][0]*r[i][1] for i in range(len(r))))/2
def state_wkt(tol=0.02):
    s = open(os.path.join(os.path.dirname(HERE), 'site', 'data', 'atlas-data.js'), encoding='utf-8').read()
    g = json.loads(s[s.index('{'):s.rstrip().rstrip(';').rindex('}')+1])['geo']
    out = {}
    for f in g['features']:
        p = f['properties']; name = p.get('state') or p.get('name')
        geom = f['geometry']; polys = geom['coordinates'] if geom['type'] == 'MultiPolygon' else [geom['coordinates']]
        parts = []
        for poly in polys:
            ring = [(x, y) for x, y in poly[0]]
            if area(ring) < 0.004 and len(polys) > 1: continue          # drop slivers under ~40 km2
            m = max(range(len(ring)), key=lambda k: (ring[k][0]-ring[0][0])**2 + (ring[k][1]-ring[0][1])**2)
            r = dp(ring[:m+1], tol)[:-1] + dp(ring[m:], tol)
            if r[0] != r[-1]: r.append(r[0])
            if len(r) >= 4: parts.append('((' + ','.join(f'{x:.3f} {y:.3f}' for x, y in r) + '))')
        out[name] = ('MULTIPOLYGON(' + ','.join(parts) + ')') if len(parts) > 1 else 'POLYGON' + parts[0]
    return out
if __name__ == '__main__':
    w = state_wkt(); print(len(w), max(len(v) for v in w.values())); print(w['Kano'][:200])
