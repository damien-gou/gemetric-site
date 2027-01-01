# GE Metric — site web

Refonte du site de GE Metric, géomètre-expert à Nice (Nice et Côte d'Azur). Optimisé SEO / GEO, 20 pages statiques.

## Structure

- `dist/` — le site prêt à déployer (HTML statique, `sitemap.xml`, `robots.txt`, `llms.txt`).
- `build/` — le générateur : `content.py` (infos du cabinet, reprises du site d'origine), `services_short.py` (contenu des 11 landing pages), `mentions.html` (mentions légales et CGV), `build.py` (gabarits).
- `build/carte.py` — carte des villes de l'accueil (liste `VILLES`) ; son fond `carte_data.py` est généré par `carte_gen.py`.
- `assets/` — styles, script, logo et photos (copiés dans `dist/assets/` à la génération).
- `static/` — fichiers serveur copiés à la racine de `dist/` : `.htaccess` (HTTPS, domaines, redirections 301 de l'ancien WordPress, cache) et `devis.php` (envoi du formulaire de devis).

## Regénérer le site

```bash
python3 build/build.py dist artifact
```

Le script génère les pages, la page `404.html`, `sitemap.xml`, `robots.txt`, `llms.txt`, et copie `assets/` et `static/` dans `dist/`.
`site.css` et `site.js` sont appelés avec une empreinte (`?v=…`) calculée à la génération : comme ces fichiers sont mis en cache longtemps, c'est elle qui force les navigateurs à recharger la nouvelle version. Toujours regénérer `dist/` après avoir modifié `assets/`.
La date `lastmod` du sitemap et `dateModified` des données structurées valent la date du jour ; pour la fixer : `SITE_DATE=2026-12-10 python3 build/build.py dist artifact`.

L'année du copyright (pied de page) est automatique : `build.py` écrit l'année de génération, puis `site.js` affiche l'année en cours à chaque visite. Rien à modifier en janvier.

## SEO / GEO (rappel)

- Chaque page porte un seul bloc JSON-LD (`@graph`) : cabinet (`LocalBusiness`), site, page (`FAQPage`, `AboutPage`, `ContactPage` ou `WebPage`), service et fil d’Ariane.
- H1 des pages services = mot-clé « service à Nice » en grand + accroche dessous.
- Police Plus Jakarta Sans hébergée dans `assets/` (licence SIL OFL), plus d’appel à Google Fonts.
- `robots.txt` : tout est ouvert (robots des IA inclus) sauf `devis.php`.

## Déploiement (Hostinger)

- Hébergement : Hostinger (Apache/LiteSpeed + PHP). hPanel > Avancé > Git déploie la branche **`hostinger`** dans `public_html`, sans build.
- La branche `hostinger` est produite automatiquement par `.github/workflows/deploy-hostinger.yml` à chaque push sur `main` qui modifie `dist/` : elle contient exactement `dist/` à la racine. Ne pas la modifier à la main.
- Donc : modifier les sources, regénérer `dist/`, committer sur `main` ; GitHub met à jour `hostinger`, puis Hostinger redéploie.
- Boutons du formulaire : listes `MISSIONS` et `ECHEANCES` dans `build/content.py`. Un lien `contact.html#<page>` pré-coche la mission de cette page.
- Pages services : formulaire court dans la page (`#devis`, mission déjà remplie, exemple de message dans `form_placeholder`), bloc Adrien et avis (`proof_section`, avis choisis par pôle dans `GOOGLE["services"]`), délai de réponse `DELAI_REPONSE` dans `build/content.py`.
- Page EDD : champs facultatifs `cases` (tableau opération, document, vote), `example` (lots avant et après) et `legal["sources"]` (textes de référence, repris en `citation` dans le JSON-LD), réutilisables sur les autres pages services. Mettre `sources_date` à jour seulement après avoir relu les textes.
- Textes juridiques des FAQ : `[[clé|texte]]` renvoie vers une source officielle de `SOURCES` (`build/content.py`). Ouvrir la source et vérifier qu’elle dit bien la même chose avant de l’ajouter.
- Formulaire : `devis.php` envoie à `contact@gemetric.fr` (expéditeur `site@gemetric.fr`, réponse au client via Reply-To). Anti-spam : champ piège, délai minimal, contrôle d'origine, 5 envois/heure/IP. Chaque demande est aussi journalisée hors du dossier public dans `../devis-demandes/`. Si le serveur ne répond pas (préversion Netlify, panne), le site affiche le téléphone et le texte de la demande à copier.
- Adresse e-mail : jamais en clair dans les fichiers publiés (robots à spam). Seule la page mentions légales la donne, en toutes lettres (`EMAIL_LISIBLE` dans `build/content.py`) ; l'adresse de réception est dans `devis.php`, exécuté côté serveur.
- `netlify.toml` ne sert qu'à la préversion gemetric.netlify.app.

## Redirections de l'ancien site WordPress (`static/.htaccess`)

| Ancienne adresse | Nouvelle |
|---|---|
| `/contactez-nous/` | `/contact.html` |
| `/mentions-legales/` | `/mentions-legales.html` |
| `/diagnostic-technique-global-nice.html` (retirée le 28/12/2026) | `/etat-descriptif-division-copropriete.html` |
| `/home/`, `/?p=…`, `/?page_id=…`, `/feed/` | `/` |
| `/wp-sitemap.xml`, `/page-sitemap.xml`, `/sitemap_index.xml` | `/sitemap.xml` |
| `/wp-admin/`, `/wp-content/…`, `/wp-login.php`, `/xmlrpc.php` | 410 (supprimé) |
| `geometre-nice.fr`, `www.*`, `http://` | `https://gemetric.fr` (même chemin) |
| `/page` ou `/page/` | `/page.html` ; `/index.html` → `/` |

## À valider avec le cabinet

- Prix et délais des FAQ (`build/chiffres.py`) : désactivés (`AFFICHER = False`), Damien ne veut aucun prix sur le site. Pour les réactiver un jour : `AFFICHER = True`, puis `ok=True` ligne par ligne après validation d’Adrien.
- Pages par commune (`build/communes.py`) : contraintes locales à relire par Adrien. Chaque page doit rester réellement différente des autres.

- Le cabinet ne réalise ni diagnostic technique global (DTG), ni DPE, ni suivi de chantier : ne jamais les lister comme prestations.
- « 14 ans de métier », « mesurées au centimètre », horaires lun.–ven. 8 h–18 h (présents seulement dans les données structurées : à aligner sur la fiche Google). Ne jamais mentionner Monaco dans les textes (choix du cabinet, photos autorisées sans légende nommant le lieu). Téléphone unique : portable 06 32 23 33 44 (celui de la fiche Google).
