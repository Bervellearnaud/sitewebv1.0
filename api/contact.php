<?php
/**
 * TECHZEN — endpoint du formulaire de devis.
 *
 * Recoit un POST JSON depuis assets/js/main.js, valide les donnees et envoie
 * un courrier electronique via SMTP authentifie vers la boite de l'agence.
 * Aucune donnee n'est enregistree sur le serveur web.
 *
 * CONFIGURATION : voir deploy/README.md. Le mot de passe se trouve soit dans
 * une variable d'environnement TECHZEN_SMTP_PASSWORD, soit dans
 * api/config.local.php (fichier ignore par Git, a creer sur l'hebergement).
 */
declare(strict_types=1);

require_once __DIR__ . '/smtp-client.php';

header('Content-Type: application/json; charset=utf-8');
header('X-Content-Type-Options: nosniff');
header('Cache-Control: no-store, private');

if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
    http_response_code(405);
    header('Allow: POST');
    echo json_encode(['ok' => false, 'error' => 'Methode non autorisee.']);
    exit;
}

/* Parametres par defaut : valeurs de la capture des reglages de messagerie.
   Peuvent etre surcharges par variables d'environnement ou config.local.php. */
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

$localConfig = __DIR__ . '/config.local.php';
if (is_file($localConfig)) {
    $overrides = require $localConfig;
    if (is_array($overrides)) {
        $config = array_merge($config, $overrides);
    }
}

if (trim((string) $config['smtp_pass']) === '') {
    http_response_code(503);
    error_log('TECHZEN : mot de passe SMTP non configure (voir deploy/README.md).');
    echo json_encode(['ok' => false, 'error' => "Le service d'envoi n'est pas encore configure."], JSON_UNESCAPED_UNICODE);
    exit;
}

/* Limitation simple des envois repetitifs (20 s entre deux messages) */
session_name('TECHZENFORM');
session_start(['cookie_httponly' => true, 'cookie_samesite' => 'Lax']);
$now = time();
if (!empty($_SESSION['last_submit']) && ($now - (int) $_SESSION['last_submit']) < 20) {
    http_response_code(429);
    echo json_encode(['ok' => false, 'error' => 'Veuillez patienter quelques secondes avant un nouvel envoi.'], JSON_UNESCAPED_UNICODE);
    exit;
}

$raw = file_get_contents('php://input');
if ($raw === false || strlen($raw) > 16000) {
    http_response_code(413);
    echo json_encode(['ok' => false, 'error' => 'Message trop volumineux.'], JSON_UNESCAPED_UNICODE);
    exit;
}
$payload = json_decode($raw, true);
if (!is_array($payload)) {
    http_response_code(400);
    echo json_encode(['ok' => false, 'error' => 'Donnees invalides.'], JSON_UNESCAPED_UNICODE);
    exit;
}

/* Nettoyage : suppression des caracteres de controle (anti-injection d'en-tetes) */
$text = function ($value, int $max): string {
    if (!is_scalar($value)) {
        return '';
    }
    $value = preg_replace('/[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]/', '', (string) $value);
    $value = trim(str_replace(["\r", "\n", "\t"], ' ', $value));
    return function_exists('mb_substr') ? mb_substr($value, 0, $max) : substr($value, 0, $max);
};

$nom = $text($payload['nom'] ?? '', 120);
$entreprise = $text($payload['entreprise'] ?? '', 120);
$email = trim((string) ($payload['email'] ?? ''));
$telephone = $text($payload['telephone'] ?? '', 40);
$service = $text($payload['service'] ?? '', 120);
$message = trim((string) ($payload['message'] ?? ''));
$message = str_replace("\r\n", "\n", $message);
$message = str_replace("\r", "\n", $message);
$consent = !empty($payload['consent']);
$honeypot = $text($payload['website'] ?? '', 200);

/* Champ piege : on repond "OK" sans rien envoyer pour ne pas aider les bots */
if ($honeypot !== '') {
    echo json_encode(['ok' => true]);
    exit;
}

$errors = [];
if (strlen($nom) < 2) {
    $errors[] = 'nom';
}
if (!filter_var($email, FILTER_VALIDATE_EMAIL) || strlen($email) > 180) {
    $errors[] = 'email';
}
if (strlen($message) < 15 || strlen($message) > 4000) {
    $errors[] = 'message';
}
if (!$consent) {
    $errors[] = 'consent';
}
if ($errors !== []) {
    http_response_code(400);
    echo json_encode(['ok' => false, 'error' => 'Veuillez verifier les champs du formulaire.', 'fields' => $errors], JSON_UNESCAPED_UNICODE);
    exit;
}
if ($service === '') {
    $service = 'Non precise';
}

$_SESSION['last_submit'] = $now;

$subject = 'Demande de devis — ' . $service;
$body = [
    'Nouvelle demande recue depuis le site TECHZEN.',
    '',
    'Prestation : ' . $service,
    'Nom : ' . $nom,
    'Entreprise : ' . ($entreprise !== '' ? $entreprise : 'Non precisee'),
    'E-mail : ' . $email,
    'Telephone : ' . ($telephone !== '' ? $telephone : 'Non precise'),
    'Date : ' . date('d/m/Y H:i:s'),
    '',
    'Message :',
    $message,
    '',
    '---',
    'Repondre directement a ce message pour contacter le visiteur (Reply-To: ' . $email . ').',
];

$result = techzen_send_mail(
    $config,
    (string) $config['mail_to'],
    $subject,
    implode("\n", $body),
    $email,
    $nom
);

if (!$result['ok']) {
    /* Log serveur uniquement : jamais de detail technique au visiteur */
    error_log('TECHZEN SMTP : ' . $result['error']);
    http_response_code(502);
    echo json_encode(['ok' => false, 'error' => "L'envoi a echoue. Reessayez ou ecrivez-nous directement."], JSON_UNESCAPED_UNICODE);
    exit;
}

echo json_encode(['ok' => true]);
