# TECHZEN — plan de mots-clés et suivi des positions

> Document généré automatiquement par `python3 scripts/build.py`.
> Source unique : `scripts/content_seo.py` (`USER_KEYWORDS`, `KEYWORD_TARGETS`, `KEYWORD_PLAN`, `PRIMARY_KEYWORDS`, `CITY_GROUPS`).

## 1. Ce qu'il faut savoir avant de parler de « premiers sur Google »

**Aucune position ne peut être garantie.** Google rappelle qu'il n'existe pas de méthode pour classer un site premier, que les résultats dépendent de la requête, du lieu et de l'appareil, et qu'il faut généralement plusieurs semaines pour mesurer l'effet d'une modification. Ce document ne fixe donc pas de promesse de classement : il associe à chaque requête une page dédiée, un contenu utile et un suivi mesurable.

Sources officielles : [SEO Starter Guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide), [Influencing title links](https://developers.google.com/search/docs/appearance/title-link), [Search Essentials](https://developers.google.com/search/docs/essentials), [Creating helpful, people-first content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content), [Link best practices](https://developers.google.com/search/docs/crawling-indexing/links-crawlable).

## 2. Vos 11 mots-clés : un terme = une page

Ces termes ont été fournis par le client. Chacun figure **dans le `<title>` et le `<h1>`** de sa page cible ; `check_site.py` le vérifie à chaque génération.

| Terme demandé | Page cible |
| --- | --- |
| `site internet` | `services/creation-site-web.html` |
| `application` | `services/application-web.html` |
| `reseaux` | `services/installation-reseaux.html` |
| `data` | `services/analyse-de-donnees.html` |
| `base de données` | `ressources/base-de-donnees-entreprise-abidjan.html` |
| `boutique en ligne` | `services/site-e-commerce.html` |
| `caméra` | `services/videosurveillance.html` |
| `vidéo surveillance` | `services/videosurveillance.html` |
| `logiciel` | `services/logiciels-serveurs.html` |
| `serveur` | `services/logiciels-serveurs.html` |
| `référencement` | `services/referencement-acquisition.html` |

## 3. Villes cibles : Toutes les villes de Côte d'Ivoire, principalement Abidjan

Ville prioritaire : **Abidjan**. Les autres villes sont couvertes, sans créer de page par ville (pratique de « doorway pages » / contenu mince). Une seule page forte, `zones-intervention.html`, regroupe les secteurs avec un contenu distinct et une liste de villes couvertes.

| Secteur | Villes couvertes |
| --- | --- |
| Abidjan — toutes les communes | Plateau, Cocody, Yopougon, Marcory, Treichville, Adjamé, Attécoubé, Port-Bouët, Koumassi, Abobo, Anyama, Bingerville, Songon, Brofodoumé |
| Centre & axe nord | Yamoussoukro, Bouaké, Katiola, Dimbokro, Toumodi, Daoukro, Béoumi, Sakassou |
| Littoral & sud | Grand-Bassam, Aboisso, Dabou, Jacqueville, Grand-Lahou, Sassandra, San-Pédro, Tabou, Soubré |
| Ouest & centre-ouest | Daloa, Gagnoa, Man, Duékoué, Guiglo, Issia, Vavoua, Séguéla, Zuénoula |
| Nord & savanes | Korhogo, Ferkessédougou, Boundiali, Odienné, Mankono, Tingréla |
| Est & Zanzan | Abengourou, Agnibilékrou, Bondoukou, Bettié, Transua |

Les prestations **site internet, application, data, base de données, boutique en ligne et référencement** sont réalisables à distance dans n'importe quelle ville. Les prestations **réseaux, caméra / vidéo surveillance, logiciel et serveur** donnent lieu à un déplacement planifié, étudié au cas par cas.

## 4. Cartographie complète des requêtes suivies

| Mot-clé ciblé | Page | Intention | Priorité |
| --- | --- | --- | --- |
| site internet | `services/creation-site-web.html` | Terme demandé par le client | Client |
| application | `services/application-web.html` | Terme demandé par le client | Client |
| reseaux | `services/installation-reseaux.html` | Terme demandé par le client | Client |
| data | `services/analyse-de-donnees.html` | Terme demandé par le client | Client |
| base de données | `ressources/base-de-donnees-entreprise-abidjan.html` | Terme demandé par le client | Client |
| boutique en ligne | `services/site-e-commerce.html` | Terme demandé par le client | Client |
| caméra | `services/videosurveillance.html` | Terme demandé par le client | Client |
| vidéo surveillance | `services/videosurveillance.html` | Terme demandé par le client | Client |
| logiciel | `services/logiciels-serveurs.html` | Terme demandé par le client | Client |
| serveur | `services/logiciels-serveurs.html` | Terme demandé par le client | Client |
| référencement | `services/referencement-acquisition.html` | Terme demandé par le client | Client |
| agence digitale à Abidjan | `index.html` | Commerciale | Haute |
| agence web Côte d'Ivoire | `a-propos.html` | Commerciale | Moyenne |
| site internet Abidjan | `services/creation-site-web.html` | Locale / transactionnelle | Haute |
| site vitrine entreprise Abidjan | `services/creation-site-web.html` | Transactionnelle | Moyenne |
| application web sur mesure Abidjan | `services/application-web.html` | Transactionnelle | Haute |
| application métier Côte d'Ivoire | `services/application-web.html` | Commerciale | Moyenne |
| boutique en ligne Abidjan | `services/site-e-commerce.html` | Transactionnelle | Haute |
| site e-commerce Côte d'Ivoire | `services/site-e-commerce.html` | Transactionnelle | Haute |
| installation réseau informatique Abidjan | `services/installation-reseaux.html` | Locale / travaux | Haute |
| câblage réseau entreprise Abidjan | `services/installation-reseaux.html` | Locale / travaux | Moyenne |
| caméra de vidéo surveillance Abidjan | `services/videosurveillance.html` | Locale / travaux | Haute |
| caméra IP entrepôt Abidjan | `services/videosurveillance.html` | Locale / travaux | Moyenne |
| installation serveur PME Abidjan | `services/logiciels-serveurs.html` | Locale / travaux | Haute |
| logiciel métier entreprise Côte d'Ivoire | `services/logiciels-serveurs.html` | Commerciale | Moyenne |
| référencement site web Abidjan | `services/referencement-acquisition.html` | Commerciale | Haute |
| agence SEO Côte d'Ivoire | `services/referencement-acquisition.html` | Commerciale | Moyenne |
| data analyse de données Abidjan | `services/analyse-de-donnees.html` | Commerciale | Haute |
| tableau de bord reporting Abidjan | `services/analyse-de-donnees.html` | Commerciale | Moyenne |
| base de données entreprise Abidjan | `ressources/base-de-donnees-entreprise-abidjan.html` | Informationnelle | Haute |
| sauvegarde base de données Côte d'Ivoire | `ressources/base-de-donnees-entreprise-abidjan.html` | Informationnelle | Moyenne |
| combien coûte un site internet à Abidjan | `ressources/combien-coute-site-web-abidjan.html` | Informationnelle | Haute |
| comment choisir une agence web à Abidjan | `ressources/choisir-agence-web-abidjan.html` | Informationnelle | Haute |
| e-commerce mobile money Côte d'Ivoire | `ressources/e-commerce-mobile-money-cote-ivoire.html` | Informationnelle | Moyenne |
| vidéo surveillance entreprise Abidjan | `ressources/videosurveillance-entreprise-abidjan.html` | Informationnelle | Moyenne |
| Google Business Profile Abidjan | `ressources/google-business-profile-abidjan.html` | Informationnelle | Haute |
| site internet Bouaké Yamoussoukro Daloa | `zones-intervention.html` | Locale | Moyenne |
| réseau informatique toutes les villes de Côte d'Ivoire | `zones-intervention.html` | Locale | Moyenne |
| devis site internet Abidjan | `contact.html` | Transactionnelle | Haute |
| FAQ agence digitale Abidjan | `faq.html` | Informationnelle | Moyenne |

Règles appliquées : une requête principale par page, présence du mot-clé dans le `<title>` et le `<h1>`, titre unique et concis, description unique, une seule page par intention (pas de cannibalisation), maillage interne avec des ancres descriptives.

## 5. Ce qui a été ajouté au site pour ces requêtes

- 8 pages de prestation, titres et H1 alignés sur vos termes exacts (`site internet`, `application`, `reseaux`, `data`, `boutique en ligne`, `caméra`, `vidéo surveillance`, `logiciel`, `serveur`, `référencement`).
- `ressources/` : 6 guides de fond, dont **`base-de-donnees-entreprise-abidjan.html`** créé spécialement pour le terme « base de données ».
- `services.html` : section « Vos mots-clés » reliant chaque terme à sa page (maillage interne avec ancres descriptives).
- `zones-intervention.html` : **une seule page locale solide** avec un contenu distinct par secteur, plutôt qu'une série de pages quasi identiques (contenu mince).
- `faq.html` : questions regroupées par thème avec données structurées `FAQPage`.
- `contact.html`, `a-propos.html`, `services.html` : titres recentrés sur les requêtes visées.
- Données structurées : `ProfessionalService` avec `hasOfferCatalog`, `BlogPosting` pour les guides, `FAQPage`, `BreadcrumbList`.
- Maillage interne : accueil → guides, guides → prestations, prestations → guides liés, pied de page → ressources / zones / FAQ.

## 6. Contrôle automatique

```bash
python3 scripts/check_site.py
```

Le script vérifie pour chaque page : terme cible présent dans le titre **et** le `<h1>`, longueur du titre et de la description, unicité des métadonnées, un seul `<h1>`, canonical, données structurées, liens internes valides, absence de page orpheline, cohérence avec `sitemap.xml`. Il vérifie en plus que les 11 termes fournis sont portés par leur page cible et que la ville prioritaire figure sur la page zones.

## 7. Suivi mensuel dans Google Search Console

| Mois | Requêtes avec impressions | Clics | CTR moyen | Position moyenne | Pages indexées | Demandes de devis |
| --- | --- | --- | --- | --- | --- | --- |
| M1 | | | | | | |
| M2 | | | | | | |
| M3 | | | | | | |

Méthode : rapport **Performances → Recherche**, filtre pays = Côte d'Ivoire et appareil = mobile ; exporter le CSV chaque mois. Une page avec beaucoup d'impressions mais peu de clics doit voir son `<title>` et sa description retravaillés. Une requête en position 8–15 mérite un contenu complémentaire et des liens internes supplémentaires.

## 8. Prochaines actions recommandées

1. Domaine canonique confirme : `https://www.techzen.ci` (hebergement TPEcloud). Creer la propriete de domaine Search Console et verifier les redirections `http` -> `https` et `techzen.ci` -> `www.techzen.ci`.
2. Créer la propriété de domaine dans Google Search Console et soumettre `sitemap.xml`.
3. Optimiser la fiche **Google Business Profile** (catégorie, photos réelles, avis, zone de service).
4. Publier un nouveau guide par mois sur une question client réelle, et ajouter des études de cas avec résultats vérifiables.
5. Obtenir des liens locaux légitimes (institutions, partenaires, presse économique ivoirienne).
6. Ne jamais acheter de liens, bourrer les titres de mots-clés ou publier des pages dupliquées par ville.

## 9. À adapter avec vous

Liste de mots-clés **validée par le client** : `site internet`, `application`, `reseaux`, `data`, `base de données`, `boutique en ligne`, `caméra`, `vidéo surveillance`, `logiciel`, `serveur`, `référencement`. Cible géographique : Toutes les villes de Côte d'Ivoire, principalement Abidjan.

Pour aller plus loin, il manque encore : le domaine définitif (`www` / sans `www`), les vraies coordonnées, des photos réelles, 2–3 études de cas avec chiffres vérifiables, et une fiche Google Business Profile optimisée. Si un terme ou une ville doit passer en priorité, dites-le : je réorganise les titres, le maillage interne et les pages sans recréer de doublons.
