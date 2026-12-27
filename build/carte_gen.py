"""Génère build/carte_data.py : le fond de la carte des villes de l'accueil.

À lancer seulement si l'on change l'emprise (pas à chaque build) :
    pip install shapely
    B=https://raw.githubusercontent.com/gregoiredavid/france-geojson/master/departements
    curl -o /tmp/06.geojson $B/06-alpes-maritimes/communes-06-alpes-maritimes.geojson
    curl -o /tmp/83.geojson $B/83-var/communes-83-var.geojson
    npm pack world-atlas@2 && tar xzf world-atlas-2.0.2.tgz   # package/countries-10m.json
    python3 build/carte_gen.py /tmp/06.geojson /tmp/83.geojson package/countries-10m.json

Sources : france-geojson (G. David), dérivé d'IGN Admin Express, Licence Ouverte Etalab ;
Natural Earth (domaine public) pour la terre au-delà des communes françaises, sans nom ni limite.
"""
import json, math, pathlib, sys
from shapely.geometry import LineString, Polygon, box, shape
from shapely.ops import linemerge, unary_union

# Emprise (degrés) : de Mandelieu à Menton, de la mer à l'arrière-pays de Vence.
LON0, LON1, LAT0, LAT1 = 6.84, 7.58, 43.46, 43.85
W = 1000
KX = math.cos(math.radians((LAT0 + LAT1) / 2))
SCALE = W / ((LON1 - LON0) * KX)
H = round((LAT1 - LAT0) * SCALE)
TOL = 0.0007  # simplification, en degrés (~ 70 m)

def path(coords, close):
    pts = []
    for lon, lat in coords:
        p = (round((lon - LON0) * KX * SCALE), round((LAT1 - lat) * SCALE))
        if not pts or p != pts[-1]:
            pts.append(p)
    if len(pts) < (4 if close else 2):
        return ""
    steps = "".join(f"l{b[0] - a[0]} {b[1] - a[1]}" for a, b in zip(pts, pts[1:]))
    return f"M{pts[0][0]} {pts[0][1]}{steps}" + ("z" if close else "")

def parts(geom, kind):
    if isinstance(geom, kind):
        return [geom]
    return [p for g in getattr(geom, "geoms", []) for p in parts(g, kind)]

def topo_country(topo, cid):
    """Décode un pays d'un TopoJSON world-atlas (arcs en deltas + transformation)."""
    (sx, sy), (tx, ty) = topo["transform"]["scale"], topo["transform"]["translate"]
    def arc(i):
        x = y = 0; pts = []
        for dx, dy in topo["arcs"][i if i >= 0 else ~i]:
            x += dx; y += dy; pts.append((x * sx + tx, y * sy + ty))
        return pts if i >= 0 else pts[::-1]
    def ring(idx):
        out = []
        for i in idx:
            out.extend(arc(i)[1 if out else 0:])
        return out
    g = next(g for g in topo["objects"]["countries"]["geometries"] if g.get("id") == cid)
    polys = g["arcs"] if g["type"] == "MultiPolygon" else [g["arcs"]]
    return unary_union([Polygon(ring(p[0]), [ring(h) for h in p[1:]]).buffer(0) for p in polys])

def main(src06, src83, world):
    clip = box(LON0, LAT0, LON1, LAT1)
    feats = [f for s in (src06, src83) for f in json.load(open(s, encoding="utf-8"))["features"]]
    towns = [(f["properties"]["nom"], shape(f["geometry"]).buffer(0)) for f in feats]
    towns = [(n, g) for n, g in towns if g.intersects(clip)]
    topo = json.load(open(world, encoding="utf-8"))
    others = unary_union([topo_country(topo, c) for c in ("380", "492")]).buffer(0.002)
    french = unary_union([g for _, g in towns])
    # Fermeture de 0,004° : comble les interstices entre les deux sources.
    land = unary_union([french, others.intersection(clip.buffer(.05))]).buffer(.004).buffer(-.004)
    land = Polygon(max(parts(land, Polygon), key=lambda p: p.area).exterior)
    isles = [p for p in parts(french, Polygon) if not p.intersects(land)]
    # Limites entre communes uniquement : ni le trait de côte, ni les frontières.
    mesh = unary_union([g.boundary for _, g in towns]).intersection(clip)
    mesh = mesh.difference(land.boundary.buffer(.002)).difference(others.buffer(.004))
    mesh = linemerge(parts(mesh, LineString)).simplify(TOL)
    shapes = [land.intersection(clip.buffer(.02)).simplify(TOL)] + [i.simplify(TOL) for i in isles]
    nice = next(g for n, g in towns if n == "Nice").simplify(TOL)
    data = {
        "LAND": "".join(path(p.exterior.coords, True) for s in shapes for p in parts(s, Polygon)),
        "MESH": "".join(path(l.coords, False) for l in parts(mesh, LineString) if l.length > .003),
        "NICE": "".join(path(p.exterior.coords, True) for p in parts(nice, Polygon)),
    }
    out = pathlib.Path(__file__).with_name("carte_data.py")
    out.write_text("# Généré par build/carte_gen.py : ne pas éditer à la main.\n"
                   f"LON0, LAT1, W, H, KX, SCALE = {LON0}, {LAT1}, {W}, {H}, {KX!r}, {SCALE!r}\n"
                   + "".join(f"{k} = {v!r}\n" for k, v in data.items()), encoding="utf-8")
    print(out, out.stat().st_size, "octets", H)

if __name__ == "__main__":
    main(*sys.argv[1:4])
