# -*- coding: utf-8 -*-
"""
Contenus editoriaux et plan de mots-cles pour le referencement local TECHZEN.

Tout est redige en francais, pour des entreprises de Cote d'Ivoire, sans
chiffre invente, sans faux client et sans promesse de position Google.
Les textes sont des propositions : a faire relire par l'agence avant publication.
"""

# ---------------------------------------------------------------------------
# Mots-cles EXACTS fournis par le client (source de verite)
# ---------------------------------------------------------------------------
USER_KEYWORDS = [
    "site internet",
    "application",
    "reseaux",
    "data",
    "base de données",
    "boutique en ligne",
    "caméra",
    "vidéo surveillance",
    "logiciel",
    "serveur",
    "référencement",
]

# Chaque terme client est porte par UNE page (une requete = une page).
KEYWORD_TARGETS = {
    "site internet": "services/creation-site-web.html",
    "application": "services/application-web.html",
    "reseaux": "services/installation-reseaux.html",
    "data": "services/analyse-de-donnees.html",
    "base de données": "ressources/base-de-donnees-entreprise-abidjan.html",
    "boutique en ligne": "services/site-e-commerce.html",
    "caméra": "services/videosurveillance.html",
    "vidéo surveillance": "services/videosurveillance.html",
    "logiciel": "services/logiciels-serveurs.html",
    "serveur": "services/logiciels-serveurs.html",
    "référencement": "services/referencement-acquisition.html",
}

# Ville prioritaire + couverture nationale (une SEULE page, pas de pages par ville)
PRIMARY_CITY = "Abidjan"
TARGET_SCOPE = "Toutes les villes de Côte d'Ivoire, principalement Abidjan"

KEYWORD_PLAN = [
    {"keyword": kw, "page": KEYWORD_TARGETS[kw], "intent": "Terme demandé par le client", "priority": "Client"}
    for kw in USER_KEYWORDS
] + [
    {"keyword": "agence digitale à Abidjan", "page": "index.html", "intent": "Commerciale", "priority": "Haute"},
    {"keyword": "agence web Côte d'Ivoire", "page": "a-propos.html", "intent": "Commerciale", "priority": "Moyenne"},
    {"keyword": "site internet Abidjan", "page": "services/creation-site-web.html", "intent": "Locale / transactionnelle", "priority": "Haute"},
    {"keyword": "site vitrine entreprise Abidjan", "page": "services/creation-site-web.html", "intent": "Transactionnelle", "priority": "Moyenne"},
    {"keyword": "application web sur mesure Abidjan", "page": "services/application-web.html", "intent": "Transactionnelle", "priority": "Haute"},
    {"keyword": "application métier Côte d'Ivoire", "page": "services/application-web.html", "intent": "Commerciale", "priority": "Moyenne"},
    {"keyword": "boutique en ligne Abidjan", "page": "services/site-e-commerce.html", "intent": "Transactionnelle", "priority": "Haute"},
    {"keyword": "site e-commerce Côte d'Ivoire", "page": "services/site-e-commerce.html", "intent": "Transactionnelle", "priority": "Haute"},
    {"keyword": "installation réseau informatique Abidjan", "page": "services/installation-reseaux.html", "intent": "Locale / travaux", "priority": "Haute"},
    {"keyword": "câblage réseau entreprise Abidjan", "page": "services/installation-reseaux.html", "intent": "Locale / travaux", "priority": "Moyenne"},
    {"keyword": "caméra de vidéo surveillance Abidjan", "page": "services/videosurveillance.html", "intent": "Locale / travaux", "priority": "Haute"},
    {"keyword": "caméra IP entrepôt Abidjan", "page": "services/videosurveillance.html", "intent": "Locale / travaux", "priority": "Moyenne"},
    {"keyword": "installation serveur PME Abidjan", "page": "services/logiciels-serveurs.html", "intent": "Locale / travaux", "priority": "Haute"},
    {"keyword": "logiciel métier entreprise Côte d'Ivoire", "page": "services/logiciels-serveurs.html", "intent": "Commerciale", "priority": "Moyenne"},
    {"keyword": "référencement site web Abidjan", "page": "services/referencement-acquisition.html", "intent": "Commerciale", "priority": "Haute"},
    {"keyword": "agence SEO Côte d'Ivoire", "page": "services/referencement-acquisition.html", "intent": "Commerciale", "priority": "Moyenne"},
    {"keyword": "data analyse de données Abidjan", "page": "services/analyse-de-donnees.html", "intent": "Commerciale", "priority": "Haute"},
    {"keyword": "tableau de bord reporting Abidjan", "page": "services/analyse-de-donnees.html", "intent": "Commerciale", "priority": "Moyenne"},
    {"keyword": "base de données entreprise Abidjan", "page": "ressources/base-de-donnees-entreprise-abidjan.html", "intent": "Informationnelle", "priority": "Haute"},
    {"keyword": "sauvegarde base de données Côte d'Ivoire", "page": "ressources/base-de-donnees-entreprise-abidjan.html", "intent": "Informationnelle", "priority": "Moyenne"},
    {"keyword": "combien coûte un site internet à Abidjan", "page": "ressources/combien-coute-site-web-abidjan.html", "intent": "Informationnelle", "priority": "Haute"},
    {"keyword": "comment choisir une agence web à Abidjan", "page": "ressources/choisir-agence-web-abidjan.html", "intent": "Informationnelle", "priority": "Haute"},
    {"keyword": "e-commerce mobile money Côte d'Ivoire", "page": "ressources/e-commerce-mobile-money-cote-ivoire.html", "intent": "Informationnelle", "priority": "Moyenne"},
    {"keyword": "vidéo surveillance entreprise Abidjan", "page": "ressources/videosurveillance-entreprise-abidjan.html", "intent": "Informationnelle", "priority": "Moyenne"},
    {"keyword": "Google Business Profile Abidjan", "page": "ressources/google-business-profile-abidjan.html", "intent": "Informationnelle", "priority": "Haute"},
    {"keyword": "site internet Bouaké Yamoussoukro Daloa", "page": "zones-intervention.html", "intent": "Locale", "priority": "Moyenne"},
    {"keyword": "réseau informatique toutes les villes de Côte d'Ivoire", "page": "zones-intervention.html", "intent": "Locale", "priority": "Moyenne"},
    {"keyword": "devis site internet Abidjan", "page": "contact.html", "intent": "Transactionnelle", "priority": "Haute"},
    {"keyword": "FAQ agence digitale Abidjan", "page": "faq.html", "intent": "Informationnelle", "priority": "Moyenne"},
]

# Variantes acceptees pour le controle automatique : le terme client OU sa
# declinaison locale doit figurer dans le <title> et le <h1> de la page cible.
PRIMARY_KEYWORDS = {
    "index.html": ["agence digitale à Abidjan"],
    "services.html": ["services digitaux à Abidjan"],
    "a-propos.html": ["agence digitale ivoirienne"],
    "contact.html": ["devis site web à Abidjan"],
    "mentions-legales.html": ["mentions légales"],
    "faq.html": ["FAQ"],
    "zones-intervention.html": ["zones d'intervention"],
    "ressources.html": ["guides pratiques"],
    "services/creation-site-web.html": ["site internet", "création de site web à Abidjan"],
    "services/application-web.html": ["application", "application web sur mesure à Abidjan"],
    "services/site-e-commerce.html": ["boutique en ligne", "site e-commerce"],
    "services/installation-reseaux.html": ["reseaux", "réseaux informatiques"],
    "services/videosurveillance.html": ["caméra", "vidéo surveillance", "vidéosurveillance"],
    "services/logiciels-serveurs.html": ["logiciel", "serveur"],
    "services/referencement-acquisition.html": ["référencement"],
    "services/analyse-de-donnees.html": ["data", "analyse de données"],
    "ressources/base-de-donnees-entreprise-abidjan.html": ["base de données"],
    "ressources/combien-coute-site-web-abidjan.html": ["combien coûte un site web à Abidjan"],
    "ressources/choisir-agence-web-abidjan.html": ["choisir une agence web à Abidjan"],
    "ressources/e-commerce-mobile-money-cote-ivoire.html": ["e-commerce et mobile money en Côte d'Ivoire"],
    "ressources/videosurveillance-entreprise-abidjan.html": ["vidéosurveillance en entreprise à Abidjan"],
    "ressources/google-business-profile-abidjan.html": ["Google Business Profile à Abidjan"],
}

# ---------------------------------------------------------------------------
# Articles de fond : une question = une page = une requete longue traine
# ---------------------------------------------------------------------------
ARTICLES = [
    {
        "slug": "combien-coute-site-web-abidjan",
        "title": "Combien coûte un site web à Abidjan ? | TECHZEN",
        "description": "Ce qui fait varier le prix d'un site web à Abidjan : périmètre, contenus, fonctionnalités, hébergement et maintenance. Comparer utilement deux devis.",
        "h1": "Combien coûte un site web à Abidjan ?",
        "keyword": "combien coûte un site web à Abidjan",
        "category": "Budget & projet",
        "date": "2026-12-12",
        "read_time": "6 min",
        "lead": "La question revient à chaque premier échange. Plutôt qu'un chiffre sorti du chapeau — qui serait faux pour votre entreprise — voici la méthode que nous utilisons chez TECHZEN pour construire un devis, et les éléments à vérifier avant de comparer deux propositions.",
        "sections": [
            {
                "h2": "Pourquoi il n'existe pas de tarif unique",
                "paras": [
                    "Un site vitrine de cinq pages, une boutique avec catalogue de deux cents produits et un portail client connecté à votre stock ne demandent pas le même travail. Le prix dépend d'abord du nombre de pages, de la complexité des fonctionnalités et du temps nécessaire pour produire des contenus de qualité.",
                    "À Abidjan, s'ajoutent des contraintes très concrètes : une navigation majoritairement sur téléphone, des débits variables selon les zones, et des moyens de paiement à intégrer si le site vend en ligne. Un site léger et bien structuré coûte souvent moins cher à faire vivre qu'un site lourd construit sans cadrage.",
                ],
            },
            {
                "h2": "Les postes qui composent un devis",
                "paras": ["Demandez un devis détaillé, ligne par ligne. Vous devez pouvoir identifier au minimum :"],
                "bullets": [
                    "Le cadrage : atelier, arborescence, maquettes et validation.",
                    "La conception et l'intégration : design, développement, adaptation mobile.",
                    "Les contenus : rédaction, relecture, photos, optimisations pour le référencement.",
                    "La mise en ligne : nom de domaine, HTTPS, hébergement, redirections, Search Console.",
                    "L'après-projet : formation, documentation, corrections et maintenance.",
                ],
                "links": [("notre prestation de création de site web", "services/creation-site-web.html")],
            },
            {
                "h2": "Les coûts que l'on oublie souvent",
                "paras": [
                    "Le nom de domaine et l'hébergement sont des dépenses récurrentes, généralement annuelles. Si vous les avez déjà achetés, c'est une bonne base : le prestataire doit travailler dessus et vous laisser la propriété des accès.",
                    "Prévoyez aussi la mise à jour des contenus, la maintenance de sécurité et, pour une boutique, les frais liés aux solutions de paiement et à la logistique. Un devis qui ne parle que de la mise en ligne est incomplet.",
                    "À l'inverse, méfiez-vous des économies qui coûtent cher ensuite : un site livré sans documentation, sans accès administrateur ou sans sauvegardes vous rend dépendant d'un seul intervenant.",
                ],
            },
            {
                "h2": "Comment comparer deux propositions",
                "paras": [
                    "Ramenez chaque devis au même périmètre : même nombre de pages, mêmes fonctionnalités, mêmes livrables. Vérifiez ce qui est inclus dans la garantie de reprise, qui fournit les textes et les photos, et ce qui se passe si le projet prend du retard.",
                    "Demandez aussi un calendrier et un interlocuteur nommé. Un prix bas sans méthode, sans maquette validée et sans recette finale se paie souvent en allers-retours.",
                ],
                "links": [("choisir une agence web à Abidjan", "ressources/choisir-agence-web-abidjan.html")],
            },
        ],
        "faq": [
            ("Faut-il payer en une seule fois ?", "Cela se décide au devis. Nous recommandons des paiements par étapes liées à des livrables concrets : cadrage, maquette validée, mise en ligne. Vous savez ainsi à chaque instant ce que vous avez payé."),
            ("Un site moins cher peut-il être bien référencé ?", "Oui, si les fondations techniques sont soignées : pages légères, titres clairs, structure logique et contenus utiles. Le budget ne remplace pas la méthode, mais un périmètre trop réduit limite le nombre de requêtes que vous pouvez cibler."),
            ("Pourquoi ne donnez-vous pas de fourchette de prix ?", "Parce qu'elle serait trompeuse sans connaître votre activité, vos contenus et vos objectifs. Nous préférons un premier échange gratuit suivi d'un devis écrit et détaillé, comparable avec d'autres propositions."),
        ],
        "related_services": ["creation-site-web", "site-e-commerce"],
    },
    {
        "slug": "choisir-agence-web-abidjan",
        "title": "Choisir une agence web à Abidjan : 7 critères | TECHZEN",
        "description": "Comment choisir une agence web à Abidjan : méthode, livrables, accès, maintenance et signaux d'alerte. Checklist pour les entreprises ivoiriennes.",
        "h1": "Comment choisir une agence web à Abidjan ?",
        "keyword": "choisir une agence web à Abidjan",
        "category": "Budget & projet",
        "date": "2026-12-12",
        "read_time": "7 min",
        "lead": "Le choix d'un prestataire digital engage votre entreprise pour plusieurs années. Voici les critères que nous conseillons d'utiliser — y compris ceux qui pourraient nous être défavorables — pour comparer sereinement les agences installées à Abidjan.",
        "sections": [
            {
                "h2": "1. Clarifiez d'abord votre propre besoin",
                "paras": [
                    "Avant de demander des devis, écrivez en quelques lignes ce que vous attendez : être trouvé sur Google, présenter vos prestations, vendre en ligne, remplacer un fichier Excel partagé, ou sécuriser vos locaux. Un besoin flou produit des propositions incomparables.",
                    "Indiquez aussi qui, dans votre équipe, mettra les contenus à jour, quels outils vous utilisez déjà et quelles sont vos échéances. Ce sont ces informations qui permettent à une agence de proposer une solution adaptée plutôt qu'un modèle standard.",
                ],
            },
            {
                "h2": "2. Examinez la méthode, pas seulement la maquette",
                "paras": [
                    "Un bel écran d'accueil ne dit rien de la façon dont le projet sera piloté. Demandez comment se déroulent le cadrage, les validations, les tests et la mise en ligne. Une agence structurée sait expliquer ses étapes, ses livrables et ses délais sans jargon.",
                    "Chez TECHZEN, nous fonctionnons par étapes : écoute et audit, proposition écrite, réalisation avec démonstrations régulières, puis mise en service et formation. Ce découpage limite les surprises, pour vous comme pour nous.",
                ],
                "links": [("notre façon de travailler", "a-propos.html")],
            },
            {
                "h2": "3. Exigez des livrables écrits",
                "paras": ["À la livraison, vous devriez repartir avec :"],
                "bullets": [
                    "Les accès complets : nom de domaine, hébergement, comptes administrateur, Search Console.",
                    "Une documentation des choix techniques et des procédures de mise à jour.",
                    "Une formation courte pour les personnes qui utiliseront l'outil.",
                    "Les fichiers sources et une procédure de sauvegarde.",
                ],
            },
            {
                "h2": "4. Vérifiez la propriété de vos données",
                "paras": [
                    "Votre nom de domaine, votre hébergement et vos données doivent rester à votre nom. C'est un point non négociable : il conditionne votre liberté de changer de prestataire plus tard.",
                    "Posez la question explicitement avant de signer, et faites-la figurer dans le devis. Une réponse évasive est un signal d'alerte.",
                ],
            },
            {
                "h2": "5. Regardez ce qui se passe après la mise en ligne",
                "paras": [
                    "Un site vit : correctifs de sécurité, mises à jour, nouvelles pages, sauvegardes. Renseignez-vous sur les modalités de maintenance, les délais d'intervention et la façon dont les demandes sont priorisées.",
                    "C'est aussi après la publication que le référencement se construit : contenus, fiche d'établissement Google, suivi des requêtes dans la Search Console. Une agence qui ne parle que de la mise en ligne vous laisse au milieu du gué.",
                ],
                "links": [("référencement et acquisition client", "services/referencement-acquisition.html")],
            },
            {
                "h2": "6. Privilégiez la proximité pour les interventions physiques",
                "paras": [
                    "Pour du câblage réseau, des caméras ou un serveur installé dans vos locaux, rien ne remplace une visite sur place. Une équipe basée à Abidjan peut se déplacer au Plateau, à Cocody, à Yopougon ou à Marcory, et constater les contraintes réelles du bâtiment.",
                    "Pour le développement et le conseil, le travail à distance fonctionne très bien, à condition que les points d'avancement soient réguliers et documentés.",
                ],
                "links": [("nos zones d'intervention", "zones-intervention.html")],
            },
            {
                "h2": "7. Méfiez-vous des promesses invérifiables",
                "paras": [
                    "« Première place garantie sur Google », « référencement en 48 heures », « site livré sans devis » : ces formulations doivent vous alerter. Google lui-même rappelle qu'aucune position ne peut être garantie et que les effets d'une modification se jugent sur plusieurs semaines.",
                    "Préférez un prestataire qui explique ce qu'il fait, ce qu'il mesure et ce qu'il ne peut pas promettre. C'est le meilleur indicateur de sérieux sur la durée.",
                ],
            },
        ],
        "faq": [
            ("Vaut-il mieux une agence locale ou un prestataire à distance ?", "Pour les prestations matérielles, une présence à Abidjan est déterminante. Pour le développement web, les deux fonctionnent si la méthode est claire. L'important est de pouvoir échanger facilement et d'obtenir des livrables documentés."),
            ("Combien de devis faut-il demander ?", "Deux ou trois, avec exactement le même cadrage écrit. Au-delà, la comparaison devient chronophage et les écarts viennent surtout de périmètres différents."),
            ("Que doit contenir un contrat de maintenance ?", "Le périmètre couvert, les délais d'intervention, la fréquence des sauvegardes et de leur test, les mises à jour de sécurité et un contact identifié."),
        ],
        "related_services": ["creation-site-web", "referencement-acquisition"],
    },
    {
        "slug": "e-commerce-mobile-money-cote-ivoire",
        "title": "E-commerce et mobile money en Côte d'Ivoire | TECHZEN",
        "description": "Vendre en ligne en Côte d'Ivoire : parcours mobile, paiements, livraison à Abidjan, fiches produits et confiance. À prévoir avant de lancer sa boutique.",
        "h1": "E-commerce et mobile money en Côte d'Ivoire : par où commencer ?",
        "keyword": "e-commerce et mobile money en Côte d'Ivoire",
        "category": "E-commerce",
        "date": "2026-12-12",
        "read_time": "6 min",
        "lead": "Ouvrir une boutique en ligne ne se résume pas à publier un catalogue. Entre les habitudes de paiement, la livraison et la confiance des acheteurs, quelques décisions prises au départ évitent beaucoup de corrections ensuite.",
        "sections": [
            {
                "h2": "Concevoir d'abord pour le téléphone",
                "paras": [
                    "La majorité de vos visiteurs découvriront la boutique sur un écran de téléphone. Un tunnel d'achat conçu pour un grand écran, avec des formulaires longs et des boutons minuscules, perd des commandes à chaque étape.",
                    "Concrètement : des fiches produits qui chargent vite, des photos compressées, un panier visible, peu de champs obligatoires et une confirmation claire. Testez le parcours complet avec une vraie connexion mobile, pas seulement sur le réseau du bureau.",
                ],
                "links": [("création de site e-commerce", "services/site-e-commerce.html")],
            },
            {
                "h2": "Paiements : partez de ce que vous avez contractualisé",
                "paras": [
                    "Paiement mobile, carte bancaire, virement ou paiement à la livraison : chaque moyen suppose un contrat avec un prestataire et une intégration technique. Le site ne peut pas activer un moyen de paiement à votre place.",
                    "Avant de lancer, listez les solutions réellement souscrites par votre entreprise, vérifiez les conditions de règlement et prévoyez un scénario de repli si une transaction échoue. Nous intégrons ensuite les solutions choisies et testons une commande de bout en bout.",
                ],
            },
            {
                "h2": "Livraison, retrait et suivi",
                "paras": [
                    "À Abidjan, beaucoup de commerces combinent livraison et retrait en boutique. Définissez des zones, des délais et des tarifs simples, et dites clairement ce qui se passe en cas d'absence du client.",
                    "Un message de confirmation et un suivi compréhensible réduisent les appels et renforcent la confiance. Ces éléments doivent être prévus dans le cadrage, pas ajoutés après les premières ventes.",
                ],
                "links": [("nos zones d'intervention", "zones-intervention.html")],
            },
            {
                "h2": "Fiches produits, photos et confiance",
                "paras": [
                    "Une fiche produit utile répond aux questions avant qu'elles ne soient posées : dimensions, composition, disponibilité, conditions de retour, délai de livraison. Des photos réelles, prises avec soin, valent mieux que des visuels génériques.",
                    "Affichez aussi vos coordonnées, votre adresse ou votre zone de service, et une politique de confidentialité compréhensible. Ce sont des signaux simples, mais décisifs pour un premier achat.",
                ],
            },
            {
                "h2": "Mesurer pour améliorer",
                "paras": [
                    "Suivez le nombre de commandes, le panier moyen, les abandons de panier et les requêtes qui amènent des visiteurs. Sans ces indicateurs, il est impossible de savoir si un changement de mise en page a amélioré les ventes ou simplement déplacé le problème.",
                    "Un tableau de bord simple, alimenté automatiquement, suffit largement au démarrage.",
                ],
                "links": [("analyse de données et tableaux de bord", "services/analyse-de-donnees.html")],
            },
        ],
        "faq": [
            ("Faut-il obligatoirement une application mobile pour vendre ?", "Non. Une boutique web responsive couvre la grande majorité des usages et évite une installation. Une application se justifie surtout pour des usages répétés ou des fonctions natives."),
            ("Combien de produits faut-il pour démarrer ?", "Mieux vaut un petit catalogue avec des fiches complètes et des photos soignées qu'un catalogue importé sans descriptions. Vous pourrez élargir ensuite sans refondre la boutique."),
            ("Peut-on relier la boutique au stock du magasin ?", "Oui, selon les outils utilisés. La question doit être posée au cadrage pour éviter les doubles saisies et les écarts de disponibilité."),
        ],
        "related_services": ["site-e-commerce", "analyse-de-donnees"],
    },
    {
        "slug": "videosurveillance-entreprise-abidjan",
        "title": "Vidéosurveillance en entreprise à Abidjan | TECHZEN",
        "description": "Installer des caméras de vidéosurveillance à Abidjan : choix des zones, matériel IP, stockage, accès distant sécurisé, information des personnes et maintenance.",
        "h1": "Vidéosurveillance en entreprise à Abidjan : les bonnes questions",
        "keyword": "vidéosurveillance en entreprise à Abidjan",
        "category": "Infrastructure",
        "date": "2026-12-12",
        "read_time": "6 min",
        "lead": "Un système de vidéosurveillance utile ne se juge pas au nombre de caméras, mais à la qualité des images le jour où l'on en a besoin. Voici la démarche que nous suivons avant toute installation.",
        "sections": [
            {
                "h2": "Commencer par les usages, pas par le catalogue",
                "paras": [
                    "Cherchez-vous à dissuader les intrusions, à sécuriser une caisse, à contrôler un accès ou à documenter des incidents de manutention ? Chaque objectif implique un angle de vue, une résolution et une durée de conservation différentes.",
                    "Une visite des locaux permet de repérer les zones sensibles, les contre-jours, les reflets et les points d'alimentation. C'est cette étude qui dimensionne réellement le matériel.",
                ],
                "links": [("installation de caméras de vidéosurveillance", "services/videosurveillance.html")],
            },
            {
                "h2": "Matériel, réseau et alimentation",
                "paras": [
                    "Les caméras IP alimentées en PoE simplifient l'installation : un seul câble transporte données et courant. Encore faut-il des switchs adaptés, une baie propre et un réseau capable d'absorber les flux vidéo sans ralentir les postes de travail.",
                    "C'est pourquoi nos interventions de vidéosurveillance et d'installation réseau sont souvent menées ensemble : un système vidéo fiable repose sur une infrastructure réseau saine.",
                ],
                "links": [("installation de réseaux informatiques", "services/installation-reseaux.html")],
            },
            {
                "h2": "Stockage et accès à distance",
                "paras": [
                    "La durée de conservation dépend de la capacité installée, du nombre de caméras et de la qualité d'image retenue. Elle doit être définie avec vous, en tenant compte des obligations applicables à votre activité.",
                    "L'accès depuis un téléphone est utile, mais il doit être protégé : comptes nominatifs, mots de passe robustes, mise à jour du firmware et aucune exposition inutile sur Internet. Un enregistrement local doit continuer même si la connexion est coupée.",
                ],
            },
            {
                "h2": "Informer et encadrer",
                "paras": [
                    "Avant la mise en service, prévoyez l'information des personnes concernées, la signalétique, la liste des personnes autorisées à consulter les images et une procédure en cas de demande d'extraction.",
                    "Nous vous accompagnons sur ces points d'organisation ; la validation juridique finale relève de votre entreprise et de la réglementation en vigueur en Côte d'Ivoire.",
                ],
            },
            {
                "h2": "Ne pas oublier la maintenance",
                "paras": [
                    "Une caméra sale, un disque plein ou un objectif légèrement déplacé produisent des images inexploitables. Un contrôle périodique, un test de relecture et la vérification des sauvegardes prennent peu de temps et évitent les mauvaises surprises.",
                ],
            },
        ],
        "faq": [
            ("Peut-on installer sans coupure d'activité ?", "Oui. La pose est planifiée pour limiter les nuisances, souvent en dehors des heures d'ouverture, et le câblage existant est réutilisé lorsqu'il est en bon état."),
            ("Combien de temps conserver les images ?", "Cela dépend de votre capacité de stockage et de vos obligations. Nous dimensionnons l'enregistreur avec vous et nous vous laissons valider la durée retenue."),
            ("Faut-il une connexion Internet permanente ?", "Non pour l'enregistrement local, oui pour la consultation à distance. La coupure n'interrompt pas l'enregistrement sur site."),
        ],
        "related_services": ["videosurveillance", "installation-reseaux"],
    },
    {
        "slug": "google-business-profile-abidjan",
        "title": "Google Business Profile à Abidjan : guide | TECHZEN",
        "description": "Créer et optimiser sa fiche Google Business Profile à Abidjan : catégories, photos, horaires, avis et zone de service. Guide pour les entreprises locales.",
        "h1": "Google Business Profile à Abidjan : le guide pour les entreprises locales",
        "keyword": "Google Business Profile à Abidjan",
        "category": "Référencement local",
        "date": "2026-12-12",
        "read_time": "7 min",
        "lead": "Pour une requête de proximité comme « agence web Abidjan » ou « installation caméra Abidjan », les fiches d'établissement apparaissent souvent avant les résultats naturels. C'est le levier local le plus rapide à activer — et il est gratuit.",
        "sections": [
            {
                "h2": "1. Créer ou revendiquer la fiche",
                "paras": [
                    "Rendez-vous sur Google Business Profile avec un compte Google appartenant à l'entreprise, puis recherchez votre nom. Si une fiche existe déjà, demandez-en la propriété ; sinon, créez-la.",
                    "La vérification peut passer par une vidéo, un appel ou un courrier selon les cas. Utilisez un compte professionnel et donnez accès à au moins deux personnes : perdre l'accès à sa fiche est une situation fréquente et évitable.",
                ],
            },
            {
                "h2": "2. Choisir les bonnes catégories",
                "paras": [
                    "La catégorie principale décrit votre activité réelle : c'est l'un des éléments les plus importants pour la pertinence. Les catégories secondaires couvrent vos autres prestations sans diluer le message.",
                    "Renseignez ensuite la liste des services avec une description courte pour chacun. Ces informations aident Google à associer votre fiche à des recherches précises.",
                ],
                "links": [("nos huit prestations", "services.html")],
            },
            {
                "h2": "3. Soigner les informations pratiques",
                "paras": [
                    "Nom exact, adresse ou zone de service, numéro de téléphone ivoirien, site web, horaires habituels et horaires exceptionnels : tout doit être complet et cohérent avec ce qui figure sur votre site et vos supports.",
                    "Cette cohérence — le trio nom, adresse, téléphone — est un repère important pour les résultats locaux. Une divergence entre le site, la fiche et un annuaire crée un signal contradictoire.",
                ],
                "links": [("nos coordonnées", "contact.html")],
            },
            {
                "h2": "4. Ajouter des photos réelles et régulières",
                "paras": [
                    "Locaux, équipe, matériel, interventions, réalisations : des photographies récentes et représentatives aident les clients à se projeter et génèrent davantage de clics. Évitez les visuels génériques.",
                    "Publiez aussi des actualités courtes : nouveau service, chantier terminé, participation à un événement à Abidjan. Une fiche active envoie des signes de vie, à vous comme à vos prospects.",
                ],
            },
            {
                "h2": "5. Demander des avis, et y répondre",
                "paras": [
                    "Après chaque prestation, envoyez le lien court de votre fiche aux clients satisfaits. Un avis détaillé, qui décrit le service rendu et la ville, est plus utile qu'une simple note.",
                    "Répondez à tous les avis, positifs comme négatifs, avec calme et précision. N'achetez jamais de faux avis : au-delà des règles de Google, cela détruit la confiance que la fiche est censée inspirer.",
                ],
            },
            {
                "h2": "6. Mesurer dans le temps",
                "paras": [
                    "Les statistiques de la fiche indiquent comment les clients vous trouvent et quelles actions ils réalisent : appel, itinéraire, visite du site. Croisez ces données avec le rapport Performances de Google Search Console pour comprendre quelles requêtes génèrent des impressions.",
                    "C'est ce suivi mensuel, plus que n'importe quelle astuce ponctuelle, qui fait progresser durablement une présence locale.",
                ],
                "links": [("référencement et acquisition client", "services/referencement-acquisition.html")],
            },
        ],
        "faq": [
            ("Peut-on payer pour apparaître en premier dans les résultats locaux ?", "Non. Google précise qu'il n'existe pas de moyen payant d'obtenir un meilleur classement local. Le travail porte sur la pertinence des informations, les avis, les photos et la notoriété de l'entreprise."),
            ("Combien de temps avant de voir la fiche apparaître ?", "Après vérification, la fiche peut mettre quelques jours à se stabiliser dans les résultats. La progression sur des requêtes concurrentielles se construit ensuite sur plusieurs mois."),
            ("Faut-il un site web si l'on a déjà une fiche ?", "Oui, les deux se complètent : la fiche capte les recherches de proximité immédiates, le site détaille vos prestations, rassure et permet de mesurer les demandes entrantes."),
        ],
        "related_services": ["referencement-acquisition", "creation-site-web"],
    },
    {
        "slug": "base-de-donnees-entreprise-abidjan",
        "title": "Base de données d'entreprise à Abidjan | TECHZEN",
        "description": "Concevoir, héberger et sécuriser une base de données d'entreprise à Abidjan : modèle, sauvegardes, accès, restauration et responsabilités. Guide pratique.",
        "h1": "Base de données d'entreprise à Abidjan : les fondamentaux",
        "keyword": "base de données entreprise Abidjan",
        "category": "Data & infrastructure",
        "date": "2026-12-12",
        "read_time": "7 min",
        "lead": "Derrière une application métier, une boutique en ligne ou un tableau de bord, il y a presque toujours une base de données. Mal conçue, elle devient le point de rupture du projet. Voici ce qu'il faut décider avant d'écrire la première ligne de code.",
        "sections": [
            {
                "h2": "À quoi sert réellement une base de données",
                "paras": [
                    "Une base de données conserve des informations structurées — clients, commandes, stocks, interventions — et permet de les retrouver, de les relier et de les mettre à jour sans les recopier d'un fichier à l'autre. C'est la mémoire de votre système d'information.",
                    "Quand plusieurs personnes travaillent sur les mêmes données, le tableur partagé montre vite ses limites : versions divergentes, écritures simultanées, historique introuvable. Une base de données apporte des règles, des contrôles et une source unique de vérité.",
                ],
                "links": [("nos applications web sur mesure", "services/application-web.html")],
            },
            {
                "h2": "Modéliser avant de choisir un outil",
                "paras": [
                    "La première étape n'est pas technique : listez les objets de votre activité, ce que vous devez enregistrer, qui peut le modifier et quelles questions vous voulez pouvoir poser plus tard. Un schéma simple sur papier suffit souvent à révéler les oublis.",
                    "C'est cette analyse qui détermine ensuite le type de base, les règles d'unicité, les relations entre tables et la durée de conservation. Changer de modèle une fois l'application en production coûte toujours plus cher qu'une journée de cadrage.",
                ],
            },
            {
                "h2": "Hébergement : sur site, chez l'hébergeur ou en infogéré",
                "paras": [
                    "Un serveur installé dans vos locaux à Abidjan donne un contrôle direct, mais suppose une alimentation stable, une climatisation, une surveillance et une personne capable d'intervenir. Une base hébergée ailleurs déplace ces contraintes chez le prestataire, avec des questions de latence et de localisation des données à trancher.",
                    "Nous commençons par vos usages réels : nombre d'utilisateurs, volume, sensibilité des informations, continuité d'activité. La réponse diffère pour un atelier, un cabinet avec plusieurs agences ou une boutique en ligne ouverte en permanence.",
                ],
                "links": [("installation et maintenance de serveurs", "services/logiciels-serveurs.html")],
            },
            {
                "h2": "Sauvegardes : la seule question qui compte",
                "paras": ["Une sauvegarde qui n'a jamais été restaurée n'est pas une sauvegarde. Avant la mise en service, faites valider par écrit :"],
                "bullets": [
                    "La fréquence des sauvegardes et la perte de données maximale acceptable.",
                    "Le lieu de stockage des copies, idéalement distinct du serveur principal.",
                    "La durée de rétention et la procédure d'accès aux archives.",
                    "Un test de restauration planifié, avec la durée réelle constatée.",
                ],
            },
            {
                "h2": "Accès, comptes et confidentialité",
                "paras": [
                    "Créez des comptes nominatifs avec le minimum de droits nécessaires, supprimez les accès génériques partagés et journalisez les opérations sensibles. Un mot de passe de base de données ne doit jamais circuler dans un tableur ou une conversation.",
                    "Pour les données personnelles de clients ou de salariés, définissez qui peut les consulter, pendant combien de temps et comment répondre à une demande de suppression. La validation juridique finale appartient à votre entreprise et à la réglementation applicable en Côte d'Ivoire.",
                ],
            },
            {
                "h2": "De la base de données au pilotage",
                "paras": [
                    "Une base propre devient un levier de décision : ventes par période, délais d'intervention, taux de retour, stock dormant. Encore faut-il que les indicateurs soient définis une fois, documentés, et calculés toujours de la même manière.",
                    "C'est précisément le lien entre notre prestation d'infrastructure et nos tableaux de bord : des données fiables en amont, des chiffres compréhensibles en aval.",
                ],
                "links": [("data, analyse et tableaux de bord", "services/analyse-de-donnees.html")],
            },
        ],
        "faq": [
            ("Une base de données remplace-t-elle Excel ?", "Pas toujours. Pour un suivi personnel et ponctuel, un tableur suffit. Dès que plusieurs personnes écrivent en même temps ou que les données alimentent une application, une base de données devient nécessaire."),
            ("Faut-il obligatoirement un serveur dans nos locaux ?", "Non. Le choix dépend de vos contraintes de disponibilité, de confidentialité et de connectivité. Nous comparons les options avec vous avant de recommander une architecture."),
            ("À quelle fréquence sauvegarder ?", "Cela dépend du volume d'activité que vous acceptez de perdre en cas d'incident. Nous fixons ce seuil avec vous, puis nous dimensionnons la fréquence et testons une restauration complète."),
        ],
        "related_services": ["logiciels-serveurs", "analyse-de-donnees"],
    },
]

# ---------------------------------------------------------------------------
# Couverture geographique : une seule page forte + un tableau de villes.
# Regroupement indicatif (pas de page par ville : ce serait du contenu mince).
# ---------------------------------------------------------------------------
CITY_GROUPS = [
    {
        "zone": "Abidjan — toutes les communes",
        "cities": ["Plateau", "Cocody", "Yopougon", "Marcory", "Treichville", "Adjamé",
                    "Attécoubé", "Port-Bouët", "Koumassi", "Abobo", "Anyama",
                    "Bingerville", "Songon", "Brofodoumé"],
        "text": "Ville prioritaire : état des lieux et interventions sur site, du centre d'affaires aux zones industrielles et à la périphérie.",
    },
    {
        "zone": "Centre & axe nord",
        "cities": ["Yamoussoukro", "Bouaké", "Katiola", "Dimbokro", "Toumodi", "Daoukro", "Béoumi", "Sakassou"],
        "text": "Déplacements regroupés par secteur ; développement, data et référencement assurés à distance sans limitation de ville.",
    },
    {
        "zone": "Littoral & sud",
        "cities": ["Grand-Bassam", "Aboisso", "Dabou", "Jacqueville", "Grand-Lahou",
                    "Sassandra", "San-Pédro", "Tabou", "Soubré"],
        "text": "Sites éloignés, ports et unités de transformation : la préparation à distance réduit le temps d'intervention sur place.",
    },
    {
        "zone": "Ouest & centre-ouest",
        "cities": ["Daloa", "Gagnoa", "Man", "Duékoué", "Guiglo", "Issia", "Vavoua", "Séguéla", "Zuénoula"],
        "text": "Contraintes de liaison et d'alimentation prises en compte avant toute proposition de serveur, de réseau ou de caméras.",
    },
    {
        "zone": "Nord & savanes",
        "cities": ["Korhogo", "Ferkessédougou", "Boundiali", "Odienné", "Mankono", "Tingréla"],
        "text": "Interventions matérielles planifiées ; sauvegardes et supervision conçues pour fonctionner malgré les coupures de connexion.",
    },
    {
        "zone": "Est & Zanzan",
        "cities": ["Abengourou", "Agnibilékrou", "Bondoukou", "Bettié", "Transua"],
        "text": "Même méthode, même documentation, quel que soit l'éloignement : un interlocuteur unique et un planning validé à l'avance.",
    },
]

CITY_NOTE = (
    "Cette liste est indicative et non exhaustive : nous étudions une intervention "
    "dans n'importe quelle ville de Côte d'Ivoire. Elle est volontairement regroupée "
    "sur une seule page plutôt que déclinée en dizaines de pages identiques, afin "
    "d'éviter le contenu mince et de garder une information réellement utile."
)


# ---------------------------------------------------------------------------
# Zones d'intervention : une seule page forte, avec du contenu distinct par zone
# (plutot que des pages quasi identiques, sanctionnees comme du contenu mince)
# ---------------------------------------------------------------------------
ZONES = [
    {
        "name": "Le Plateau",
        "kind": "Quartier d'affaires · Abidjan",
        "text": "Bureaux, cabinets et sièges d'entreprise : les besoins portent souvent sur une présence web soignée, un réseau structuré et la sécurisation des accès aux locaux. Les interventions sont planifiées pour ne pas perturber l'activité pendant les heures de bureau.",
        "services": ["creation-site-web", "installation-reseaux"],
    },
    {
        "name": "Cocody",
        "kind": "Résidentiel & tertiaire · Abidjan",
        "text": "Commerces de proximité, cabinets médicaux et structures de services cherchent surtout à être trouvés localement et à proposer une prise de contact simple. La fiche d'établissement Google et un site rapide sur mobile y font une différence immédiate.",
        "services": ["referencement-acquisition", "creation-site-web"],
    },
    {
        "name": "Yopougon",
        "kind": "Zone mixte & industrielle · Abidjan",
        "text": "Entrepôts, ateliers et points de vente combinent souvent des besoins de vidéosurveillance, de couverture Wi-Fi et de suivi des stocks. Nous commençons par une visite technique pour relever les contraintes du bâtiment avant de proposer du matériel.",
        "services": ["videosurveillance", "installation-reseaux"],
    },
    {
        "name": "Marcory & Treichville",
        "kind": "Commerce & logistique · Abidjan",
        "text": "Pour les activités commerciales à fort passage, la priorité est la continuité : réseau fiable, systèmes de caisse accessibles, sauvegardes régulières et boutique en ligne reliée aux stocks quand c'est pertinent.",
        "services": ["site-e-commerce", "logiciels-serveurs"],
    },
    {
        "name": "Adjamé, Attécoubé & Port-Bouët",
        "kind": "Commerces & flux · Abidjan",
        "text": "Dans les zones de forte circulation, l'enjeu est souvent de couvrir correctement les accès et les zones de stockage, tout en gardant des images exploitables malgré la lumière changeante et la poussière.",
        "services": ["videosurveillance", "installation-reseaux"],
    },
    {
        "name": "Bingerville & Grand-Bassam",
        "kind": "Périphérie d'Abidjan",
        "text": "Sur des sites plus étendus, la distance entre les bâtiments et la qualité de la liaison réseau déterminent l'architecture retenue. Les déplacements sont regroupés et planifiés avec vous pour limiter les interruptions.",
        "services": ["installation-reseaux", "logiciels-serveurs"],
    },
    {
        "name": "Bouaké, Yamoussoukro, San-Pédro, Korhogo, Daloa",
        "kind": "Autres villes de Côte d'Ivoire",
        "text": "Pour les installations matérielles hors d'Abidjan, nous étudions le déplacement au cas par cas : état des lieux à distance, planning regroupé et documentation envoyée avant l'intervention. Les prestations de développement, de référencement et d'analyse de données se déroulent entièrement à distance.",
        "services": ["application-web", "analyse-de-donnees"],
    },
    {
        "name": "Tout le pays, à distance",
        "kind": "Prestations sans déplacement",
        "text": "Création de sites web, applications métier, e-commerce, référencement et tableaux de bord peuvent être menés où que vous soyez en Côte d'Ivoire, avec des points d'avancement en visioconférence et des livrables documentés.",
        "services": ["application-web", "analyse-de-donnees"],
    },
]

# Groupes de questions pour la page FAQ (contenu unique, sans duplication de pages)
from site_data import HOME_FAQ, SERVICES  # noqa: E402

FAQ_GROUPS = [("L'agence et les projets", HOME_FAQ)] + [
    (s["short"], s["faq"]) for s in SERVICES
]
