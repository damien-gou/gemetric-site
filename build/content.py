# -*- coding: utf-8 -*-
# Contenu du site GE Metric. Les textes marqués VERBATIM sont repris mot pour mot du site gemetric.fr.

SITE = "https://gemetric.fr"
PHONE = "06 32 23 33 44"
PHONE_INTL = "+33632233344"
# Adresse e-mail : jamais écrite telle quelle dans les pages, les données structurées, llms.txt ou site.js (robots à spam).
# Seule la page mentions légales la donne, en toutes lettres (la loi impose de l'indiquer). devis.php l'utilise côté serveur.
EMAIL_LISIBLE = "contact [arobase] gemetric.fr"
ADDRESS = ("142 avenue de la Clua", "06100", "Nice")
# Horaires d’ouverture (confirmés par Damien le 15/12/2026, identiques à la fiche Google) : une seule source pour l’affichage et le JSON-LD.
HOURS_DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
HOURS_OPEN, HOURS_CLOSE = "08:00", "18:00"
HOURS = "Du lundi au vendredi, de 8 h à 18 h"
HOURS_SHORT = "Lun.–ven., 8 h–18 h"
LINKEDIN = "https://www.linkedin.com/in/adrien-arnal-1a89b749"
# Lien WhatsApp vers le portable du cabinet, avec un début de message prérempli.
WHATSAPP = f"https://wa.me/{PHONE_INTL.lstrip('+')}?text=Bonjour%2C%20je%20vous%20contacte%20depuis%20gemetric.fr%20au%20sujet%20de%20mon%20projet%20%3A%20"
# Repères sur Adrien affichés sur l’accueil (icône, titre, détail) : uniquement des faits repris de BIO.
PARCOURS = [
    ("diplome", "Diplômé de l’ESGT", "École Supérieure des Géomètres et Topographes"),
    ("serment", "Géomètre-expert assermenté", "Serment prêté auprès de l’Ordre des Géomètres-Experts"),
    ("cabinet", "Fondateur de GE Metric", "Cabinet indépendant à Nice, pour les particuliers et les professionnels"),
]

# VERBATIM
TAGLINE = "La précision au service de vos projets."
CABINET = ("Basé à Nice, GE Metric intervient à Nice et sur toute la Côte d’Azur dans les domaines de la topographie, "
           "de l’urbanisme, du foncier, de la copropriété et du relevé d’architecte. Chaque projet est conduit avec "
           "exigence, précision et discrétion, au service de la fiabilité des mesures et de la valeur du patrimoine.")
BIO = [
    "Diplômé de l’École Supérieure des Géomètres et Topographes (ESGT) en 2012, et après avoir travaillé au sein de plusieurs cabinets de géomètre, j’ai prêté serment auprès de l’Ordre des Géomètres-Experts en mars 2020. J’exerce depuis la profession de géomètre-expert avec rigueur et écoute dans chacune de mes missions.",
    "J’ai décidé de fonder le cabinet GE Metric en 2025 afin de proposer mes services aux particuliers et aux professionnels de la région.",
    "Attaché à une pratique indépendante, responsable et conforme aux exigences ordinales, GE Metric s’inscrit dans une démarche fondée sur la transparence, l’écoute et la pédagogie, afin de permettre à chaque client de comprendre pleinement les enjeux techniques, juridiques et réglementaires de son projet.",
]

# Les 4 pôles (VERBATIM pour nom + description)
PILLARS = [
    {"key": "foncier", "name": "Foncier",
     "desc": "Délimitation, bornage, servitudes, établissement de plans de propriété et de documents d’urbanisme. GE Metric garantit la <strong>sécurité juridique des limites</strong> et la <strong>fiabilité des documents fonciers</strong>, en conformité avec la réglementation et les exigences de l’<strong>Ordre des Géomètres-Experts</strong>.",
     "pages": ["bornage-terrain-nice", "division-parcellaire-nice", "servitude-droit-de-passage"]},
    {"key": "topographie", "name": "Topographie / Implantation",
     "desc": "Relevés topographiques, nivellements et implantations. GE Metric met en œuvre des <strong>outils de mesure de haute précision</strong> pour offrir des <strong>plans fiables et exploitables</strong>, adaptés à chaque <strong>phase du projet de construction</strong>.",
     "pages": ["plan-topographique-nice", "nivellement-nice", "implantation-construction"]},
    {"key": "copropriete", "name": "Copropriété / Volumétrie",
     "desc": "Élaboration et <strong>mise à jour des règlements de copropriété, états descriptifs de division</strong> et <strong>plans annexés</strong>. GE Metric accompagne les notaires, syndics, marchands de biens et promoteurs dans la création ou la réorganisation des immeubles en copropriété. Conformément à l’arrêt de la <strong>Cour de cassation (29 juin 2022, n° 20-18.136), le géomètre-expert est seul habilité à établir les plans de copropriété.</strong>",
     "pages": ["etat-descriptif-division-copropriete", "division-en-volumes"]},
    {"key": "releve", "name": "Relevé d’architecte / Acquisition 3D",
     "desc": "Relevés intérieurs, façades, coupes et nuage de point 3D. Le cabinet met la technologie au service du détail, produisant des restitutions architecturales précises pour la rénovation, la réhabilitation ou la valorisation patrimoniale.",
     "pages": ["releve-architecte-nice", "scan-3d-nuage-de-points"]},
]

# Boutons du formulaire de devis. pages : pages dont le lien « Demander un devis » (contact.html#page) coche ce bouton.
# solo : décoche les autres choix.
MISSIONS = [
    {"label": "Bornage", "pages": ["bornage-terrain-nice"]},
    {"label": "Division de terrain", "pages": ["division-parcellaire-nice"]},
    {"label": "Servitude", "pages": ["servitude-droit-de-passage"]},
    {"label": "Plan topographique", "pages": ["plan-topographique-nice"]},
    {"label": "Nivellement", "pages": ["nivellement-nice"]},
    {"label": "Implantation", "pages": ["implantation-construction"]},
    {"label": "Copropriété", "pages": ["etat-descriptif-division-copropriete", "division-en-volumes"]},
    {"label": "Relevé d’architecte", "pages": ["releve-architecte-nice"]},
    {"label": "Scan 3D", "pages": ["scan-3d-nuage-de-points"]},
    {"label": "Je ne sais pas encore", "pages": [], "solo": True},
]
DELAI_REPONSE = "Réponse en général sous 48 h ouvrées"  # même engagement que le message affiché après l’envoi
ECHEANCES = ["Dès que possible", "Dans le mois", "Dans les 3 mois", "Pas pressé"]

# ---------------------------------------------------------------------------
# Landing pages services
# ---------------------------------------------------------------------------
SERVICES = {}

SERVICES["bornage-terrain-nice"] = dict(
    pillar="foncier", plan="parcel", nav="Bornage de terrain",
    title="Bornage de terrain à Nice et sur la Côte d’Azur | Géomètre-Expert GE Metric",
    desc="Limite contestée, vente, clôture ou construction : faites borner votre terrain par un géomètre-expert à Nice. Procès-verbal de bornage opposable. Devis : 06 32 23 33 44.",
    eyebrow="Foncier · Bornage",
    h1="Fixez la limite de votre terrain <em>une fois pour toutes</em>",
    lede="Vous vendez, vous clôturez, vous construisez en limite ou votre voisin conteste la séparation : le bornage contradictoire fixe la limite de propriété de façon définitive. À Nice et sur la Côte d’Azur, GE Metric le réalise dans le respect des règles de l’Ordre des Géomètres-Experts.",
    answer_title="Le bornage en bref",
    answer="Le bornage est l’opération par laquelle un géomètre-expert fixe, avec l’accord des voisins, la limite séparative entre deux terrains et la matérialise par des bornes. Il se conclut par un procès-verbal signé des propriétaires, qui fait foi pour l’avenir.",
    answer_dl=[("Qui", "Un géomètre-expert inscrit à l’Ordre, seul habilité"),
               ("Texte", "Article 646 du Code civil"),
               ("Résultat", "Procès-verbal de bornage + bornes posées"),
               ("Frais", "Partagés entre voisins (art. 646)")],
    pains_title="Vous êtes dans l’une de ces situations ?",
    pains=[("Vente", "Vous vendez un terrain à bâtir", "L’acquéreur et le notaire veulent connaître la surface et les limites exactes. Pour un terrain à bâtir en lotissement, l’acte doit préciser si le descriptif résulte d’un bornage."),
           ("Clôture", "Vous voulez construire un mur ou une clôture", "Bâtir quelques centimètres chez le voisin expose à une démolition. Le bornage préalable sécurise l’implantation."),
           ("Litige", "Votre voisin conteste la limite", "Haie déplacée, mur ancien, borne disparue : le bornage contradictoire met tout le monde autour de la même table, sur le terrain."),
           ("Construction", "Vous construisez près de la limite", "Le PLU impose des reculs par rapport aux limites séparatives. Encore faut-il savoir précisément où elles passent."),
           ("Cadastre", "Le plan cadastral ne correspond pas au terrain", "Le cadastre est un document fiscal : il ne garantit ni les limites ni les surfaces. Seul le bornage a une valeur juridique."),
           ("Succession", "Vous héritez ou partagez un terrain", "Avant de partager ou de vendre, connaître les limites exactes évite les contestations entre héritiers et voisins.")],
    deliver_title="Ce que vous obtenez",
    deliverables=[("Un procès-verbal de bornage", "Signé par vous et vos voisins, il fixe la limite de façon définitive et s’impose aux propriétaires suivants."),
                  ("Des bornes posées sur le terrain", "La limite est matérialisée physiquement aux points d’angle convenus."),
                  ("Un plan de bornage coté", "Rattaché aux coordonnées, il permet de retrouver chaque point même si une borne disparaît."),
                  ("Un enregistrement par l’Ordre", "Le bornage est référencé dans la base foncière des géomètres-experts (Géofoncier), consultable par les professionnels.")],
    steps=[("Analyse des titres", "Actes de propriété, plans anciens, bornages voisins existants, cadastre : nous reconstituons l’historique des limites."),
           ("Convocation des voisins", "Chaque propriétaire riverain concerné est convoqué par écrit à une réunion sur place."),
           ("Réunion contradictoire", "Sur le terrain, nous présentons les éléments et recueillons l’accord des parties sur la limite."),
           ("Bornes et procès-verbal", "Pose des bornes, rédaction du procès-verbal signé par tous, remise du plan.")],
    legal=dict(label="Pourquoi un géomètre-expert", title="Seul le géomètre-expert peut fixer une limite de propriété",
               paras=["La loi n° 46-942 du 7 mai 1946 réserve aux géomètres-experts inscrits à l’Ordre les travaux qui fixent les limites des biens fonciers. Un bornage réalisé par un autre intervenant n’a pas de valeur juridique.",
                      "Si un voisin refuse le bornage amiable ou ne se présente pas, le géomètre-expert dresse un procès-verbal de carence. Le bornage peut alors être demandé devant le tribunal judiciaire, qui désigne un expert."]),
    faq=[("Le bornage est-il obligatoire pour vendre un terrain ?", "Pas dans tous les cas. Il est fortement recommandé pour tout terrain à bâtir, et l’acte de vente d’un terrain à bâtir situé dans un lotissement doit indiquer si le descriptif du terrain résulte d’un bornage. En pratique, acquéreurs et notaires le demandent de plus en plus souvent."),
         ("Qui paie le bornage ?", "L’article 646 du Code civil prévoit que le bornage se fait à frais communs entre voisins. Dans la pratique, le propriétaire qui en prend l’initiative règle souvent les honoraires, les parties restant libres de s’entendre autrement."),
         ("Combien coûte un bornage à Nice ?", "Le prix dépend de la localisation, du nombre de voisins à convoquer, de la configuration du terrain (pente, végétation, accessibilité) et des recherches documentaires nécessaires. GE Metric établit un devis détaillé pour chaque mission."),
         ("Combien de temps dure un bornage ?", "Il faut compter le temps de recherche des titres, le délai de convocation des voisins puis la réunion sur place. La durée dépend surtout de la disponibilité des riverains : nous vous donnons un calendrier dès le devis."),
         ("Que se passe-t-il si mon voisin refuse de signer ?", "Le géomètre-expert dresse un procès-verbal de carence ou de désaccord. Vous pouvez ensuite saisir le tribunal judiciaire pour obtenir un bornage judiciaire."),
         ("Le plan cadastral suffit-il à connaître mes limites ?", "Non. Le cadastre est un document fiscal, établi pour calculer l’impôt foncier. Ses limites et ses surfaces sont indicatives et ne peuvent pas être opposées à un voisin.")],
    related=["division-parcellaire-nice", "servitude-droit-de-passage", "implantation-construction"],
    cta_title="Une limite à fixer ou à vérifier ?",
    cta_text="Décrivez votre terrain et votre situation : nous vous rappelons pour cadrer la mission et vous adresser un devis.",
)

SERVICES["division-parcellaire-nice"] = dict(
    pillar="foncier", plan="division", nav="Division parcellaire",
    title="Division parcellaire à Nice : diviser son terrain pour vendre ou construire | GE Metric",
    desc="Vous voulez détacher un lot à bâtir de votre terrain à Nice ou sur la Côte d’Azur ? Étude de faisabilité PLU, plan de division, DMPC et bornage par un géomètre-expert.",
    eyebrow="Foncier · Division",
    h1="Détachez un terrain à bâtir de votre propriété, <em>sans mauvaise surprise</em>",
    lede="Vendre une partie de son jardin, créer un lot pour un enfant, préparer une promesse de vente : la division parcellaire passe par le PLU, une autorisation d’urbanisme et un document d’arpentage. GE Metric vous accompagne de l’étude de faisabilité jusqu’à la nouvelle parcelle cadastrale.",
    answer_title="La division en bref",
    answer="Diviser un terrain consiste à créer une ou plusieurs nouvelles parcelles. Le géomètre-expert vérifie la faisabilité au regard du PLU, établit le plan de division, borne les nouveaux lots et dresse le document modificatif du parcellaire cadastral (DMPC) qui crée les nouveaux numéros de parcelle.",
    answer_dl=[("Urbanisme", "Déclaration préalable ou permis d’aménager selon le projet"),
               ("Cadastre", "Document modificatif du parcellaire cadastral (DMPC)"),
               ("Limites", "Bornage des nouveaux lots"),
               ("Règles", "PLU métropolitain Nice Côte d’Azur ou PLU communal")],
    pains_title="Les questions qui bloquent un projet de division",
    pains=[("Faisabilité", "Mon terrain est-il divisible ?", "Emprise au sol, accès, réseaux, zone du PLU, risques : certains terrains ne peuvent pas accueillir une construction supplémentaire. Mieux vaut le savoir avant de signer une promesse."),
           ("Accès", "Comment desservir le lot détaché ?", "Sur les collines niçoises, l’accès conditionne souvent tout le projet : largeur, pente, servitude de passage à créer."),
           ("Autorisation", "Déclaration préalable ou permis d’aménager ?", "Le régime dépend du nombre de lots, de la création de voies ou d’espaces communs et du secteur. Certaines communes des Alpes-Maritimes soumettent aussi toute division à déclaration préalable."),
           ("Vente", "Le notaire attend un plan et une surface", "La promesse de vente doit désigner précisément le lot vendu. Le plan de division et le bornage apportent cette précision."),
           ("Constructibilité", "Quelle surface garder autour de ma maison ?", "Diviser peut rendre votre maison existante non conforme aux règles de recul ou d’emprise. L’étude préalable le vérifie."),
           ("Famille", "Je veux donner un terrain à un enfant", "Donation, partage ou indivision : la division prépare chacun de ces actes avec une désignation exacte.")],
    deliver_title="Ce que comprend la mission",
    deliverables=[("Étude de faisabilité", "Lecture du PLU, servitudes, accès, réseaux, risques : nous vérifions que la division tient la route avant d’engager les frais."),
                  ("Plan de division", "Proposition de découpage avec surfaces, accès et reculs, ajustable selon vos objectifs."),
                  ("Dossier d’urbanisme", "Plans nécessaires à la déclaration préalable ou au permis d’aménager."),
                  ("Bornage et DMPC", "Bornage des nouveaux lots et document modificatif du parcellaire cadastral pour créer les nouvelles parcelles.")],
    steps=[("Visite et faisabilité", "Analyse du terrain, des règles d’urbanisme et des contraintes d’accès."),
           ("Plan de division", "Découpage proposé, échange avec vous, et le cas échéant avec votre notaire ou l’acquéreur."),
           ("Autorisation d’urbanisme", "Constitution des plans pour la déclaration préalable ou le permis d’aménager."),
           ("Bornage et cadastre", "Bornage des lots, DMPC, transmission au notaire pour l’acte.")],
    legal=dict(label="Point de vigilance", title="La division engage le foncier et l’urbanisme en même temps",
               paras=["Une division mal préparée peut aboutir à un lot inconstructible, à un accès impossible ou à une maison existante devenue non conforme. L’étude préalable du géomètre-expert sert à éviter ces impasses.",
                      "Les plans de division et le bornage qui fixent les nouvelles limites relèvent de la compétence exclusive des géomètres-experts (loi du 7 mai 1946)."]),
    faq=[("Faut-il une autorisation pour diviser un terrain ?", "Une division en vue de construire constitue un lotissement au sens du Code de l’urbanisme. Elle relève en général d’une déclaration préalable, ou d’un permis d’aménager lorsque des voies ou espaces communs sont créés dans certains secteurs. Certaines communes imposent en outre une déclaration préalable pour toute division (article L115-3 du Code de l’urbanisme)."),
         ("Qu’est-ce que le DMPC ?", "Le document modificatif du parcellaire cadastral, établi par le géomètre, permet au service du cadastre de créer les nouvelles parcelles et leurs numéros. Le notaire en a besoin pour rédiger l’acte."),
         ("Combien coûte une division parcellaire ?", "Le coût dépend du nombre de lots, de la complexité du terrain, du dossier d’urbanisme et du bornage à réaliser. GE Metric détaille chaque poste dans son devis."),
         ("Combien de temps prend une division ?", "Il faut ajouter au travail du géomètre le délai d’instruction de l’autorisation d’urbanisme par la mairie. Nous établissons un calendrier réaliste dès l’étude de faisabilité."),
         ("Puis-je vendre avant d’avoir l’autorisation ?", "Une promesse de vente peut être signée sous condition suspensive d’obtention de l’autorisation. Le plan de division permet d’y désigner précisément le lot.")],
    related=["bornage-terrain-nice", "servitude-droit-de-passage", "plan-topographique-nice"],
    cta_title="Vous envisagez de diviser ?",
    cta_text="Envoyez-nous l’adresse du terrain : nous commençons par vérifier ce que le PLU permet.",
)

SERVICES["servitude-droit-de-passage"] = dict(
    pillar="foncier", plan="parcel", nav="Servitudes et droit de passage",
    title="Servitude de passage et terrain enclavé à Nice | Plan de servitude géomètre-expert",
    desc="Terrain enclavé, droit de passage contesté, réseaux traversant une propriété : GE Metric établit le plan d’assiette de la servitude pour votre notaire à Nice et sur la Côte d’Azur.",
    eyebrow="Foncier · Servitudes",
    h1="Un passage, un réseau, une vue : <em>définissez la servitude</em> avant qu’elle ne divise",
    lede="Terrain enclavé, chemin utilisé depuis des années sans acte, canalisation qui traverse le jardin du voisin : une servitude mal décrite finit souvent en conflit. GE Metric relève les lieux et établit le plan d’assiette qui permettra au notaire de rédiger un acte clair.",
    answer_title="La servitude en bref",
    answer="Une servitude est une charge imposée à un terrain au profit d’un autre (passage, canalisation, vue, écoulement des eaux). Le géomètre-expert en définit l’emprise exacte, l’assiette, sur un plan coté qui est annexé à l’acte notarié.",
    answer_dl=[("Enclave", "Article 682 du Code civil"),
               ("Document", "Plan d’assiette de servitude, coté"),
               ("Acte", "Rédigé et publié par le notaire"),
               ("Utilité", "Vente, division, litige de voisinage")],
    pains_title="Les situations les plus fréquentes",
    pains=[("Enclave", "Mon terrain n’a pas d’accès à la voie publique", "Le propriétaire d’un terrain enclavé peut réclamer un passage sur le fonds voisin. Encore faut-il en définir le tracé et la largeur."),
           ("Usage", "On passe chez le voisin depuis toujours, sans acte", "Une tolérance n’est pas un droit. Au moment d’une vente, l’absence d’acte peut bloquer la transaction."),
           ("Division", "Le lot que je détache doit être desservi", "Créer un lot en second rang impose souvent de créer une servitude de passage et de réseaux."),
           ("Réseaux", "Une canalisation traverse ma propriété", "Eau, assainissement, électricité : le tracé et la bande de servitude doivent être localisés pour construire sans risque."),
           ("Litige", "La largeur du passage est contestée", "Véhicules, portail, stationnement : un plan coté met fin aux interprétations."),
           ("Vente", "Le notaire demande un plan de servitude", "Pour publier la servitude au service de la publicité foncière, l’acte doit désigner précisément son assiette.")],
    deliver_title="Ce que vous obtenez",
    deliverables=[("Un relevé des lieux", "Chemin, portail, clôtures, réseaux visibles, pentes : l’existant est mesuré avec précision."),
                  ("Un plan d’assiette coté", "Tracé, largeur et surface de la servitude, rattachés aux limites de propriété."),
                  ("Un document prêt pour le notaire", "Le plan est conçu pour être annexé à l’acte constitutif de servitude."),
                  ("Un bornage si nécessaire", "Lorsque les limites elles-mêmes sont incertaines, nous les fixons dans la même mission.")],
    steps=[("Analyse des titres", "Actes existants, servitudes déjà publiées, plans anciens."),
           ("Relevé sur place", "Mesure de l’existant et des contraintes d’accès."),
           ("Proposition de tracé", "Plan d’assiette soumis aux propriétaires concernés."),
           ("Plan définitif", "Transmission au notaire pour l’acte et sa publication.")],
    legal=dict(label="Ce que dit le Code civil", title="Le terrain enclavé a droit à un passage",
               paras=["L’article 682 du Code civil permet au propriétaire d’un fonds enclavé, sans issue ou avec une issue insuffisante sur la voie publique, de réclamer un passage sur les fonds voisins, moyennant une indemnité proportionnée au dommage causé.",
                      "Le tracé et la largeur se discutent. Un plan établi par un géomètre-expert donne une base objective à cette discussion, à l’amiable comme devant le juge."]),
    faq=[("Comment prouver un droit de passage ?", "Un droit de passage conventionnel se prouve par un titre, en général un acte notarié. En cas d’enclave, le droit découle de la loi (art. 682 du Code civil) mais son assiette doit être fixée par accord ou par le juge."),
         ("Le géomètre peut-il créer la servitude ?", "Le géomètre-expert définit et représente l’assiette de la servitude. L’acte qui la crée est rédigé par le notaire et publié au service de la publicité foncière."),
         ("Quelle largeur pour un passage ?", "Elle dépend de l’usage prévu (piéton, véhicules, engins de chantier) et de la configuration des lieux. Le plan coté fixe la largeur retenue par les parties."),
         ("Une servitude peut-elle être déplacée ?", "Oui, sous conditions, notamment lorsque le propriétaire du terrain grevé propose un tracé aussi commode. Un nouveau plan d’assiette est alors nécessaire.")],
    related=["bornage-terrain-nice", "division-parcellaire-nice", "plan-topographique-nice"],
    cta_title="Un passage à définir ou à régulariser ?",
    cta_text="Indiquez l’adresse et la situation : nous vous disons quels documents réunir et comment procéder.",
)

SERVICES["plan-topographique-nice"] = dict(
    pillar="topographie", plan="topo", nav="Plan topographique",
    title="Plan topographique à Nice pour permis de construire et architecte | GE Metric",
    desc="Terrain en pente, permis de construire, piscine, extension : obtenez un plan topographique précis et exploitable par votre architecte à Nice et sur la Côte d’Azur. Livraison DWG et PDF.",
    eyebrow="Topographie · Relevé",
    h1="Le plan topographique qui fait <em>avancer votre permis de construire</em>",
    lede="Sur les terrains en restanques et en pente de la Côte d’Azur, l’architecte ne peut pas concevoir sans connaître précisément les niveaux, les arbres, les murs et les réseaux. GE Metric livre un plan topographique fiable, directement exploitable en conception.",
    answer_title="Le plan topographique en bref",
    answer="Le plan topographique représente le terrain tel qu’il existe : altitudes, courbes de niveau, murs, talus, bâtiments, arbres, réseaux visibles et limites apparentes. Il sert de base au plan de masse et aux coupes du permis de construire.",
    answer_dl=[("Pour qui", "Particuliers, architectes, promoteurs, bureaux d’études"),
               ("Livrables", "Plan DWG et PDF, altitudes rattachées"),
               ("Usage", "Permis de construire, piscine, extension, VRD"),
               ("Terrain", "Pentes, restanques, accès difficiles")],
    pains_title="Pourquoi votre projet a besoin d’un relevé topographique",
    pains=[("Permis", "Votre architecte vous le demande", "Le plan de masse et le plan en coupe du terrain du dossier de permis de construire s’appuient sur un relevé fiable de l’existant."),
           ("Hauteur", "La hauteur de votre construction est mesurée depuis le terrain naturel", "Une erreur de niveau peut faire dépasser la hauteur autorisée par le PLU, et exposer le permis à un recours."),
           ("Pente", "Votre terrain est en restanques", "Murs de soutènement, talus, accès : sur les collines niçoises, les volumes de terrassement se jouent au relevé."),
           ("Piscine", "Vous projetez une piscine ou une extension", "Implantation, reculs, terrassements, évacuation des eaux : le plan topographique permet de dimensionner juste."),
           ("Études", "Le bureau d’études a besoin de données fiables", "VRD, assainissement, structure : chaque intervenant travaille sur la même base."),
           ("Achat", "Vous achetez un terrain et voulez savoir ce qu’il permet", "Le relevé révèle les contraintes réelles avant de vous engager.")],
    deliver_title="Ce que contient le plan",
    deliverables=[("Altimétrie complète", "Points cotés, courbes de niveau, rattachement altimétrique."),
                  ("Planimétrie", "Bâtiments, murs, clôtures, talus, escaliers, accès, arbres avec leur emprise."),
                  ("Réseaux visibles", "Regards, coffrets, avaloirs, poteaux et éléments de surface."),
                  ("Fichiers exploitables", "DWG pour l’architecte et PDF à l’échelle pour le dossier.")],
    steps=[("Cadrage", "Périmètre, niveau de détail et format attendus par votre architecte."),
           ("Relevé terrain", "Mesures sur site avec des instruments de haute précision."),
           ("Restitution", "Dessin du plan, contrôle, calcul des altitudes."),
           ("Livraison", "Envoi des fichiers DWG et PDF, échange avec l’architecte si besoin.")],
    legal=dict(label="Conseil", title="Relevé topographique et bornage : deux documents différents",
               paras=["Le plan topographique décrit le terrain et ses limites apparentes (murs, clôtures). Il ne fixe pas la limite juridique de propriété.",
                      "Si votre projet s’approche des limites séparatives, associez-le à un bornage : vous saurez exactement où commencent les reculs imposés par le PLU."]),
    faq=[("Le plan topographique est-il obligatoire pour un permis de construire ?", "Il n’est pas listé comme pièce obligatoire, mais le plan de masse et le plan en coupe du terrain doivent représenter fidèlement le terrain. En pratique, la plupart des architectes l’exigent, surtout sur un terrain en pente."),
         ("Quelle est la différence avec un bornage ?", "Le plan topographique décrit ce qui existe sur le terrain. Le bornage fixe juridiquement la limite avec les voisins. Les deux sont souvent réalisés ensemble."),
         ("Sous quel format le plan est-il livré ?", "En DWG, directement exploitable par les logiciels de l’architecte, et en PDF à l’échelle. D’autres formats peuvent être fournis sur demande."),
         ("Combien coûte un relevé topographique ?", "Le prix dépend de la surface, de la densité de détails, de la végétation et de l’accessibilité du terrain. GE Metric établit un devis au cas par cas.")],
    related=["implantation-construction", "bornage-terrain-nice", "scan-3d-nuage-de-points"],
    cta_title="Votre architecte attend le relevé ?",
    cta_text="Transmettez-nous l’adresse et le périmètre à relever : nous calons le format avec votre architecte.",
)

SERVICES["implantation-construction"] = dict(
    pillar="topographie", plan="implant", nav="Implantation de construction",
    title="Implantation de construction à Nice | Géomètre GE Metric",
    desc="Implantez votre maison, piscine ou immeuble exactement là où le permis l’autorise. Vérification du plan de masse, piquetage et repères de niveau par un géomètre-expert à Nice.",
    eyebrow="Topographie · Implantation",
    h1="Construisez <em>exactement</em> là où le permis l’autorise",
    lede="Quelques dizaines de centimètres de décalage suffisent pour sortir des reculs autorisés ou dépasser une hauteur. L’implantation par un géomètre-expert positionne votre construction conformément au permis, avant que le béton ne soit coulé.",
    answer_title="L’implantation en bref",
    answer="L’implantation consiste à reporter sur le terrain la position exacte d’un futur ouvrage (angles du bâtiment, axes, niveaux) à partir des plans du permis de construire. Le géomètre matérialise ces points pour l’entreprise de gros œuvre avant le terrassement.",
    answer_dl=[("Pour qui", "Maîtres d’ouvrage, constructeurs, entreprises de gros œuvre"),
               ("Moment", "Avant terrassement"),
               ("Objet", "Positions et niveaux de l’ouvrage projeté"),
               ("Enjeu", "Conformité au permis de construire")],
    pains_title="Ce que l’implantation vous évite",
    pains=[("Recul", "Une construction trop proche de la limite", "Le non-respect des reculs du PLU peut conduire à un refus de conformité, voire à un contentieux avec le voisin."),
           ("Hauteur", "Un dépassement de hauteur", "Le niveau du plancher fixé au départ conditionne la hauteur finale du bâtiment."),
           ("Conformité", "Un blocage à la déclaration d’achèvement", "La mairie peut contester la conformité des travaux déclarés achevés."),
           ("Coût", "Des reprises de gros œuvre", "Corriger une erreur d’implantation après coulage des fondations coûte bien plus cher que la mesure initiale."),
           ("Coordination", "Des corps d’état qui ne s’alignent pas", "Axes, niveaux, réservations : chaque entreprise travaille sur les mêmes repères."),
           ("Piscine", "Un bassin mal positionné", "Reculs, local technique, plages : l’implantation se vérifie avant de creuser.")],
    deliver_title="Ce que comprend la mission",
    deliverables=[("Vérification des plans", "Contrôle de cohérence du plan de masse avec le terrain réel et les limites."),
                  ("Piquetage de l’ouvrage", "Matérialisation des angles, axes et repères de niveau sur le terrain."),
                  ("Compte rendu", "Document attestant les positions implantées, utile en cas de contestation.")],
    steps=[("Analyse du permis", "Plans de masse, reculs, cotes de niveau autorisées."),
           ("Repères de référence", "Mise en place de points stables autour du chantier."),
           ("Implantation", "Piquetage de l’ouvrage avant terrassement."),
           ("Remise", "Points et repères transmis à l’entreprise de gros œuvre.")],
    legal=dict(label="Conseil", title="Commencez par connaître vos limites",
               paras=["L’implantation se calcule à partir des limites de propriété. Si elles n’ont jamais été bornées, les reculs mesurés depuis une clôture ou un mur ancien peuvent être faux.",
                      "Lorsque la construction est proche d’une limite, GE Metric recommande un bornage préalable : c’est la base la plus sûre pour une implantation conforme."]),
    faq=[("Quand faire appel au géomètre pour l’implantation ?", "Avant le début du terrassement, une fois le permis de construire obtenu et purgé des recours. Contactez-nous dès que le planning de chantier est connu."),
         ("L’entreprise de maçonnerie peut-elle implanter elle-même ?", "Elle le peut techniquement, mais l’implantation par un géomètre apporte une mesure indépendante et rattachée aux limites, qui protège le maître d’ouvrage en cas d’écart."),
         ("Faut-il borner le terrain avant d’implanter ?", "Lorsque la construction est proche d’une limite, c’est recommandé : les reculs se mesurent depuis la limite réelle, pas depuis une clôture ou un mur ancien."),
         ("Intervenez-vous pour les promoteurs et constructeurs ?", "Oui. GE Metric intervient pour les particuliers comme pour les professionnels de la construction à Nice et sur toute la Côte d’Azur.")],
    related=["plan-topographique-nice", "bornage-terrain-nice", "division-en-volumes"],
    cta_title="Votre chantier démarre bientôt ?",
    cta_text="Envoyez-nous le plan de masse et la date prévisionnelle de terrassement.",
)

SERVICES["etat-descriptif-division-copropriete"] = dict(
    pillar="copropriete", plan="copro", nav="EDD et règlement de copropriété",
    title="État descriptif de division et modificatif de copropriété à Nice | Géomètre-Expert",
    desc="Création de lots, vente de combles ou de parties communes, réunion d’appartements, calcul des tantièmes : GE Metric établit EDD, modificatifs et plans de copropriété à Nice et sur la Côte d’Azur.",
    eyebrow="Copropriété · EDD",
    h1="Mettez votre copropriété en règle <em>avant</em> la vente ou les travaux",
    lede="Vente de combles ou d’un couloir commun, réunion de deux appartements, transformation d’un local, mise en copropriété d’un immeuble : chaque changement impose de mettre à jour l’état descriptif de division et ses plans. Depuis 2022, la Cour de cassation réserve ces plans au géomètre-expert.",
    answer_title="L’EDD en bref",
    answer="L’état descriptif de division (EDD) identifie chaque lot d’une copropriété : sa situation, sa consistance et sa quote-part de parties communes (tantièmes). Il est accompagné de plans annexés. Toute création, division ou réunion de lots impose un modificatif.",
    answer_dl=[("Pour qui", "Notaires, syndics, marchands de biens, promoteurs, copropriétaires"),
               ("Documents", "EDD, modificatif, plans annexés, tantièmes"),
               ("Jurisprudence", "Cass. 1re civ., 29 juin 2022, n° 20-18.136"),
               ("Validation", "Vote en assemblée générale selon les cas")],
    pains_title="Les opérations qui imposent de modifier l’EDD",
    pains=[("Combles", "Vendre des combles ou un couloir commun", "Une partie commune cédée à un copropriétaire devient un lot ou s’ajoute à un lot existant : nouvelle désignation, nouveaux tantièmes."),
           ("Réunion", "Réunir deux appartements", "Deux lots réunis ou un lot divisé imposent un modificatif pour que le notaire puisse instrumenter."),
           ("Création", "Mettre un immeuble en copropriété", "Un immeuble détenu par un seul propriétaire, vendu par lots, doit être doté d’un EDD et d’un règlement de copropriété."),
           ("Marchand de biens", "Découper un immeuble pour le revendre", "La division en lots et la répartition des charges conditionnent la commercialisation."),
           ("Tantièmes", "Les charges ne correspondent plus à la réalité", "Après des travaux ou des annexions successives, la répartition des tantièmes doit parfois être recalculée."),
           ("Vente bloquée", "Le notaire relève une incohérence", "Lot qui ne correspond pas aux lieux, plan absent ou erroné : la vente attend une mise à jour.")],
    deliver_title="Ce que GE Metric établit",
    deliverables=[("Relevé des lots concernés", "Mesure des lots et des parties communes touchées par l’opération."),
                  ("État descriptif de division ou modificatif", "Désignation des lots, consistance, situation, quotes-parts."),
                  ("Plans annexés", "Plans par niveau identifiant chaque lot, opposables aux copropriétaires successifs."),
                  ("Calcul des tantièmes", "Quotes-parts de parties communes et, si besoin, des charges.")],
    steps=[("Analyse documentaire", "Règlement de copropriété, EDD et modificatifs existants, titres."),
           ("Relevé sur place", "Mesure des lots et parties communes concernés."),
           ("Projet de modificatif", "Nouvelle désignation, tantièmes et plans, transmis au syndic et au notaire."),
           ("Assemblée et acte", "Documents prêts pour le vote en AG puis la publication par le notaire.")],
    legal=dict(label="Ce qu’a jugé la Cour de cassation", title="Les plans de copropriété relèvent du seul géomètre-expert",
               paras=["Dans un arrêt du 29 juin 2022 (n° 20-18.136), la Cour de cassation a jugé que les plans annexés aux actes de copropriété, qui délimitent les droits fonciers des copropriétaires, relèvent de la compétence exclusive des géomètres-experts.",
                      "Des plans établis par un autre intervenant sont irréguliers et ne peuvent pas être opposés aux copropriétaires successifs. Faire appel à un géomètre-expert protège la validité de l’opération."]),
    faq=[("Quand faut-il un modificatif de l’état descriptif de division ?", "Dès qu’un lot est créé, divisé, réuni à un autre, ou qu’une partie commune est cédée ou transformée en partie privative. Le notaire ne peut pas publier l’acte sans désignation à jour."),
         ("Qui décide de la vente d’une partie commune ?", "L’assemblée générale des copropriétaires, à la majorité prévue par la loi du 10 juillet 1965. Le modificatif et ses plans sont généralement présentés lors de ce vote."),
         ("Comment sont calculés les tantièmes ?", "La quote-part de parties communes de chaque lot est proportionnelle à sa valeur relative, qui résulte de sa consistance, de sa superficie et de sa situation (article 5 de la loi du 10 juillet 1965)."),
         ("Travaillez-vous avec les notaires et syndics ?", "Oui. GE Metric accompagne les notaires, syndics, marchands de biens et promoteurs, et échange directement avec eux pour fournir des documents conformes à leurs attentes."),
         ("Intervenez-vous en dehors de Nice ?", "Oui : la zone d’activité principale de GE Metric couvre Nice et toute la Côte d’Azur. Contactez-nous pour examiner votre projet.")],
    related=["division-en-volumes", "releve-architecte-nice", "bornage-terrain-nice"],
    cta_title="Une vente ou une réunion de lots en préparation ?",
    cta_text="Indiquez l’adresse de l’immeuble et l’opération envisagée : nous vous disons quels documents réunir.",
)

SERVICES["division-en-volumes"] = dict(
    pillar="copropriete", plan="volumes", nav="Division en volumes",
    title="Division en volumes : ensembles immobiliers complexes à Nice | Géomètre-Expert",
    desc="Parking public sous des logements, commerces et bureaux superposés, ouvrage sur domaine public : GE Metric établit l’état descriptif de division en volumes de vos opérations complexes.",
    eyebrow="Volumétrie",
    h1="Superposez des propriétés différentes <em>dans un même ensemble</em>",
    lede="Parking public sous une résidence, commerces sous des logements sociaux, équipement sur dalle : quand la copropriété ne convient pas, la division en volumes découpe la propriété en trois dimensions. GE Metric établit l’état descriptif de division en volumes et ses plans.",
    answer_title="La division en volumes en bref",
    answer="La division en volumes découpe un ensemble immobilier en volumes de propriété définis en plan et en altitude, indépendants les uns des autres. Elle évite d’imposer une copropriété unique à des propriétaires aux usages très différents, souvent publics et privés.",
    answer_dl=[("Pour qui", "Promoteurs, collectivités, bailleurs, notaires"),
               ("Document", "État descriptif de division en volumes (EDDV)"),
               ("Définition", "Emprises en plan + cotes d’altitude"),
               ("Usage", "Ensembles mixtes, dalles, ouvrages publics")],
    pains_title="Quand envisager une division en volumes",
    pains=[("Mixité", "Logements, commerces et parking public", "Des propriétaires aux règles de gestion incompatibles ne peuvent pas cohabiter dans une copropriété unique."),
           ("Public / privé", "Un ouvrage public sous ou sur un bâtiment privé", "La domanialité publique est incompatible avec le régime de la copropriété."),
           ("Phasage", "Une opération livrée en plusieurs tranches", "Chaque volume peut être vendu, construit et géré indépendamment."),
           ("Restructuration", "Un ensemble existant à réorganiser", "La division en volumes peut clarifier une situation devenue ingérable en copropriété.")],
    deliver_title="Ce que GE Metric établit",
    deliverables=[("Analyse du programme", "Usages, propriétaires futurs, ouvrages communs, servitudes réciproques."),
                  ("État descriptif de division en volumes", "Désignation de chaque volume, emprises et cotes altimétriques."),
                  ("Plans et coupes", "Représentation de chaque volume en plan par niveau et en coupe."),
                  ("Coordination", "Échanges avec le notaire, l’architecte et le promoteur.")],
    steps=[("Programme", "Compréhension du projet et des futurs propriétaires."),
           ("Découpage", "Définition des volumes et des servitudes entre eux."),
           ("Plans", "Plans par niveau, coupes, tableau des volumes."),
           ("Acte", "Transmission au notaire pour l’acte et le cahier des charges.")],
    legal=dict(label="Conseil", title="Une solution sur mesure, à préparer tôt",
               paras=["La division en volumes se conçoit idéalement en phase de conception, en lien avec l’architecte, pour que les limites des volumes suivent la structure du bâtiment.",
                      "Elle s’accompagne de servitudes réciproques (appui, passage, réseaux) et d’un cahier des charges organisant la gestion des éléments communs."]),
    faq=[("Quelle différence entre copropriété et division en volumes ?", "La copropriété répartit des lots comprenant une partie privative et une quote-part de parties communes. La division en volumes crée des propriétés distinctes, sans parties communes, liées par des servitudes."),
         ("Quand est-elle obligatoire ?", "Elle n’est pas imposée par un texte général, mais elle devient la solution adaptée dès qu’un ouvrage public est intégré à un ensemble privé ou que les usages sont trop différents pour une copropriété."),
         ("À quel moment intervenir ?", "Le plus tôt possible, idéalement pendant la conception du projet, afin que le découpage soit cohérent avec la structure.")],
    related=["etat-descriptif-division-copropriete", "scan-3d-nuage-de-points", "implantation-construction"],
    cta_title="Un ensemble immobilier complexe en projet ?",
    cta_text="Partagez le programme et les plans de l’architecte : nous étudions le découpage le plus adapté.",
)

SERVICES["releve-architecte-nice"] = dict(
    pillar="releve", plan="releve", nav="Relevé d’architecte",
    title="Relevé d’architecte à Nice : plans, façades et coupes de l’existant | GE Metric",
    desc="Rénovation, réhabilitation, extension ou permis de construire : GE Metric réalise les plans de l’existant (intérieurs, façades, coupes) à Nice et sur la Côte d’Azur. Livraison DWG et PDF.",
    eyebrow="Relevé d’architecte",
    h1="Des plans de l’existant <em>fiables</em> pour rénover sans surprise",
    lede="Appartement haussmannien, villa des années 30, immeuble à réhabiliter : les plans d’origine sont souvent absents ou faux. GE Metric relève intérieurs, façades et coupes pour que l’architecte et les entreprises travaillent sur des cotes réelles.",
    answer_title="Le relevé d’architecte en bref",
    answer="Le relevé d’architecte produit les plans de l’existant d’un bâtiment : plans de niveaux, façades, coupes, avec les épaisseurs de murs, hauteurs sous plafond, ouvertures et niveaux. Il sert de base aux projets de rénovation, de réhabilitation et aux dossiers d’urbanisme.",
    answer_dl=[("Pour qui", "Architectes, architectes d’intérieur, propriétaires, investisseurs"),
               ("Livrables", "Plans, façades, coupes en DWG et PDF"),
               ("Option", "Nuage de points 3D, maquette"),
               ("Usage", "Rénovation, extension, permis, valorisation")],
    pains_title="Quand le relevé fait la différence",
    pains=[("Rénovation", "Vous rénovez un appartement ou une villa", "Cuisines, menuiseries, cloisons : les métrés d’entreprise ne suffisent pas pour concevoir et chiffrer juste."),
           ("Permis", "Votre projet nécessite un permis ou une déclaration", "Façades, coupes et plans de l’existant sont attendus dans le dossier."),
           ("Investissement", "Vous achetez un bien à transformer", "Connaître précisément les surfaces et les volumes avant d’acheter évite les mauvaises surprises."),
           ("Patrimoine", "Le bâtiment a une valeur patrimoniale", "Modénatures, voûtes, façades ornées : le relevé documente l’existant avant intervention.")],
    deliver_title="Ce que vous recevez",
    deliverables=[("Plans de niveaux", "Cloisons, épaisseurs, ouvertures, hauteurs sous plafond, équipements fixes."),
                  ("Façades", "Ouvertures, modénatures, matériaux apparents, altitudes."),
                  ("Coupes", "Niveaux de planchers, hauteurs, toitures."),
                  ("Fichiers de travail", "DWG structurés par calques et PDF à l’échelle.")],
    steps=[("Cadrage", "Niveau de détail et livrables attendus par l’architecte."),
           ("Relevé sur site", "Mesures intérieures et extérieures, scan 3D si pertinent."),
           ("Dessin", "Restitution et contrôle de cohérence des plans."),
           ("Livraison", "Envoi des fichiers et échange avec l’équipe de conception.")],
    legal=dict(label="Pour les copropriétés", title="Relevé et plans de copropriété, une seule intervention",
               paras=["Si votre projet modifie un lot de copropriété (réunion, annexion d’une partie commune), le relevé peut servir de base au modificatif de l’état descriptif de division.",
                      "GE Metric étant géomètre-expert, les deux missions peuvent être menées ensemble, avec des plans directement exploitables par le notaire."]),
    faq=[("Quelle différence entre un relevé d’architecte et un diagnostic de surface ?", "Le relevé d’architecte produit des plans complets et cotés du bâtiment, utilisables pour concevoir un projet. Un diagnostic de surface ne fournit qu’une surface chiffrée."),
         ("Livrez-vous des maquettes 3D ?", "Le cabinet réalise des acquisitions 3D par nuage de points, qui peuvent servir de base à une modélisation 3D selon vos besoins."),
         ("Combien de temps faut-il ?", "Le délai dépend de la surface et du niveau de détail demandé. Nous l’indiquons dans le devis, après échange sur le périmètre.")],
    related=["scan-3d-nuage-de-points", "etat-descriptif-division-copropriete", "plan-topographique-nice"],
    cta_title="Un projet de rénovation à préparer ?",
    cta_text="Indiquez le type de bien, sa surface et les plans attendus par votre architecte.",
)

SERVICES["scan-3d-nuage-de-points"] = dict(
    pillar="releve", plan="scan", nav="Scan 3D et nuage de points",
    title="Scan 3D et nuage de points à Nice : acquisition 3D de bâtiments | GE Metric",
    desc="Façades complexes, bâtiments patrimoniaux, sites industriels : GE Metric réalise l’acquisition 3D par nuage de points pour vos projets de rénovation, réhabilitation et modélisation à Nice et sur la Côte d’Azur.",
    eyebrow="Acquisition 3D",
    h1="Le bâtiment entier en 3D, <em>mesurable depuis votre bureau</em>",
    lede="Quand l’existant est complexe, un relevé point par point ne suffit plus. L’acquisition 3D enregistre des millions de points en quelques heures sur site : façades ornées, charpentes, locaux techniques, tout devient mesurable depuis le bureau.",
    answer_title="Le nuage de points en bref",
    answer="Un nuage de points est un ensemble de millions de mesures 3D qui reproduit fidèlement la géométrie d’un bâtiment ou d’un site. Il permet d’extraire plans, coupes et façades, ou de servir de base à une modélisation 3D.",
    answer_dl=[("Pour qui", "Architectes, bureaux d’études, industriels, maîtres d’ouvrage"),
               ("Livrables", "Nuage de points, plans, coupes, façades"),
               ("Atout", "Exhaustivité, temps sur site réduit"),
               ("Usage", "Rénovation, réhabilitation, patrimoine, modélisation")],
    pains_title="Quand choisir l’acquisition 3D",
    pains=[("Complexité", "Façades ornées, voûtes, charpentes", "La géométrie est trop riche pour être relevée à la main de façon fiable."),
           ("Accès", "Locaux difficiles d’accès ou en activité", "Le temps passé sur site est réduit, les mesures se prennent ensuite au bureau."),
           ("Exhaustivité", "Vous ne savez pas encore ce dont vous aurez besoin", "Tout est enregistré : une cote oubliée se retrouve dans le nuage, sans retour sur site."),
           ("Modélisation", "Votre équipe travaille en 3D", "Le nuage de points sert de référence fiable pour modéliser l’existant.")],
    deliver_title="Ce que vous recevez",
    deliverables=[("Nuage de points", "Assemblé, nettoyé, géoréférencé si nécessaire, dans un format standard."),
                  ("Plans et coupes extraits", "Plans de niveaux, coupes et façades dessinés à partir du nuage."),
                  ("Visualisation", "Accès aux données pour toute l’équipe de projet."),
                  ("Base de modélisation", "Données prêtes pour une modélisation 3D de l’existant.")],
    steps=[("Cadrage", "Périmètre, précision attendue et livrables."),
           ("Acquisition", "Scan 3D sur site, complété par des mesures topographiques."),
           ("Traitement", "Assemblage, contrôle et nettoyage du nuage."),
           ("Livraison", "Nuage de points et plans extraits selon le besoin.")],
    legal=dict(label="Conseil", title="Combinez 3D et topographie",
               paras=["Pour un projet qui touche à la fois au bâtiment et au terrain, l’acquisition 3D peut être rattachée au relevé topographique et aux limites de propriété.",
                      "Toute l’équipe de projet travaille alors dans un même système de référence."]),
    faq=[("Quels formats de nuage de points livrez-vous ?", "Les formats standards du marché, compatibles avec les principaux logiciels de CAO et de modélisation. Précisez vos logiciels lors de la demande de devis."),
         ("Le scan 3D remplace-t-il le relevé classique ?", "Il le complète. Pour un appartement simple, un relevé classique suffit souvent. Pour un bâtiment complexe ou patrimonial, l’acquisition 3D est plus fiable et plus complète."),
         ("Pouvez-vous fournir les plans en plus du nuage ?", "Oui, plans, coupes et façades peuvent être extraits et dessinés à partir du nuage de points.")],
    related=["releve-architecte-nice", "plan-topographique-nice", "division-en-volumes"],
    cta_title="Un bâtiment complexe à relever ?",
    cta_text="Décrivez le bâtiment et l’usage prévu des données : nous proposons la méthode la plus adaptée.",
)

# ---------------------------------------------------------------------------
# Accueil : routeur par problème
# ---------------------------------------------------------------------------
HOME_ROUTER = [
    ("bornage-terrain-nice", "Je veux connaître ou fixer les limites de mon terrain", "Vente, clôture, litige avec un voisin"),
    ("division-parcellaire-nice", "Je veux diviser mon terrain pour vendre un lot", "Faisabilité PLU, plan de division, cadastre"),
    ("plan-topographique-nice", "Mon architecte me demande un plan topographique", "Permis de construire, terrain en pente"),
    ("implantation-construction", "Mon chantier démarre et je dois implanter", "Conformité au permis, niveaux, reculs"),
    ("etat-descriptif-division-copropriete", "Je vends des combles ou je réunis deux lots", "Modificatif de l’EDD, tantièmes, plans"),
    ("servitude-droit-de-passage", "Mon terrain est enclavé ou le passage est contesté", "Plan d’assiette de servitude"),
    ("releve-architecte-nice", "Je rénove et je n’ai pas de plans fiables", "Plans, façades, coupes de l’existant"),
    ("scan-3d-nuage-de-points", "Le bâtiment est complexe ou patrimonial", "Nuage de points, acquisition 3D"),
]

# Textes officiels cités dans les FAQ et les encadrés juridiques : [[clé|texte]] y mène, dans un nouvel onglet.
# Chaque page a été ouverte et relue le 28/12/2026. N’ajouter une source qu’après avoir vérifié qu’elle dit bien ce que le site affirme.
SOURCES = {
    "loi-1946": "https://www.legifrance.gouv.fr/loda/id/JORFTEXT000000874428",
    "cass-2022": "https://www.legifrance.gouv.fr/juri/id/JURITEXT000046013475",
    "loi-1965": "https://www.legifrance.gouv.fr/loda/id/JORFTEXT000000880200",
    "loi-1965-art-5": "https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000039313521",
    "loi-1965-art-11": "https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000039280650",
    "loi-1965-art-24": "https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000051749514",
    "loi-1965-art-25": "https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000051749507",
    "loi-1965-art-26": "https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000050623612",
    "decret-1955-71-1": "https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000026846323",
    "decret-1955-71-3": "https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000026846339",
    "decret-1955-71-4": "https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000026846341",
    "decret-1955-71-6": "https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000026846345",
    "decret-1955-71-9": "https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000044929526",
    "sp-tantiemes": "https://www.service-public.gouv.fr/particuliers/vosdroits/F35451",
    "sp-reglement-copie": "https://www.service-public.gouv.fr/particuliers/vosdroits/F2127",
    "cciv-646": "https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000006429902",
    "cciv-682": "https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000006430276",
    "cciv-701": "https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000006430477",
    "urba-l115-3": "https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000031210395",
    "urba-l115-4": "https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000031210397",
    "urba-l121-13": "https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000033746340",
    "patrimoine-l621-30": "https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000032860394",
    "sp-bornage": "https://www.service-public.gouv.fr/particuliers/vosdroits/F3037",
    "sp-debroussaillement": "https://www.service-public.gouv.fr/particuliers/vosdroits/F33298",
}

# Documents à préparer avant un devis (FAQ de l’accueil et de Contact). Le formulaire n’accepte pas de pièce jointe :
# ne pas écrire « envoyez » ou « joignez ».
DOCS_DEVIS = """L’adresse suffit pour commencer. Les autres documents, si vous les avez, aident à préciser le devis :
- l’adresse du bien ;
- le titre de propriété (l’acte notarié) ;
- les plans existants : bornage, plan topographique, plans d’architecte ;
- en copropriété, le règlement et l’état descriptif de division."""

# Dans une réponse, [[page|texte]] devient un lien (page du site ou clé de SOURCES) et « \n- » une puce ;
# le JSON-LD et llms.txt reçoivent le texte seul.
HOME_FAQ = [
    ("Quand faire appel à un géomètre-expert ?", "Avant de [[bornage-terrain-nice|borner un terrain]], de [[division-parcellaire-nice|le diviser]], de [[plan-topographique-nice|préparer un permis de construire]] ou de [[etat-descriptif-division-copropriete|modifier un lot de copropriété]]."),
    ("Un géomètre-expert est-il obligatoire ?", "Oui pour fixer les limites d’un terrain ([[loi-1946|loi du 7 mai 1946]]), et pour établir les plans annexés aux actes de copropriété qui délimitent les lots ([[cass-2022|Cour de cassation, 29 juin 2022]]). Pour un simple relevé qui ne touche pas aux limites, la loi ne l’impose pas."),
    ("Quelle différence entre un géomètre-expert et un géomètre-topographe ?", "Les deux mesurent le terrain. Le géomètre-expert est inscrit à l’Ordre : lui seul peut fixer des limites de propriété."),
    ("De quoi dépend le prix d’un géomètre-expert ?", "De la localisation, du terrain (pente, végétation, surface, accès), du type de mission et des documents à produire. Chaque mission fait l’objet d’un [[contact|devis]]."),
    ("Quels documents préparer avant de demander un devis ?", DOCS_DEVIS),
    ("Comment se déroule une mission ?", "Vous décrivez votre projet et l’adresse du bien, puis vous recevez un devis. La mission démarre au retour du devis signé, avec un acompte de 50 % et la copie de votre titre de propriété."),
]

CONTACT_FAQ = [
    ("Quels documents préparer avant de demander un devis ?", DOCS_DEVIS),
    ("De quoi dépend le montant du devis ?", "Du type de mission, de la localisation, du terrain (surface, pente, végétation, accès) et des documents à produire."),
    ("Que se passe-t-il après ma demande ?", "Nous vous répondons en général sous 48 h ouvrées. La mission démarre au retour du devis signé, avec un acompte de 50 %."),
]

ZONES = [("Nice", "06"), ("Saint-Laurent-du-Var", "06"), ("Cagnes-sur-Mer", "06"), ("Villefranche-sur-Mer", "06"),
         ("Saint-Jean-Cap-Ferrat", "06"), ("Beaulieu-sur-Mer", "06"), ("Èze", "06"), ("Cap-d’Ail", "06"),
         ("Beausoleil", "06"), ("La Turbie", "06"), ("Roquebrune-Cap-Martin", "06"), ("Menton", "06"),
         ("Saint-André-de-la-Roche", "06"), ("La Trinité", "06"), ("Saint-Martin-du-Var", "06"), ("Carros", "06"),
         ("Vence", "06"), ("Saint-Paul-de-Vence", "06"), ("Antibes", "06"),
         ("Cannes", "06"), ("Mandelieu-la-Napoule", "06")]

# ---------------------------------------------------------------------------
# Photos (fournies par le client)
# ---------------------------------------------------------------------------
PHOTOS = {
    "nice": dict(src="assets/nice-baie-des-anges-1600.jpg", srcset="assets/nice-baie-des-anges-900.jpg 900w, assets/nice-baie-des-anges-1600.jpg 1600w",
                 modern="nice-baie-des-anges", w=1600, h=1067, alt="Vue sur la baie des Anges et les collines de Nice depuis la colline du Château",
                 caption="Nice · la baie des Anges et les collines depuis la colline du Château"),
    "port": dict(src="assets/nice-port-lympia.jpg", srcset=None, modern="nice-port-lympia", widths=(500,), w=500, h=889,
                 alt="Le port Lympia de Nice et les immeubles anciens qui l’entourent",
                 caption="Nice · le port Lympia et ses immeubles anciens"),
    # Image d’illustration générée par IA (fournie par Damien) : ne pas la présenter comme une photo de chantier réelle,
    # ne pas nommer le lieu.
    "scan_balcon": dict(src="assets/scanner-laser-balcon-cote-azur-1146.jpg",
                 srcset="assets/scanner-laser-balcon-cote-azur-900.jpg 900w, assets/scanner-laser-balcon-cote-azur-1146.jpg 1146w",
                 modern="scanner-laser-balcon-cote-azur", widths=(900, 1146), w=1146, h=864,
                 alt="Scanner laser 3D sur trépied, installé sur un balcon face à la mer sur la Côte d’Azur",
                 caption="Côte d’Azur · scanner laser 3D en station (image d’illustration)"),
    # Image d’illustration générée par IA (fournie par Damien) : ne pas la présenter comme une photo de chantier réelle.
    "villefranche": dict(src="assets/scanner-laser-3d-villefranche-sur-mer-1152.jpg",
                 srcset="assets/scanner-laser-3d-villefranche-sur-mer-600.jpg 600w, assets/scanner-laser-3d-villefranche-sur-mer-1152.jpg 1152w",
                 modern="scanner-laser-3d-villefranche-sur-mer", widths=(600, 1152), w=1152, h=864,
                 alt="Illustration : scanner laser 3D sur une terrasse de Villefranche-sur-Mer, la rade et Saint-Jean-Cap-Ferrat en arrière-plan",
                 caption="Villefranche-sur-Mer · la rade et Saint-Jean-Cap-Ferrat (image d’illustration)"),
    "riviera": dict(src="assets/riviera-cote-azur.jpg", srcset=None, modern="riviera-cote-azur", widths=(563,), w=563, h=750,
                   alt="Immeubles en bord de mer sur la Côte d’Azur",
                   caption="Côte d’Azur · un bâti construit en hauteur"),
    # Image d’illustration générée par IA (fournie par Damien, métadonnées C2PA « Created by Google Generative AI ») : ne pas la présenter comme une photo de chantier du cabinet.
    "nivellement": dict(src="assets/nivellement-terrain-restanques-1344.jpg",
                 srcset="assets/nivellement-terrain-restanques-700.jpg 700w, assets/nivellement-terrain-restanques-1344.jpg 1344w",
                 modern="nivellement-terrain-restanques", widths=(700, 1344), w=1344, h=756,
                 alt="Illustration : station totale de géomètre sur trépied, sur un terrain en restanques planté d’oliviers",
                 caption="Illustration · une station totale sur un terrain en restanques"),
    # Image d’illustration générée par IA : ne pas la présenter comme une photo de chantier du cabinet
    "scan": dict(src="assets/scanner-laser-3d-collines-nice-1146.jpg",
                 srcset="assets/scanner-laser-3d-collines-nice-600.jpg 600w, assets/scanner-laser-3d-collines-nice-1146.jpg 1146w",
                 modern="scanner-laser-3d-collines-nice", widths=(600, 1146), w=1146, h=864,
                 alt="Illustration : scanner laser 3D sur trépied dans les collines de Nice, la ville et la mer en arrière-plan",
                 caption="Illustration · un scanner laser 3D sur les hauteurs de Nice"),
}

SERVICE_PHOTOS = {
    "bornage-terrain-nice": ("nice", "50% 35%", "Sur les collines niçoises, les limites sont rarement évidentes",
        "Murs de restanques, haies anciennes, parcelles redécoupées au fil des successions : sur les hauteurs de Nice, la limite visible sur le terrain ne correspond pas toujours au titre de propriété. Le bornage la fixe à partir des documents, en plus de ce qui est construit."),
    "division-parcellaire-nice": ("nice", "80% 40%", "Une forte pression foncière, des règles strictes",
        "Sur la Côte d’Azur, chaque mètre carré compte. Avant de détacher un lot, il faut vérifier ce que le PLU autorise, comment le lot sera desservi et ce qu’il restera autour de la maison existante."),
    "plan-topographique-nice": ("nice", "100% 30%", "Des terrains en pente, des niveaux qui comptent",
        "Entre la mer et les premiers reliefs, les terrains niçois montent vite. Pour une construction, une piscine ou un mur de soutènement, chaque altitude relevée entre dans le calcul des hauteurs et des terrassements."),
    "etat-descriptif-division-copropriete": ("port", None, "Des immeubles anciens, des copropriétés qui évoluent",
        "Autour du port et dans les quartiers anciens de Nice, les immeubles ont souvent été divisés, réunis ou surélevés au fil du temps. Les états descriptifs de division n’ont pas toujours suivi : la mise à jour se fait au moment de la vente ou des travaux."),
    "releve-architecte-nice": ("port", None, "Façades niçoises, plans d’origine introuvables",
        "Les immeubles anciens de Nice ont rarement des plans fiables. Le relevé de l’existant donne à l’architecte et aux entreprises une base mesurée, pièce par pièce et façade par façade."),
    "division-en-volumes": ("riviera", None, "Là où la ville se construit en hauteur",
        "Sur la Riviera, le foncier rare pousse à superposer logements, commerces, parkings et équipements. La division en volumes organise ces propriétés empilées, chacune avec ses propres limites en plan et en altitude."),
}

# ---------------------------------------------------------------------------
# Avis Google (fiche « GE Metric - Géomètre-Expert », relevés le 27 décembre 2026, textes d'origine)
# count = total affiché par Google. L'avis d'un proche du gérant est compté par Google mais pas repris ici.
# rows = les deux lignes du nuage défilant, dans l'ordre d'affichage.
# ---------------------------------------------------------------------------
GOOGLE = dict(
    rating="5,0", rating_num=5.0, count=6,
    url="https://www.google.com/maps/place/?q=place_id:ChIJZTFscd3PzRIRuPmeCSSNZ4M",
    lat=43.7364497, lng=7.2402261,  # position de la fiche Google Maps, relevée le 2026-12-27
    write_url="https://search.google.com/local/writereview?placeid=ChIJZTFscd3PzRIRuPmeCSSNZ4M",
    # Avis repris sur les pages services, par pôle et sans défilement : ni proche d’Adrien, ni prestataire du site.
    # Le second avis change d’un pôle à l’autre ; celui de Sylvain M. parle de copropriété et reste sur ces pages.
    services={"copropriete": ["Sylvain M.", "Thomas O."], "foncier": ["Thomas O.", "Mathieu M."],
              "topographie": ["Thomas O.", "Cedric R."], "releve": ["Thomas O.", "Mathieu M."]},
    rows=[
        [
            ("Thomas O.", "Projet urgent", "J’avais une urgence sur un projet et j’ai contacté Adrien. Il a été très réactif et très détaillé dans son travail. Merci beaucoup pour le temps que tu as passé chez moi."),
            ("Mathieu M.", "Local Guide", "Excellent géomètre-expert je recommande"),
            ("Cedric R.", "Local Guide", "Excellent professionnel je recommande Adrien.. 👌"),
        ],
        [
            ("Sylvain M.", "Copropriété", "GE METRIC est intervenu dans ma copropriété et je recommande chaudement. Très professionnel et réactif ! Merci beaucoup !"),
            ("Damien G.", "Décembre 2026", "Très bonne expérience avec ce géomètre-expert ! Il a été très réactif, est intervenu rapidement et a réalisé son travail avec efficacité et professionnalisme. […]"),
        ],
    ],
)
