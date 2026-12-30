"""Pictogrammes des prestations, un par page service (toutes les cartes, voir card() dans build.py).

Dessin au trait sur une grille de 64 x 64. Le trait suit la couleur du texte de la
carte ; la classe « a » (trait) ou « af » (aplat) porte l'accent, réglé par
--pic-accent dans site.css selon le fond de la carte.
"""

def _pts(cls, r, *pts):
    return "".join(f'<circle class="{cls}" cx="{x}" cy="{y}" r="{r}"/>' for x, y in pts)

_DESSINS = {
    # Parcelle et ses quatre bornes
    "bornage-terrain-nice":
        '<path d="M10 22 40 10l14 26-34 18z"/>' + _pts("af", 5, (10, 22), (40, 10), (54, 36), (20, 54)),
    # Parcelle coupée par la nouvelle limite
    "division-parcellaire-nice":
        '<path class="fond" d="M34 14h20v36H28z"/><path d="M10 14h44v36H10z"/>'
        '<path class="a" d="M36 5 26 59" stroke-dasharray="6 5"/>',
    # Courbes de niveau et point coté
    "plan-topographique-nice":
        '<path d="M5 41C4 29 13 25 20 17S38 5 48 9s13 15 10 25-9 11-17 17-16 7-24 5S6 49 5 41z"/>'
        '<path d="M14 41c-1-8 6-11 12-17s12-9 18-6 7 9 4 16-7 7-13 11-10 5-14 4-7-4-7-8z"/>'
        '<path d="M22 40c0-5 5-8 9-12s9-5 11-2 1 7-3 10-6 5-10 6-7 1-7-2z"/>' + _pts("af", 3.2, (32, 35)),
    # Maison à venir (pointillés), piquets et cordeau
    "implantation-construction":
        '<path d="M18 42V25L32 12l14 13v17" stroke-dasharray="5 4.5"/>'
        '<path d="M8 34v22M56 34v22M4 56h56"/><path class="a" d="M8 42h48"/>',
    # Niveau sur trépied, visée horizontale et mire sur le terrain plus haut
    "nivellement-nice":
        '<path d="M6 16h17v10H6zM14.5 26v7M14.5 33 7 56M14.5 33 22 56M46 6h11v42H46zM46 13h5M46 33h5M46 40h5M4 56h26l9-8h21"/>'
        '<path class="a" d="M27 21h16" stroke-dasharray="5 5"/>' + _pts("af", 3.4, (51.5, 21)),
    # Immeuble découpé en volumes superposés
    "division-en-volumes":
        '<path class="af" d="M32 6 54 17 32 28 10 17z"/><path class="fond" d="M10 32 32 43 54 32V47L32 58 10 47z"/>'
        '<path d="M32 6 54 17v30L32 58 10 47V17zM10 17l22 11 22-11M32 28v30M10 32l22 11 22-11"/>',
    # Immeuble en coupe, un lot mis en évidence sous les combles
    "etat-descriptif-division-copropriete":
        '<path class="af" d="M32 8 52 25H12z"/><path d="M12 25v31h40V25M12 40.5h40M32 25v31M6 30 32 8l26 22"/>',
    # Terrain du fond desservi par un passage à travers le terrain de devant
    "servitude-droit-de-passage":
        '<path d="M10 8h44v42H10zM10 29h15M39 29h15M4 58h56"/>'
        '<path class="a" d="M32 52V19M25 25l7-7 7 7"/>',
    # Plan d'étage avec porte et cote
    "releve-architecte-nice":
        '<path d="M38 52h14V20H10v32h14M31 20v14M24 52V38a14 14 0 0 1 14 14"/>'
        '<path class="a" d="M10 10h42M10 6v8M52 6v8"/>',
    # Scanner sur trépied et façade restituée en points
    "scan-3d-nuage-de-points":
        '<path d="M8 18h12v13H8zM14 31v7M14 38 6 57M14 38l8 19M14 38v15"/>'
        + _pts("af", 2.1, (43, 9), (36, 15), (50, 15), (29.5, 21), (43, 21), (56.5, 21),
               (29.5, 30), (38.5, 30), (47.5, 30), (56.5, 30), (29.5, 39), (38.5, 39), (47.5, 39), (56.5, 39),
               (29.5, 48), (38.5, 48), (47.5, 48), (56.5, 48), (29.5, 57), (38.5, 57), (47.5, 57), (56.5, 57)),
}

def picto(slug):
    """SVG en ligne, décoratif : le titre de la carte dit déjà la prestation."""
    d = _DESSINS.get(slug)
    return f'<svg class="card-pic" viewBox="0 0 64 64" aria-hidden="true">{d}</svg>' if d else ""
