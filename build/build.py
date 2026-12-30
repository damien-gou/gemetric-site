# -*- coding: utf-8 -*-
import datetime, json, os, random, re, sys, html as H
sys.path.insert(0, os.path.dirname(__file__))
from content import *
from services_short import SERVICES, SERVICE_PHOTOS, FLOW
import chiffres
from communes import COMMUNES
from carte import carte_villes
from icones import picto

OUT_PROD = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/site/dist"
OUT_ART = sys.argv[2] if len(sys.argv) > 2 else "/home/claude/site/artifact"

ORG_ID = SITE + "/#cabinet"
SITE_ID = SITE + "/#site"
BUILD_DATE = os.environ.get("SITE_DATE") or datetime.date.today().isoformat()
OG_IMAGE = (SITE + "/assets/nice-baie-des-anges-1600.jpg", 1600, 1067)
PERSON_ID = SITE + "/#adrien-arnal"
# Photo de fond en « cover » : sur mobile la section est haute, l'image déborde en largeur
PILLAR = {p["key"]: p for p in PILLARS}

ICON_PHONE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>'
def _trait(d):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'

# Accueil, section Adrien : toque de diplômé, diplôme avec sceau, immeuble du cabinet
ICONS_PARCOURS = {
    "diplome": _trait('<path d="M12 4.5 1.8 9.3 12 14.1l10.2-4.8z"/><path d="M6 11.4v4.8c0 1.5 2.7 2.9 6 2.9s6-1.4 6-2.9v-4.8M22.2 9.3v6.2"/>'),
    "serment": _trait('<path d="M11.5 17H4a1.5 1.5 0 0 1-1.5-1.5v-10A1.5 1.5 0 0 1 4 4h16a1.5 1.5 0 0 1 1.5 1.5v4"/><path d="M6.5 8h8M6.5 11.5h4.5"/><circle cx="17" cy="14" r="3"/><path d="m15.2 16.4-.7 4.6 2.5-1.4 2.5 1.4-.7-4.6"/>'),
    "cabinet": _trait('<path d="M5 21V4.5A1.5 1.5 0 0 1 6.5 3h7A1.5 1.5 0 0 1 15 4.5V21M15 10h3a1.5 1.5 0 0 1 1.5 1.5V21M2.5 21h19"/><path d="M8.5 7h3M8.5 10.5h3M8.5 14h3M10 21v-3.5"/>'),
}
ICON_WHATSAPP = '<svg class="ic-wa" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 0 1-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 0 1-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 0 1 2.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0 0 12.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 0 0 5.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 0 0-3.48-8.413"/></svg>'
ICON_LINKEDIN = '<svg class="ic-li" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433a2.062 2.062 0 0 1-2.063-2.065 2.064 2.064 0 1 1 2.063 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z"/></svg>'
ICON_ARROW = '<span class="ic" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M7 17 17 7M8 7h9v9"/></svg></span>'
CORNER = '<span class="ic card-ic" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M7 17 17 7M8 7h9v9"/></svg></span>'

PAGE_UPDATED = {"index": "2026-12-28", "contact": "2026-12-28", **dict.fromkeys(SERVICES, "2026-12-28"),
                **dict.fromkeys(("geometre-expert-cagnes-sur-mer", "geometre-expert-villefranche-sur-mer", "geometre-expert-vence"), "2026-12-28"),
                "geometre-expert-nice": "2026-12-28", "mentions-legales": "2026-12-28", "cabinet-adrien-arnal": "2026-12-27",
                "geometre-expert-saint-laurent-du-var": "2026-12-27", "geometre-expert-menton": "2026-12-27"}  # pages dont le contenu a changé après BUILD_DATE

def page_date(slug):
    """Date de la page : celle de la génération, ou sa date de publication si elle est plus récente (published)."""
    return max(BUILD_DATE, SERVICES.get(slug, {}).get("published", ""), PAGE_UPDATED.get(slug, ""))

def url(slug):
    return SITE + "/" if slug == "index" else f"{SITE}/{slug}.html"

def esc(s):
    return H.escape(s, quote=True)

def strip_tags(s):
    import re
    return re.sub(r"<[^>]+>", "", s)

# ---------------------------------------------------------------- schema
def org_schema():
    return {
        "@type": "LocalBusiness",
        "@id": ORG_ID,
        "name": "GE Metric",
        "legalName": "SASU GE METRIC",
        "alternateName": ["Gemetric", "GE Metric Géomètre-Expert"],
        "slogan": TAGLINE,
        "description": CABINET,
        "url": SITE + "/",
        "logo": SITE + "/assets/logo.svg",
        "image": [SITE + "/assets/adrien-arnal-geometre-expert.jpg", SITE + "/assets/nice-baie-des-anges-1600.jpg"],
        "telephone": PHONE_INTL,
        "address": {"@type": "PostalAddress", "streetAddress": ADDRESS[0], "postalCode": ADDRESS[1],
                    "addressLocality": ADDRESS[2], "addressRegion": "Provence-Alpes-Côte d’Azur", "addressCountry": "FR"},
        "areaServed": [{"@type": "AdministrativeArea", "name": "Côte d’Azur"}, {"@type": "AdministrativeArea", "name": "Alpes-Maritimes"}]
                      + [{"@type": "City", "name": n} for n, _ in ZONES],
        "geo": {"@type": "GeoCoordinates", "latitude": GOOGLE["lat"], "longitude": GOOGLE["lng"]},
        "hasMap": GOOGLE["url"],
        "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": HOURS_DAYS, "opens": HOURS_OPEN, "closes": HOURS_CLOSE}],
        "founder": {"@type": "Person", "@id": PERSON_ID, "name": "Adrien Arnal", "jobTitle": "Géomètre-Expert"},
        "foundingDate": "2025",
        "vatID": "FR10992581470",
        "taxID": "992 581 470",
        "identifier": [
            {"@type": "PropertyValue", "propertyID": "SIRET", "value": "99258147000018"},
            {"@type": "PropertyValue", "propertyID": "RCS Nice", "value": "992 581 470"},
            {"@type": "PropertyValue", "propertyID": "Ordre des Géomètres-Experts", "value": "STR_00000186"}],
        "knowsAbout": ["Bornage", "Division parcellaire", "Servitudes", "Relevé topographique", "Nivellement", "Implantation",
                       "État descriptif de division", "Règlement de copropriété", "Division en volumes",
                       "Relevé d’architecte", "Nuage de points 3D"],
        "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Services de géomètre-expert",
            "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": SERVICES[s]["nav"], "url": url(s)}}
                                for p in PILLARS for s in p["pages"]]},
        "sameAs": [LINKEDIN],
    }

def person_schema():
    return {
        "@type": "Person", "@id": PERSON_ID,
        "name": "Adrien Arnal", "jobTitle": "Géomètre-Expert",
        "image": SITE + "/assets/adrien-arnal-geometre-expert.jpg",
        "worksFor": {"@id": ORG_ID},
        "alumniOf": {"@type": "CollegeOrUniversity", "name": "École Supérieure des Géomètres et Topographes (ESGT)"},
        "hasCredential": [{"@type": "EducationalOccupationalCredential", "credentialCategory": "Diplôme", "name": "Ingénieur ESGT (2012)"},
                          {"@type": "EducationalOccupationalCredential", "credentialCategory": "Inscription ordinale",
                           "name": "Géomètre-Expert, prestation de serment auprès de l’Ordre des Géomètres-Experts (mars 2020)"}],
        "sameAs": [LINKEDIN],
    }

def crumbs_schema(items):
    return {"@type": "BreadcrumbList", "@id": url(items[-1][1]) + "#breadcrumb",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": url(s)} for i, (n, s) in enumerate(items)]}

FAQ_LINK = re.compile(r"\[\[([^|\]]+)\|([^\]]+)\]\]")
def faq_text(a):
    """Réponse sans liens ni puces, sur une ligne : JSON-LD et llms.txt."""
    return FAQ_LINK.sub(r"\2", a).replace("\n- ", " ")

def rich(t):
    """Texte échappé, avec ses liens [[clé|texte]] : page du site, ou texte officiel de SOURCES (nouvel onglet)."""
    def lien(m):
        cle, texte = m.groups()
        if cle in SOURCES:
            return f'<a class="src" href="{SOURCES[cle]}" target="_blank" rel="noopener">{texte}<span class="sr-only"> (nouvel onglet)</span></a>'
        assert cle in SERVICES or cle == "contact", f"lien inconnu dans une FAQ : {cle}"
        return f'<a href="{cle}.html">{texte}</a>'
    return FAQ_LINK.sub(lien, esc(t))

def faq_entities(faq):
    return [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": faq_text(a)}} for q, a in faq]

def service_schema(slug, s):
    return {"@type": "Service", "@id": url(slug) + "#service",
            "name": s["nav"], "serviceType": s["nav"], "description": s["answer"],
            "provider": {"@id": ORG_ID}, "url": url(slug),
            "areaServed": [{"@type": "City", "name": "Nice"}, {"@type": "AdministrativeArea", "name": "Côte d’Azur"}],
            "category": PILLAR[s["pillar"]]["name"]}

def website_schema():
    return {"@type": "WebSite", "@id": SITE_ID, "url": SITE + "/", "name": "GE Metric", "inLanguage": "fr-FR", "publisher": {"@id": ORG_ID}}

def webpage_schema(slug, title, desc, kind="WebPage", crumbs=True, main=None, faq=None, cite=None):
    """Nœud WebPage : relie chaque page au site, au cabinet et à son fil d’Ariane (lecture par les moteurs et les IA)."""
    o = {"@type": kind, "@id": url(slug) + "#webpage", "url": url(slug), "name": title, "description": desc,
         "inLanguage": "fr-FR", "isPartOf": {"@id": SITE_ID}, "about": {"@id": main or ORG_ID},
         "publisher": {"@id": ORG_ID}, "dateModified": page_date(slug),
         "primaryImageOfPage": {"@type": "ImageObject", "url": OG_IMAGE[0], "width": OG_IMAGE[1], "height": OG_IMAGE[2]}}
    if crumbs: o["breadcrumb"] = {"@id": url(slug) + "#breadcrumb"}
    if cite: o["citation"] = cite  # textes officiels cités dans la page
    if faq:  # page de questions-réponses : FAQPage est un sous-type de WebPage
        o["@type"] = "FAQPage"; o["mainEntity"] = faq_entities(faq)
    return o

def ld(*objs):
    """Un seul bloc JSON-LD par page (@graph) : le cabinet y figure toujours, les références @id se résolvent dans la page."""
    graph = [o for o in objs if o]
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False) + "</script>"

# ---------------------------------------------------------------- plans (illustrations)
def plan_svg(kind, label):
    g = []
    W, Hh = 480, 360
    for x in range(40, W, 40): g.append(f'<line class="grid" x1="{x}" y1="0" x2="{x}" y2="{Hh-40}"/>')
    for y in range(40, Hh - 40, 40): g.append(f'<line class="grid" x1="0" y1="{y}" x2="{W}" y2="{y}"/>')
    contours = ['M-10 70 C 90 40 190 95 300 60 S 470 30 500 55', 'M-10 120 C 100 92 200 140 310 108 S 470 85 500 104',
                'M-10 175 C 110 150 215 190 320 160 S 470 140 500 156', 'M-10 232 C 120 210 230 245 330 214 S 470 196 500 210',
                'M-10 290 C 130 270 240 300 340 272 S 470 256 500 266']
    body = []
    if kind in ("parcel", "division", "topo", "implant", "home"):
        body += [f'<path class="contour" d="{d}"/>' for d in contours]
    if kind in ("parcel", "division", "home", "implant"):
        pts = [(120, 78), (360, 62), (392, 262), (98, 280)]
        body.append('<polygon class="parcel" pathLength="1" points="' + " ".join(f"{x},{y}" for x, y in pts) + '"/>')
        if kind != "implant":
            body.append('<rect class="bldg" x="168" y="128" width="96" height="70" transform="rotate(-4 216 163)"/>')
        if kind == "division":
            body.append('<line class="cut" x1="238" y1="70" x2="250" y2="271" stroke="var(--red)" stroke-width="2" stroke-dasharray="7 5"/>')
            body.append('<text class="lbl" x="150" y="240">LOT A</text><text class="lbl" x="296" y="200">LOT B</text>')
        if kind == "implant":
            b = [(186, 130), (306, 122), (312, 214), (192, 222)]
            body.append('<polygon points="' + " ".join(f"{x},{y}" for x, y in b) + '" fill="none" stroke="var(--ink)" stroke-width="1.5" stroke-dasharray="4 4"/>')
            for i, (x, y) in enumerate(b):
                body.append(f'<path d="M{x-7} {y}h14M{x} {y-7}v14" stroke="var(--red)" stroke-width="2"/><text class="lbl" x="{x+8}" y="{y-6}">P{i+1}</text>')
            body.append('<path d="M98 280 L192 222" stroke="var(--ink-3)" stroke-dasharray="2 3"/><text class="lbl" x="118" y="244">recul</text>')
        else:
            for i, (x, y) in enumerate(pts):
                body.append(f'<g class="borne-g" style="--i:{i}"><circle class="borne" cx="{x}" cy="{y}" r="5.5"/><circle class="borne-ring" cx="{x}" cy="{y}" r="10" fill="none" stroke="var(--red)" stroke-width="1"/></g>')
                body.append(f'<text class="lbl" x="{x+12}" y="{y-10}">B{i+1}</text>')
            if kind == "division":
                for x, y in [(238, 70), (250, 271)]:
                    body.append(f'<circle class="borne" cx="{x}" cy="{y}" r="5.5"/>')
        body.append('<text class="lbl" x="22" y="330" opacity=".8">Parcelle voisine</text>')
    if kind == "topo":
        for x, y, z in [(90, 96, "z 148.2"), (210, 132, "z 141.7"), (330, 180, "z 134.9"), (150, 262, "z 127.3"), (390, 250, "z 125.8")]:
            body.append(f'<path d="M{x-5} {y-5}l10 10M{x+5} {y-5}l-10 10" stroke="var(--red)" stroke-width="2"/><text class="lbl" x="{x+9}" y="{y+4}">{z}</text>')
        body.append('<rect class="bldg" x="250" y="56" width="80" height="54"/><path d="M60 300 Q 160 250 220 200 T 420 120" fill="none" stroke="var(--ink)" stroke-width="1.5" stroke-dasharray="9 4"/>')
        for cx, cy in [(120, 170), (380, 300), (430, 70), (60, 230)]:
            body.append(f'<circle cx="{cx}" cy="{cy}" r="13" fill="none" stroke="var(--ink-2)"/><circle cx="{cx}" cy="{cy}" r="2" fill="var(--ink-2)"/>')
    if kind == "copro":
        body.append('<rect x="60" y="40" width="360" height="240" fill="var(--surface)" stroke="var(--ink)" stroke-width="3"/>')
        body.append('<path d="M200 40V280M60 160H200M300 40V160M200 160H420M300 160V280" stroke="var(--ink)" stroke-width="1.5"/>')
        body.append('<rect x="200" y="40" width="100" height="120" fill="var(--red-soft)"/>')
        for x, y, t in [(105, 104, "LOT 12"), (105, 224, "LOT 13"), (222, 104, "PARTIES"), (222, 120, "COMMUNES"), (335, 104, "LOT 14"), (226, 224, "LOT 15"), (335, 224, "LOT 16")]:
            body.append(f'<text class="lbl" x="{x}" y="{y}">{t}</text>')
        body.append('<text class="lbl" x="60" y="310">Niveau R+3 — plan annexé à l’EDD</text>')
    if kind == "volumes":
        layers = [(220, 270, "VOLUME 1 · Parking public", "var(--paper-2)"), (160, 220, "VOLUME 2 · Commerces", "var(--red-soft)"),
                  (60, 160, "VOLUME 3 · Logements", "var(--surface)")]
        for y1, y2, t, f in layers:
            body.append(f'<rect x="80" y="{y1}" width="320" height="{y2-y1}" fill="{f}" stroke="var(--ink)" stroke-width="1.5"/><text class="lbl" x="96" y="{(y1+y2)//2+4}">{t}</text>')
        body.append('<line x1="40" y1="220" x2="440" y2="220" stroke="var(--red)" stroke-width="1.5" stroke-dasharray="6 4"/><text class="lbl" x="404" y="214">sol</text>')
        for y, z in [(60, "NGF +24.30"), (160, "NGF +12.10"), (270, "NGF +5.60")]:
            body.append(f'<text class="lbl" x="404" y="{y+4}">{z}</text><path d="M396 {y}h-8" stroke="var(--ink)"/>')
    if kind == "releve":
        body.append('<rect x="90" y="60" width="300" height="230" fill="var(--surface)" stroke="var(--ink)" stroke-width="2"/><path d="M80 60 L240 20 L400 60" fill="none" stroke="var(--ink)" stroke-width="2"/>')
        for r, y in enumerate([84, 160, 230]):
            for c in range(4):
                x = 112 + c * 70
                hh = 52 if r < 2 else 60
                body.append(f'<rect x="{x}" y="{y}" width="36" height="{hh}" fill="var(--paper-2)" stroke="var(--ink)" stroke-width="1.2"/>')
        body.append('<path d="M60 160h20M60 60v230" stroke="var(--red)" stroke-width="1.2"/><text class="lbl" x="20" y="64">+9.80</text><text class="lbl" x="20" y="164">+4.95</text><text class="lbl" x="20" y="294">±0.00</text>')
        body.append('<text class="lbl" x="90" y="318">Façade sud — relevé de l’existant</text>')
    if kind == "scan":
        rnd = random.Random(7)
        def edge(x1, y1, x2, y2, n):
            for _ in range(n):
                t = rnd.random(); jx = rnd.gauss(0, 1.4); jy = rnd.gauss(0, 1.4)
                body.append(f'<circle cx="{x1+(x2-x1)*t+jx:.1f}" cy="{y1+(y2-y1)*t+jy:.1f}" r="1.3" fill="var(--ink)"/>')
        for e in [(90, 290, 390, 290, 90), (90, 290, 90, 90, 60), (390, 290, 390, 90, 60), (70, 95, 240, 30, 60), (240, 30, 410, 95, 60),
                  (90, 90, 390, 90, 70), (150, 290, 150, 200, 26), (200, 290, 200, 200, 26), (150, 200, 200, 200, 16)]:
            edge(*e)
        for wx in (250, 320):
            for (a, b, c, d) in [(wx, 140, wx + 40, 140), (wx, 200, wx + 40, 200), (wx, 140, wx, 200), (wx + 40, 140, wx + 40, 200)]:
                edge(a, b, c, d, 14)
        for _ in range(160):
            body.append(f'<circle cx="{rnd.uniform(95,385):.1f}" cy="{rnd.uniform(95,285):.1f}" r="1" fill="var(--ink-3)" opacity=".5"/>')
        for _ in range(40):
            body.append(f'<circle cx="{rnd.uniform(100,380):.1f}" cy="{rnd.uniform(100,280):.1f}" r="1.4" fill="var(--red)"/>')
    # north + scale
    deco = ('<g transform="translate(446 34)"><path d="M0 -18 L7 8 L0 3 L-7 8 Z" fill="var(--ink)"/><text class="lbl" x="-4" y="24">N</text></g>'
            f'<g transform="translate(300 {Hh-22})"><rect width="40" height="5" fill="var(--ink)"/><rect x="40" width="40" height="5" fill="none" stroke="var(--ink)"/>'
            '<text class="lbl" x="0" y="18">0</text><text class="lbl" x="74" y="18">10 m</text></g>')
    return (f'<svg class="plan" viewBox="0 0 {W} {Hh}" role="img" aria-label="{esc(label)}">'
            f'<rect width="{W}" height="{Hh}" fill="var(--surface)"/>' + "".join(g) + "".join(body) + deco + "</svg>")


def img_tag(key, pos=None, cls="", eager=False, sizes="(max-width: 860px) 100vw, 1180px"):
    ph = PHOTOS[key]
    ss = f' srcset="{ph["srcset"]}" sizes="{sizes}"' if ph["srcset"] else ""
    st = f' style="object-position:{pos}"' if pos else ""
    img = (f'<img src="{ph["src"]}"{ss} alt="{esc(ph["alt"])}" width="{ph["w"]}" height="{ph["h"]}"'
           f' loading="{"eager" if eager else "lazy"}" decoding="async"{st}{(" class=" + chr(34) + cls + chr(34)) if cls else ""}>')
    return picture(ph.get("modern"), sizes, img, ph.get("widths", (900, 1600)))

def picture(base, sizes, img, widths=(900, 1600)):
    """AVIF puis WebP (fichiers aux noms distincts du JPEG, compatibles avec le cache immuable), JPEG en repli."""
    if not base: return img
    src = lambda ext: ", ".join(f"assets/{base}-{w}.{ext} {w}w" for w in widths)
    return (f'<picture><source type="image/avif" srcset="{src("avif")}" sizes="{sizes}">'
            f'<source type="image/webp" srcset="{src("webp")}" sizes="{sizes}">{img}</picture>')

def portrait(sizes, alt):
    return picture("adrien-arnal-portrait", sizes, f'<img src="assets/adrien-arnal-geometre-expert.jpg" alt="{alt}" width="300" height="300">', (640,))

def figure(key, pos=None, cls="photo", caption=True, eager=False, sizes="(max-width: 860px) 100vw, 1180px"):
    cap = f'<figcaption>{esc(PHOTOS[key]["caption"])}</figcaption>' if caption else ""
    return f'<figure class="{cls}"><div class="photo-frame px-scene">{img_tag(key, pos, cls="px", eager=eager, sizes=sizes)}</div>{cap}</figure>'

def terrain_section(slug):
    if slug not in SERVICE_PHOTOS: return ""
    key, pos, title, text = SERVICE_PHOTOS[slug]
    txt = f'<div class="sec-head rv" style="margin-bottom:0"><h2>{esc(title)}</h2><p>{esc(text)}</p></div>'
    if PHOTOS[key]["w"] > PHOTOS[key]["h"]:
        return f'<section class="section section-photo"><div class="wrap photo-stack">{txt}{figure(key, pos, "photo photo-wide")}</div></section>'
    return f'<section class="section section-photo"><div class="wrap photo-split">{txt}{figure(key, None, "photo photo-tall", sizes="(max-width: 860px) 100vw, 420px")}</div></section>'

# ---------------------------------------------------------------- layout pieces
# Police hébergée sur le site (plus de requête vers Google Fonts : affichage plus rapide, pas de transfert d’IP des visiteurs à Google)
def asset_v(name):
    """Empreinte du fichier, ajoutée en ?v= : chaque modification change l'URL et contourne le cache navigateur."""
    import hashlib
    path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", name)
    with open(path, "rb") as f:
        return hashlib.sha1(f.read()).hexdigest()[:10]

FONTS = '<link rel="preload" href="assets/plus-jakarta-sans-latin.woff2" as="font" type="font/woff2" crossorigin>'

def head_tags(slug, title, desc, schema, short_title):
    return f"""<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url(slug)}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta property="og:type" content="website"><meta property="og:locale" content="fr_FR"><meta property="og:site_name" content="GE Metric — Géomètre-Expert">
<meta property="og:title" content="{esc(short_title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{url(slug)}">
<meta property="og:image" content="{OG_IMAGE[0]}"><meta property="og:image:width" content="{OG_IMAGE[1]}"><meta property="og:image:height" content="{OG_IMAGE[2]}"><meta property="og:image:alt" content="Vue sur la baie des Anges à Nice"><meta name="twitter:card" content="summary_large_image">
<meta name="geo.region" content="FR-06"><meta name="geo.placename" content="Nice">
<link rel="icon" href="favicon.ico" sizes="32x32">
<link rel="icon" href="assets/favicon-ge.svg" type="image/svg+xml" sizes="any">
<link rel="icon" href="assets/favicon-ge-96.png" type="image/png" sizes="96x96">
<link rel="apple-touch-icon" href="assets/apple-touch-icon-ge.png">
{FONTS}
<link rel="stylesheet" href="assets/site.css?v={asset_v('site.css')}">
{schema}"""

def devis_href(slug):
    """Boutons « Demander un devis » : formulaire de la page sur les pages services, page Contact ailleurs."""
    return "#devis" if slug in SERVICES else "contact.html"

def nav_html(slug=""):
    cols = []
    for p in PILLARS:
        links = "".join(f'<a href="{s}.html">{esc(SERVICES[s]["nav"])}</a>' for s in p["pages"])
        cols.append(f'<div><p class="nav-h">{esc(p["name"])}</p>{links}</div>')
    CHEV = '<svg class="mp-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="m9 6 6 6-6 6"/></svg>'
    def row(href, label):
        cur = ' aria-current="page"' if href == f"{slug}.html" else ""
        return f'<li><a href="{href}"{cur}><span>{esc(label)}</span>{CHEV}</a></li>'
    mob = "".join(f'<p class="nav-h">{esc(p["name"])}</p><ul class="mp-group">' + "".join(row(f"{s}.html", SERVICES[s]["nav"]) for s in p["pages"]) + "</ul>" for p in PILLARS)
    mob += '<p class="nav-h">Le cabinet</p><ul class="mp-group">' + row("index.html", "Accueil") + row("cabinet-adrien-arnal.html", "Adrien Arnal, géomètre-expert") + row("geometre-expert-nice.html", "Zone d’intervention") + row("contact.html", "Contact et devis") + "</ul>"
    return f"""<header class="site-header"><div class="wrap"><div class="header-pill">
<a class="logo" href="index.html" aria-label="GE Metric, accueil"><img src="assets/logo.svg" alt="GE Metric Géomètre-Expert" width="62" height="64"></a>
<nav class="nav" aria-label="Navigation principale">
<details class="dd"><summary>Services<span class="dd-ic" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="m6 9 6 6 6-6"/></svg></span></summary><div class="dd-panel">{''.join(cols)}</div></details>
<a href="geometre-expert-nice.html">Zone d’intervention</a>
<a href="cabinet-adrien-arnal.html">Le cabinet</a>
<a href="contact.html">Contact</a>
<a class="phone" href="tel:{PHONE_INTL}" data-cta="header-phone">{PHONE}</a>
<a class="btn btn-red btn-sm" href="{devis_href(slug)}" data-cta="header-devis">Devis {ICON_ARROW}</a>
</nav>
<details class="menu-btn"><summary><span class="burger" aria-hidden="true"><i></i><i></i></span><span class="mb-open">Menu</span><span class="mb-close">Fermer</span></summary><nav class="menu-panel" aria-label="Menu">
<div class="mp-actions"><a class="btn btn-red" href="{devis_href(slug)}" data-cta="menu-devis">Demander un devis</a><a class="btn btn-light" href="tel:{PHONE_INTL}" data-cta="menu-phone">{ICON_PHONE}Appeler</a></div>
{mob}
</nav></details>
</div></div></header>"""

def footer_html(slug=""):
    svc = "".join(f'<li><a href="{s}.html">{esc(SERVICES[s]["nav"])}</a></li>' for p in PILLARS for s in p["pages"])
    # Barre fixe mobile, absente de Contact : le formulaire et le téléphone y sont déjà en haut de page
    bar = "" if slug == "contact" else f"""<div class="mbar"><a class="btn btn-light" href="tel:{PHONE_INTL}" data-cta="mbar-phone">{ICON_PHONE}Appeler</a><a class="btn btn-red" href="{devis_href(slug)}" data-cta="mbar-devis">Demander un devis</a></div>"""
    return f"""<footer class="site-footer"><div class="wrap"><div class="footer-card">
<div><a class="logo" href="index.html" style="display:inline-block"><img src="assets/logo.svg" alt="GE Metric Géomètre-Expert" width="80" height="84"></a>
<address><b>GE Metric</b><span>{ADDRESS[0]}</span><span>{ADDRESS[1]} {ADDRESS[2].upper()}</span><a href="tel:{PHONE_INTL}">{PHONE}</a><span>{HOURS_SHORT}</span></address></div>
<div><p class="nav-h">Services</p><ul>{svc}</ul></div>
<div><p class="nav-h">Cabinet</p><ul><li><a href="cabinet-adrien-arnal.html">Adrien Arnal</a></li><li><a href="geometre-expert-nice.html">Zone d’intervention</a></li><li><a href="contact.html">Contactez-nous</a></li><li><a href="mentions-legales.html">Mentions légales</a></li><li><a href="{LINKEDIN}" rel="noopener" target="_blank">LinkedIn</a></li></ul></div>
</div></div>
<div class="foot-legal"><div class="wrap"><span>SASU GE METRIC · Société de Géomètres-Experts · Ordre des Géomètres-Experts n° STR_00000186 · RCS 992 581 470 NICE</span><span>Copyright © 2026 Gemetric</span></div></div>
</footer>
{bar}
<script src="assets/site.js?v={asset_v('site.js')}" defer></script>"""

def crumbs_html(items):
    lis = "".join(f'<li><a href="{"index" if s=="index" else s}.html">{esc(n)}</a></li>' if i < len(items) - 1 else f'<li aria-current="page">{esc(n)}</li>' for i, (n, s) in enumerate(items))
    return f'<nav class="crumbs wrap" aria-label="Fil d’Ariane"><ol>{lis}</ol></nav>'

VARIANTS = ["dark", "red", "light", "photo:port", "light", "dark", "photo:riviera", "light"]
def card(href, tag, title, sub="", variant="light", eager=False):
    pic = picto(href.removesuffix(".html"))
    bg = ""
    cls = variant
    if variant.startswith("photo:"):
        key = variant.split(":")[1]; cls = "photo"
        bg = img_tag(key, cls="card-bg px", sizes="(max-width: 760px) 100vw, 300px")
    sub_html = f'<span class="card-sub">{esc(sub)}</span>' if sub else ""
    return f'<a class="card card-{cls} rv{" px-scene" if bg else ""}" href="{href}">{bg}{pic}<span class="card-body"><b class="card-title">{esc(title)}</b>{sub_html}</span>{CORNER}</a>'

STAR = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.5l2.9 6.1 6.6.8-4.9 4.6 1.3 6.6L12 17.3 6.1 20.6l1.3-6.6L2.5 9.4l6.6-.8z"/></svg>'
def rev_card(n, tag, t):
    size = " rev-short" if len(t) < 70 else ""
    return (f'<figure class="rev-card{size}"><span class="stars stars-sm" aria-hidden="true">{STAR * 5}</span>'
            f'<blockquote>«\u00a0{esc(t.replace(' !', chr(160) + '!'))}\u00a0»</blockquote>'
            f'<figcaption><span class="rev-av" aria-hidden="true">{esc(n[0])}</span><span><b>{esc(n)}</b><small>{esc(tag)} · Avis Google</small></span></figcaption></figure>')

def reviews_html():
    g = GOOGLE
    stars = f'<span class="stars" role="img" aria-label="Note {g["rating"]} sur 5">' + STAR * 5 + '</span>'
    # Chaque ligne défile en boucle : site.js duplique .rev-set (une seule copie dans le HTML)
    rows = "".join(
        f'<div class="rev-row"><div class="rev-track"><div class="rev-set">{"".join(rev_card(*r) for r in row)}</div></div></div>'
        for row in g["rows"])
    return f"""<section class="reviews" aria-labelledby="avis-titre"><div class="wrap reviews-grid">
<div class="rev-score rv">
<p class="rev-kicker" id="avis-titre">Avis clients Google</p>
<p class="rev-note"><b data-count-dec="{g["rating"]}">{g["rating"]}</b><span>/5</span></p>
{stars}
<p class="rev-count">Note moyenne des {g["count"]} avis publiés sur la fiche Google du cabinet.</p>
<div class="rev-links"><a class="btn btn-white btn-sm" href="{g["url"]}" target="_blank" rel="noopener" data-cta="reviews-google">Voir les avis {ICON_ARROW}</a><a class="rev-write" href="{g["write_url"]}" target="_blank" rel="noopener">Laisser un avis</a></div>
<button class="rev-pause" type="button" aria-label="Mettre en pause le défilement des avis" hidden><svg viewBox="0 0 24 24" aria-hidden="true"><path class="i-pause" d="M8 5v14M16 5v14"/><path class="i-play" d="M8 5l11 7-11 7z"/></svg></button>
</div>
<div class="rev-list rv-group">{rows}</div>
</div></section>
"""

def band(title, text):
    return f"""<section class="band-wrap"><div class="wrap"><div class="band rv">
<div><h2>{esc(title)}</h2><p>{esc(text)}</p></div>
<div><div class="cta-row"><a class="btn btn-red" href="contact.html" data-cta="band-devis">Demander un devis {ICON_ARROW}</a><a class="btn btn-ghost" href="tel:{PHONE_INTL}" data-cta="band-phone">{ICON_PHONE}{PHONE}</a></div>
</div>
</div></div></section>"""

TRUST = ['Inscrit à l’Ordre des Géomètres-Experts', 'Assermenté depuis 2020', 'Assuré RC pro &amp; décennale']
def trust_html():
    return '<ul class="trust">' + "".join(f"<li>{t}</li>" for t in TRUST) + "</ul>"

def faq_html(faq):
    """faq : liste de (question, réponse) ou (question, réponse, à_confirmer)."""
    def item(q, a, tbc=False):
        texte, *puces = a.split("\n- ")
        liste = "<ul>" + "".join(f"<li>{rich(p)}</li>" for p in puces) + "</ul>" if puces else ""
        badge = '<span class="tbc" title="Chiffres en attente de validation par le cabinet">à confirmer</span> ' if tbc else ""
        question = re.sub(r'(?i)géomètre-(?:expert|topographe)', r'<span class="nw">\g<0></span>', esc(q))
        return f'<details><summary><span>{question}</span></summary><div class="a"><p>{badge}{rich(texte)}</p>{liste}</div></details>'
    return '<div class="faq rv">' + "".join(item(*e) for e in faq) + "</div>"

def faq_with_prices(slug, faq):
    """Insère la question prix + délai (build/chiffres.py) en tête de FAQ, à la place de l’ancienne question « Combien coûte… ».
    Renvoie (faq affichée, faq des données structurées) : une ligne non validée n’entre pas dans le JSON-LD."""
    c = chiffres.CHIFFRES.get(slug) if chiffres.AFFICHER else None
    base = [e for e in faq if not e[0].startswith("Combien coûte")] if c else list(faq)
    if not c:
        return base, base
    entry = (c["q"], chiffres.answer(c))
    shown = [entry + ((not c["ok"]),)] + base
    schema = ([entry] if c["ok"] else []) + base
    return shown, schema

SEC_GRID = '<div class="sec-grid px" aria-hidden="true"></div>'
def rythme(body):
    """Fond des sections (site.css, « RYTHME ») : gris quadrillé et blanc en alternance, papier pour la dernière,
    qui se prolonge sous le bandeau de devis. Ne touche ni l’accueil (classes explicites) ni les pages à une seule section."""
    parts = re.split(r'<section class="section([^"]*)"([^>]*)>', body)
    n = (len(parts) - 1) // 3
    if n < 2 or "sheet" in body: return body
    out = parts[0]
    for k in range(n):
        cls, attrs, rest = parts[1 + 3 * k:4 + 3 * k]
        gris = k < n - 1 and k % 2 == 0
        fond = " section-alt sheet px-scene" if gris else " sheet sheet-paper" if k == n - 1 else " sheet sheet-white"
        out += f'<section class="section{cls}{fond}"{attrs}>{SEC_GRID if gris else ""}{rest}'
    return out

def doc(slug, title, desc, schema, body, artifact=False, short=None):
    head = head_tags(slug, title, desc, schema, short or title)
    body = rythme(body)
    main = f'<a class="skip" href="#contenu">Aller au contenu</a>\n{nav_html(slug)}\n<main id="contenu">{body}</main>\n{footer_html(slug)}'
    if artifact and slug == "index":
        return head + "\n" + main + "\n"
    return f'<!doctype html>\n<html lang="fr">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n{head}\n</head>\n<body>\n{main}\n</body>\n</html>\n'

def nivellement_svg():
    """Principe du nivellement direct : 42,180 + 1,620 − 0,845 = 42,955."""
    label = ("Schéma : un niveau vise une mire posée sur un repère d’altitude 42,180 m (lecture 1,620), puis une mire posée "
             "sur le terrain (lecture 0,845). L’altitude du second point est 42,955 m, soit un dénivelé de 0,775 m.")
    def mire(x, base):
        ticks = "".join(f'<path d="M{x-6} {y}h{12 if k % 5 == 0 else 6}"/>' for k, y in enumerate(range(base - 10, 58, -10)))
        return f'<rect x="{x-7}" y="54" width="14" height="{base-54}" fill="var(--surface)" stroke="var(--ink)" stroke-width="1.5"/><g stroke="var(--ink)" stroke-width="1">{ticks}</g>'
    return f"""<svg class="plan" viewBox="0 0 480 330" role="img" aria-label="{esc(label)}"><rect width="480" height="330" fill="var(--surface)"/>
<path d="M0 262 H112 C 190 262 230 236 300 212 S 380 185 410 185 H480 V330 H0Z" fill="var(--paper-2)" stroke="var(--ink)" stroke-width="1.5"/>
{mire(90, 262)}{mire(400, 185)}
<path d="M240 118 L214 243 M240 118 L240 234 M240 118 L268 224" stroke="var(--ink)" stroke-width="3" fill="none"/>
<rect x="222" y="92" width="36" height="20" rx="4" fill="var(--ink)"/><rect x="232" y="112" width="16" height="8" fill="var(--ink)"/>
<path d="M222 102H90M258 102H400" stroke="var(--red)" stroke-width="2" stroke-dasharray="7 5"/>
<circle cx="90" cy="102" r="5" fill="var(--red)"/><circle cx="400" cy="102" r="5" fill="var(--red)"/>
<circle cx="90" cy="262" r="6" fill="var(--red)"/><circle cx="400" cy="185" r="6" fill="var(--red)"/>
<g class="niv-t"><text x="108" y="92">lecture 1,620</text><text x="384" y="92" text-anchor="end">lecture 0,845</text>
<text x="240" y="62" text-anchor="middle">niveau</text>
<text x="24" y="290"><tspan class="b">Repère connu</tspan><tspan x="24" dy="21">42,180 m</tspan></text>
<text x="462" y="222" text-anchor="end"><tspan class="b">Votre terrain</tspan><tspan x="462" dy="21">42,955 m</tspan></text>
<text x="462" y="290" text-anchor="end"><tspan class="b r">Dénivelé + 0,775 m</tspan></text></g></svg>"""

def hero_visual(s):
    """Visuel du hero : photo si la page en déclare une (hero_photo), sinon plan dessiné."""
    if s.get("hero_photo"):
        key, pos = s["hero_photo"]
        return (f'<figure class="hero-plan hero-shot px-scene px-exit">{img_tag(key, pos, cls="px", eager=True, sizes="(max-width: 500px) 500px, (max-width: 900px) 100vw, 1020px")}'
                f'<figcaption>{esc(PHOTOS[key]["caption"])}</figcaption></figure>')
    return f'<div class="hero-plan">{plan_svg(s["plan"], "Illustration : " + s["nav"])}</div>'

def explain_section(s):
    """Section pédagogique facultative (explain) : définition, vocabulaire et schéma."""
    e = s.get("explain")
    if not e: return ""
    terms = "".join(f"<div><dt>{esc(a)}</dt><dd>{esc(b)}</dd></div>" for a, b in e["terms"])
    return f"""
<section class="section"><div class="wrap split split-center">
<div class="rv"><div class="sec-head"><h2>{esc(e["title"])}</h2><p>{esc(e["text"])}</p></div><dl class="terms">{terms}</dl></div>
<figure class="explain-fig rv">{nivellement_svg()}<figcaption>{esc(e["caption"])}</figcaption></figure>
</div></section>
"""

def cases_section(s):
    """Tableau « opération → document → vote » (cases) : remplace les cartes « pains ». Lignes empilées sur mobile (data-l)."""
    c = s["cases"]
    head = "".join(f'<th scope="col">{esc(h)}</th>' for h in c["head"])
    rows = "".join(f'<tr><th scope="row">{esc(op)}</th><td data-l="{esc(c["head"][1])}">{rich(doc_)}</td><td data-l="{esc(c["head"][2])}">{rich(vote)}</td></tr>'
                   for op, doc_, vote in c["rows"])
    return f"""
<section class="section"><div class="wrap">
<div class="sec-head sec-head-row rv"><h2>{esc(c["title"])}</h2><p>{esc(c["intro"])}</p></div>
<table class="cases rv"><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table>
<div class="cases-cta rv"><p>{esc(c["cta"])}</p><a class="btn btn-line" href="#devis" data-cta="cas-devis">{esc(c["cta_btn"])}</a></div>
</div></section>
"""

def example_section(s):
    """Exemple chiffré facultatif (example) : lots avant et après l’acte modificatif."""
    e = s.get("example")
    if not e: return ""
    def tableau(cls, nom, lots):
        rows = "".join(f'<tr><th scope="row">{esc(n)}</th><td>{esc(d)}</td><td class="q">{esc(q)}</td></tr>' for n, d, q in lots)
        return (f'<table class="lots {cls}"><caption>{esc(nom)}</caption><thead class="sr-only"><tr><th scope="col">Lot</th><th scope="col">Désignation</th>'
                f'<th scope="col">Tantièmes</th></tr></thead><tbody>{rows}</tbody></table>')
    notes = "".join(f"<li>{rich(n)}</li>" for n in e["notes"])
    return f"""
<section class="section"><div class="wrap split split-center">
<div class="rv"><div class="sec-head"><h2>{esc(e["title"])}</h2><p>{esc(e["text"])}</p></div><ul class="ex-notes">{notes}</ul></div>
<div class="ex-lots rv">{tableau("lots-avant", *e["before"])}{tableau("lots-apres", *e["after"])}</div>
</div></section>
"""

def sources_html(legal):
    """Liste des textes de référence sous l’encadré juridique (legal["sources"]), avec leur date de consultation."""
    if not legal.get("sources"): return ""
    li = "".join(f"<li>{rich(f'[[{cle}|{nom}]]')} : {esc(sujet)}</li>" for cle, nom, sujet in legal["sources"])
    return f'<h3 class="src-t">Textes de référence</h3><ul class="src-list">{li}</ul><p class="src-date">Textes consultés le {esc(legal["sources_date"])}.</p>'

def hero_proof():
    """Sous le bouton du hero : note Google (lien vers les avis de la page) et délai de réponse."""
    return (f'<p class="hero-proof"><a href="#adrien">{STAR}<span><b>{GOOGLE["rating"]}/5</b> · {GOOGLE["count"]} avis Google</span></a>'
            f'<span>{DELAI_REPONSE}</span></p>')

def proof_section(s):
    """Pages services : qui est Adrien, et ce qu’en disent ses clients (avis choisis par pôle dans GOOGLE["services"])."""
    avis = {r[0]: r for row in GOOGLE["rows"] for r in row}
    choix = [avis[n] for n in GOOGLE["services"][s["pillar"]]]
    return f"""
<section class="section" id="adrien"><div class="wrap proof">
<div class="proof-who rv">{portrait("(max-width: 620px) 96px, 200px", "Adrien Arnal, géomètre-expert à Nice")}
<div><h2>Adrien Arnal, votre <span class="nw">géomètre-expert</span></h2>
<p>Diplômé de l’ESGT et assermenté auprès de l’Ordre des Géomètres-Experts, il a fondé GE Metric, cabinet indépendant à Nice.</p>
<a class="proof-more" href="cabinet-adrien-arnal.html">Découvrir son parcours →</a></div></div>
<div class="proof-avis"><p class="proof-note rv"><span class="stars" role="img" aria-label="Note {GOOGLE["rating"]} sur 5">{STAR * 5}</span><b>{GOOGLE["rating"]}/5</b><a href="{GOOGLE["url"]}" target="_blank" rel="noopener" data-cta="service-avis-google">{GOOGLE["count"]} avis Google</a></p>
<div class="proof-revs rv-group">{"".join(rev_card(*r) for r in choix)}</div></div>
</div></section>
"""

def form_section(s):
    """Fin de page service : formulaire de devis dans la page, la mission est déjà connue."""
    return f"""<section class="section" id="devis"><div class="wrap split form-split">
<div class="sec-head"><h2>{esc(s["cta_title"])}</h2><p>{esc(s["cta_text"])}</p>{trust_html()}
<div class="cta-row"><a class="btn btn-line" href="tel:{PHONE_INTL}" data-cta="form-phone">{ICON_PHONE}{PHONE}</a></div></div>
<div>{devis_form(service=s["nav"], placeholder=s["form_placeholder"])}</div>
</div></section>"""

# ---------------------------------------------------------------- pages
def service_page(slug, s):
    # Fil d’Ariane à deux niveaux : les pôles n’ont pas de page propre (l’ancien niveau « Foncier » pointait vers le bornage)
    items = [("Accueil", "index"), (s["nav"], slug)]
    kw = s.get("kw") or f'{s["nav"]} à Nice' 
    dl = "".join(f"<dt>{esc(a)}</dt><dd>{esc(b)}</dd>" for a, b in s["answer_dl"])
    pains = "".join(f'<div class="pain"><span class="tag">{esc(t)}</span><h3>{esc(h)}</h3><p>{esc(x)}</p></div>' for t, h, x in s["pains"])
    deliv = "".join(f"<li><div><b>{esc(b)}</b><span>{esc(x)}</span></div></li>" for b, x in s["deliverables"])
    steps = "".join(f"<li><h3>{esc(h)}</h3><p>{esc(x)}</p></li>" for h, x in s["steps"])
    legal = s["legal"]
    rel = "".join(card(f"{r}.html", PILLAR[SERVICES[r]["pillar"]]["name"], SERVICES[r]["nav"], variant=["dark","red","light"][k % 3]) for k, r in enumerate(s["related"]))
    dlrow = "".join(f'<div><dt>{esc(a)}</dt><dd>{esc(b)}</dd></div>' for a, b in s["answer_dl"])
    pains = "".join(f'<details class="pain-card"><summary><span class="tag">{esc(t)}</span><span class="pain-q">{esc(h)}</span></summary><p>{esc(x)}</p></details>' for t, h, x in s["pains"])
    faq_shown, faq_schema = faq_with_prices(slug, s["faq"])
    # Titres propres à la page (services_short.py) ; sans eux, la page garde les titres communs
    pains_intro = f'<p>{esc(s["pains_intro"])}</p>' if s.get("pains_intro") else ""
    steps_head = (f'<h2>{esc(s["steps_title"])}</h2><p>Quatre étapes. Ce que vous recevez est marqué d’un ✓.</p>'
                  if s.get("steps_title") else "<h2>Les étapes, et ce que vous recevez</h2>")
    flow = ""
    for k, (h, x, recv) in enumerate(FLOW[slug]):
        chips = "".join(f'<li>{esc(r)}</li>' for r in recv)
        flow += f'<li class="{"has-recv" if recv else ""}"><span class="flow-n">{k+1}</span><h3>{esc(h)}</h3><p>{esc(x)}</p>' + (f'<ul class="recv" aria-label="Vous recevez">{chips}</ul>' if recv else "") + "</li>"
    situations = cases_section(s) if s.get("cases") else f"""<section class="section"><div class="wrap">
<div class="sec-head{" sec-head-row" if pains_intro else ""} rv"><h2>{esc(s["pains_title"])}</h2>{pains_intro}</div>
<div class="pain-grid rv-group pains-{3 if len(s["pains"])==3 else 2}">{pains}</div>
</div></section>
"""
    body = f"""{crumbs_html(items)}
<section class="hero hero-lp"><div class="wrap hero-split">
<div class="panel hero-copy">
<h1 class="h1-lp"><span class="h1-kw">{esc(kw)}</span><span class="sr-only"> : </span><span class="h1-hook">{s["h1"]}</span></h1>
<p class="lede">{esc(s["lede"])}</p>
<div class="cta-row"><a class="btn btn-red" href="#devis" data-cta="hero-devis">Demander un devis {ICON_ARROW}</a></div>
{hero_proof()}
</div>
{hero_visual(s)}
</div></section>

<section class="brief-wrap" aria-labelledby="enbref"><div class="wrap"><div class="brief brief-grid rv">
<p class="brief-text"><b id="enbref">En bref.</b> {esc(s["answer"])}</p>
<dl class="brief-dl">{dlrow}</dl>
</div></div></section>
{explain_section(s)}
{situations}{example_section(s)}{proof_section(s)}{terrain_section(slug)}
<section class="section"><div class="wrap">
<div class="sec-head{" sec-head-row" if s.get("steps_title") else ""} rv">{steps_head}</div>
<ol class="flow rv-group">{flow}</ol>
</div></section>

<section class="section"><div class="wrap faq-split faq-legal">
<div class="sec-head rv"><h2>{esc(s["nav"])}&nbsp;: vos questions</h2></div>
{faq_html(faq_shown)}
<div class="callout callout-inline rv"><h3>{esc(legal["title"])}</h3>{''.join(f"<p>{rich(x)}</p>" for x in legal["paras"])}{sources_html(legal)}</div>
</div></section>

<section class="section"><div class="wrap">
<div class="sec-head rv"><h2>Ces missions vont souvent ensemble</h2></div>
<div class="cards cards-3">{rel}</div>
</div></section>
{form_section(s)}"""
    schema = ld(org_schema(), person_schema(), website_schema(), webpage_schema(slug, s["title"], s["desc"], main=url(slug) + "#service", faq=faq_schema,
                                                                              cite=[SOURCES[c] for c, _, _ in legal.get("sources", [])]),
                service_schema(slug, s), crumbs_schema(items))
    return s["title"], s["desc"], schema, body

def home_page():
    router = "".join(f'<a href="{sl}.html"><small>{esc(PILLAR[SERVICES[sl]["pillar"]]["name"])}</small><b>{esc(q)}</b><span>{esc(sub)}</span></a>' for sl, q, sub in HOME_ROUTER)
    svcs = ""
    for i, p in enumerate(PILLARS):
        links = "".join(f'<li><a href="{s}.html">{esc(SERVICES[s]["nav"])}</a></li>' for s in p["pages"])
        svcs += f'<article class="svc"><div class="svc-top"><h3>{esc(p["name"])}</h3></div><p>{p["desc"].split(". ")[0].rstrip(".")}.</p><ul>{links}</ul></article>'
    parcours = "".join(f"<li>{ICONS_PARCOURS[k]}<div><b>{esc(t)}</b><p>{esc(d)}</p></div></li>" for k, t, d in PARCOURS)
    router = "".join(card(f"{sl}.html", PILLAR[SERVICES[sl]["pillar"]]["name"], q, sub, VARIANTS[k % len(VARIANTS)]) for k, (sl, q, sub) in enumerate(HOME_ROUTER))
    B = [(842, 312), (950, 296), (968, 360), (854, 380)]
    edges = ""
    for k in range(4):
        (x1, y1), (x2, y2) = B[k], B[(k + 1) % 4]
        edges += f'<line class="hl-edge" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" pathLength="1"><animate attributeName="stroke-dashoffset" from="1" to="0" begin="{1.6 + k:.1f}s" dur=".25s" fill="freeze"/></line>'
    bornes = "".join(f'<g class="hl-b"><circle cx="{x}" cy="{y}" r="0" class="hl-dot"><animate attributeName="r" values="0;8;5" begin="{0.8 + k:.1f}s" dur=".45s" fill="freeze"/></circle><circle cx="{x}" cy="{y}" r="6" class="hl-ring"><animate attributeName="r" values="6;20" begin="{0.8 + k:.1f}s" dur="1.2s" repeatCount="indefinite"/><animate attributeName="opacity" values=".9;0" begin="{0.8 + k:.1f}s" dur="1.2s" repeatCount="indefinite"/></circle><text x="{x + (12 if k in (1, 2) else -12)}" y="{y + (20 if k in (2, 3) else -10)}" text-anchor="{'start' if k in (1, 2) else 'end'}" class="hl-lbl" opacity="0">B{k+1}<set attributeName="opacity" to="1" begin="{0.9 + k:.1f}s"/></text></g>' for k, (x, y) in enumerate(B))
    xs = ";".join(str(B[k][0]) for k in [0, 0, 1, 1, 2, 2, 3, 3, 0]); ys = ";".join(str(B[k][1]) for k in [0, 0, 1, 1, 2, 2, 3, 3, 0])
    kt = "0;.2;.25;.45;.5;.7;.75;.95;1"
    poly = " ".join(f"{x},{y}" for x, y in B)
    scene = f"""<svg class="hl-svg" viewBox="0 0 1024 434" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
<polygon class="hl-fill" points="{poly}" opacity="0"><animate attributeName="opacity" from="0" to="1" begin="4.9s" dur=".8s" fill="freeze"/></polygon>
{edges}
<g opacity="0"><set attributeName="opacity" to="1" begin="5.1s"/>
<text class="hl-cote" x="872" y="296" transform="rotate(-8 872 296)">11,84 m</text><text class="hl-cote" x="945" y="318" transform="rotate(74 945 318)">7,46 m</text></g>
<g class="hl-laser" opacity="0"><set attributeName="opacity" to="1" begin=".8s"/>
<line x1="735" y1="100" x2="{B[0][0]}" y2="{B[0][1]}" class="hl-beam-glow"><animate attributeName="x2" values="{xs}" keyTimes="{kt}" dur="4s" begin=".8s" repeatCount="indefinite"/><animate attributeName="y2" values="{ys}" keyTimes="{kt}" dur="4s" begin=".8s" repeatCount="indefinite"/></line>
<line x1="735" y1="100" x2="{B[0][0]}" y2="{B[0][1]}" class="hl-beam"><animate attributeName="x2" values="{xs}" keyTimes="{kt}" dur="4s" begin=".8s" repeatCount="indefinite"/><animate attributeName="y2" values="{ys}" keyTimes="{kt}" dur="4s" begin=".8s" repeatCount="indefinite"/></line>
<circle r="4" class="hl-hit" cx="{B[0][0]}" cy="{B[0][1]}"><animate attributeName="cx" values="{xs}" keyTimes="{kt}" dur="4s" begin=".8s" repeatCount="indefinite"/><animate attributeName="cy" values="{ys}" keyTimes="{kt}" dur="4s" begin=".8s" repeatCount="indefinite"/></circle>
<circle cx="735" cy="100" r="5" class="hl-src"/></g>
{bornes}
</svg>"""
    pills = [("bornage-terrain-nice", "J’ai un doute sur mes limites", "Bornage", "nice", "35% 40%"),
             ("division-parcellaire-nice", "Je divise mon terrain", "Division parcellaire", "nice", "85% 45%"),
             ("plan-topographique-nice", "Je construis ou j’agrandis", "Plan topographique", "station", "75% 40%"),
             ("etat-descriptif-division-copropriete", "Je vends ou réunis des lots", "Copropriété", "port", "50% 70%")]
    pill_html = "".join(f'<a class="hp-pill" href="{sl}.html" data-cta="hero-pill-{sl}"><span class="hp-txt"><b>{esc(sv)}</b><small>{esc(t)}</small></span><span class="ic" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M7 17 17 7M8 7h9v9"/></svg></span></a>' for sl, t, sv, k, pos in pills)
    body = f"""<section class="hero hero-live"><div class="wrap"><div class="hl-card px-scene px-exit">
<div class="hl-scene px"><picture><source type="image/avif" srcset="assets/station-totale-geometre-expert-960.avif 960w, assets/station-totale-geometre-expert-1440.avif 1440w, assets/station-totale-geometre-expert-1926.avif 1926w" sizes="(max-width: 900px) 100vw, 1700px"><source type="image/webp" srcset="assets/station-totale-geometre-expert-960.webp 960w, assets/station-totale-geometre-expert-1440.webp 1440w, assets/station-totale-geometre-expert-1926.webp 1926w" sizes="(max-width: 900px) 100vw, 1700px"><img src="assets/station-totale-geometre-expert-1440.jpg" srcset="assets/station-totale-geometre-expert-960.jpg 960w, assets/station-totale-geometre-expert-1440.jpg 1440w, assets/station-totale-geometre-expert-1926.jpg 1926w" sizes="(max-width: 900px) 100vw, 1700px" alt="Station totale de géomètre-expert en train de relever les bornes d’une parcelle" width="1926" height="816" fetchpriority="high" decoding="async"></picture>{scene}</div>
<div class="hl-copy">
<p class="hl-proof"><a href="#avis-titre" data-cta="hero-avis">{STAR}<span><b>{GOOGLE["rating"]}/5</b> · {GOOGLE["count"]} avis Google</span></a><span>Inscrit à l’Ordre<span class="hl-long"> des Géomètres-Experts</span></span></p>
<h1><span class="nw">Géomètre-expert</span> à <em>Nice</em> et sur la Côte d’Azur</h1>
<p class="hl-sub">Seul un géomètre-expert peut fixer légalement vos limites de propriété. <span>Quel est votre projet ?</span></p>
<div class="hp-grid">{pill_html}</div>
<div class="hl-foot"><a class="btn btn-red" href="contact.html" data-cta="hero-devis">Demander un devis {ICON_ARROW}</a><a class="link-phone" href="tel:{PHONE_INTL}" data-cta="hero-phone">{ICON_PHONE}{PHONE}</a><span class="hl-delay">{DELAI_REPONSE}</span></div>
</div>
</div></div></section>

{reviews_html()}
<section class="section section-alt sheet px-scene" id="projet">{SEC_GRID}<div class="wrap">
<div class="sec-head sec-head-row rv"><h2>Nos prestations de géomètre-expert à Nice</h2><p>Bornage, division, topographie, copropriété, relevé : partez de votre situation.</p></div>
<div class="cards cards-4">{router}</div>
</div></section>

<section class="section sheet sheet-white"><div class="wrap expert-home">
<div class="expert-intro rv"><h2>Votre <span class="nw">géomètre-expert</span> : Adrien Arnal</h2>
<p class="lede">Rigueur, écoute et pédagogie : Adrien vous aide à comprendre les enjeux techniques, juridiques et réglementaires de votre projet.</p></div>
<figure class="rv"><div class="expert-photo px-scene">{picture("adrien-arnal-portrait", "360px", '<img class="px" src="assets/adrien-arnal-geometre-expert.jpg" alt="Adrien Arnal, géomètre-expert, fondateur de GE Metric à Nice" width="639" height="640" loading="lazy" decoding="async">', (640,))}</div><figcaption>Adrien Arnal · Géomètre-Expert · Fondateur</figcaption></figure>
<ul class="parcours rv-group">{parcours}</ul>
<div class="expert-act rv">
<div class="cta-row"><a class="btn btn-white" href="{WHATSAPP}" target="_blank" rel="noopener" data-cta="expert-whatsapp">{ICON_WHATSAPP}<span>WhatsApp <span class="nw">{PHONE}</span></span></a><a class="btn btn-white" href="{LINKEDIN}" target="_blank" rel="noopener" data-cta="expert-linkedin">{ICON_LINKEDIN}<span>Profil LinkedIn</span></a></div>
<p class="expert-more"><a href="cabinet-adrien-arnal.html">Découvrir le cabinet →</a></p>
</div>
</div></section>

<section class="zone-nice sheet px-scene">
<div class="zone-nice-bg"><picture><source media="(max-width: 620px)" type="image/avif" srcset="assets/nice-carte-fond-720.avif"><source media="(max-width: 620px)" type="image/webp" srcset="assets/nice-carte-fond-720.webp"><source media="(max-width: 620px)" srcset="assets/nice-carte-fond-720.jpg"><source type="image/avif" srcset="assets/nice-carte-fond-1600.avif"><source type="image/webp" srcset="assets/nice-carte-fond-1600.webp"><img class="px" src="assets/nice-carte-fond-1600.jpg" alt="" width="1600" height="1067" loading="lazy" decoding="async"></picture></div>
<div class="wrap zone-nice-in">
<div class="zone-nice-txt rv"><h2>Basé à Nice, sur toute la Côte d’Azur</h2>
<a class="btn btn-white" href="geometre-expert-nice.html">Voir la zone d’intervention {ICON_ARROW}</a>
<div class="zone-nice-why"><h3>Pourquoi choisir un géomètre-expert ?</h3>
<p>Lui seul peut fixer les limites de propriété (loi du 7 mai 1946) et établir les plans de copropriété (Cass., 29 juin 2022).</p></div></div>
{carte_villes(COMMUNES)}
</div></section>

<section class="section sheet sheet-paper"><div class="wrap faq-split">
<div class="sec-head rv"><h2>Faire appel à un <span class="nw">géomètre-expert</span> : vos questions</h2>
<p>Une autre question ? Appelez Adrien Arnal, du lundi au vendredi.</p>
<a class="link-phone" href="tel:{PHONE_INTL}" data-cta="faq-phone">{ICON_PHONE}{PHONE}</a></div>
{faq_html(HOME_FAQ)}
</div></section>
{band("Un devis de géomètre à Nice ?", "Décrivez votre projet avec l’adresse du bien : nous revenons vers vous avec un devis.")}"""
    title = "Géomètre-Expert à Nice et sur la Côte d’Azur | GE Metric"
    desc = "GE Metric, géomètre-expert à Nice : bornage, division parcellaire, topographie, copropriété, relevé d’architecte et scan 3D sur la Côte d’Azur. 06 32 23 33 44."
    schema = ld(org_schema(), person_schema(), website_schema(), webpage_schema("index", title, desc, crumbs=False, faq=HOME_FAQ))
    return title, desc, schema, body

def zone_page():
    items = [("Accueil", "index"), ("Zone d’intervention", "geometre-expert-nice")]
    town_pages = {c["name"]: sl for sl, c in COMMUNES.items()}
    zl = "".join((f'<li><a href="{town_pages[n]}.html">{esc(n)}</a><span>{c}</span></li>' if n in town_pages else f"<li>{esc(n)}<span>{c}</span></li>") for n, c in ZONES)
    svc = "".join(card(f"{s}.html", p["name"], SERVICES[s]["nav"], variant=["dark","red","light","light"][k % 4]) for k, (p, s) in enumerate((p, s) for p in PILLARS for s in p["pages"]))
    faq = [("Quel PLU s’applique à Nice ?", "Le PLU métropolitain de la Métropole Nice Côte d’Azur. D’autres communes de la zone ont leur propre document : nous vérifions celui de votre parcelle."),
           ("Le déplacement est-il facturé ?", "Le devis tient compte de la localisation de la mission, notamment du temps de trajet depuis le bureau.")]
    body = f"""{crumbs_html(items)}
<section class="hero-city-wrap"><div class="wrap"><div class="hero-photo hero-city px-scene px-exit">
{picture("nice-baie-des-anges", "100vw", '<img class="hero-photo-img px" src="assets/nice-baie-des-anges-1600.jpg" srcset="assets/nice-baie-des-anges-900.jpg 900w, assets/nice-baie-des-anges-1600.jpg 1600w" sizes="100vw" alt="Vue sur la baie des Anges et les collines de Nice depuis la colline du Château" width="1600" height="1067" fetchpriority="high" decoding="async">')}
<div class="wrap hero-photo-inner">
<div class="hero-copy"><span class="eyebrow">Zone d’intervention</span>
<h1>Géomètre-expert autour de <em>Nice</em> : nos communes d’intervention</h1>
<p class="lede">Un cabinet local, qui connaît les pentes, les restanques et les règles d’urbanisme de la Riviera.</p>
<div class="cta-row"><a class="btn btn-red" href="contact.html" data-cta="hero-devis">Demander un devis {ICON_ARROW}</a><a class="btn btn-ghost" href="tel:{PHONE_INTL}" data-cta="hero-phone">{ICON_PHONE}{PHONE}</a></div>
<p class="hero-addr">GE Metric · {ADDRESS[0]}, {ADDRESS[1]} {ADDRESS[2]}</p>
</div></div></div></div></section>
<section class="section"><div class="wrap">
<div class="sec-head rv"><h2>Où intervenons-nous ?</h2></div>
<ul class="zones rv">{zl}</ul>
<p class="cta-note" style="margin-top:1rem">Liste non exhaustive.</p>
</div></section>
<section class="section"><div class="wrap">
<div class="sec-head rv"><h2>Du port de Nice à la Riviera</h2></div>
<div class="gallery gallery-2">{figure("port", None, "photo", sizes="(max-width: 860px) 50vw, 580px")}{figure("riviera", None, "photo", sizes="(max-width: 860px) 50vw, 580px")}</div>
</div></section>
<section class="section"><div class="wrap">
<div class="sec-head rv"><h2>Nos missions à Nice et sur la Côte d’Azur</h2></div>
<div class="cards cards-3">{svc}</div></div></section>
<section class="section"><div class="wrap faq-split"><div class="sec-head rv"><h2>Questions fréquentes</h2></div>{faq_html(faq)}</div></section>
{band("Un projet sur la Côte d’Azur ?", "Indiquez l’adresse du bien : nous vous rappelons.")}"""
    title = "Zone d’intervention : géomètre-expert autour de Nice | GE Metric"
    desc = "Géomètre-expert basé à Nice : missions à Saint-Laurent-du-Var, Cagnes-sur-Mer, Villefranche, Èze, Menton, Vence, Antibes, Cannes, Mandelieu et sur la Côte d’Azur."
    return (title, desc, ld(org_schema(), website_schema(), webpage_schema("geometre-expert-nice", title, desc, faq=faq), crumbs_schema(items)), body)

def commune_photo(c):
    """Photo facultative d’une page commune : c["photo_section"] = (clé PHOTOS, titre, texte[, cadrage object-position])."""
    if not c.get("photo_section"): return ""
    key, title, text, *pos = c["photo_section"]
    txt = f'<div class="sec-head rv" style="margin-bottom:0"><h2>{esc(title)}</h2><p>{esc(text)}</p></div>'
    return f'<section class="section section-photo"><div class="wrap photo-stack">{txt}{figure(key, pos[0] if pos else None, "photo photo-wide")}</div></section>'

def commune_page(slug, c):
    items = [("Accueil", "index"), ("Zone d’intervention", "geometre-expert-nice"), (c["name"], slug)]
    dlrow = "".join(f'<div><dt>{esc(a)}</dt><dd>{esc(b)}</dd></div>' for a, b in c["brief"])
    missions = "".join(card(f"{s}.html", PILLAR[SERVICES[s]["pillar"]]["name"], SERVICES[s]["nav"], sub, variant=["dark", "red", "light"][k % 3]) for k, (s, sub) in enumerate(c["missions"]))
    others = "".join(f'<li><a href="{sl}.html">{esc(o["name"])}</a></li>' for sl, o in COMMUNES.items() if sl != slug)
    body = f"""{crumbs_html(items)}
<section class="hero"><div class="wrap"><div class="panel hero-copy">
<span class="eyebrow">Zone d’intervention · Alpes-Maritimes</span>
<h1>{c["h1"]}</h1>
<p class="lede">{esc(c["lede"])}</p>
<div class="cta-row"><a class="btn btn-red" href="contact.html" data-cta="hero-devis">Demander un devis {ICON_ARROW}</a><a class="btn btn-line" href="tel:{PHONE_INTL}" data-cta="hero-phone">{ICON_PHONE}{PHONE}</a></div>
</div></div></section>

<section class="brief-wrap" aria-labelledby="enbref"><div class="wrap"><div class="brief brief-grid rv">
<p class="brief-text"><b id="enbref">À {esc(c["name"])}.</b> {esc(c["context"])}</p>
<dl class="brief-dl">{dlrow}</dl>
</div></div></section>

{commune_photo(c)}
<section class="section"><div class="wrap">
<div class="sec-head rv"><h2>Les missions les plus demandées à {esc(c["name"])}</h2></div>
<div class="cards cards-3">{missions}</div>
<p class="cta-note" style="margin-top:1rem"><a href="geometre-expert-nice.html">Toutes nos missions et communes desservies →</a></p>
</div></section>

<section class="section"><div class="wrap faq-split">
<div class="sec-head rv"><h2>Géomètre à {esc(c["name"])}&nbsp;: vos questions</h2></div>
{faq_html(c["faq"])}
</div></section>

<section class="section"><div class="wrap">
<div class="sec-head rv"><h2>Nous intervenons aussi à</h2></div>
<ul class="zones rv">{others}<li><a href="geometre-expert-nice.html">Nice</a></li></ul>
</div></section>
{band(f"Un projet à {c['name']} ?", "Indiquez l’adresse du bien : nous vous rappelons avec un devis.")}"""
    area = {"@type": "City", "name": c["name"], "containedInPlace": {"@type": "AdministrativeArea", "name": "Alpes-Maritimes"}}
    svc = {"@type": "Service", "@id": url(slug) + "#service", "name": f"Géomètre-expert à {c['name']}", "serviceType": "Géomètre-expert",
           "provider": {"@id": ORG_ID}, "areaServed": area, "url": url(slug)}
    schema = ld(org_schema(), website_schema(), webpage_schema(slug, c["title"], c["desc"], main=url(slug) + "#service", faq=c["faq"]), svc, crumbs_schema(items))
    return c["title"], c["desc"], schema, body

def cabinet_page():
    items = [("Accueil", "index"), ("Le cabinet", "cabinet-adrien-arnal")]
    bio = "".join(f"<p>{esc(b)}</p>" for b in BIO)
    body = f"""{crumbs_html(items)}
<section class="hero"><div class="wrap"><div class="panel expert">
<figure>{portrait("320px", "Portrait d’Adrien Arnal, géomètre-expert à Nice")}<figcaption>Adrien Arnal · Géomètre-Expert</figcaption></figure>
<div class="hero-copy"><span class="eyebrow">Le cabinet</span><h1>Adrien Arnal, <em>géomètre-expert</em> à Nice</h1>
<div class="prose">{bio}</div>
<div class="cta-row"><a class="btn btn-red" href="contact.html" data-cta="hero-devis">Demander un devis {ICON_ARROW}</a><a class="btn btn-white" href="{LINKEDIN}" target="_blank" rel="noopener">Profil LinkedIn</a></div>
</div></div></div></section>
<section class="section"><div class="wrap split">
<div><div class="sec-head rv"><h2>GE Metric, cabinet de géomètre-expert à Nice</h2><p>{esc(CABINET)}</p></div>{figure("port", None, "photo photo-card photo-card-tall", sizes="(max-width: 860px) 100vw, 560px")}</div>
<dl class="nap rv">
<div><dt>Société</dt><dd>SASU GE METRIC, Société de Géomètres-Experts au capital de 5 000 euros</dd></div>
<div><dt>Ordre</dt><dd>Inscrite à l’Ordre des Géomètres-Experts sous le numéro STR_00000186 depuis le 16/10/2025</dd></div>
<div><dt>Bureau</dt><dd>{ADDRESS[0]} – {ADDRESS[1]} {ADDRESS[2].upper()}<br>{HOURS}</dd></div>
<div><dt>Assurance</dt><dd>Responsabilité civile professionnelle et décennale : MMA IARD Assurances Mutuelles / MMA IARD, par le courtier SOPHIASSUR</dd></div>
<div><dt>RCS</dt><dd>992 581 470 NICE – SIRET 992 581 470 00018</dd></div>
</dl></div></section>
<section class="section"><div class="wrap"><div class="sec-head rv"><h2>Quatre domaines d’intervention</h2></div>
<div class="cards cards-4">{''.join(card(f'{p["pages"][0]}.html', "Pôle", p["name"], variant=["dark","red","light","photo:riviera"][k]) for k, p in enumerate(PILLARS))}</div></div></section>
{band("Parlons de votre projet", "Nous prenons le temps d’expliquer les enjeux.")}"""
    title = "Adrien Arnal, Géomètre-Expert à Nice | Le cabinet GE Metric"
    desc = "Adrien Arnal, géomètre-expert diplômé de l’ESGT, assermenté auprès de l’Ordre en 2020, fondateur de GE Metric à Nice en 2025. Rigueur, écoute et pédagogie."
    return (title, desc, ld(org_schema(), person_schema(), website_schema(), webpage_schema("cabinet-adrien-arnal", title, desc, kind="AboutPage"), crumbs_schema(items)), body)

def choices(kind, name, legend, hint, options, cls=""):
    """Groupe de boutons à cocher (kind : checkbox ou radio). options : (libellé, clés d'ancre, exclusif)."""
    items = "".join(
        f'<label class="choice"><input type="{kind}" name="{name}" value="{esc(label)}"'
        + (f' data-keys="{" ".join(keys)}"' if keys else "") + (" data-solo" if solo else "")
        + f'><span class="choice-box">{esc(label)}</span></label>' for label, keys, solo in options)
    hint_html = f' <span class="choices-hint">{esc(hint)}</span>' if hint else ""
    return f'<fieldset class="choices {cls}"><legend>{esc(legend)}{hint_html}</legend><div class="choices-list">{items}</div></fieldset>'

def devis_form(service=None, placeholder="Ex. : je souhaite vendre une partie de mon terrain à Nice, environ 1 200 m², accès par un chemin privé."):
    """Formulaire de devis (envoi : devis.php, comportement : site.js), partagé par Contact et les landing pages.
    service : mission imposée par la page (champ caché, formulaire raccourci) ; sinon boutons MISSIONS et ECHEANCES."""
    facultatif = " (facultatif)" if service else ""  # sur Contact, c'est le titre du groupe qui le dit
    nom = '<div class="field"><label for="f-nom">Nom *</label><input id="f-nom" name="nom" required autocomplete="name"></div>'
    adresse = f'<div class="field"><label for="f-adresse">Adresse du bien{facultatif}</label><input id="f-adresse" name="adresse" autocomplete="street-address"></div>'
    joindre = '''<div class="contact-duo"><div class="row"><div class="field"><label for="f-tel">Téléphone</label><input id="f-tel" name="tel" type="tel" autocomplete="tel" aria-describedby="f-duo"></div>
<div class="field"><label for="f-email">E-mail</label><input id="f-email" name="email" type="email" autocomplete="email" aria-describedby="f-duo"></div></div>
<p class="field-hint" id="f-duo">Téléphone ou e-mail : un seul des deux suffit.</p></div>'''
    message = f'<div class="field"><label for="f-message">Message{facultatif}</label><textarea id="f-message" name="message" placeholder="{esc(placeholder)}"></textarea></div>'
    if service:
        champs = f'''<input type="hidden" name="service" value="{esc(service)}"><div class="row">{nom}
{adresse}</div>
{joindre}
{message}'''
    else:
        besoin = choices("checkbox", "service[]", "Votre besoin", "plusieurs choix possibles", [(m["label"], m["pages"], m.get("solo")) for m in MISSIONS], "choices-grid")
        echeance = choices("radio", "delai", "Échéance souhaitée", "", [(e, (), False) for e in ECHEANCES])
        champs = f'''<div class="form-part" role="group" aria-labelledby="fp-projet"><h2 class="form-step" id="fp-projet"><span class="form-num" aria-hidden="true">1</span>Votre projet <small>facultatif</small></h2>
{besoin}{echeance}
{adresse}
{message}</div>
<div class="form-part" role="group" aria-labelledby="fp-vous"><h2 class="form-step" id="fp-vous"><span class="form-num" aria-hidden="true">2</span>Vos coordonnées</h2>
{nom}
{joindre}</div>'''
    # Sur les pages services, le délai de réponse est rappelé au moment d'envoyer
    note = f"{DELAI_REPONSE}. * champ obligatoire" if service else "* champ obligatoire"
    return f"""<form class="form" id="devis-form" action="devis.php" method="post" novalidate>
<div class="form-trap" aria-hidden="true" style="position:absolute;left:-10000px;width:1px;height:1px;overflow:hidden"><label for="f-site">Ne pas remplir ce champ</label><input id="f-site" name="site_web" tabindex="-1" autocomplete="off"></div><input type="hidden" name="t" id="f-t" value="">
{champs}
<p class="legal">Les informations recueillies par nos formulaires nous sont transmises par mail et sont destinées à un usage interne uniquement.</p>
<div class="cta-row"><button class="btn btn-red" type="submit" data-cta="form-submit">Envoyer ma demande {ICON_ARROW}</button><span class="cta-note">{note}</span></div>
</form>
<div class="form-done" id="devis-sent" hidden role="status">
<p class="h3">Merci, votre demande est envoyée</p>
<p>Nous vous répondons rapidement, en général sous 48 h ouvrées. Pour une urgence, appelez le <a class="nw" href="tel:{PHONE_INTL}">{PHONE}</a>.</p>
</div>
<div class="form-done" id="devis-done" hidden role="alert">
<p class="h3">Votre demande n’a pas pu être envoyée</p>
<p>Appelez-nous au <b class="nw" style="user-select:all">{PHONE}</b>, ou copiez le texte ci-dessous et envoyez-le par SMS à ce numéro. Vous pouvez aussi modifier votre demande et réessayer.</p>
<pre id="devis-text"></pre>
<div class="cta-row"><a class="btn btn-red" href="tel:{PHONE_INTL}" data-cta="form-fallback-phone">{ICON_PHONE}Appeler le {PHONE}</a><button class="btn btn-line" type="button" id="devis-copy">Copier la demande</button><button class="btn btn-line" type="button" id="devis-edit">Modifier</button></div>
</div>"""

def contact_page():
    items = [("Accueil", "index"), ("Contactez-nous", "contact")]
    body = f"""{crumbs_html(items)}
<section class="hero"><div class="wrap contact-grid">
<div class="contact-head"><h1>Devis de <span class="nw">géomètre-expert</span> <span class="nw">à Nice</span></h1>
<p class="lede">Décrivez votre projet et l’adresse du bien : nous revenons vers vous avec un devis.</p>
<a class="link-phone contact-call" href="tel:{PHONE_INTL}" data-cta="contact-phone">{ICON_PHONE}{PHONE}</a></div>
<div class="contact-form">{devis_form()}</div>
<div class="contact-side"><aside class="contact-card" aria-label="Coordonnées">
<div class="contact-who">{portrait("72px", "Adrien Arnal, géomètre-expert à Nice")}<p><b>Adrien Arnal</b><span>Géomètre-expert, GE Metric</span></p></div>
<p class="contact-ask">Vous préférez en parler ?</p>
<a class="btn btn-line" href="tel:{PHONE_INTL}" data-cta="contact-card-phone">{ICON_PHONE}{PHONE}</a>
<dl><div><dt>Horaires</dt><dd>{HOURS_SHORT}</dd></div>
<div><dt>Bureau</dt><dd>{ADDRESS[0]}<br>{ADDRESS[1]} {ADDRESS[2]}</dd></div></dl>
</aside>
<div class="contact-faq"><h2>Votre devis : ce qu’il faut savoir</h2>
{faq_html(CONTACT_FAQ)}</div></div>
</div></section>"""
    title = "Devis de géomètre-expert à Nice | Contact GE Metric"
    desc = "Demandez un devis à GE Metric, géomètre-expert à Nice : bornage, division, plan topographique, copropriété. Formulaire en ligne ou 06 32 23 33 44."
    return (title, desc, ld(org_schema(), website_schema(), webpage_schema("contact", title, desc, kind="ContactPage"), crumbs_schema(items)), body)

def legal_page():
    items = [("Accueil", "index"), ("Mentions légales", "mentions-legales")]
    L = open(os.path.join(os.path.dirname(__file__), "mentions.html"), encoding="utf-8").read().replace("{EMAIL_LISIBLE}", EMAIL_LISIBLE)
    body = f"""{crumbs_html(items)}<section class="section"><div class="wrap"><div class="sec-head"><h1>Mentions légales</h1></div><div class="legal-doc">{L}</div></div></section>"""
    title, desc = "Mentions légales et CGV | GE Metric", "Mentions légales et conditions générales de vente de la SASU GE METRIC, société de géomètres-experts à Nice."
    return (title, desc, ld(org_schema(), website_schema(), webpage_schema("mentions-legales", title, desc), crumbs_schema(items)), body)

# ---------------------------------------------------------------- write
def build(out, artifact):
    os.makedirs(out, exist_ok=True)
    pages = {"index": home_page(), "geometre-expert-nice": zone_page(), "cabinet-adrien-arnal": cabinet_page(),
             "contact": contact_page(), "mentions-legales": legal_page()}
    for sl, s in SERVICES.items(): pages[sl] = service_page(sl, s)
    for sl, c in COMMUNES.items(): pages[sl] = commune_page(sl, c)
    for sl, (t, d, sc, b) in pages.items():
        with open(os.path.join(out, sl + ".html"), "w", encoding="utf-8") as f:
            f.write(doc(sl, t, d, sc, b, artifact=artifact))
    if not artifact:
        with open(os.path.join(out, "404.html"), "w", encoding="utf-8") as f:
            f.write(not_found_page())
    return pages

def not_found_page():
    """Page 404 : hors sitemap, non indexée, liens résolus depuis la racine (servie à n'importe quelle profondeur)."""
    body = f"""<section class="hero"><div class="wrap"><div class="panel hero-copy"><span class="eyebrow">Erreur 404</span><h1>Cette page n’existe pas ou a été déplacée</h1>
<p class="lede">Le site de GE Metric a été refait : l’adresse que vous cherchez a peut-être changé. Voici les pages les plus demandées.</p>
<div class="cta-row"><a class="btn btn-red" href="contact.html">Demander un devis {ICON_ARROW}</a><a class="btn btn-line" href="index.html">Retour à l’accueil</a><a class="btn btn-line" href="tel:{PHONE_INTL}">{PHONE}</a></div>
</div></div></section>"""
    html = doc("index", "Page introuvable | GE Metric, Géomètre-Expert à Nice", "Cette page n’existe pas ou a été déplacée.", "", body)
    import re
    html = re.sub(r'<link rel="canonical"[^>]*>\n', "", html)
    html = re.sub(r'<meta property="og:url"[^>]*>', "", html)
    html = html.replace('<meta name="robots" content="index,follow,max-image-preview:large">', '<meta name="robots" content="noindex,follow">')
    return html.replace("<head>\n", '<head>\n<base href="/">\n', 1)

def copy_static(out):
    """Copie assets/ dans dist/assets/ et static/ (.htaccess, devis.php) à la racine de dist/."""
    import shutil
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    os.makedirs(os.path.join(out, "assets"), exist_ok=True)
    for name in os.listdir(os.path.join(root, "assets")):
        shutil.copy2(os.path.join(root, "assets", name), os.path.join(out, "assets", name))
    for name in os.listdir(os.path.join(root, "static")):
        shutil.copy2(os.path.join(root, "static", name), os.path.join(out, name))

pages = build(OUT_PROD, False)
copy_static(OUT_PROD)
build(OUT_ART, True)

# SEO / GEO files (prod)
with open(os.path.join(OUT_PROD, "sitemap.xml"), "w", encoding="utf-8") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
    for sl in pages: f.write(f"  <url><loc>{url(sl)}</loc><lastmod>{page_date(sl)}</lastmod></url>\n")
    f.write("</urlset>\n")

# Un seul groupe de règles pour tous les robots (les robots nommés lisent uniquement leur groupe) :
# tout est ouvert, sauf le script du formulaire. Les robots des moteurs de réponse IA sont listés pour être explicitement autorisés (GEO).
AI_BOTS = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "Claude-User",
           "PerplexityBot", "Perplexity-User", "Google-Extended", "Applebot-Extended", "Bingbot", "Googlebot"]
with open(os.path.join(OUT_PROD, "robots.txt"), "w", encoding="utf-8") as f:
    f.write("User-agent: *\n" + "".join(f"User-agent: {b}\n" for b in AI_BOTS)
            + f"Allow: /\nDisallow: /devis.php\n\nSitemap: {SITE}/sitemap.xml\n")

with open(os.path.join(OUT_PROD, "llms.txt"), "w", encoding="utf-8") as f:
    f.write(f"# GE Metric — Géomètre-Expert à Nice\n\n> {TAGLINE} {CABINET}\n\n")
    f.write(f"- Géomètre-expert : Adrien Arnal (ESGT 2012, serment auprès de l’Ordre des Géomètres-Experts en mars 2020), fondateur en 2025\n- Société : SASU GE METRIC, Ordre des Géomètres-Experts n° STR_00000186, RCS 992 581 470 Nice\n- Adresse : {ADDRESS[0]}, {ADDRESS[1]} {ADDRESS[2]}\n- Téléphone : {PHONE}\n- Horaires : {HOURS.lower()}\n- Zone d’activité principale : Nice et Côte d’Azur\n- Communes desservies (liste non exhaustive) : {', '.join(n for n, _ in ZONES)}\n- Devis : {url('contact')}\n\n## Services\n\n")
    for p in PILLARS:
        f.write(f"### {p['name']}\n\n")
        for s in p["pages"]:
            c = chiffres.CHIFFRES.get(s) if chiffres.AFFICHER else None
            extra = f" {chiffres.answer(c)}" if c and c["ok"] else ""
            f.write(f"- [{SERVICES[s]['nav']}]({url(s)}) : {SERVICES[s]['answer']}{extra}\n")
        f.write("\n")
    f.write("## Pages par commune\n\n")
    for sl, c in COMMUNES.items():
        f.write(f"- [Géomètre-expert à {c['name']}]({url(sl)}) : {c['context']}\n")
    f.write("\n")
    f.write("## Questions fréquentes\n\n")
    for q, a in HOME_FAQ:
        f.write(f"- **{q}** {faq_text(a)}\n")
    f.write(f"\n## Pages\n\n- [Accueil]({url('index')})\n- [Zone d’intervention]({url('geometre-expert-nice')})\n- [Le cabinet]({url('cabinet-adrien-arnal')})\n- [Contact]({url('contact')})\n- [Mentions légales]({url('mentions-legales')})\n")
print("ok", len(pages), "pages")
