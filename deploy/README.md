# Déploiement & connexion de la messagerie TECHZEN

Ce dossier contient uniquement des fichiers d'aide au déploiement. **Ne pas téléverser `deploy/` ni `scripts/` sur le serveur de production.**

> 📘 **Procédure complète de mise en ligne (TPEcloud, domaine `www.techzen.ci`) : [`DEPLOIEMENT.md`](../DEPLOIEMENT.md)** — prérequis, DNS/HTTPS, liste des fichiers, tests, Search Console, désactivation du site Netlify résiduel et fiche de validation. Ce fichier-ci se concentre sur la messagerie SMTP.

---

## 1. Ce que disent les paramètres de votre capture

| Réglage | Valeur | Rôle |
| --- | --- | --- |
| Nom d'utilisateur | `mysupport@techzen.ci` | Compte de messagerie de l'agence |
| Mot de passe | *« Utilisez le mot de passe du compte de messagerie »* | **Non fourni** : à saisir côté serveur uniquement |
| Serveur entrant | `mail.techzen.ci` — IMAP `993` / POP3 `995` | Pour **consulter** la boîte dans Thunderbird, Outlook, Gmail, webmail… |
| Serveur sortant | `mail.techzen.ci` — SMTP `465` (SSL/TLS) | Pour **envoyer** des e-mails, et donc pour le formulaire du site |
| Authentification | Requise pour IMAP, POP3 et SMTP | Le site s'authentifie avec le compte `mysupport@techzen.ci` |

⚠️ **Point important : un site statique ne « reçoit » pas d'e-mails.** Il ne peut qu'**envoyer** un message via SMTP. Les demandes du formulaire arrivent dans la boîte `mysupport@techzen.ci`, que vous consultez ensuite en IMAP (port 993) depuis votre client de messagerie ou votre webmail. Les réglages IMAP/POP3 de la capture servent à configurer ce client, pas le site web.

---

## 2. Ce qui a été ajouté au code

| Fichier | Rôle |
| --- | --- |
| `api/contact.php` | Endpoint POST JSON : valide les champs, limite les abus, envoie le message par SMTP |
| `api/smtp-client.php` | Client SMTP minimal, sans dépendance (SSL implicite 465 / STARTTLS 587, AUTH LOGIN) |
| `api/config.example.php` | Modèle de configuration **sans secret** |
| `api/config.local.php` | **À créer sur le serveur**, contient le mot de passe, ignoré par Git |
| `api/.htaccess` | Protège `config.local.php`, les logs et `smtp-client.php` — compatible Apache 2.2/2.4 et LiteSpeed, **sans directive `Options`** (cause d'erreur 500 sur TPEcloud) |
| `api/index.html` | Empêche le listage du dossier sans recourir à `Options -Indexes` |
| `assets/js/main.js` | Envoi `fetch` vers `api/contact.php` + repli automatique vers la messagerie du visiteur si l'endpoint est indisponible |
| `deploy/preflight.php` | Script CLI de pré-vérification : PHP, OpenSSL, DNS, ports 465/587, présence du mot de passe (sans l'afficher) |
| `deploy/test-smtp.php` | Script CLI de test de connexion SMTP |
| `deploy/.htaccess.example` | HTTPS, redirection canonique, cache, compression, protection de `config.local.php` |

Le formulaire conserve un **repli honnête** : si le PHP n'est pas exécuté (aperçu local, maintenance), il propose d'ouvrir un e-mail pré-rempli vers `mysupport@techzen.ci` plutôt que d'afficher un faux « message envoyé ».

---

## 3. Mise en place sur l'hébergement

> 🔐 **Ne m'envoyez jamais le mot de passe**, ne le collez pas dans le chat, et ne le mettez pas dans Git. La capture indique elle-même qu'il faut utiliser le mot de passe du compte : saisissez-le directement dans votre panneau d'hébergement.

### Étape 1 — Vérifier PHP

Le endpoint nécessite **PHP ≥ 7.3** avec l'extension **OpenSSL** (standard sur les hébergements cPanel / mutualisés). Vérifier dans le panneau de l'hébergeur ou en SSH : `php -v`. Pour un contrôle complet en une commande : `php deploy/preflight.php` (version PHP, OpenSSL, résolution DNS de `mail.techzen.ci`, ports 465/587, configuration locale — sans jamais afficher le mot de passe).

### Étape 2 — Fournir le mot de passe (au choix)

**Option A — fichier local (la plus simple)** : copier `api/config.example.php` en `api/config.local.php` **sur le serveur**, puis remplir :

```php
'smtp_pass' => 'LE_MOT_DE_PASSE_DU_COMPTE',
```

`config.local.php` est ignoré par `.gitignore` et protégé par `api/.htaccess` + `deploy/.htaccess.example`. Vérifiez qu'un `https://votre-domaine.ci/api/config.local.php` renvoie bien une erreur 403/404.

**Option B — variable d'environnement** : définir `TECHZEN_SMTP_PASSWORD` dans le panneau de l'hébergeur (variables d'environnement / `php.ini` / `.env` chargé côté serveur). Variables disponibles : `TECHZEN_SMTP_HOST`, `TECHZEN_SMTP_PORT`, `TECHZEN_SMTP_SECURE`, `TECHZEN_SMTP_USER`, `TECHZEN_MAIL_FROM`, `TECHZEN_MAIL_TO`, `TECHZEN_SITE_URL`.

### Étape 3 — Téléverser

À la racine du site (`public_html` / `www`) : tous les `.html`, `assets/`, `services/`, `sitemap.xml`, `robots.txt`, `site.webmanifest`, **et le dossier `api/`** (avec `contact.php`, `smtp-client.php`, `.htaccess`, `config.local.php`). Ne pas téléverser `scripts/`, `deploy/`, `README.md`.

### Étape 4 — Tester

1. En SSH : `php deploy/preflight.php` → `Environnement pret`, puis `php deploy/test-smtp.php` → doit afficher `OK : message envoyé`. Vérifier la réception dans `mysupport@techzen.ci` (et les indésirables).
2. Dans le navigateur : remplir `https://votre-domaine.ci/contact.html#devis`, envoyer, puis confirmer la réception.
3. Si le message n'arrive pas : consulter les logs PHP de l'hébergement (`error_log` du script commence par `TECHZEN SMTP :`).

### Étape 5 — Sécuriser / finaliser

- Supprimer `deploy/preflight.php` et `deploy/test-smtp.php` du serveur après le test (idéalement ne jamais les téléverser).
- Si le certificat du serveur de messagerie est auto-signé, le test échouera sur `verify_peer` : corriger le certificat côté hébergeur de préférence ; `smtp_verify_peer => false` n'est qu'un dernier recours.
- Configurer **SPF, DKIM et DMARC** sur la zone DNS de `techzen.ci` pour éviter que les messages partent en indésirable (votre hébergeur fournit les enregistrements).
- Vérifier que le port **465 sortant** n'est pas bloqué par l'hébergeur ; sinon utiliser `587` + `'smtp_secure' => 'tls'` (STARTTLS, déjà pris en charge).
- Mettre à jour la durée de conservation des courriels dans `mentions-legales.html`.

---

## 4. Si l'hébergement ne propose pas PHP (ou si Netlify reste actif)

Le formulaire continue de fonctionner en mode dégradation gracieuse (ouverture de la messagerie du visiteur). Pour un envoi automatique sans PHP, il faut remplacer `api/contact.php` par un endpoint équivalent dans une technologie disponible (Node.js, fonction serverless, service de formulaire tiers) en conservant le même contrat : `POST` JSON → réponse `{"ok": true}`. Dans ce cas, mettez à jour `data-endpoint` dans `scripts/pages.py` puis régénérez le site.

**Le site définitif est hébergé hors Netlify** : si l'ancien site Netlify `monsitewebv1` publie encore le dépôt, il crée un doublon public. Déconnectez-le dans Netlify ou activez `netlify-noindex.toml.example` (voir `DEPLOIEMENT.md` étape 9).

---

## 5. Dépannage rapide

| Symptôme | Cause probable |
| --- | --- |
| `Le service d'envoi du site n'est pas actif sur cet aperçu` | Aperçu statique sans PHP : normal. Sur l'hébergement, l'endpoint répondra en JSON. |
| `Le service d'envoi n'est pas encore configuré` (503) | `smtp_pass` vide : créer `config.local.php` ou définir la variable d'environnement. |
| `Connexion au serveur SMTP impossible` | Port 465 bloqué, pare-feu, ou hôte `mail.techzen.ci` incorrect. |
| `Negociation TLS` / erreur de certificat | Certificat SSL du serveur de messagerie invalide ou auto-signé. |
| `Reponse SMTP inattendue` après AUTH | Identifiant ou mot de passe incorrect (utiliser l'adresse complète `mysupport@techzen.ci`). |
| Message envoyé mais reçu en indésirable | SPF / DKIM / DMARC à configurer sur le DNS. |
| Erreur 500 sur `/api/` (constaté en ligne sur TPEcloud/LiteSpeed) | `api/.htaccess` a été corrigé : plus de directive `Options` et protections conditionnelles `mod_authz_core` / `Deny from all`. **Retéléverser `api/.htaccess`**, puis vérifier que `/api/contact.php` répond en JSON 405. Si le 500 persiste, renommer temporairement le fichier pour confirmer l'origine. |
