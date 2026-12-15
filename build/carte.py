"""Carte statique de la zone d'intervention (SVG en ligne, aucune ressource externe, aucun cookie).

Le fond (contours des communes) vient de carte_data.py, généré par carte_gen.py.
Chaque commune principale renvoie vers sa page quand elle existe dans le build (COMMUNES) :
sans page, le point reste un simple repère, non cliquable.
"""
from html import escape as _esc
from carte_data import LON0, LAT1, W, H, KX, SCALE, LAND, SERVED

# Communes principales : (nom, longitude, latitude du centre, côté de l'étiquette : t/b/l/r).
# Nice = siège du cabinet. Coordonnées : mairie / centre-ville.
VILLES = [
    ("Nice", 7.2663, 43.7034, "t"),
    ("Saint-Laurent-du-Var", 7.1900, 43.6731, "r"),
    ("Cagnes-sur-Mer", 7.1489, 43.6644, "b"),
    ("Villefranche-sur-Mer", 7.3111, 43.7040, "r"),
    ("Èze", 7.3617, 43.7279, "r"),
    ("Menton", 7.4975, 43.7747, "l"),
    ("Vence", 7.1119, 43.7225, "t"),
    ("Antibes", 7.1239, 43.5808, "r"),
]

def _pos(lon, lat):
    x = (lon - LON0) * KX * SCALE
    y = (LAT1 - lat) * SCALE
    return round(100 * x / W, 2), round(100 * y / H, 2)

def zone_map(communes=None):
    pages = {c["name"]: slug for slug, c in (communes or {}).items()}
    pins = []
    for name, lon, lat, side in VILLES:
        x, y = _pos(lon, lat)
        cls = f"zpin zpin-{side}" + (" zpin-hq" if name == "Nice" else "")
        label = _esc(name)
        if name == "Nice":
            label = f"{label} <small>cabinet</small>"
        style = f"left:{x}%;top:{y}%"
        if name in pages:
            pins.append(f'<a class="{cls}" style="{style}" href="{pages[name]}.html"><i></i><span>{label}</span></a>')
        else:
            pins.append(f'<span class="{cls}" style="{style}"><i></i><span>{label}</span></span>')
    svg = (f'<svg viewBox="0 0 {W} {H}" aria-hidden="true" focusable="false" preserveAspectRatio="xMidYMid meet">'
           f'<path class="zmap-land" d="{LAND}"/><path class="zmap-served" d="{SERVED}"/>'
           f'<text class="zmap-sea" x="{round(W*0.62)}" y="{round(H*0.86)}">Mer Méditerranée</text></svg>')
    return (f'<figure class="zmap rv"><div class="zmap-canvas">{svg}{"".join(pins)}</div>'
            '<figcaption><span class="zmap-key zmap-key-hq">Cabinet</span>'
            '<span class="zmap-key zmap-key-town">Communes les plus fréquentes</span>'
            '<span class="zmap-key zmap-key-area">Zone desservie</span></figcaption></figure>')
