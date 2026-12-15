# -*- coding: utf-8 -*-
# Prix et délais indicatifs affichés dans la FAQ de chaque page service.
#
# IMPORTANT : ces fourchettes sont des PROPOSITIONS à faire valider par Adrien (estimations de marché pour la
# Côte d’Azur, non vérifiées sur ses propres devis). Tant que ok=False :
#   - la réponse s’affiche avec une pastille « à confirmer » bien visible ;
#   - elle n’entre ni dans les données structurées (FAQPage) ni dans llms.txt.
# Une fois une ligne validée (ou corrigée) par Adrien, passer ok=True : la pastille disparaît et la réponse
# devient lisible par Google et les IA.
#
# Format : question, prix, délai, précision (ce qui fait varier le prix).

# Décision de Damien (15/12/2026) : aucun prix sur le site. Tant que AFFICHER vaut False, rien de ce fichier
# n’est publié (ni page, ni JSON-LD, ni llms.txt) : les FAQ gardent leur réponse « sur devis ».
AFFICHER = False

CHIFFRES = {
    "bornage-terrain-nice": dict(ok=False,
        q="Combien coûte un bornage et combien de temps faut-il ?",
        prix="1 200 à 2 500 € HT", delai="2 à 4 mois",
        note="Le prix varie surtout avec le nombre de voisins à convoquer et le terrain (pente, végétation). Le délai dépend de la disponibilité des voisins pour la réunion sur place."),
    "division-parcellaire-nice": dict(ok=False,
        q="Combien coûte une division et combien de temps faut-il ?",
        prix="3 000 à 6 000 € HT pour une division simple en deux lots, bornage et cadastre compris", delai="3 à 6 mois",
        note="Le délai inclut l’instruction en mairie : un mois pour une déclaration préalable, trois mois pour un permis d’aménager. L’étude de faisabilité seule est facturée à part si le projet s’arrête là."),
    "servitude-droit-de-passage": dict(ok=False,
        q="Combien coûte un plan de servitude et en combien de temps ?",
        prix="900 à 2 000 € HT", delai="3 à 6 semaines",
        note="Un bornage des limites, s’il est nécessaire, s’ajoute au devis."),
    "plan-topographique-nice": dict(ok=False,
        q="Combien coûte un plan topographique et en combien de temps ?",
        prix="900 à 2 500 € HT pour un terrain de villa", delai="2 à 4 semaines",
        note="Le prix dépend de la surface, de la pente, de la végétation et du niveau de détail demandé par l’architecte."),
    "implantation-construction": dict(ok=False,
        q="Combien coûte une implantation et sous quel délai ?",
        prix="700 à 1 500 € HT pour une maison ou une piscine", delai="intervention sous 1 à 2 semaines",
        note="Prévenez-nous dès que la date de terrassement est connue."),
    "etat-descriptif-division-copropriete": dict(ok=False,
        q="Combien coûte un modificatif d’EDD et en combien de temps ?",
        prix="1 500 à 3 500 € HT pour un modificatif courant (vente de combles, réunion de lots)", delai="1 à 2 mois, hors assemblée générale",
        note="La création complète d’une copropriété se chiffre selon le nombre de lots."),
    "division-en-volumes": dict(ok=False,
        q="Combien coûte une division en volumes ?",
        prix="à partir de 5 000 € HT", delai="selon le calendrier du projet",
        note="Chaque ensemble est différent : le devis suit l’analyse du programme."),
    "releve-architecte-nice": dict(ok=False,
        q="Combien coûte un relevé d’architecte et en combien de temps ?",
        prix="8 à 15 € HT par m² de plancher, minimum 800 € HT", delai="2 à 3 semaines",
        note="Façades et coupes s’ajoutent selon le nombre demandé."),
    "scan-3d-nuage-de-points": dict(ok=False,
        q="Combien coûte un scan 3D et en combien de temps ?",
        prix="à partir de 1 500 € HT", delai="2 à 4 semaines",
        note="Le prix dépend de la surface scannée et des plans à extraire du nuage de points."),
}


def answer(c):
    return f"Prix indicatif : {c['prix']}. Délai : {c['delai']}. {c['note']} Chaque mission fait l’objet d’un devis détaillé."
