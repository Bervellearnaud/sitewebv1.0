# TECHZEN — Référencement, Google Search Console et objectif « premier sur Google »

> Document de travail pour la mise en ligne du site (domaine et hébergement déjà achetés).
> Public cible : entreprises de Côte d'Ivoire, priorité Abidjan. Langue : français.
> À lire avec le `README.md` du projet.

---

## 0. Réponse franche : peut-on « passer premier sur Google » ?

**Non, personne ne peut le garantir — et Google le dit lui-même.** La documentation officielle précise qu'il n'existe aucun secret qui classe automatiquement un site premier, que personne ne peut garantir une première position, et qu'il faut se méfier de tout prestataire qui le promet ([Do you need an SEO?](https://developers.google.com/search/docs/fundamentals/do-i-need-seo), [SEO Starter Guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide)). Google n'accepte pas d'argent pour inclure ou classer un site dans les résultats naturels ; payer pour Google Ads n'améliore pas le référencement organique ([même source](https://developers.google.com/search/docs/fundamentals/do-i-need-seo)).

Pourquoi c'est impossible à promettre :

- Les résultats varient selon **la requête exacte, la localisation, la langue, l'appareil, l'historique et le moment** de la recherche ([How Google Search works](https://developers.google.com/search/docs/fundamentals/how-search-works)). « Premier sur Google » n'a donc de sens que pour une requête, un lieu et un appareil donnés.
- L'indexation elle-même n'est pas garantie : Google explore, analyse et choisit la version canonique d'une page, mais certaines pages ne sont pas indexées ([même source](https://developers.google.com/search/docs/fundamentals/how-search-works)).
- Google recommande d'attendre **quelques semaines** pour évaluer l'effet d'une modification ; certains changements prennent effet en quelques heures, d'autres en plusieurs mois ([SEO Starter Guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide)).

### Objectif réaliste à viser à la place

| Horizon | Objectif mesurable |
| --- | --- |
| S1–S4 | 22/22 pages indexées ; requête de marque « TECHZEN », « TECHZEN Abidjan » en 1re position ; fiche Google Business Profile visible |
| M1–M3 | Premières impressions puis premiers clics sur des requêtes longues et locales ; 5 à 10 avis clients réels ; 4 à 6 contenus publiés |
| M3–M6 | Top 10 puis top 3 sur 5 à 8 requêtes longue traîne (« installation caméra de surveillance Abidjan », etc.) ; demandes de devis entrantes |
| M6–M12 | Consolidation du top 3 local, présence dans le « pack local » Google Maps, progression sur des requêtes plus concurrentielles |

Pour une agence locale, **le levier le plus rapide est souvent le pack local (Google Maps)**, pas la 1re place organique nationale. Google classe les résultats locaux principalement selon **pertinence, distance et notoriété**, et rappelle qu'on ne peut pas payer pour améliorer ce classement ([Améliorer votre classement local](https://support.google.com/business/answer/7091?hl=fr-CA)).

---

## 1. Ce qui est déjà en place dans le site livré

| Élément | Où | Intérêt |
| --- | --- | --- |
| 22 pages indexables + 1 page 404 en `noindex` | racine + `services/` + `ressources/` | Une page par intention de recherche locale |
| `title` et `description` uniques, un seul `<h1>`, hiérarchie de titres | toutes les pages | Compréhension du sujet, taux de clic dans les résultats |
| Balises `canonical`, `robots`, Open Graph / Twitter, image 1200×630 | `<head>` de chaque page | Évite les doublons, améliore le partage social |
| `sitemap.xml` (22 URL) + `robots.txt` | racine | Découverte et exploration |
| Données structurées `ProfessionalService`, `WebSite`, `Service`, `FAQPage`, `BreadcrumbList`, `ContactPage` | JSON-LD | Aide Google à comprendre l'activité, la zone desservie et les prestations |
| Maillage interne | cartes, pages liées, fil d'Ariane, pied de page | Diffusion de la popularité interne, découverte des pages |
| HTML sémantique, accessibilité, mobile-first | `styles.css`, `main.js` | Expérience utilisateur, notamment sur téléphone |
| Zéro dépendance externe, polices système, SVG inline | `assets/` | Chargement rapide, meilleures Core Web Vitals |
| `404.html`, mentions légales, favicons, manifest | racine | Confiance, ergonomie, propreté technique |
| Script de contrôle | `scripts/check_site.py` | Détecte liens morts, métadonnées dupliquées, incohérences de sitemap |
| Exemple de configuration serveur | `deploy/.htaccess.example` | HTTPS, redirection canonique, compression, cache |

✅ **Domaine canonique confirmé : `https://www.techzen.ci`** (TPEcloud). ⚠️ Les **coordonnées** (téléphone, adresse, raison sociale, horaires) restent provisoires : corrigez-les avant de soumettre le site et de créer la fiche Google (voir `README.md`, section 4). Des données fausses dans le JSON-LD nuiraient à la cohérence locale.

---

## 2. Google Search Console : procédure pas à pas

La Search Console est un **outil de diagnostic et de communication** avec Google. Elle ne fait pas monter un site toute seule : elle permet de voir ce qui bloque l'indexation, quelles requêtes génèrent des impressions, et donc **quelles corrections décider**.

### 2.1 Pré-requis (à faire avant de créer la propriété)

1. Activer **HTTPS** chez l'hébergeur (certificat souvent gratuit).
2. Décider une bonne fois pour toutes de l'URL canonique : `https://www.votre-domaine.ci` **ou** `https://votre-domaine.ci`. Une seule version sert le site ; toutes les autres redirigent en **301**.
3. Régénérer le site avec ce domaine : `python3 scripts/build.py --domain https://www.votre-domaine.ci`.
4. Téléverser les fichiers publics, puis vérifier que `https://www.votre-domaine.ci/robots.txt` et `/sitemap.xml` répondent bien en `200`.
5. Utiliser un **compte Google professionnel** appartenant à l'entreprise (pas le compte personnel d'un prestataire) et donner accès à au moins deux personnes.
6. Ne jamais partager vos identifiants DNS / hébergeur / Google dans un e-mail ou un chat : saisissez-les vous-même dans les interfaces officielles.

### 2.2 Créer la propriété (méthode recommandée : propriété de domaine)

1. Aller sur **<https://search.google.com/search-console>** → *Ajouter une propriété* → choisir **Domaine** (colonne de droite), saisir `votre-domaine.ci` (sans `https://`, sans `www`).
2. Google fournit un jeton de la forme `google-site-verification=xxxxxxxx`. Chez votre registrar (là où le nom de domaine a été acheté), ajouter un **enregistrement DNS TXT** avec ce jeton, généralement sur l'hôte `@` (ou le nom indiqué par Google). Laisser la propagation se faire : quelques minutes à 24 h.
3. Revenir sur Search Console → **Vérifier**. Ne supprimez jamais cet enregistrement TXT ensuite.

Pourquoi la propriété de domaine ? Elle agrège les données de **tous les protocoles, sous-domaines et chemins** (`http`, `https`, `www`, non-`www`) en une seule vue, ce qui évite de sous-estimer le trafic ; Google la recommande, avec une vérification DNS simplifiée chez de nombreux registrars ([Domain properties](https://developers.google.com/search/blog/2019/02/announcing-domain-wide-data-in-search), [Auto-DNS verification](https://developers.google.com/search/blog/2019/09/auto-dns-verification)).

**Alternative** si l'accès DNS est compliqué : propriété **Préfixe d'URL** (`https://www.votre-domaine.ci/`) vérifiée par fichier HTML à la racine ou balise `<meta>` dans le `<head>`. Les méthodes DNS TXT/CNAME, fichier et meta sont documentées par Google ([Site Verification API](https://developers.google.com/site-verification/v1/getting_started)). Inconvénient : les données sont fractionnées selon le protocole et le sous-domaine.

### 2.3 Soumettre le sitemap

1. Menu **Sitemaps** (Exploration) → champ « Ajouter un sitemap » → saisir `sitemap.xml` → **Envoyer**.
2. Attendre le statut **Réussi** et vérifier le nombre d'URL découvertes (13 attendues pour ce site). L'API Search Console permet aussi de soumettre un sitemap programmatiquement ([Sitemaps: submit](https://developers.google.com/webmaster-tools/v1/sitemaps/submit)).
3. Si statut « Erreur » : contrôler que le fichier est accessible publiquement, en UTF-8, et que les URL correspondent **exactement** au domaine canonique.

Un sitemap aide à la découverte ; ce n'est **pas** un facteur de classement.

### 2.4 Accélérer l'indexation des pages importantes

1. Barre **Inspecter une URL** → coller l'URL de l'accueil → **Demander une indexation**. Répéter pour `services.html`, `contact.html` et les 3–4 pages de service prioritaires.
2. Le quota de demandes manuelles est limité : inutile de soumettre les 22 pages une par une, Google découvrira les autres par les liens internes et le sitemap.
3. Après quelques jours, tester dans Google : `site:votre-domaine.ci`. Si rien n'apparaît, consulter le rapport **Pages** pour comprendre l'exclusion (noindex, redirection, 404, doublon canonique, erreur serveur).

### 2.5 Relier les autres outils

- **Google Analytics 4** (ou équivalent respectueux de la vie privée) : conversions « demande de devis », pages vues, provenance géographique.
- **Google Business Profile** : indispensable pour une agence locale (section 3).
- **Bing Webmaster Tools** : facultatif, peut importer la propriété Google.

### 2.6 Le rituel de suivi (30 min par mois)

| Rapport | Ce qu'on regarde | Action déclenchée |
| --- | --- | --- |
| **Performances → Recherche** | Impressions, clics, CTR, position moyenne ; filtres pays = Côte d'Ivoire, appareil = mobile, requêtes contenant « abidjan » | Une page avec beaucoup d'impressions mais peu de clics → retravailler `title` + `description` |
| **Performances → Pages** | Pages qui génèrent des impressions | Renforcer le maillage interne vers les pages qui décollent |
| **Indexation → Pages** | Nombre de pages indexées / exclues et motifs | Corriger chaque motif d'exclusion technique |
| **Expérience → Core Web Vitals** | LCP, INP, CLS sur mobile | Compresser les images, réduire le JS, corriger les décalages de mise en page |
| **Liens** | Liens internes et externes | Compléter le maillage vers les pages de service |
| **Sitemaps** | Statut et URL découvertes | Re-soumettre après une refonte |
| **Sécurité et actions manuelles** | Alertes éventuelles | Réagir immédiatement |

Repères officiels de qualité perçue : **LCP ≤ 2,5 s**, **INP ≤ 200 ms**, **CLS ≤ 0,1**, mesurés au 75e percentile des visites, séparément sur mobile et desktop ([Web Vitals](https://web.dev/articles/vitals)).

Exporter chaque mois le rapport Performances en CSV : c'est votre historique, bien plus fiable que des captures d'écran de positions.

---

## 3. Google Business Profile : le levier n°1 pour Abidjan

Le « pack local » (carte + 3 fiches) apparaît avant ou à côté des résultats naturels pour les requêtes de proximité. Pour « agence digitale Abidjan », c'est souvent là que se joue le premier contact.

1. Créer ou revendiquer la fiche sur **<https://www.google.com/business/>**.
2. **Catégorie principale** la plus juste (ex. « Agence de marketing digital », « Société de création de sites web »), puis catégories secondaires pour les autres prestations.
3. Renseigner intégralement : nom exact, adresse ou zone de service, téléphone ivoirien, site web, horaires (y compris jours fériés), description, liste des 8 services, attributs, lien de prise de rendez-vous/devis.
4. Ajouter des **photos réelles** : locaux, équipe, chantiers réseau/vidéosurveillance, captures de projets (avec autorisation client). Des photos récentes génèrent plus de clics.
5. **Avis** : demander un avis à chaque client satisfait avec le lien court de la fiche, répondre à tous les avis, ne jamais en acheter. Les avis positifs et les réponses aident la visibilité locale.
6. Publier des **actualités** (posts) : nouveau service, réalisation, guide pratique, événement à Abidjan.
7. Cohérence **NAP** (Nom, Adresse, Téléphone) identique sur le site, la fiche, les annuaires et les réseaux sociaux. Toute divergence crée un signal contradictoire.

Google résume le classement local en trois facteurs — pertinence, distance, notoriété — et recommande informations complètes, vérification, horaires à jour, réponses aux avis et photos ; il précise aussi qu'il n'existe **aucun moyen payant** d'obtenir un meilleur classement local ([Aide Google Profil d'entreprise](https://support.google.com/business/answer/7091?hl=fr-CA)).

---

## 4. Mots-clés : viser la longue traîne locale

> 📌 **Plan complet et suivi mensuel : `SEO-MOTS-CLES.md`** (généré depuis `scripts/content_seo.py`). Il reprend les **11 mots-clés validés par le client**, les décline en 40 requêtes suivies et couvre **toutes les villes de Côte d'Ivoire, Abidjan en priorité**, avec une grille de suivi des positions. Les termes exacts sont placés dans les `<title>` et `<h1>` ; `check_site.py` le vérifie.

### Les 11 mots-clés validés par le client

| Terme exact | Page porteuse | Dans `<title>` et `<h1>` |
| --- | --- | --- |
| site internet | `services/creation-site-web.html` | ✅ |
| application | `services/application-web.html` | ✅ |
| reseaux | `services/installation-reseaux.html` | ✅ |
| data | `services/analyse-de-donnees.html` | ✅ |
| base de données | `ressources/base-de-donnees-entreprise-abidjan.html` | ✅ |
| boutique en ligne | `services/site-e-commerce.html` | ✅ |
| caméra | `services/videosurveillance.html` | ✅ |
| vidéo surveillance | `services/videosurveillance.html` | ✅ |
| logiciel | `services/logiciels-serveurs.html` | ✅ |
| serveur | `services/logiciels-serveurs.html` | ✅ |
| référencement | `services/referencement-acquisition.html` | ✅ |

> 🎯 **Villes cibles : toutes les villes de Côte d'Ivoire, principalement Abidjan.** Une seule page `zones-intervention.html` couvre 51 villes regroupées par secteur. Nous ne créons **pas** une page par ville : ce serait du contenu mince / « doorway pages », contraire aux consignes de Google. Les déclinaisons « terme + Abidjan » sont suivies dans Search Console avec un filtre pays = Côte d'Ivoire.

Ne visez pas « site web » ou « agence digitale » seuls : ce sont des requêtes nationales/internationales très disputées. Une requête précise + une ville + une intention commerciale convertit mieux.

| Requête cible | Page correspondante | Intention |
| --- | --- | --- |
| agence digitale Abidjan / agence web Côte d'Ivoire | `index.html`, `a-propos.html` | Trouver un partenaire global |
| création site web Abidjan / site vitrine entreprise CI | `services/creation-site-web.html` | Acheter une prestation |
| développement application web Abidjan | `services/application-web.html` | Acheter une prestation |
| création site e-commerce Côte d'Ivoire / boutique en ligne Abidjan | `services/site-e-commerce.html` | Acheter une prestation |
| installation réseau entreprise Abidjan / câblage informatique | `services/installation-reseaux.html` | Intervention locale |
| installation caméra de vidéosurveillance Abidjan | `services/videosurveillance.html` | Intervention locale |
| installation serveur / infogérance PME Abidjan | `services/logiciels-serveurs.html` | Intervention locale |
| référencement site web Abidjan / agence SEO Côte d'Ivoire | `services/referencement-acquisition.html` | Acheter une prestation |
| analyse de données / tableau de bord entreprise CI | `services/analyse-de-donnees.html` | Acheter une prestation |
| combien coûte un site web à Abidjan ? | `ressources/combien-coute-site-web-abidjan.html` ✅ | Question / comparaison |
| comment choisir une agence web à Abidjan | `ressources/choisir-agence-web-abidjan.html` ✅ | Question / comparaison |
| e-commerce mobile money Côte d'Ivoire | `ressources/e-commerce-mobile-money-cote-ivoire.html` ✅ | Question |
| vidéosurveillance entreprise Abidjan | `ressources/videosurveillance-entreprise-abidjan.html` ✅ | Question |
| Google Business Profile Abidjan | `ressources/google-business-profile-abidjan.html` ✅ | Question |
| base de données entreprise Abidjan | `ressources/base-de-donnees-entreprise-abidjan.html` ✅ | Question |
| agence web Cocody / Plateau / Yopougon | `zones-intervention.html` ✅ | Proximité |

Règles appliquées dans le site : une requête principale par page, cohérence entre URL, `title`, `<h1>` et premier paragraphe, pas de deux pages en concurrence sur le même mot-clé, maillage interne depuis l'accueil et le pied de page.

---

## 5. Contenu : publier pour des humains, régulièrement

Google privilégie les contenus **utiles, originaux et démontrant une expertise de terrain** (expérience, expertise, autorité, confiance), et déconseille le contenu produit en masse pour manipuler les classements ([Creating helpful, reliable, people-first content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content)). Le guide SEO officiel insiste sur la qualité rédactionnelle, l'organisation en sections et l'unicité du contenu ([SEO Starter Guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide)).

Rythme conseillé : **2 contenus par mois**, rédigés ou relus par l'agence, avec des exemples ivoiriens. Six guides sont déjà en ligne dans `ressources/` ; les idées ci-dessous constituent la suite du calendrier éditorial.

Idées de sujets à fort potentiel local :

1. *Combien coûte un site web pour une PME à Abidjan ?* (avec votre propre grille de tarifs)
2. *E-commerce en Côte d'Ivoire : paiements mobiles, livraison et confiance*
3. *Vidéosurveillance en entreprise : bonnes pratiques et cadre à respecter en CI*
4. *Checklist réseau informatique pour une PME qui déménage à Abidjan*
5. *Sauvegardes et continuité d'activité : le minimum vital pour une PME ivoirienne*
6. *Google Business Profile : guide pratique pour les commerces d'Abidjan*
7. *Études de cas réelles* : « refonte du site de X : + de demandes de devis en 3 mois » (chiffres vérifiables, autorisation écrite du client)
8. *Comprendre les rapports Google Search Console quand on débute*

Bonnes pratiques : titre descriptif (pas de promesse sensationnaliste), photos réelles compressées en WebP/AVIF avec `alt` et dimensions, auteur identifiable, date de mise à jour, pas de copier-coller de concurrents, ajout d'une section FAQ quand c'est pertinent, lien vers la page de service correspondante. La section « Ressources » existe désormais (`ressources.html`). Pour ajouter un guide, créez une entrée dans `ARTICLES` (`scripts/content_seo.py`) puis relancez `python3 scripts/build.py` : la page, le sitemap et le maillage interne sont mis à jour automatiquement.

---

## 6. Autorité locale et liens : qualité, jamais quantité

À faire :

- Fiche Google Business Profile complète et active (cf. section 3).
- Annuaires et institutions crédibles : Chambre de Commerce et d'Industrie de Côte d'Ivoire, CGECI, annuaires professionnels sérieux, incubateurs et écoles partenaires.
- Partenariats réels : hébergeurs, intégrateurs, agences complémentaires, fournisseurs de matériel réseau.
- Presse économique locale et interventions (conférences, formations, podcasts) avec lien vers le site.
- Témoignages clients avec lien, études de cas, citations de vos experts.
- Réseaux sociaux professionnels avec le même NAP et un lien vers le site.

À éviter : achat de liens, réseaux de sites privés (PBN), annuaires automatiques, échanges de liens massifs, « soumission à 1 000 moteurs », faux avis. Google recommande explicitement la méfiance envers ces pratiques ([Do you need an SEO?](https://developers.google.com/search/docs/fundamentals/do-i-need-seo)). Méfiez-vous également des outils tiers qui prétendent détenir des données internes de Google ou garantir des performances ([Third-party SEO tools](https://developers.google.com/search/docs/fundamentals/third-party-seo)).

---

## 7. Checklist technique permanente

- [ ] HTTPS actif, certificat renouvelé, aucune ressource en `http://`
- [ ] Une seule URL canonique, redirections 301 en place, canonical cohérents avec le domaine réel
- [ ] `/robots.txt` et `/sitemap.xml` accessibles, sitemap soumis et « Réussi »
- [ ] 22 pages indexées, 404 en `noindex`, pas de `noindex` sur une page commerciale
- [ ] Core Web Vitals dans les seuils sur mobile (LCP ≤ 2,5 s, INP ≤ 200 ms, CLS ≤ 0,1)
- [ ] Images WebP/AVIF compressées, dimensions renseignées, `loading="lazy"` sous la ligne de flottaison
- [ ] CSS/JS minifiés en production, cache navigateur et compression activés
- [ ] Données structurées testées dans l'outil de test des résultats enrichis, aucune erreur signalée dans Search Console
- [ ] NAP identique sur le site, la fiche Google et les annuaires ; coordonnées réelles partout (y compris dans le JSON-LD)
- [ ] Liens internes : chaque page de service est liée depuis l'accueil, le hub et le pied de page
- [ ] Formulaires, e-mails et numéros de téléphone testés sur un vrai mobile
- [ ] Enregistrement DNS TXT de vérification Google conservé
- [ ] Mentions légales et politique de confidentialité complétées et validées

---

## 8. Calendrier et indicateurs de suivi

| Période | Actions | Indicateurs |
| --- | --- | --- |
| **J0** | Domaine définitif, HTTPS, 301, déploiement, propriété de domaine GSC, sitemap soumis, fiche Google créée, GA4 en place | 22 URL dans le sitemap, statut « Réussi », fiche vérifiée |
| **S1–S2** | Inspection d'URL sur 5–6 pages clés, test `site:`, corrections d'indexation, 1er contenu, 1res demandes d'avis | Pages indexées, absence d'erreurs d'exploration |
| **M1** | 2 contenus, photos réelles, 5 avis, vérification des Core Web Vitals | Impressions > 0, premières requêtes longues traîne, 1ers clics |
| **M2–M3** | 4–6 contenus, optimisation des `title` à faible CTR, partenariats locaux | Positions moyennes sur 10 requêtes cibles, CTR, demandes de devis |
| **M4–M6** | Études de cas, pages locales/quartiers si pertinent, amélioration du maillage | Top 10 puis top 3 sur 5–8 requêtes, appels depuis la fiche Google |
| **M6–M12** | Consolidation, mise à jour des contenus, revue technique trimestrielle | Trafic organique qualifié, nombre de devis signés attribuables au web |

Mesurer **les devis et les appels**, pas seulement les positions. Une 8e place sur une requête qui amène des clients vaut mieux qu'une 1re place sur une requête que personne ne tape.

Rappel utile : Google indique qu'il faut généralement quelques semaines pour juger l'effet d'une modification, et que certains changements mettent plusieurs mois à se refléter ([SEO Starter Guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide)).

---

## 9. À ne jamais faire

| Pratique | Pourquoi |
| --- | --- |
| « Je vous garantis la 1re place » | Google affirme que personne ne peut le garantir ; fuyez ce prestataire ([source](https://developers.google.com/search/docs/fundamentals/do-i-need-seo)) |
| Bourrage de mots-clés, texte caché, cloaking | Contenu écrit pour les robots, contraire aux consignes officielles |
| Achat de liens / faux avis / fermes de contenu | Risque de sanction et de perte de confiance |
| Contenu IA publié en masse sans valeur ajoutée | Considéré comme une manipulation des classements ([source](https://developers.google.com/search/docs/fundamentals/creating-helpful-content)) |
| Coordonnées ou avis fictifs | Nuit à la cohérence locale et à la confiance (E-E-A-T) |
| Multiplier les propriétés Search Console et les domaines | Données éclatées, historique perdu |
| Changer de domaine ou refondre le site tous les 6 mois | Perte des signaux accumulés |
| Croire que Google Ads améliore le naturel | Aucun effet sur le classement organique ([source](https://developers.google.com/search/docs/fundamentals/do-i-need-seo)) |

---

## 10. Ce qu'il me faut de votre part pour la suite

1. ✅ **Domaine reçu : `https://www.techzen.ci`** (`www` retenu, hébergement TPEcloud). Reste à confirmer que `http` et `techzen.ci` redirigent bien en 301 vers cette URL.
2. **Les vraies coordonnées** : e-mail, téléphone, adresse complète, horaires, raison sociale, numéro d'immatriculation, nom de l'hébergeur.
3. **Votre logo** (SVG de préférence), photos des locaux/équipe/interventions, charte si elle existe.
4. **Vos références** : 2–3 réalisations avec l'accord du client, et les avis que vous pouvez publier.
5. **Vos engagements commerciaux réels** : délais, formules de maintenance, fourchettes de prix, zones d'intervention confirmées.
6. **Le lien de votre fiche Google Business Profile** (ou le droit de la créer avec vous).
7. **La personne qui publiera les contenus** et la fréquence possible (objectif : 2 par mois).
8. ✅ **Liste de mots-clés reçue** : site internet, application, reseaux, data, base de données, boutique en ligne, caméra, vidéo surveillance, logiciel, serveur, référencement — cible : toutes les villes, principalement Abidjan. Reste à prioriser un terme ou un secteur si vous le souhaitez.
9. La confirmation que le **mot de passe SMTP** a été saisi sur l'hébergement (`api/config.local.php`) — sans nous le transmettre — et qu'un e-mail de test a bien été reçu dans `mysupport@techzen.ci`.

> 🔐 Ne m'envoyez jamais de mots de passe (hébergement, messagerie), tokens ou accès DNS/hébergement dans la conversation. Gardez-les chez vous et saisissez-les directement dans les interfaces officielles ; je vous guide étape par étape.

---

## 11. Checklist « jour de la mise en ligne »

> 📘 Procédure opérationnelle complète (hébergement PHP hors Netlify) : **[`DEPLOIEMENT.md`](DEPLOIEMENT.md)**.

- [ ] `python3 scripts/build.py --domain https://www.techzen.ci` (domaine confirmé)
- [ ] `python3 scripts/check_site.py` → aucune erreur
- [ ] Coordonnées, mentions légales et formulaire remplacés / validés
- [ ] HTTPS + redirection 301 unique + `.htaccess` adapté
- [ ] Fichiers publics téléversés (dont `api/`), `scripts/` et `deploy/` absents du serveur
- [ ] `php deploy/preflight.php` validé (PHP ≥ 7.3, OpenSSL, port 465), `api/config.local.php` créé avec le mot de passe SMTP, `php deploy/test-smtp.php` validé, e-mail de test reçu dans `mysupport@techzen.ci`
- [ ] `/robots.txt`, `/sitemap.xml`, une page de service, un guide et une 404 testés en direct
- [ ] Ancien site Netlify déconnecté ou `noindex` activé (éviter le contenu dupliqué)
- [ ] SPF / DKIM / DMARC publiés sur la zone DNS
- [ ] Propriété **Domaine** Search Console vérifiée par DNS TXT
- [ ] `sitemap.xml` soumis → statut « Réussi », 22 URL découvertes
- [ ] Indexation demandée sur 5–6 pages clés
- [ ] Fiche Google Business Profile complète, vérifiée, avec photos et 1ers avis demandés
- [ ] GA4 (ou équivalent) relié et objectif « demande de devis » configuré
- [ ] Plan `SEO-MOTS-CLES.md` validé avec les 11 mots-clés, `python3 scripts/check_site.py` sans erreur
- [ ] Rendez-vous mensuel de 30 min posé dans l'agenda pour le suivi Search Console

---

## Sources officielles

- [SEO Starter Guide — Google Search Central](https://developers.google.com/search/docs/fundamentals/seo-starter-guide)
- [Do you need an SEO? — Google Search Central](https://developers.google.com/search/docs/fundamentals/do-i-need-seo)
- [Creating helpful, reliable, people-first content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content)
- [How Google Search works](https://developers.google.com/search/docs/fundamentals/how-search-works)
- [Guidance on third-party SEO tools](https://developers.google.com/search/docs/fundamentals/third-party-seo)
- [Domain properties in Search Console](https://developers.google.com/search/blog/2019/02/announcing-domain-wide-data-in-search)
- [Auto-DNS verification](https://developers.google.com/search/blog/2019/09/auto-dns-verification)
- [Méthodes de vérification de propriété](https://developers.google.com/site-verification/v1/getting_started)
- [Sitemaps: submit — Search Console API](https://developers.google.com/webmaster-tools/v1/sitemaps/submit)
- [Améliorer votre classement local sur Google](https://support.google.com/business/answer/7091?hl=fr-CA)
- [Web Vitals — seuils officiels](https://web.dev/articles/vitals)
- [Google Business Profile](https://www.google.com/business/)
- [Google Search Console](https://search.google.com/search-console)
