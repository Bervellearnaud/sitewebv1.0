# -*- coding: utf-8 -*-
"""
Toutes les donnees editees du site TECHZEN.

Ce fichier est la source unique du contenu. Apres modification, regenerateur :
    python3 scripts/build.py

Les valeurs marquees "A REMPLACER" sont des donnees provisoires :
domaine, e-mail, telephone, adresse exacte, raisons sociales, etc.
"""

CONFIG = {
    "brand": "TECHZEN",
    "baseline": "Agence digitale à Abidjan",
    "mission": "Digitaliser toutes les entreprises du pays",
    # La capture des parametres mail confirme le domaine techzen.ci.
    # >>> A CONFIRMER : choix final www / sans www, puis regenerer avec --domain <<<
    "site_url": "https://www.techzen.ci",
    # Adresse de reception des demandes du formulaire (fournie par le client)
    "email": "mysupport@techzen.ci",
    # >>> A REMPLACER par les autres coordonnees reelles de l'agence <<<
    "phone": "+225 XX XX XX XX XX",
    "phone_href": "tel:+2250000000000",
    "address": "Abidjan, Côte d'Ivoire",
    "legal_name": "TECHZEN (raison sociale à compléter)",
    "host": "Hébergeur (nom et coordonnées à compléter)",
    "lang": "fr",
    "locale": "fr_CI",
    "lastmod": "2026-12-12",
}

CATEGORIES = [
    {"id": "web", "label": "Web & commerce"},
    {"id": "infra", "label": "Infrastructure & sécurité"},
    {"id": "growth", "label": "Croissance & pilotage"},
]

SERVICES = [
    {
        "slug": "creation-site-web",
        "short": "Création de site web",
        "h1": "Création de site internet à Abidjan pour votre entreprise",
        "title": "Site internet à Abidjan : création de site web | TECHZEN",
        "description": "Site internet vitrine rapide, mobile et bien référencé pour les entreprises d'Abidjan et de Côte d'Ivoire. Cadrage, mise en ligne et formation.",
        "eyebrow": "Site vitrine & présence en ligne",
        "icon": "globe",
        "category": "web",
        "lead": "Un site clair, rapide et facile à faire évoluer, pensé pour vos clients en Côte d'Ivoire et prêt à être trouvé sur Google.",
        "intro": [
            "Pour beaucoup de clients, votre site web est le premier contact avec votre entreprise. Il doit charger vite sur un téléphone, afficher l'essentiel sans détour et inspirer confiance : qui vous êtes, ce que vous faites, où vous trouver et comment vous joindre.",
            "TECHZEN conçoit des sites vitrines sur mesure pour les entreprises d'Abidjan : artisans, PME, cabinets, commerces, institutions. Nous travaillons le contenu, la structure et la technique ensemble, pour que le site soit agréable à lire pour un visiteur et compréhensible pour les moteurs de recherche.",
        ],
        "deliverables": [
            ("Audit & cadrage", "Vos objectifs, vos clients, vos concurrents locaux et l'arborescence de vos pages."),
            ("Design sur mesure", "Maquettes à votre image, cohérentes avec vos supports et lisibles sur petit écran."),
            ("Intégration responsive", "HTML, CSS et JavaScript propres, sans dépendance inutile, compatibles mobile et desktop."),
            ("Contenus & SEO de base", "Titres, descriptions, données structurées, sitemap et bonnes pratiques d'indexation."),
            ("Mise en ligne", "Configuration HTTPS, nom de domaine, hébergement, redirections et vérification finale."),
            ("Formation & suivi", "Prise en main, documentation et possibilité d'un contrat de maintenance."),
        ],
        "steps": [
            ("Écoute", "Un échange pour comprendre votre activité et ce que vous attendez du site."),
            ("Proposition", "Arborescence, maquette, périmètre et devis détaillé, sans surprise."),
            ("Réalisation", "Design, développement, relecture des contenus et tests sur plusieurs appareils."),
            ("Publication", "Mise en ligne, soumission à Google Search Console et accompagnement après le lancement."),
        ],
        "faq": [
            ("Combien de temps faut-il pour créer un site ?", "Un site vitrine se construit généralement en deux à quatre semaines, selon le nombre de pages, la disponibilité des contenus et la rapidité des validations. Le calendrier est fixé avec vous au moment du devis."),
            ("Pourrai-je modifier mes textes et mes photos ?", "Oui. Nous vous formons à la mise à jour des contenus et, si vous souhaitez une interface d'administration, nous intégrons un outil adapté à votre équipe."),
            ("J'ai déjà acheté mon nom de domaine et mon hébergement : est-ce un problème ?", "Au contraire, c'est une bonne base. Nous travaillons avec votre hébergeur, configurons le domaine, le HTTPS et les redirections, puis vous restez propriétaire de l'ensemble."),
            ("Combien coûte un site web ?", "Le tarif dépend du nombre de pages, des fonctionnalités et de l'accompagnement souhaité. Chaque projet fait l'objet d'un devis personnalisé et détaillé, remis après un premier échange gratuit."),
        ],
    },
    {
        "slug": "application-web",
        "short": "Création d'application web",
        "h1": "Création d'application web sur mesure à Abidjan",
        "title": "Application web sur mesure à Abidjan | TECHZEN",
        "description": "TECHZEN développe des applications web métier à Abidjan : gestion interne, CRM, stocks, portails clients et tableaux de bord accessibles depuis un navigateur.",
        "eyebrow": "Outils métier & automatisation",
        "icon": "code",
        "category": "web",
        "lead": "Remplacez les fichiers éparpillés et les tâches répétitives par un outil métier conçu pour votre façon de travailler.",
        "intro": [
            "Quand une entreprise grandit, les tableurs et les échanges par messagerie montrent leurs limites : doubles saisies, informations perdues, difficulté à savoir où en est un dossier. Une application web centralise vos processus dans un outil unique, accessible depuis n'importe quel navigateur.",
            "Nous développons des applications sur mesure pour les organisations d'Abidjan et de Côte d'Ivoire : suivi de commandes, gestion de stocks, CRM, espace client, gestion de flotte, planning d'interventions ou reporting interne. Le périmètre est défini avec les utilisateurs, pas imposé par un logiciel générique.",
        ],
        "deliverables": [
            ("Analyse des processus", "Cartographie de vos flux de travail, des rôles et des règles de gestion réelles."),
            ("Prototype & maquettes", "Écrans validés avec vos équipes avant d'écrire la première ligne de code."),
            ("Architecture & données", "Modèle de données, comptes utilisateurs, droits d'accès et sauvegardes."),
            ("Développement", "Fonctionnalités prioritaires livrées par étapes, avec des démonstrations régulières."),
            ("Tests & sécurité", "Tests fonctionnels, protection des accès, journalisation et chiffrement des échanges."),
            ("Déploiement & formation", "Mise en production, documentation et accompagnement des utilisateurs."),
        ],
        "steps": [
            ("Cadrage", "Atelier avec les utilisateurs pour décrire les besoins et prioriser les fonctionnalités."),
            ("Conception", "Maquettes, modèle de données et choix techniques validés ensemble."),
            ("Itérations", "Livraisons successives, tests et ajustements au fil des retours."),
            ("Exploitation", "Mise en production, formation, corrections et évolutions futures."),
        ],
        "faq": [
            ("Application web ou application mobile : que choisir ?", "Une application web fonctionne dans le navigateur, sans installation, et convient à la grande majorité des usages internes. Si un usage terrain hors connexion ou des fonctions natives sont nécessaires, nous étudions avec vous la solution la plus pertinente."),
            ("Où sont hébergées nos données ?", "Sur le serveur de votre choix : chez votre hébergeur, dans vos locaux ou chez un fournisseur cloud. Nous définissons avec vous les sauvegardes, les accès et la politique de confidentialité."),
            ("Pouvez-vous reprendre un outil existant ?", "Oui. Nous commençons par un audit de l'existant, puis nous proposons soit une reprise progressive, soit une refonte, selon l'état du code et la valeur des données à conserver."),
            ("L'application pourra-t-elle évoluer ?", "Oui. Le code est structuré par modules afin d'ajouter des fonctionnalités ou d'interfacer l'outil avec d'autres services (comptabilité, paiement, messagerie) sans tout reconstruire."),
        ],
    },
    {
        "slug": "site-e-commerce",
        "short": "Création de site e-commerce",
        "h1": "Création de boutique en ligne en Côte d'Ivoire",
        "title": "Boutique en ligne & site e-commerce à Abidjan | TECHZEN",
        "description": "Boutique en ligne adaptée au marché ivoirien : catalogue, panier, paiements mobiles et carte, gestion des commandes et livraison à Abidjan. Devis par TECHZEN.",
        "eyebrow": "Vente en ligne & paiements locaux",
        "icon": "cart",
        "category": "web",
        "lead": "Vendez en ligne avec un parcours d'achat simple, des paiements adaptés à vos clients et un back-office que votre équipe maîtrise.",
        "intro": [
            "Le commerce en ligne progresse vite à Abidjan, mais les habitudes d'achat sont spécifiques : navigation majoritairement mobile, paiement mobile, retrait en boutique ou livraison organisée par le commerçant. Une boutique performante doit tenir compte de ces réalités dès sa conception.",
            "TECHZEN crée des sites e-commerce pour les commerces, marques et distributeurs de Côte d'Ivoire : catalogue produit, tunnel de commande clair, gestion des stocks et des livraisons, et intégration des moyens de paiement que vous avez contractualisés auprès de vos prestataires.",
        ],
        "deliverables": [
            ("Catalogue produits", "Catégories, fiches détaillées, variantes, photos optimisées et recherche interne."),
            ("Parcours d'achat", "Panier, commande en quelques étapes, confirmation et suivi par e-mail ou SMS."),
            ("Paiements", "Intégration des solutions de paiement mobile et par carte souscrites par votre entreprise."),
            ("Back-office", "Commandes, stocks, clients, retours et export des données commerciales."),
            ("Livraison & retrait", "Zones, tarifs, points de retrait et suivi adaptés à votre organisation à Abidjan et au-delà."),
            ("SEO & acquisition", "Fiches produits indexables, données structurées et suivi des conversions."),
        ],
        "steps": [
            ("Cadrage commercial", "Produits, prix, zones de livraison, moyens de paiement et processus de préparation."),
            ("Conception", "Maquettes du parcours d'achat et organisation du catalogue."),
            ("Développement", "Boutique, paiements, back-office et tests de commande de bout en bout."),
            ("Lancement", "Mise en ligne, formation, suivi des premières ventes et optimisations."),
        ],
        "faq": [
            ("Quels moyens de paiement peuvent être intégrés ?", "Nous intégrons les solutions que votre entreprise a contractées : paiement mobile, carte bancaire, virement ou paiement à la livraison. Nous vous accompagnons dans les échanges techniques avec le prestataire choisi."),
            ("Puis-je gérer mes stocks et mes commandes moi-même ?", "Oui, le back-office est prévu pour une utilisation quotidienne par votre équipe, avec une formation à la prise en main."),
            ("Le site fonctionnera-t-il correctement sur téléphone ?", "Oui. Le tunnel d'achat est conçu en priorité pour le mobile : pages légères, boutons lisibles et formulaire réduit au minimum."),
            ("Peut-on connecter la boutique à ma comptabilité ou à mon stock en magasin ?", "Oui, selon les outils utilisés. Nous étudions les interfaces possibles dès le cadrage pour éviter les doubles saisies."),
        ],
    },
    {
        "slug": "installation-reseaux",
        "short": "Installation réseaux",
        "h1": "Installation de réseaux informatiques à Abidjan",
        "title": "Installation de réseaux informatiques à Abidjan | TECHZEN",
        "description": "Conception, câblage et configuration de réseaux d'entreprise à Abidjan : Wi-Fi professionnel, switchs, routeurs, VLAN et sécurité. Intervention TECHZEN.",
        "eyebrow": "Infrastructure & connectivité",
        "icon": "network",
        "category": "infra",
        "lead": "Un réseau stable et documenté, dimensionné pour vos usages actuels et pour ce que votre entreprise deviendra.",
        "intro": [
            "Un réseau mal dimensionné se traduit par des coupures, des impressions qui bloquent, une visioconférence qui saccade et des données difficiles à sécuriser. Tout commence par une étude du site : nombre de postes, disposition des locaux, usages et besoins de séparation des accès.",
            "TECHZEN accompagne les entreprises d'Abidjan dans la conception et le déploiement de leur infrastructure : câblage structuré, baie de brassage, Wi-Fi professionnel, routeurs, switchs, segmentation et règles de sécurité. Chaque intervention se termine par des tests et une documentation remise à votre équipe.",
        ],
        "deliverables": [
            ("Audit du site", "État des lieux des locaux, du matériel existant, des débits et des besoins par service."),
            ("Plan de câblage", "Implantation des prises, de la baie et des points d'accès Wi-Fi, avec repérage."),
            ("Fourniture & pose", "Matériel adapté au budget, installation soignée et tests de continuité."),
            ("Configuration", "Routeur, switchs, VLAN, Wi-Fi invité, adressage et qualité de service."),
            ("Sécurisation", "Mots de passe d'administration, pare-feu, segmentation et mises à jour."),
            ("Documentation", "Schéma réseau, inventaire, identifiants remis en main propre et préconisations."),
        ],
        "steps": [
            ("Visite technique", "Relevé sur place et recueil des contraintes métiers."),
            ("Proposition", "Schéma d'architecture, matériel, planning et devis."),
            ("Déploiement", "Pose, configuration et tests, en limitant l'interruption de votre activité."),
            ("Recette", "Vérification des performances, remise de la documentation et passation."),
        ],
        "faq": [
            ("Intervenez-vous dans tous les quartiers d'Abidjan ?", "Oui, nous intervenons à Abidjan et dans ses environs (Plateau, Cocody, Yopougon, Marcory, Treichville, Bingerville, entre autres). Pour les autres villes du pays, le déplacement est étudié au cas par cas."),
            ("Fournissez-vous le matériel ?", "Nous pouvons proposer le matériel ou travailler avec celui que vous avez déjà acheté. Dans les deux cas, le choix est validé avec vous avant toute commande."),
            ("Combien de temps dure une installation ?", "Une petite structure peut être équipée en une à deux journées. Les sites plus étendus nécessitent un planning précis, communiqué avant le démarrage des travaux."),
            ("Assurez-vous la maintenance ?", "Oui, un suivi peut être prévu : contrôle périodique, mises à jour, remplacement préventif et assistance en cas d'incident."),
        ],
    },
    {
        "slug": "videosurveillance",
        "short": "Caméras de vidéosurveillance",
        "h1": "Installation de caméras et de vidéo surveillance à Abidjan",
        "title": "Caméra & vidéo surveillance à Abidjan | TECHZEN",
        "description": "Installation de caméras IP et de systèmes de vidéosurveillance pour bureaux, commerces et entrepôts à Abidjan : étude, pose, accès distant sécurisé et maintenance.",
        "eyebrow": "Sécurité des locaux",
        "icon": "camera",
        "category": "infra",
        "lead": "Voir ce qui se passe dans vos locaux, depuis vos bureaux ou à distance, avec une installation fiable et correctement configurée.",
        "intro": [
            "La vidéosurveillance n'est pas seulement une question de caméras : angles de vue, éclairage, stockage des enregistrements, alimentation et accès à distance déterminent l'utilité réelle du système. Une installation approximative produit des images inexploitables au moment où l'on en a besoin.",
            "TECHZEN installe des systèmes de vidéosurveillance IP pour les commerces, bureaux, entrepôts et sites industriels d'Abidjan. Nous dimensionnons le matériel, posons le câblage, configurons l'enregistrement et sécurisons les accès distants, tout en vous accompagnant sur les obligations d'information et de confidentialité applicables à votre site.",
        ],
        "deliverables": [
            ("Étude des zones", "Points sensibles, angles de vue, conditions de lumière et objectifs de couverture."),
            ("Choix du matériel", "Caméras IP, enregistreur, disques de stockage et alimentation adaptés au site."),
            ("Pose & câblage", "Fixation, cheminement des câbles, alimentation PoE et intégration au réseau."),
            ("Configuration", "Qualité d'image, plages horaires, détection de mouvement et comptes utilisateurs."),
            ("Accès distant", "Consultation sécurisée depuis un téléphone ou un poste autorisé, sans exposition inutile sur Internet."),
            ("Formation & maintenance", "Prise en main, consignes d'usage, contrôle périodique et intervention en cas de panne."),
        ],
        "steps": [
            ("Visite & besoins", "Identification des zones à couvrir et des usages attendus."),
            ("Étude technique", "Plan d'implantation, matériel, capacité de stockage et devis."),
            ("Installation", "Pose, raccordement, configuration et essais en conditions réelles."),
            ("Livraison", "Formation, remise des accès et des consignes de confidentialité."),
        ],
        "faq": [
            ("Puis-je consulter les caméras depuis mon téléphone ?", "Oui. Nous configurons un accès distant protégé pour les appareils autorisés, avec des comptes nominatifs et des mots de passe robustes."),
            ("Combien de temps les images sont-elles conservées ?", "La durée dépend de la capacité de stockage installée et de vos obligations. Nous la définissons ensemble lors de l'étude, en veillant au respect de la réglementation en vigueur."),
            ("Que se passe-t-il en cas de coupure Internet ?", "L'enregistrement local continue sur l'enregistreur. Seule la consultation à distance est interrompue pendant la coupure."),
            ("L'installation est-elle possible dans un bâtiment déjà occupé ?", "Oui. Nous planifions la pose pour limiter les nuisances, souvent en dehors des heures d'activité, et nous réutilisons le câblage existant lorsqu'il est en bon état."),
        ],
    },
    {
        "slug": "logiciels-serveurs",
        "short": "Logiciels & serveurs",
        "h1": "Installation de logiciels et de serveurs à Abidjan",
        "title": "Logiciel & serveur à Abidjan : installation | TECHZEN",
        "description": "Installation et maintenance de serveurs et logiciels métier pour les entreprises ivoiriennes : sauvegardes, sécurité et supervision.",
        "eyebrow": "Systèmes & exploitation",
        "icon": "server",
        "category": "infra",
        "lead": "Des systèmes installés proprement, sauvegardés automatiquement et documentés, pour que votre activité ne dépende pas d'un seul poste.",
        "intro": [
            "Un serveur ou un logiciel métier mal installé fonctionne souvent… jusqu'au premier incident. Mises à jour absentes, sauvegardes jamais testées, comptes partagés et documentation inexistante rendent la reprise longue et coûteuse.",
            "TECHZEN installe et configure les briques logiciels et serveurs des PME d'Abidjan : systèmes d'exploitation, bases de données, outils collaboratifs, logiciels de gestion, sauvegardes et supervision. Nous intervenons sur site ou sur une infrastructure cloud, selon vos contraintes de confidentialité et de budget.",
        ],
        "deliverables": [
            ("Audit de l'existant", "Inventaire des postes, serveurs, logiciels, licences et sauvegardes actuelles."),
            ("Architecture", "Choix entre serveur local, hébergement ou cloud, et dimensionnement des ressources."),
            ("Installation", "Système, services réseau, bases de données et logiciels métier paramétrés."),
            ("Comptes & droits", "Annuaire, groupes, permissions et procédures d'arrivée et de départ des collaborateurs."),
            ("Sauvegardes", "Planification, chiffrement, stockage externe et test régulier de restauration."),
            ("Supervision", "Alertes sur l'espace disque, les services critiques et la disponibilité des machines."),
        ],
        "steps": [
            ("Diagnostic", "Revue technique et identification des risques prioritaires."),
            ("Plan d'action", "Architecture cible, calendrier, impacts et devis."),
            ("Déploiement", "Installation, migration des données et tests de bout en bout."),
            ("Exploitation", "Documentation, formation et maintenance préventive."),
        ],
        "faq": [
            ("Vaut-il mieux un serveur sur site ou dans le cloud ?", "Cela dépend de votre connectivité, de la sensibilité de vos données et de votre budget. Nous comparons les deux options avec vous, chiffres à l'appui, avant toute décision."),
            ("Nos sauvegardes sont-elles vraiment restaurables ?", "Nous mettons en place des sauvegardes automatiques et nous testons périodiquement une restauration complète : une sauvegarde non testée n'est pas une garantie."),
            ("Pouvez-vous migrer nos anciennes données ?", "Oui. La migration est préparée sur un environnement de test, validée avec vous, puis réalisée avec une procédure de retour en arrière."),
            ("Intervenez-vous en urgence ?", "Un contrat de maintenance peut prévoir des délais d'intervention et un contact dédié en cas d'incident. Les modalités sont définies au moment du devis."),
        ],
    },
    {
        "slug": "referencement-acquisition",
        "short": "Référencement & acquisition client",
        "h1": "Référencement & acquisition client à Abidjan",
        "title": "Référencement & acquisition client à Abidjan | TECHZEN",
        "description": "SEO local, Google Business Profile, contenus et campagnes pour générer des demandes qualifiées en Côte d'Ivoire. Suivi transparent dans Google Search Console.",
        "eyebrow": "Visibilité & croissance",
        "icon": "trend",
        "category": "growth",
        "lead": "Être trouvé au moment où un client à Abidjan cherche exactement ce que vous proposez — et mesurer ce que cela vous rapporte.",
        "intro": [
            "Un site bien construit ne suffit pas : encore faut-il qu'il apparaisse sur les requêtes que vos prospects utilisent réellement. Le référencement local combine des fondations techniques, des pages utiles, une fiche d'établissement Google soignée et la confiance accumulée au fil des projets et des avis clients.",
            "TECHZEN accompagne les entreprises ivoiriennes sur toute la chaîne : configuration de Google Search Console, recherche de mots-clés, optimisation des pages, contenus éditoriaux, suivi des performances et, si pertinent, campagnes publicitaires. Les actions et les résultats sont documentés dans un reporting mensuel lisible.",
        ],
        "deliverables": [
            ("Audit technique", "Exploration, indexation, vitesse, mobile, canonical et données structurées."),
            ("Recherche de mots-clés", "Requêtes locales à intention commerciale, priorisées par potentiel et concurrence."),
            ("Optimisation on-page", "Titres, contenus, maillage interne, images et pages dédiées par service."),
            ("Google Business Profile", "Création ou optimisation de la fiche, photos, catégories, zone de service et avis."),
            ("Contenus & autorité", "Guides pratiques, études de cas réelles et partenariats locaux de qualité."),
            ("Mesure", "Search Console, statistiques de trafic, suivi des demandes de devis et reporting mensuel."),
        ],
        "steps": [
            ("Audit", "Photographie de l'existant et des positions sur vos requêtes cibles."),
            ("Stratégie", "Choix des requêtes, plan de contenus et priorisation des actions."),
            ("Exécution", "Corrections techniques, optimisation des pages et publication régulière."),
            ("Suivi", "Analyse des impressions, clics et conversions, puis ajustements chaque mois."),
        ],
        "faq": [
            ("Pouvez-vous garantir la première place sur Google ?", "Non, et personne ne peut le faire honnêtement. Google rappelle qu'aucune méthode ne garantit une première position : les résultats dépendent de la requête, de la localisation, de la concurrence et de la qualité perçue des pages. Notre engagement porte sur des actions mesurables, un suivi transparent et une progression durable."),
            ("Au bout de combien de temps voit-on des résultats ?", "L'indexation des nouvelles pages prend généralement quelques jours à quelques semaines. Les premiers mouvements sur des requêtes peu concurrentielles apparaissent souvent dans les premières semaines ; les positions sur des requêtes plus disputées se construisent sur plusieurs mois."),
            ("La Search Console fait-elle monter le site dans les résultats ?", "Non, c'est un outil de diagnostic et de communication avec Google : il sert à vérifier l'indexation, soumettre un sitemap et comprendre les requêtes qui génèrent des impressions. Le gain vient des corrections et des contenus que ces données permettent de décider."),
            ("Faut-il aussi faire de la publicité ?", "Les campagnes peuvent accélérer les premiers contacts pendant que le référencement naturel se construit. Elles restent optionnelles et font l'objet d'un budget distinct, validé avec vous."),
        ],
    },
    {
        "slug": "analyse-de-donnees",
        "short": "Analyse de données",
        "h1": "Data et analyse de données à Abidjan : pilotez votre activité",
        "title": "Data & analyse de données à Abidjan | TECHZEN",
        "description": "Data, analyse de données et reporting à Abidjan : centralisez vos indicateurs dans des tableaux de bord fiables pour décider plus vite. Devis TECHZEN.",
        "eyebrow": "Pilotage & décision",
        "icon": "chart",
        "category": "growth",
        "lead": "Passer des chiffres dispersés à quelques indicateurs fiables, disponibles chaque semaine sans ressaisie manuelle.",
        "intro": [
            "La plupart des entreprises disposent déjà de données : ventes, devis, stocks, interventions, fréquentation du site web, campagnes. Le problème est rarement le manque d'informations, plutôt leur dispersion et le temps passé à reconstruire le même rapport chaque mois.",
            "TECHZEN structure vos sources, définit avec vous les indicateurs utiles et construit des tableaux de bord lisibles : chiffre d'affaires, panier moyen, délais, taux de transformation, taux de disponibilité, suivi des demandes entrantes. L'objectif n'est pas de produire plus de graphiques, mais de raccourcir le chemin entre un chiffre et une décision.",
        ],
        "deliverables": [
            ("Audit des sources", "Inventaire des fichiers, logiciels et bases de données, et évaluation de leur fiabilité."),
            ("Définition des KPI", "Choix des indicateurs, règles de calcul et responsabilités de validation."),
            ("Centralisation", "Collecte automatisée, nettoyage et modèle de données unique."),
            ("Tableaux de bord", "Vues adaptées à la direction et aux équipes, lisibles sur mobile."),
            ("Automatisation", "Rapports périodiques envoyés sans intervention manuelle."),
            ("Formation", "Lecture des indicateurs, interprétation et autonomie sur les outils."),
        ],
        "steps": [
            ("Cadrage", "Questions de pilotage et décisions à améliorer en priorité."),
            ("Données", "Connexion des sources, nettoyage et contrôle de qualité."),
            ("Restitution", "Maquettes de tableaux de bord, itérations avec les utilisateurs."),
            ("Adoption", "Mise à disposition, formation et ajustement des indicateurs."),
        ],
        "faq": [
            ("Avec quels outils travaillez-vous ?", "Nous nous adaptons à votre environnement : tableurs, bases de données relationnelles, outils de visualisation ou développement d'un tableau de bord sur mesure. Le choix dépend de votre volume de données et de vos compétences internes."),
            ("Nos données sont-elles confidentielles ?", "Oui. Les accès sont nominatifs, les transferts chiffrés et l'hébergement choisi avec vous. Nous limitons les données collectées à ce qui est nécessaire aux indicateurs définis."),
            ("Nous n'avons pas encore de données propres : est-ce bloquant ?", "Non. Nous commençons souvent par fiabiliser deux ou trois sources essentielles, puis nous élargissons progressivement le périmètre."),
            ("Combien de temps avant un premier tableau de bord ?", "Un premier jeu d'indicateurs peut être disponible en quelques semaines, une fois les sources identifiées et accessibles. Le calendrier précis est fixé au cadrage."),
        ],
    },
]

PILLARS = [
    ("pin", "Ancrés à Abidjan", "Une équipe qui connaît le tissu économique ivoirien, vos contraintes de connectivité, de paiement et de déplacement, et qui peut se rendre sur site."),
    ("layers", "Un interlocuteur pour tout", "Du site web au réseau, du serveur à l'acquisition : un seul pilotage, une vision cohérente de votre infrastructure et de votre communication."),
    ("check", "Du cadrage à l'après-projet", "Audit, devis détaillé, réalisation par étapes, documentation, formation et maintenance. Vous savez à chaque étape ce qui est livré."),
    ("shield", "Des choix durables", "Des technologies standard, documentées et sans dépendance inutile, pour que votre outil reste évolutif et que vous restiez propriétaire de vos données."),
]

PROCESS = [
    ("01", "Écoute & audit", "Nous partons de votre activité, de vos clients et de vos outils actuels, pas d'un modèle tout fait."),
    ("02", "Proposition claire", "Périmètre, calendrier, livrables et devis détaillé. Vous validez avant tout engagement."),
    ("03", "Réalisation par étapes", "Des points d'avancement réguliers, des démonstrations et des corrections intégrées au fur et à mesure."),
    ("04", "Mise en service & suivi", "Livraison, documentation, formation, mise en ligne et accompagnement dans la durée."),
]

HOME_FAQ = [
    ("Quels sont les services proposés par TECHZEN ?", "Création de sites web, d'applications web et de sites e-commerce, installation de réseaux et de caméras de vidéosurveillance, installation de logiciels et serveurs, référencement et acquisition client, et analyse de données. Chaque service dispose d'une page dédiée avec le détail des prestations."),
    ("Où intervenez-vous ?", "TECHZEN est basée à Abidjan et intervient dans l'ensemble du district autonome et de la Côte d'Ivoire. Les prestations à distance (web, référencement, données) sont possibles partout dans le pays ; les installations matérielles font l'objet d'un déplacement planifié."),
    ("J'ai déjà un nom de domaine et un hébergement, pouvez-vous travailler dessus ?", "Oui. Nous configurons votre domaine, activons le HTTPS, mettons en place les redirections et déployons le site sur votre hébergement. Vous restez propriétaire de vos accès."),
    ("Comment se déroule un premier contact ?", "Un échange gratuit permet de comprendre votre besoin et vos contraintes. Nous vous remettons ensuite une proposition avec le périmètre, le calendrier et un devis détaillé, sans engagement."),
    ("Le référencement est-il inclus dans la création d'un site ?", "Les fondations techniques sont incluses : sémantique, titres, vitesse, sitemap, données structurées et configuration de Google Search Console. Le travail de fond (contenus, autorité, suivi mensuel) fait l'objet d'un accompagnement dédié."),
    ("Pouvez-vous garantir la première position sur Google ?", "Non. Aucune agence sérieuse ne peut garantir une position : Google le rappelle explicitement. Ce que nous garantissons, c'est une base technique saine, des contenus utiles, une stratégie locale et un suivi transparent des résultats dans le temps."),
]

ABOUT_VALUES = [
    ("Proximité", "Comprendre le terrain ivoirien, parler le langage de vos équipes et rester joignable après la mise en ligne."),
    ("Utilité", "Une technologie n'a de valeur que si elle résout un problème concret : gagner du temps, vendre, sécuriser, décider."),
    ("Transparence", "Un périmètre écrit, un devis détaillé, des comptes rendus et des accès qui vous appartiennent."),
    ("Transmission", "Documenter, former et rendre vos équipes autonomes plutôt que créer une dépendance."),
]
