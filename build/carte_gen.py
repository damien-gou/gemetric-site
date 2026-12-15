"""Génère build/carte_data.py : le fond de la carte « zone d'intervention ».

À lancer seulement si l'on change l'emprise ou la liste des communes (pas à chaque build) :
    pip install shapely
    curl -o /tmp/communes06.geojson https://raw.githubusercontent.com/gregoiredavid/france-geojson/master/departements/06-alpes-maritimes/communes-06-alpes-maritimes.geojson
    npm pack world-atlas@2 && tar xzf world-atlas-2.0.2.tgz   # package/countries-10m.json (Natural Earth, domaine public)
    python3 build/carte_gen.py /tmp/communes06.geojson package/countries-10m.json

Source des contours : france-geojson (G. David), dérivé d'IGN Admin Express, Licence Ouverte Etalab.
Seules les communes françaises sont tracées : aucun autre territoire n'apparaît sur la carte.
"""
import json, math, sys, pathlib
from shapely.geometry import shape, box, MultiPolygon, Polygon
from shapely.ops import unary_union

# Emprise (degrés) : d'Antibes à Menton, de la mer à Carros.
LON0, LON1, LAT0, LAT1 = 7.03, 7.532, 43.535, 43.845
W = 1000
KX = math.cos(math.radians((LAT0 + LAT1) / 2))
SCALE = W / ((LON1 - LON0) * KX)
H = round((LAT1 - LAT0) * SCALE)
TOL = 0.0009  # simplification, en degrés (~ 90 m)

# Communes desservies (noms du fichier source) — même liste que ZONES dans content.py.
SERVED = ["Nice", "Saint-Laurent-du-Var", "Cagnes-sur-Mer", "Villefranche-sur-Mer", "Saint-Jean-Cap-Ferrat",
          "Beaulieu-sur-Mer", "Èze", "Cap-d'Ail", "Beausoleil", "Turbie", "Roquebrune-Cap-Martin", "Menton",
          "Saint-André-de-la-Roche", "Trinité", "Saint-Martin-du-Var", "Carros", "Vence", "Saint-Paul-de-Vence", "Antibes"]

def xy(lon, lat):
    return ((lon - LON0) * KX * SCALE, (LAT1 - lat) * SCALE)

def ring_d(coords):
    pts = [xy(*c) for c in coords]
    out, prev = [], None
    for x, y in pts:
        p = (round(x), round(y))
        if p != prev:
            out.append(p); prev = p
    if len(out) < 4:
        return ""
    s = f"M{out[0][0]} {out[0][1]}"
    for (x0, y0), (x1, y1) in zip(out, out[1:]):
        s += f"l{x1 - x0} {y1 - y0}"
    return s + "z"

def path_d(geom):
    polys = geom.geoms if isinstance(geom, MultiPolygon) else [geom] if isinstance(geom, Polygon) else [g for g in getattr(geom, "geoms", []) if isinstance(g, Polygon)]
    return "".join(ring_d(p.exterior.coords) + "".join(ring_d(r.coords) for r in p.interiors) for p in polys)

def topo_country(path, cid):
    """Décode un pays d'un TopoJSON world-atlas (arcs delta-encodés + transform)."""
    t = json.load(open(path, encoding="utf-8"))
    (sx, sy), (tx, ty) = t["transform"]["scale"], t["transform"]["translate"]
    arcs = []
    for a in t["arcs"]:
        x = y = 0; pts = []
        for dx, dy in a:
            x += dx; y += dy; pts.append((x * sx + tx, y * sy + ty))
        arcs.append(pts)
    def ring(idx):
        out = []
        for i in idx:
            pts = arcs[i] if i >= 0 else arcs[~i][::-1]
            out.extend(pts if not out else pts[1:])
        return out
    g = next(g for g in t["objects"]["countries"]["geometries"] if g.get("id") == cid)
    polys = g["arcs"] if g["type"] == "MultiPolygon" else [g["arcs"]]
    return unary_union([Polygon(ring(p[0]), [ring(h) for h in p[1:]]).buffer(0) for p in polys])

def main(src, world=None):
    feats = json.load(open(src, encoding="utf-8"))["features"]
    clip = box(LON0, LAT0, LON1, LAT1)
    geoms = {f["properties"]["nom"]: shape(f["geometry"]) for f in feats}
    land = unary_union([g for g in geoms.values() if g.intersects(clip)]).intersection(clip)
    # Au-delà de la frontière, au nord-est de Menton : terre neutre, sans nom ni repère,
    # pour qu'elle ne passe pas pour de la mer (Natural Earth 1:10M, seul ce pays voisin est repris).
    if world:
        land = unary_union([land, topo_country(world, "380").intersection(clip).difference(land)])
    land = land.simplify(TOL, preserve_topology=True)
    served_lines = []
    for n in SERVED:
        g = geoms[n].intersection(clip).simplify(TOL, preserve_topology=True)
        served_lines.append(path_d(g))
    out = pathlib.Path(__file__).with_name("carte_data.py")
    out.write_text(
        "# Généré par build/carte_gen.py — ne pas éditer à la main.\n"
        f"LON0, LON1, LAT0, LAT1 = {LON0}, {LON1}, {LAT0}, {LAT1}\n"
        f"W, H, KX, SCALE = {W}, {H}, {KX!r}, {SCALE!r}\n"
        f"LAND = {path_d(land)!r}\n"
        f"SERVED = {''.join(served_lines)!r}\n", encoding="utf-8")
    print(out, out.stat().st_size, "octets")

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
