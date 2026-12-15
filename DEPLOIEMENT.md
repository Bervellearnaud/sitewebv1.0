# Mise en ligne — `https://www.techzen.ci` chez TPEcloud

> **Domaine canonique confirmé : `https://www.techzen.ci`** (avec `www`, en HTTPS).
> **Hébergeur confirmé : TPEcloud** — mutualisé cPanel / CloudLinux / LiteSpeed, avec PHP, terminal SSH, certificat SSL Let's Encrypt, comptes e-mail POP3/IMAP/SMTP/webmail et sauvegardes quotidiennes sur les offres concernées ([offre TPE](https://tpecloud.me/store/hebergement-site-web-perso-et-micro-entreprises), [offre Développeur](https://tpecloud.me/store/hebergement-web-mutualise-pour-developpeur-web)). Vérifiez les caractéristiques de **votre** formule dans cPanel : elles peuvent différer.
>
> ✅ Le PHP y est disponible : `api/contact.php` peut donc envoyer réellement les demandes à `mysupport@techzen.ci`. Pas besoin de Netlify Function.
>
> Détails SMTP et dépannage : [`deploy/README.md`](deploy/README.md). Suivi SEO : [`SEO-MOTS-CLES.md`](SEO-MOTS-CLES.md) et [`SEO-GOOGLE-SEARCH-CONSOLE.md`](SEO-GOOGLE-SEARCH-CONSOLE.md).

---

## 0. Constat en ligne (vérifié depuis cette session)

| Vérification | Résultat |
| --- | --- |
| `https://www.techzen.ci/` | ✅ **200** — site v3 en ligne : menu déroulant, adresse e-mail, guides, page zones, FAQ |
| `/sitemap.xml` | ✅ 22 URL, toutes en `https://www.techzen.ci` |
| `/robots.txt` | ✅ `Sitemap: https://www.techzen.ci/sitemap.xml`, `/api/` interdit |
| `/ressources/base-de-donnees-entreprise-abidjan.html` | ✅ 200 — dernier guide bien publié |
| `/zones-intervention.html` | ✅ 200 — 51 villes, 6 secteurs |
| `http://www.techzen.ci` → `https://www.techzen.ci` | ✅ Redirection observée |
| `https://techzen.ci` → `https://www.techzen.ci` | ✅ Redirection observée |
| **`/api/config.example.php`** | ❌ **HTTP 500** → le dossier `api/` est en erreur : **le formulaire ne peut pas envoyer** |
| `/api/contact.php`, `/api/config.local.php`, `/api/smtp-client.php` | ⚠️ Inaccessibles (403/500 à confirmer après correction) |

**Cause la plus probable du 500** : l'ancien `api/.htaccess` contenait `Options -Indexes`. Sur les mutualisés cPanel / CloudLinux / LiteSpeed, cette directive est souvent interdite dans un `.htaccess` et fait planter **tout** le dossier. Elle a été retirée du dépôt : `api/.htaccess` utilise maintenant des protections conditionnelles compatibles Apache 2.2 / 2.4 / LiteSpeed, sans directive `Options`.

> 🎯 **Action prioritaire : retéléverser `api/.htaccess` (et `api/index.html`) sur TPEcloud**, puis ouvrir `https://www.techzen.ci/api/contact.php` dans un navigateur : vous devez obtenir le JSON `{"ok":false,"error":"Methode non autorisee."}` (code 405). Si c'est le cas, PHP fonctionne.

---

## 1. Vérifier l'environnement TPEcloud (cPanel)

| Prérequis | Où le régler dans cPanel | Attendu |
| --- | --- | --- |
| Version PHP | **Sélectionner une version PHP / MultiPHP Manager** | **PHP 8.x** recommandé (≥ 7.3 minimum) |
| Extension OpenSSL | **Sélectionner une version PHP → Options PHP** | `openssl` cochée (standard) |
| Certificat SSL | **SSL/TLS Status → AutoSSL** | Cadenas actif sur `www.techzen.ci` ✅ déjà constaté |
| Port sortant 465 / 587 | Terminal SSH, ou demande au support | 465 ouvert (sinon 587 + STARTTLS) |
| Compte e-mail | **Comptes e-mail** | `mysupport@techzen.ci` existant |
| SPF / DKIM / DMARC | **Email Deliverability** (cPanel) | 3 enregistrements « valides » |
| Accès fichiers | **Gestionnaire de fichiers** ou FTP/SFTP | `public_html` accessible |
| Terminal | **Terminal** (SSH) | Disponible sur les offres TPEcloud concernées |

En SSH, à la racine du site :

```bash
php -v
php deploy/preflight.php     # diagnostic complet, sans jamais afficher le mot de passe
```

`deploy/preflight.php` contrôle PHP, OpenSSL, la résolution DNS de `mail.techzen.ci`, l'ouverture des ports 465/587 et la présence du mot de passe. Il ne modifie rien et n'envoie aucun e-mail. **À supprimer du serveur après le test.**

> 💡 Les offres TPEcloud affichent une limite d'envoi d'e-mails de l'ordre de 100–200/heure selon la formule : largement suffisant pour un formulaire de contact protégé par une limite de 20 s entre deux envois.

---

## 2. Domaine : rien à changer, mais à régénérer proprement

Le domaine est confirmé. Pour garantir que canonical, Open Graph, JSON-LD, sitemap et robots sont tous cohérents :

```bash
python3 scripts/build.py --domain https://www.techzen.ci
python3 scripts/check_site.py          # 0 erreur, 0 avertissement
node --check assets/js/main.js
```

`check_site.py` lit le domaine depuis `robots.txt` et vérifie les 23 pages, les 22 URL du sitemap et les 11 mots-clés.

> ⚠️ Ne modifiez pas les fichiers HTML à la main : ils sont régénérés. Modifiez `scripts/site_data.py` / `scripts/content_seo.py`, puis relancez `build.py`. Si vous changiez un jour de domaine, il faudrait refaire canonical, sitemap, redirections et Search Console.

---

## 3. DNS, HTTPS et redirections — déjà en place, à confirmer

Les redirections `http → https` et `techzen.ci → www.techzen.ci` ont été observées en ligne ✅. Vérifiez tout de même dans cPanel :

1. **Domaines / Redirections** : une seule redirection **301** vers `https://www.techzen.ci`, pas de chaîne de redirections.
2. Le `.htaccess` racine, s'il est utilisé, doit être celui de `deploy/.htaccess.example` : il contient déjà `https://www.techzen.ci` et la protection de `config.local.php` en version compatible LiteSpeed.
3. `https://www.techzen.ci/une-page-inexistante` doit afficher la page `404.html` personnalisée.
4. LiteSpeed lit les `.htaccess` Apache ; si vous passez par l'interface « Redirections » de cPanel, évitez d'activer **deux** règles concurrentes.

---

## 4. Ce qui doit être présent sur le serveur

À la racine du site (`public_html`) :

```
✅  Tous les fichiers .html (23 pages, dont 404.html)
✅  assets/            (css, js, img)
✅  services/         (8 pages)
✅  ressources/       (6 guides)
✅  api/               (contact.php, smtp-client.php, index.html, .htaccess, config.local.php)
✅  sitemap.xml  robots.txt  site.webmanifest
✅  .htaccess         (issu de deploy/.htaccess.example, déjà au bon domaine)
```

```
❌  scripts/                 (générateur Python — outil local)
❌  deploy/                   (aide, preflight.php, test-smtp.php)
❌  README.md, DEPLOIEMENT.md, SEO-*.md
❌  api/config.example.php    (inutile en production ; supprimez-le s'il y est)
❌  .git/, __pycache__/, .env*
```

Droits : **644** fichiers, **755** dossiers, **600 ou 640** pour `api/config.local.php`. `robots.txt` interdit `/scripts/`, `/deploy/` et `/api/`.

---

## 5. Réparer le formulaire et configurer la messagerie

> 🔐 **Ne communiquez jamais le mot de passe** dans le chat, par e-mail, ni dans Git. Saisissez-le directement dans cPanel / le gestionnaire de fichiers.

1. **Retéléverser `api/.htaccess` corrigé** + `api/index.html` (voir section 0). Tester : `/api/contact.php` en GET doit renvoyer un **JSON 405**, jamais du code source ni une erreur 500.
2. **Supprimer `api/config.example.php` du serveur** s'il a été téléversé : c'est lui qui a révélé le 500, et il n'a aucune utilité en production.
3. Sur le serveur, créer **`api/config.local.php`** à partir du modèle et remplir :
   ```php
   'smtp_pass' => 'LE_MOT_DE_PASSE_DU_COMPTE',
   'site_url'  => 'https://www.techzen.ci',
   ```
   Les autres valeurs conviennent : `mail.techzen.ci`, port `465`, `ssl`, utilisateur et destinataire `mysupport@techzen.ci`.
   *Alternative* : variable d'environnement `TECHZEN_SMTP_PASSWORD` (voir [`deploy/README.md`](deploy/README.md)).
4. Vérifier que `https://www.techzen.ci/api/config.local.php` renvoie **403 ou 404**, jamais le contenu.
5. En SSH :
   ```bash
   php deploy/preflight.php      # « Environnement pret »
   php deploy/test-smtp.php      # « OK : message envoye »
   ```
6. Vérifier la boîte `mysupport@techzen.ci` (et les indésirables).
7. **Supprimer** `deploy/preflight.php` et `deploy/test-smtp.php` du serveur.
8. Tester le vrai parcours : `https://www.techzen.ci/contact.html#devis` → « Envoyer ma demande » → confirmation (pas le repli mailto) → courriel reçu, avec `Reply-To` = adresse du visiteur.

**Si le 500 persiste après le nouveau `.htaccess`** : renommez temporairement `api/.htaccess` en `api/.htaccess.off` pour confirmer l'origine, puis consultez les journaux d'erreurs cPanel (« Erreurs » / `error_log`). Vérifiez aussi que la version PHP sélectionnée n'est pas 5.6 (le code exige ≥ 7.3).

Rappel : le site **envoie** par SMTP ; pour **consulter** la boîte, utilisez le webmail TPEcloud ou un client en **IMAP `mail.techzen.ci:993`**. Les ports IMAP/POP3 ne servent pas au site.

---

## 6. Délivrabilité des e-mails

Dans cPanel → **Email Deliverability** (ou « Délivrabilité des e-mails »), publier / corriger pour `techzen.ci` :

| Enregistrement | Rôle |
| --- | --- |
| **SPF** (`TXT`) | Autoriser le serveur à envoyer pour le domaine |
| **DKIM** (`TXT` / `CNAME`) | Signature des messages |
| **DMARC** (`TXT`) | Politique en cas d'échec SPF/DKIM |

Sans cela, les demandes de devis risquent d'arriver en indésirables. Vérifiez aussi que le `From` (`mysupport@techzen.ci`) correspond à un compte réel.

---

## 7. Contrôle de mise en ligne

| Vérification | Attendu |
| --- | --- |
| `https://www.techzen.ci/` | 200, bandeau `mysupport@techzen.ci`, menu déroulant Services |
| Une page de service, un guide, `zones-intervention.html`, `faq.html` | 200, CSS/JS chargés |
| `/sitemap.xml` | 22 URL, toutes en `https://www.techzen.ci` ✅ constaté |
| `/robots.txt` | `Sitemap:` au bon domaine, `/api/` interdit ✅ constaté |
| `canonical` d'une page | `https://www.techzen.ci/…` |
| `/une-page-inexistante` | Page `404.html` |
| `http://…` et `techzen.ci` | 301 vers `https://www.techzen.ci` ✅ constaté |
| `/api/config.local.php` | 403 / 404 |
| `/api/contact.php` en GET | **JSON 405** (et non 500) ⚠️ à corriger |
| Formulaire de contact | Envoi réel + réception dans la boîte |
| Sur mobile | Menu, dropdown, formulaire et guides lisibles |

---

## 8. Déclarer le site à Google

1. **Google Search Console** → propriété **Domaine** `sc-domain:techzen.ci`, vérifiée par **DNS TXT** chez le registrar : elle couvre `http`, `https`, `www` et les sous-domaines.
2. Soumettre `https://www.techzen.ci/sitemap.xml` → statut « Réussi », 22 URL découvertes.
3. **Inspection d'URL** sur l'accueil, une page de service et un guide ; corriger les erreurs d'exploration / `canonical` / mobile.
4. Remplir chaque mois la grille de [`SEO-MOTS-CLES.md`](SEO-MOTS-CLES.md) avec filtre pays = Côte d'Ivoire, appareil = mobile.
5. **Google Business Profile** : catégorie cohérente, adresse et téléphone identiques au site (NAP), photos réelles, horaires, avis et réponses.
6. Publier 1 à 2 contenus par mois sur de vraies questions clients, avec études de cas vérifiables et liens locaux légitimes. Aucune position ne peut être garantie ; les effets se mesurent sur plusieurs semaines.

---

## 9. ⚠️ Couper le site Netlify résiduel

Le dépôt a été relié à un site Netlify (`monsitewebv1`) qui publie une **copie publique** du même contenu à chaque PR.

- Dans Netlify : **Site configuration → Build & deploy → Repository → arrêter les builds / dissocier le dépôt**, ou supprimer le site.
- Sinon, copiez `deploy/netlify-noindex.toml.example` en `netlify.toml` à la racine du dépôt : toutes les URL Netlify recevront `X-Robots-Tag: noindex, nofollow`.
- Vérifier ensuite `site:monsitewebv1.netlify.app` dans Google (déréférencement en quelques jours).

---

## 10. Mentions légales et contenus à finaliser

Dans `scripts/site_data.py`, puis régénérer avec `python3 scripts/build.py` :

- [ ] téléphone réel (`+225 …`) et lien `tel:` ; adresse complète à Abidjan ;
- [ ] raison sociale, numéro d'immatriculation, nom de l'hébergeur, horaires ;
- [ ] **durée de conservation des courriels** dans `mentions-legales.html` ;
- [ ] logo, photos des locaux / équipe / interventions, 2–3 références avec accord écrit ;
- [ ] faire relire les 6 guides par l'agence (vocabulaire, tarifs, engagements) ;
- [ ] si ajout de GA4 : prévoir le consentement et mettre à jour la politique de confidentialité.

---

## 11. Entretien courant

| Fréquence | Action |
| --- | --- |
| À chaque modification | `build.py` + `check_site.py`, puis téléverser les fichiers modifiés |
| Hebdomadaire | Vérifier la réception des demandes et les logs cPanel (`TECHZEN SMTP :`) |
| Mensuel | Sauvegarde, grille Search Console, avis/photos Google, 1–2 contenus |
| Trimestriel | Version PHP côté cPanel, certificat SSL, test de restauration, pages à faible CTR |

---

## 12. Fiche de validation

| Étape | Date | Fait par | OK |
| --- | --- | --- | --- |
| 0. **`api/.htaccess` corrigé retéléversé, 500 disparu** | | | ☐ |
| 1. PHP 8.x + OpenSSL, `php deploy/preflight.php` validé | | | ☐ |
| 2. `build.py --domain https://www.techzen.ci` + `check_site.py` | | | ☐ |
| 3. Redirections 301 et 404 vérifiées | | | ☐ |
| 4. Fichiers publics à jour, `scripts/` et `deploy/` absents | | | ☐ |
| 5. `config.local.php` protégé, test SMTP et formulaire réels | | | ☐ |
| 6. SPF / DKIM / DMARC valides dans cPanel | | | ☐ |
| 7. Contrôle de mise en ligne complet | | | ☐ |
| 8. Search Console + sitemap + fiche Google | | | ☐ |
| 9. Netlify déconnecté ou `noindex` | | | ☐ |
| 10. Mentions légales et coordonnées | | | ☐ |

---

## En cas de blocage

| Symptôme | Piste |
| --- | --- |
| **HTTP 500 sur `/api/`** | `api/.htaccess` corrigé à retéléverser ; sinon renommer le fichier pour isoler, puis lire `error_log` cPanel |
| `/api/contact.php` affiche du code PHP | PHP non actif → sélectionner PHP 8.x dans cPanel |
| « Le service d'envoi n'est pas encore configuré » (503) | `smtp_pass` vide → créer `config.local.php` |
| « Connexion au serveur SMTP impossible » | Port 465 bloqué → 587 + `'smtp_secure' => 'tls'`, ou demander l'ouverture à TPEcloud |
| Erreur de certificat TLS | Certificat de `mail.techzen.ci` invalide → corriger côté messagerie |
| Message reçu en indésirable | SPF / DKIM / DMARC manquants |
| Le formulaire ouvre la messagerie du visiteur | Endpoint en erreur → regarder la réponse réseau de `api/contact.php` |

Tableau complet : [`deploy/README.md`](deploy/README.md) § 5.
