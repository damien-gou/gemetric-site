"""Carte des villes d'intervention de l'accueil : SVG en ligne, sans ressource externe ni cookie.

Le fond vient de carte_data.py (généré par carte_gen.py). Les noms sont du texte HTML posé
sur le SVG : ils gardent une taille lisible quand la carte rétrécit sur mobile.
"""
from html import escape
from carte_data import KX, H, LAND, LAT1, LON0, MESH, NICE, SCALE, W

# (nom, longitude, latitude du centre-ville, position de l'étiquette :
#  t/b au-dessus/au-dessous, l/r à gauche/à droite, tr au-dessus alignée à gauche, sl et vf posées dans la mer).
# « | » : coupure de ligne sur mobile.
VILLES = [
    ("Mandelieu-|la-Napoule", 6.9380, 43.5460, "tr"),
    ("Cannes", 7.0174, 43.5528, "b"),
    ("Antibes", 7.1239, 43.5808, "r"),
    ("Cagnes-sur-Mer", 7.1489, 43.6644, "l"),
    ("Vence", 7.1119, 43.7225, "t"),
    ("Saint-Laurent-du-Var", 7.1900, 43.6731, "sl"),
    ("Nice", 7.2663, 43.7034, "t"),
    ("Villefranche-|sur-Mer", 7.3111, 43.7040, "vf"),
    ("Menton", 7.4975, 43.7747, "t"),
]

def carte_villes(communes):
    pages = {c["name"]: slug for slug, c in communes.items()}
    items = ""
    for texte, lon, lat, cote in VILLES:
        nom = texte.replace("|", "")
        x = 100 * (lon - LON0) * KX * SCALE / W
        y = 100 * (LAT1 - lat) * SCALE / H
        cls = f"cv-{cote}" + (" cv-siege" if nom == "Nice" else "")
        label = f"<span>{escape(texte).replace('|', '<br>')}</span>"
        if nom in pages:
            label = f'<a href="{pages[nom]}.html">{label}</a>'
        items += f'<li class="{cls}" style="left:{x:.2f}%;top:{y:.2f}%">{label}</li>'
    return (f'<div class="carte-villes"><svg viewBox="0 0 {W} {H}" aria-hidden="true" focusable="false">'
            f'<path class="cv-land" d="{LAND}"/><path class="cv-nice" d="{NICE}"/><path class="cv-mesh" d="{MESH}"/>'
            f'<path class="cv-coast" d="{LAND}"/></svg>'
            f'<ul aria-label="Principales villes d’intervention">{items}</ul></div>')
