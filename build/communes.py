# -*- coding: utf-8 -*-
# Pages locales par commune. Chaque page doit rester différente des autres (contraintes locales réelles,
# missions les plus fréquentes sur place) : des pages copiées-collées où seul le nom change sont
# considérées comme des « pages satellites » par Google et pénalisent le site.
# Ne jamais nommer Monaco.

COMMUNES = {}

COMMUNES["geometre-expert-saint-laurent-du-var"] = dict(
    name="Saint-Laurent-du-Var", photo="riviera",
    title="Géomètre-expert à Saint-Laurent-du-Var : bornage | GE Metric",
    desc="Géomètre-expert pour Saint-Laurent-du-Var : bornage, division parcellaire, plan topographique et copropriété. Cabinet basé à Nice. 06 32 23 33 44.",
    h1="Géomètre-expert à <em>Saint-Laurent-du-Var</em>",
    lede="De la plaine du Var aux collines résidentielles, nous bornons, divisons et relevons les terrains de Saint-Laurent-du-Var depuis notre cabinet niçois.",
    brief=[("Urbanisme", "PLU métropolitain Nice Côte d’Azur"),
           ("Point de vigilance", "Zones inondables de la basse vallée du Var"),
           ("Missions fréquentes", "Division, bornage, plan topo")],
    context="Saint-Laurent-du-Var fait partie de la Métropole Nice Côte d’Azur : c’est donc le PLU métropolitain qui fixe les règles de construction et de division. Dans la partie basse de la commune, le plan de prévention du risque inondation peut limiter ce qui est constructible. Sur les collines, ce sont plutôt la pente, l’accès et les reculs qui décident de la faisabilité d’un projet.",
    missions=[("division-parcellaire-nice", "Détacher un lot dans un grand jardin des collines"),
              ("bornage-terrain-nice", "Clôturer ou vendre une parcelle pavillonnaire"),
              ("plan-topographique-nice", "Préparer un permis sur un terrain en pente")],
    faq=[("Mon terrain est-il en zone inondable ?", "Le plan de prévention du risque inondation de la basse vallée du Var couvre une partie de la commune. Nous le vérifions sur votre parcelle avant toute étude de division ou de construction."),
         ("Quel PLU s’applique à Saint-Laurent-du-Var ?", "Le PLU métropolitain de la Métropole Nice Côte d’Azur, consultable en ligne. Nous lisons pour vous la zone et les règles qui concernent votre terrain.")],
)

COMMUNES["geometre-expert-cagnes-sur-mer"] = dict(
    name="Cagnes-sur-Mer", photo="riviera",
    title="Géomètre-expert à Cagnes-sur-Mer : bornage | GE Metric",
    desc="Géomètre-expert pour Cagnes-sur-Mer : bornage, division parcellaire, plan topographique, modificatif de copropriété. Cabinet basé à Nice. 06 32 23 33 44.",
    h1="Géomètre-expert à <em>Cagnes-sur-Mer</em>",
    lede="Du Haut-de-Cagnes au Cros-de-Cagnes, chaque quartier a ses contraintes. Nous intervenons pour les particuliers, les notaires et les syndics de la commune.",
    brief=[("Urbanisme", "PLU métropolitain Nice Côte d’Azur"),
           ("Point de vigilance", "Abords de monuments historiques, cours d’eau"),
           ("Missions fréquentes", "Copropriété, bornage, division")],
    context="Cagnes-sur-Mer relève du PLU métropolitain. Autour du Haut-de-Cagnes, les abords des monuments historiques imposent l’avis de l’architecte des Bâtiments de France sur les travaux. Le long de la Cagne et du Malvan, le risque inondation peut restreindre la constructibilité. En bord de mer, les résidences en copropriété génèrent de nombreuses ventes de lots et réunions d’appartements.",
    missions=[("etat-descriptif-division-copropriete", "Vendre un lot ou réunir deux appartements"),
              ("bornage-terrain-nice", "Fixer une limite avant une vente ou une clôture"),
              ("division-parcellaire-nice", "Diviser une propriété dans les quartiers résidentiels")],
    faq=[("Mon projet est-il soumis à l’architecte des Bâtiments de France ?", "C’est le cas si votre bien se situe dans les [[patrimoine-l621-30|abords d’un monument historique]], nombreux autour du Haut-de-Cagnes. Nous le vérifions au début de la mission, car cela allonge le délai d’instruction."),
         ("Travaillez-vous avec les syndics de Cagnes-sur-Mer ?", "Oui. Nous établissons les [[etat-descriptif-division-copropriete|modificatifs d’état descriptif de division]] et les plans de copropriété, en lien avec le syndic et le notaire.")],
)

COMMUNES["geometre-expert-villefranche-sur-mer"] = dict(
    name="Villefranche-sur-Mer", photo="port",
    title="Géomètre-expert à Villefranche-sur-Mer : bornage | GE Metric",
    desc="Géomètre-expert pour Villefranche-sur-Mer : plan topographique sur terrain en forte pente, bornage, servitudes, copropriété. Cabinet basé à Nice. 06 32 23 33 44.",
    h1="Géomètre-expert à <em>Villefranche-sur-Mer</em>",
    lede="Terrains en forte pente, accès étroits, villas en restanques au-dessus de la rade : à Villefranche, un projet se joue souvent au centimètre.",
    brief=[("Urbanisme", "PLU métropolitain et loi Littoral"),
           ("Point de vigilance", "Pentes fortes, accès, protections patrimoniales"),
           ("Missions fréquentes", "Plan topo, servitudes, copropriété")],
    context="Commune littorale de la Métropole Nice Côte d’Azur, Villefranche-sur-Mer cumule le PLU métropolitain, la loi Littoral et des protections patrimoniales sur une partie de son territoire. Sur des terrains aussi pentus, l’accès est souvent le vrai sujet : une servitude de passage bien définie conditionne une vente ou un permis. Dans la vieille ville, les immeubles anciens imposent régulièrement de mettre à jour l’état descriptif de division.",
    missions=[("plan-topographique-nice", "Relever un terrain en restanques pour l’architecte"),
              ("servitude-droit-de-passage", "Définir un accès partagé ou un chemin privé"),
              ("etat-descriptif-division-copropriete", "Mettre à jour un immeuble de la vieille ville")],
    photo_section=("villefranche", "Au-dessus de la rade",
                   "Les terrains descendent en restanques jusqu’à la mer : niveaux, murs et accès se relèvent avant tout projet.", "50% 70%"),
    faq=[("La loi Littoral change-t-elle mon projet ?", "Elle encadre l’extension de l’urbanisation près du rivage ([[urba-l121-13|art. L121-13 du Code de l’urbanisme]]). Selon la situation de votre terrain, elle peut limiter une division ou une construction nouvelle : nous le vérifions avec le PLU dès l’étude préalable."),
         ("Le relevé est-il plus long sur un terrain en forte pente ?", "Il demande plus de points et plus de temps sur place, surtout avec des murs de restanques et de la végétation. Nous en tenons compte dans le devis et le planning.")],
)

COMMUNES["geometre-expert-vence"] = dict(
    name="Vence", photo="nice",
    title="Géomètre-expert à Vence : bornage, division | GE Metric",
    desc="Géomètre-expert pour Vence : bornage de terrain, division parcellaire, plan topographique et implantation de villa ou de piscine. Cabinet basé à Nice. 06 32 23 33 44.",
    h1="Géomètre-expert à <em>Vence</em>",
    lede="Grands terrains, restanques, limites anciennes jamais bornées : sur les collines de Vence, nous fixons les limites et préparons les projets de construction.",
    brief=[("Urbanisme", "PLU métropolitain Nice Côte d’Azur"),
           ("Point de vigilance", "Risque incendie, débroussaillement, accès"),
           ("Missions fréquentes", "Bornage, division, implantation")],
    context="Vence relève du PLU métropolitain de la Métropole Nice Côte d’Azur. Les propriétés y sont souvent grandes et anciennes, avec des limites tracées par des murs ou des haies qui ne correspondent pas toujours aux titres. Le risque incendie de forêt peut imposer des règles particulières sur une partie de la commune, et l’accès des secours compte dans la faisabilité d’une division.",
    missions=[("bornage-terrain-nice", "Retrouver une limite ancienne entre deux propriétés"),
              ("division-parcellaire-nice", "Détacher un lot à bâtir d’une grande propriété"),
              ("implantation-construction", "Implanter une villa ou une piscine conformément au permis")],
    faq=[("Mon grand terrain peut-il être divisé ?", "Cela dépend de la zone du PLU, de l’accès, des réseaux et des risques, notamment le risque incendie. L’étude de faisabilité répond à cette question avant tout engagement."),
         ("Le débroussaillement a-t-il un lien avec mes limites ?", "Oui : l’[[sp-debroussaillement|obligation de débroussailler]] s’applique autour des constructions et peut déborder chez le voisin. Connaître la limite exacte évite les désaccords sur qui doit entretenir quoi.")],
)

COMMUNES["geometre-expert-menton"] = dict(
    name="Menton", photo="riviera",
    title="Géomètre-expert à Menton : copropriété, bornage | GE Metric",
    desc="Géomètre-expert pour Menton : modificatif de copropriété, relevé d’architecte et scan 3D, plan topographique et bornage. Cabinet basé à Nice. 06 32 23 33 44.",
    h1="Géomètre-expert à <em>Menton</em>",
    lede="Anciens palaces divisés en appartements, villas en restanques, vieille ville en pente : à Menton, nous intervenons sur les copropriétés comme sur les terrains.",
    brief=[("Urbanisme", "PLU de Menton (hors Métropole Nice Côte d’Azur)"),
           ("Point de vigilance", "Loi Littoral, secteurs patrimoniaux, pentes"),
           ("Missions fréquentes", "Copropriété, relevé, plan topo")],
    context="Menton ne fait pas partie de la Métropole Nice Côte d’Azur : c’est le PLU de la commune qui s’applique, pas le PLU métropolitain. Commune littorale, elle est aussi soumise à la loi Littoral. Beaucoup d’immeubles anciens, dont des palaces de la Belle Époque, ont été divisés en appartements : leurs états descriptifs de division doivent souvent être mis à jour au moment d’une vente ou de travaux.",
    missions=[("etat-descriptif-division-copropriete", "Mettre à jour la copropriété d’un immeuble ancien"),
              ("releve-architecte-nice", "Relever un appartement ou une façade avant rénovation"),
              ("plan-topographique-nice", "Relever une villa en restanques pour un permis")],
    photo_section=("scan_balcon", "Des bâtiments en hauteur, face à la mer",
                   "Façades, terrasses et balcons se relèvent au scanner laser 3D : tout est mesuré en une seule visite, puis exploité au bureau."),
    faq=[("Quel PLU s’applique à Menton ?", "Le PLU de la commune de Menton, qui n’est pas couverte par le PLU métropolitain de Nice. Nous vérifions la zone et les règles de votre parcelle dès l’étude préalable."),
         ("Avez-vous un bureau de géomètre à Menton ?", "Non, le cabinet est basé à Nice. Menton fait partie de notre zone d’intervention, et le temps de trajet est pris en compte dans le devis.")],
)
