<?php
/**
 * MODELE DE CONFIGURATION — ne contient aucun secret.
 *
 * Sur l'hebergement : copier ce fichier en  api/config.local.php  puis remplir
 * smtp_pass avec le mot de passe du compte mysupport@techzen.ci.
 *
 * Ce fichier (config.local.php) est ignore par Git et protege par .htaccess :
 * ne jamais le committer, ne jamais le coller dans une conversation.
 * Alternative sans fichier : definir la variable d'environnement
 * TECHZEN_SMTP_PASSWORD dans le panneau de l'hebergeur.
 */
return [
    // Parametres de la capture "Secure SSL/TLS Settings"
    'smtp_host' => 'mail.techzen.ci',
    'smtp_port' => 465,
    'smtp_secure' => 'ssl',            // 465 = ssl implicite ; 587 = 'tls' (STARTTLS)
    'smtp_user' => 'mysupport@techzen.ci',
    'smtp_pass' => '',                 // <-- mot de passe du compte de messagerie
    'smtp_verify_peer' => true,        // a ne desactiver qu'en dernier recours (certificat invalide)

    'mail_from' => 'mysupport@techzen.ci',
    'mail_from_name' => 'Site web TECHZEN',
    'mail_to' => 'mysupport@techzen.ci',
    'site_url' => 'https://www.techzen.ci',
];
