# TECHZEN — site web v1

Site statique de l'agence digitale ivoirienne **TECHZEN** (Abidjan) : HTML, CSS et JavaScript natifs, sans framework, sans dépendance externe, sans cookie ni traceur tiers.

> Objectif de l'agence : *digitaliser toutes les entreprises du pays*.
> 8 services, 14 pages HTML, dont une page dédiée à chaque prestation pour le référencement local.

---

## 1. Comment je m'y suis pris (méthode)

| Étape | Ce qui a été fait | Pourquoi |
| --- | --- | --- |
| 1. Cadrage | Reprise des 8 services et de la mission, définition d'une arborescence : accueil, hub services, 8 pages de prestation, à propos, contact, mentions légales, 404 | Une page = une intention de recherche = une requête locale ciblable |
| 2. Contenu | Rédaction de textes originaux, concrets et adaptés au contexte ivoirien (mobile, paiements locaux, quartiers d'Abidjan, contraintes de connectivité) | Google valorise les contenus utiles écrits pour des humains, pas pour les moteurs |
| 3. Design | Identité sobre bleu nuit / orange, composants responsive, navigation mobile accessible, animations légères respectant `prefers-reduced-motion` | Mobile-first : l'essentiel du trafic en Côte d'Ivoire vient du téléphone |
| 4. Intégration | HTML sémantique, un seul `<h1>` par page, titres hiérarchisés, attributs `alt`/ARIA, CSS et JS locaux | Accessibilité, lisibilité pour les robots, performance |
| 5. SEO technique | `title`/`description` uniques, canonical, Open Graph, données structurées JSON-LD, `sitemap.xml`, `robots.txt`, `404.html` en `noindex`, favicons, image OG 1200×630 | Faciliter l'exploration, l'indexation et la compréhension du site |
| 6. Qualité | Script `scripts/check_site.py` : liens morts, doublons de métadonnées, H1, canonical, cohérence du sitemap | Éviter les erreurs bêtes le jour de la mise en ligne |
| 7. Documentation | Ce README + `SEO-GOOGLE-SEARCH-CONSOLE.md` (procédure Search Console, Google Business Profile, stratégie de mots-clés, calendrier) | Vous rendre autonome sur le référencement, domaine et hébergement déjà achetés |

Le site est généré par un petit script Python **uniquement pour éviter de recopier 14 fois le même en-tête**. Le résultat livré au navigateur reste du HTML/CSS/JS pur, ouvrable sans serveur ni build. Les fichiers `scripts/` ne doivent **pas** être envoyés sur l'hébergement.

---

## 2. Lancer le site en local

```bash
# Aperçu local (le site fonctionne aussi en ouvrant index.html directement)
python3 -m http.server 3000 --bind 0.0.0.0
# puis ouvrir http://localhost:3000
```

Aucune installation, aucune clé API, aucun `npm install`.

---

## 3. Structure du dépôt

```
├── index.html                    Accueil
├── services.html                 Vue d'ensemble + filtres par catégorie
├── services/                     8 pages de prestation (une par mot-clé local)
│   ├── creation-site-web.html
│   ├── application-web.html
│   ├── site-e-commerce.html
│   ├── installation-reseaux.html
│   ├── videosurveillance.html
│   ├── logiciels-serveurs.html
│   ├── referencement-acquisition.html
│   └── analyse-de-donnees.html
├── a-propos.html                 Mission, méthode, engagements
├── contact.html                  Coordonnées + formulaire de devis
├── mentions-legales.html         Modèle à compléter / faire valider
├── 404.html                      Page d'erreur (noindex)
├── assets/css/styles.css         Toute la mise en page
├── assets/js/main.js             Menu, filtres, FAQ, validation du formulaire
├── assets/img/                   Favicon SVG/PNG, icônes PWA, og-image.png
├── sitemap.xml                   13 URL publiques
├── robots.txt
├── site.webmanifest
├── deploy/.htaccess.example      Exemple Apache : HTTPS, www, 404, cache, compression
├── scripts/                      Générateur + contenu + contrôles (outils, pas à déployer)
└── SEO-GOOGLE-SEARCH-CONSOLE.md Guide complet de référencement
```

---

## 4. ⚠️ À remplacer AVANT la mise en ligne

Le site contient volontairement des **valeurs provisoires**. Toutes sont centralisées dans `scripts/site_data.py` (`CONFIG` et `SERVICES`).

| Élément | Valeur actuelle | Action |
| --- | --- | --- |
| Nom de domaine | `https://www.techzen.ci` | Régénérer avec le vrai domaine (voir ci-dessous) |
| E-mail | `contact@techzen.ci` | Remplacer dans `CONFIG["email"]` |
| Téléphone | `+225 XX XX XX XX XX` | Remplacer `CONFIG["phone"]` **et** `phone_href` |
| Adresse | `Abidjan, Côte d'Ivoire` | Ajouter la rue / commune / boîte postale réelles |
| Raison sociale, immatriculation, hébergeur | « à compléter » | Compléter `mentions-legales.html` via `CONFIG` |
| Horaires, zone d'intervention, quartiers | propositions | Confirmer qu'ils correspondent à votre activité |
| Logo, photos d'équipe / chantiers | illustration générée | Fournir les fichiers réels (WebP, compressés) |
| Témoignages clients, chiffres, références | **aucun inventé** | Ajouter uniquement des éléments réels et autorisés |
| Formule commerciale / délais / tarifs | formulations prudentes | Valider avec vous avant publication |
| Fichier de vérification Google | absent | Ajouter l'enregistrement DNS TXT fourni par Search Console |
| Réseaux sociaux | absents | Ajouter les liens officiels une fois créés |

### Changer le domaine partout en une commande

```bash
python3 scripts/build.py --domain https://www.votre-domaine.ci
python3 scripts/check_site.py
```

Cette commande régénère les 14 pages ainsi que les balises `canonical`, Open Graph, `sitemap.xml` et `robots.txt` avec le bon domaine. **Le choix `www` / sans `www` doit être identique partout** (hébergement, redirections, Search Console, sitemap).

### Modifier un texte

Éditer `scripts/site_data.py` (contenus) ou `scripts/pages.py` (structure), puis relancer `python3 scripts/build.py`. Pour remplacer les images de marque : `python3 scripts/make_assets.py` (nécessite `pip install Pillow`).

---

## 5. Le formulaire de contact

Le formulaire est **fonctionnel côté navigateur** : validation des champs, messages d'erreur accessibles, champ anti-spam, puis préparation d'un e-mail dans la messagerie du visiteur. Il n'y a **ni backend ni stockage de données**, donc aucun envoi automatique pour l'instant.

Pour un vrai envoi avant mise en ligne, choisir une option et remplacer le bloc correspondant dans `assets/js/main.js` :

1. endpoint PHP / Node fourni par votre hébergeur (recommandé, données chez vous) ;
2. service de formulaire tiers type Formspree / EmailJS (vérifier la conformité et la confidentialité) ;
3. fonction serverless chez votre hébergeur.

Pensez alors à mettre à jour la section « Données personnelles » de `mentions-legales.html` et la note affichée sous le formulaire.

---

## 6. Déployer chez votre hébergeur

1. Activer le **certificat SSL / HTTPS** (souvent gratuit, Let's Encrypt, dans cPanel).
2. Choisir une seule URL canonique et rediriger les autres en **301** (http → https, non-www → www, `/index.html` → `/`).
3. Téléverser à la racine (public_html / www) **uniquement** : les `.html`, `assets/`, `services/`, `sitemap.xml`, `robots.txt`, `site.webmanifest`, `404.html`. Ne pas téléverser `scripts/`, `deploy/`, `README.md` ni les documents de travail.
4. Adapter puis copier `deploy/.htaccess.example` en `.htaccess` si l'hébergement est Apache (sinon transposer les règles en Nginx).
5. Vérifier dans un navigateur : `https://votre-domaine.ci/robots.txt`, `/sitemap.xml`, une page de service, une URL inexistante (doit afficher la page 404), et le cadenas HTTPS.
6. Passer la **checklist de mise en ligne** en fin de `SEO-GOOGLE-SEARCH-CONSOLE.md`, puis créer la propriété Search Console et soumettre le sitemap.

> 🔐 Ne communiquez jamais vos identifiants d'hébergement, DNS ou Google dans une conversation. Saisissez-les vous-même dans les interfaces officielles ; je peux vous guider étape par étape.

---

## 7. Ce qui est déjà fait côté SEO

- 13 pages indexables, 1 page par service → ciblage de la longue traîne locale (« installation caméra de surveillance Abidjan », etc.).
- Métadonnées uniques, canonical, Open Graph/Twitter, image de partage 1200×630.
- Données structurées : `ProfessionalService`, `WebSite`, `Service`, `FAQPage`, `BreadcrumbList`, `ContactPage`.
- `sitemap.xml` + `robots.txt` + `404.html` en `noindex`.
- Maillage interne : cartes de services, pages liées, fil d'Ariane, pied de page.
- Performance : zéro bibliothèque externe, polices système, icônes SVG inline, CSS/JS minifiables, images optimisées.
- Accessibilité : lien d'évitement, focus visible, `aria-expanded`, `prefers-reduced-motion`, contrastes.

👉 La suite (Search Console, fiche Google Business Profile, contenus, délais réalistes) est détaillée dans **`SEO-GOOGLE-SEARCH-CONSOLE.md`**.

---

## 8. Commandes utiles

```bash
python3 scripts/build.py --domain https://www.votre-domaine.ci   # régénérer le site
python3 scripts/make_assets.py                                    # régénérer les images
python3 scripts/check_site.py                                     # contrôles SEO/liens
python3 -m http.server 3000 --bind 0.0.0.0                         # aperçu local
```

---

## 9. Limites connues de cette v1

- Pas de CMS : la modification du contenu passe par les scripts (ou un CMS à intégrer dans un second temps).
- Pas de backend : formulaire en mode « préparation d'e-mail », mentions légales à faire valider.
- Aucun chiffre, client, avis ou tarif inventé : ces éléments doivent venir de vous.
- Le domaine, les coordonnées et les horaires sont des **placeholders** : ne publiez pas tant qu'ils ne sont pas remplacés.
- Le contenu rédactionnel est une proposition : faites-le relire par l'agence pour coller à votre vocabulaire et à vos engagements commerciaux.
