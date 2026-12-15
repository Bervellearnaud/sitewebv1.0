# TECHZEN — site web v1

Site statique de l'agence digitale ivoirienne **TECHZEN** (Abidjan) : HTML, CSS et JavaScript natifs, sans framework, sans dépendance externe, sans cookie ni traceur tiers.

> Objectif de l'agence : *digitaliser toutes les entreprises du pays*.
> 8 services, 23 pages HTML, dont une page dédiée à chaque prestation pour le référencement local.
>
> **v2** : menu déroulant « Services » dans la barre de navigation (8 prestations regroupées par catégorie), adresse `mysupport@techzen.ci` affichée en haut de chaque page et formulaire de devis connecté via SMTP.
>
> **v3 (référencement)** : 23 pages dont 6 guides de fond, une page de zones d'intervention (51 villes), une FAQ complète, un plan de mots-clés (`SEO-MOTS-CLES.md`) et un audit SEO automatisé.
>
> **v3b** : plan recadré sur les **11 mots-clés fournis par le client** et sur « toutes les villes de Côte d'Ivoire, principalement Abidjan ». Voir `scripts/content_seo.py`.

---

## 1. Comment je m'y suis pris (méthode)

| Étape | Ce qui a été fait | Pourquoi |
| --- | --- | --- |
| 1. Cadrage | Reprise des 8 services et de la mission, définition d'une arborescence : accueil, hub services, 8 pages de prestation, à propos, contact, mentions légales, 404 | Une page = une intention de recherche = une requête locale ciblable |
| 2. Contenu | Rédaction de textes originaux, concrets et adaptés au contexte ivoirien (mobile, paiements locaux, quartiers d'Abidjan, contraintes de connectivité) | Google valorise les contenus utiles écrits pour des humains, pas pour les moteurs |
| 3. Design | Identité sobre bleu nuit / orange, composants responsive, navigation mobile accessible, animations légères respectant `prefers-reduced-motion` | Mobile-first : l'essentiel du trafic en Côte d'Ivoire vient du téléphone |
| 4. Intégration | HTML sémantique, un seul `<h1>` par page, titres hiérarchisés, attributs `alt`/ARIA, CSS et JS locaux | Accessibilité, lisibilité pour les robots, performance |
| 5. SEO technique | `title`/`description` uniques, canonical, Open Graph, données structurées JSON-LD, `sitemap.xml`, `robots.txt`, `404.html` en `noindex`, favicons, image OG 1200×630 | Faciliter l'exploration, l'indexation et la compréhension du site |
| 5b. SEO éditorial | 11 termes client + 40 requêtes cartographiées, 6 guides de fond, 51 villes couvertes, page zones, FAQ complète, maillage interne, titres/H1 alignés | Répondre aux requêtes réelles des entreprises ivoiriennes |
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
├── zones-intervention.html      Page locale : Abidjan, communes, autres villes
├── faq.html                      Toutes les questions fréquentes (FAQPage)
├── ressources.html               Hub des guides pratiques
├── ressources/                   5 articles de fond (une requête = une page)
├── mentions-legales.html         Modèle à compléter / faire valider
├── 404.html                      Page d'erreur (noindex)
├── assets/css/styles.css         Toute la mise en page
├── assets/js/main.js             Menu, filtres, FAQ, validation du formulaire
├── assets/img/                   Favicon SVG/PNG, icônes PWA, og-image.png
├── sitemap.xml                   13 URL publiques
├── robots.txt
├── site.webmanifest
├── api/                          Endpoint du formulaire (PHP + SMTP)
│   ├── contact.php               Validation + envoi du message
│   ├── smtp-client.php           Client SMTP sans dépendance
│   ├── config.example.php        Modèle sans secret
│   └── .htaccess                 Protection des fichiers sensibles
├── deploy/                       Aide au déploiement (ne pas téléverser)
│   ├── .htaccess.example         Apache : HTTPS, www, 404, cache, compression
│   ├── README.md                 Connexion de la messagerie mysupport@techzen.ci
│   ├── preflight.php             Pré-vérification PHP / OpenSSL / ports (CLI)
│   ├── test-smtp.php              Test CLI de la connexion SMTP
│   └── netlify-noindex.toml.example  Protection anti-doublon si Netlify reste actif
├── scripts/                      Générateur + contenu + contrôles (outils, pas à déployer)
│   ├── content_seo.py            Plan de mots-clés, articles, zones, FAQ
│   └── pages_seo.py              Rendu des nouvelles pages SEO
├── DEPLOIEMENT.md                Procédure de mise en ligne (hébergement PHP hors Netlify)
├── SEO-MOTS-CLES.md              Plan de mots-clés et suivi (généré)
└── SEO-GOOGLE-SEARCH-CONSOLE.md Guide complet de référencement
```

---

## 4. ⚠️ À remplacer AVANT la mise en ligne

Le site contient volontairement des **valeurs provisoires**. Toutes sont centralisées dans `scripts/site_data.py` (`CONFIG` et `SERVICES`).

| Élément | Valeur actuelle | Action |
| --- | --- | --- |
| Nom de domaine | **`https://www.techzen.ci`** ✅ | Choix `www` confirmé par le client ; hébergement **TPEcloud** (cPanel / LiteSpeed / PHP). Ne plus modifier sans refaire canonical, sitemap et redirections |
| E-mail | `mysupport@techzen.ci` ✅ | Adresse fournie : visible en haut de chaque page, dans le bandeau d'appel à l'action, le pied de page, la page contact, les mentions légales et le JSON-LD ; destinataire du formulaire |
| Mot de passe messagerie | **absent, volontairement** | À saisir sur l'hébergement dans `api/config.local.php` ou en variable d'environnement — jamais dans Git ni dans le chat |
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

Cette commande régénère les 23 pages ainsi que les balises `canonical`, Open Graph, `sitemap.xml` et `robots.txt`. **Le domaine confirmé est `https://www.techzen.ci`** : il doit être identique partout (hébergement, redirections 301, Search Console, sitemap, `api/config.local.php`).

### Modifier un texte

Éditer `scripts/site_data.py` (contenus) ou `scripts/pages.py` (structure), puis relancer `python3 scripts/build.py`. Pour remplacer les images de marque : `python3 scripts/make_assets.py` (nécessite `pip install Pillow`).

---

## 5. Le formulaire de contact et la messagerie

Le formulaire valide les champs côté navigateur, puis envoie un `POST` JSON à **`api/contact.php`**. Ce script PHP relaie le message par **SMTP authentifié** vers `mysupport@techzen.ci` :

- serveur sortant `mail.techzen.ci`, port **465** en SSL/TLS (ou 587 en STARTTLS) ;
- utilisateur `mysupport@techzen.ci`, mot de passe **uniquement côté serveur** ;
- `Reply-To` = e-mail du visiteur : répondre au message suffit pour le recontacter ;
- aucune base de données : les données ne sont pas stockées sur l'hébergement web ;
- protections : champ piège anti-spam, limite de 20 s entre deux envois, nettoyage des en-têtes, taille maximale, réponses JSON sans détail technique.

👉 **Procédure SMTP (mot de passe, test, SPF/DKIM/DMARC, dépannage) : `deploy/README.md`. Procédure complète de mise en ligne : `DEPLOIEMENT.md`.**

Si l'endpoint n'est pas disponible (aperçu statique sans PHP, maintenance), le formulaire **bascule automatiquement** sur l'ouverture d'un e-mail pré-rempli vers `mysupport@techzen.ci` : aucun faux message « envoyé » n'est affiché.

> 🔐 Ne communiquez jamais le mot de passe de la messagerie dans une conversation, et ne le versionnez pas. La capture indique « Utilisez le mot de passe du compte de messagerie » : saisissez-le vous-même dans `api/config.local.php` sur l'hébergement.

---

## 6. Déployer chez votre hébergeur

> ✅ **Site en ligne** : `https://www.techzen.ci` chez **TPEcloud** (hors Netlify). Consultez [`DEPLOIEMENT.md`](DEPLOIEMENT.md) pour le constat de mise en ligne et les étapes restantes.
>
> 📘 **Le site est hébergé hors Netlify, sur un hébergement avec PHP.** La procédure détaillée, les contrôles et la fiche de validation sont dans **[`DEPLOIEMENT.md`](DEPLOIEMENT.md)**. `api/contact.php` y est exécuté : le formulaire envoie réellement les messages, contrairement à un hébergement statique. Pensez aussi à déconnecter le site Netlify résiduel (étape 9 du guide).

1. Activer le **certificat SSL / HTTPS** (souvent gratuit, Let's Encrypt, dans cPanel).
2. Choisir une seule URL canonique et rediriger les autres en **301** (http → https, non-www → www, `/index.html` → `/`).
3. Téléverser à la racine (public_html / www) **uniquement** : les `.html`, `assets/`, `services/`, `ressources/`, `api/`, `sitemap.xml`, `robots.txt`, `site.webmanifest`, `404.html`. Ne pas téléverser `scripts/`, `deploy/`, `README.md`, `DEPLOIEMENT.md` ni les documents de travail.
4. Adapter puis copier `deploy/.htaccess.example` en `.htaccess` si l'hébergement est Apache (sinon transposer les règles en Nginx).
5. Vérifier dans un navigateur : `https://votre-domaine.ci/robots.txt`, `/sitemap.xml`, une page de service, une URL inexistante (doit afficher la page 404), et le cadenas HTTPS.
6. Lancer `php deploy/preflight.php` en SSH (environnement + ports), créer `api/config.local.php` avec le mot de passe SMTP, lancer `php deploy/test-smtp.php`, puis envoyer une vraie demande depuis `/contact.html#devis` et vérifier la réception dans `mysupport@techzen.ci` ; supprimer ensuite les scripts de test du serveur (détails dans `deploy/README.md`).
7. Passer la **checklist de mise en ligne** de `DEPLOIEMENT.md` (étape 7) et celle de `SEO-GOOGLE-SEARCH-CONSOLE.md`, puis créer la propriété Search Console et soumettre le sitemap.

> 🔐 Ne communiquez jamais vos identifiants d'hébergement, DNS ou Google dans une conversation. Saisissez-les vous-même dans les interfaces officielles ; je peux vous guider étape par étape.

---

## 7. Ce qui est déjà fait côté SEO

- 22 pages indexables, 1 page par service → ciblage de la longue traîne locale (« installation caméra de surveillance Abidjan », etc.).
- **11 mots-clés validés par le client** (`site internet`, `application`, `reseaux`, `data`, `base de données`, `boutique en ligne`, `caméra`, `vidéo surveillance`, `logiciel`, `serveur`, `référencement`) : chacun est présent dans le `<title>` et le `<h1>` de sa page cible, vérifié automatiquement.
- **Toutes les villes de Côte d'Ivoire, Abidjan en priorité** : une seule page `zones-intervention.html` avec 51 villes regroupées par secteur, sans pages dupliquées par ville.
- Plan de mots-clés généré dans **`SEO-MOTS-CLES.md`** : requête, page cible, intention, priorité, grille de suivi mensuel.
- 6 guides de fond (`ressources/`) — dont `base-de-donnees-entreprise-abidjan.html` créé pour le terme « base de données » — + page `zones-intervention.html` + `faq.html` : une seule page locale forte plutôt que des pages dupliquées par quartier.
- Métadonnées uniques, canonical, Open Graph/Twitter, image de partage 1200×630.
- Données structurées : `ProfessionalService` + `hasOfferCatalog`, `WebSite`, `Service`, `BlogPosting`, `FAQPage`, `BreadcrumbList`, `ContactPage`, `CollectionPage`.
- `sitemap.xml` + `robots.txt` + `404.html` en `noindex`.
- Maillage interne : cartes de services, pages liées, fil d'Ariane, pied de page.
- Performance : zéro bibliothèque externe, polices système, icônes SVG inline, CSS/JS minifiables, images optimisées.
- Accessibilité : lien d'évitement, focus visible, `aria-expanded`, `prefers-reduced-motion`, contrastes.

👉 La suite (Search Console, fiche Google Business Profile, contenus, délais réalistes) est détaillée dans **`SEO-GOOGLE-SEARCH-CONSOLE.md`**, et le ciblage mot-clé dans **`SEO-MOTS-CLES.md`**.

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
- Le formulaire nécessite **PHP ≥ 7.3 + OpenSSL** et le mot de passe SMTP saisi sur l'hébergement ; sinon il bascule sur l'ouverture de la messagerie du visiteur.
- Mentions légales : la durée de conservation des courriels reste à préciser par l'agence.
- Aucun chiffre, client, avis ou tarif inventé : ces éléments doivent venir de vous.
- Le domaine `https://www.techzen.ci` et l'e-mail `mysupport@techzen.ci` sont confirmés. Le **téléphone, l'adresse, les horaires et la raison sociale** restent des placeholders : ne publiez pas de coordonnées fictives.
- Le contenu rédactionnel (notamment les 6 guides) est une proposition : faites-le relire par l'agence pour coller à votre vocabulaire, à vos tarifs et à vos engagements commerciaux.
- La liste des mots-clés est désormais celle fournie par le client ; pour changer une priorité, modifiez `USER_KEYWORDS` / `KEYWORD_TARGETS` dans `scripts/content_seo.py` puis relancez `python3 scripts/build.py`.
