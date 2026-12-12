<?php
/**
 * Test de connexion SMTP — A LANCER UNIQUEMENT EN LIGNE DE COMMANDE (SSH).
 *
 *   php deploy/test-smtp.php
 *
 * Envoie un message de test a la boite configuree. Supprimez ce fichier du
 * serveur apres verification (ou ne le televersez pas du tout).
 */
declare(strict_types=1);

if (PHP_SAPI !== 'cli') {
    http_response_code(404);
    exit;
}

$root = dirname(__DIR__);
require_once $root . '/api/smtp-client.php';

$config = [
    'smtp_host' => getenv('TECHZEN_SMTP_HOST') ?: 'mail.techzen.ci',
    'smtp_port' => (int) (getenv('TECHZEN_SMTP_PORT') ?: 465),
    'smtp_secure' => getenv('TECHZEN_SMTP_SECURE') ?: 'ssl',
    'smtp_user' => getenv('TECHZEN_SMTP_USER') ?: 'mysupport@techzen.ci',
    'smtp_pass' => getenv('TECHZEN_SMTP_PASSWORD') ?: '',
    'smtp_verify_peer' => true,
    'mail_from' => getenv('TECHZEN_MAIL_FROM') ?: 'mysupport@techzen.ci',
    'mail_from_name' => 'Site web TECHZEN',
    'mail_to' => getenv('TECHZEN_MAIL_TO') ?: 'mysupport@techzen.ci',
    'site_url' => getenv('TECHZEN_SITE_URL') ?: 'https://www.techzen.ci',
];

$local = $root . '/api/config.local.php';
if (is_file($local)) {
    $overrides = require $local;
    if (is_array($overrides)) {
        $config = array_merge($config, $overrides);
    }
}

if (trim((string) $config['smtp_pass']) === '') {
    fwrite(STDERR, "ERREUR : mot de passe SMTP absent. Creez api/config.local.php ou definissez TECHZEN_SMTP_PASSWORD.\n");
    exit(1);
}

echo 'Connexion a ' . $config['smtp_host'] . ':' . $config['smtp_port'] . ' (' . $config['smtp_secure'] . ")...\n";
echo 'Envoi d\'un message de test vers ' . $config['mail_to'] . "...\n";

$result = techzen_send_mail(
    $config,
    (string) $config['mail_to'],
    'TEST SMTP — site web TECHZEN',
    "Bonjour,\n\nCeci est un message de test envoye depuis le formulaire de contact du site TECHZEN.\nSi vous le recevez, la configuration SMTP est operationnelle.\n\n— TECHZEN"
);

if ($result['ok']) {
    echo "OK : message envoye. Verifiez la boite de reception (et les courriers indesirables).\n";
    exit(0);
}

fwrite(STDERR, "ECHEC : " . $result['error'] . "\n");
fwrite(STDERR, "Verifiez : port 465 ouvert en sortie, certificat SSL, identifiant et mot de passe.\n");
exit(1);
