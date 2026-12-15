<?php
/**
 * TECHZEN — pre-verification de l'hebergement.
 *
 * A LANCER UNIQUEMENT EN LIGNE DE COMMANDE (SSH) :
 *     php deploy/preflight.php
 *
 * Controle PHP, OpenSSL, la resolution DNS et l'acces au serveur SMTP.
 * Ne modifie rien, n'envoie aucun e-mail et n'affiche JAMAIS le mot de passe.
 * Supprimer ce fichier du serveur apres verification.
 */
declare(strict_types=1);

if (PHP_SAPI !== 'cli') {
    http_response_code(404);
    exit;
}

$root = dirname(__DIR__);
$host = getenv('TECHZEN_SMTP_HOST') ?: 'mail.techzen.ci';
$port = (int) (getenv('TECHZEN_SMTP_PORT') ?: 465);
$blocking = 0;

function check(string $label, bool $ok, string $detail = ''): void
{
    global $blocking;
    if (!$ok) {
        $blocking++;
    }
    echo ($ok ? '  OK    ' : '  ECHEC ') . $label . ($detail !== '' ? ' — ' . $detail : '') . "\n";
}

function info(string $label, string $value): void
{
    echo '  INFO  ' . $label . ' : ' . $value . "\n";
}

echo "TECHZEN — pre-verification de l'hebergement\n";
echo "------------------------------------------------------------\n";

/* 1. Environnement PHP ---------------------------------------------------- */
check('PHP >= 7.3', version_compare(PHP_VERSION, '7.3.0', '>='), PHP_VERSION);
check('Extension OpenSSL', extension_loaded('openssl'));
check('Fonction stream_socket_client', function_exists('stream_socket_client'));
check('api/contact.php present', is_file($root . '/api/contact.php'));
check('api/smtp-client.php present', is_file($root . '/api/smtp-client.php'));

/* 2. Resolution DNS du serveur de messagerie ------------------------------ */
$ip = gethostbyname($host);
$dnsOk = $ip !== $host && filter_var($ip, FILTER_VALIDATE_IP) !== false;
check('Resolution DNS de ' . $host, $dnsOk, $dnsOk ? $ip : 'introuvable');

/* 3. Connexion TCP/TLS au port SMTP configure ---------------------------- */
$errno = 0;
$errstr = '';
$remote = ($port === 465 ? 'ssl://' : 'tcp://') . $host . ':' . $port;
$socket = @stream_socket_client($remote, $errno, $errstr, 6, STREAM_CLIENT_CONNECT);
$connOk = is_resource($socket);
check('Connexion ' . $host . ':' . $port, $connOk, $connOk ? 'port ouvert' : trim($errstr ?: 'port indisponible (code ' . $errno . ')'));
if ($connOk) {
    $banner = fgets($socket, 512);
    if (is_string($banner)) {
        info('Banniere SMTP', trim($banner));
    }
    fclose($socket);
}

$otherPort = $port === 465 ? 587 : 465;
$otherRemote = ($otherPort === 465 ? 'ssl://' : 'tcp://') . $host . ':' . $otherPort;
$other = @stream_socket_client($otherRemote, $errno, $errstr, 4, STREAM_CLIENT_CONNECT);
info('Port de repli ' . $otherPort, is_resource($other) ? 'ouvert' : 'ferme ou non teste');
if (is_resource($other)) {
    fclose($other);
}

/* 4. Configuration locale (sans jamais afficher le secret) ---------------- */
$local = $root . '/api/config.local.php';
$hasLocal = is_file($local);
$password = getenv('TECHZEN_SMTP_PASSWORD') ?: '';
$siteUrl = 'https://www.techzen.ci (valeur par defaut)';
if ($hasLocal) {
    $overrides = require $local;
    if (is_array($overrides)) {
        $password = (string) ($overrides['smtp_pass'] ?? $password);
        $siteUrl = (string) ($overrides['site_url'] ?? $siteUrl);
    }
}
info('api/config.local.php', $hasLocal ? 'present' : 'absent');
info('Mot de passe SMTP', trim($password) !== '' ? 'renseigne (valeur masquee)' : 'NON RENSEIGNE — voir DEPLOIEMENT.md etape 5');
info('site_url', $siteUrl);
info('api/.htaccess', is_file($root . '/api/.htaccess') ? 'present' : 'absent');

/* 5. Conclusion ----------------------------------------------------------- */
echo "------------------------------------------------------------\n";
if ($blocking > 0) {
    echo $blocking . " blocage(s) : corriger avant de poursuivre.\n";
    echo "Aide : DEPLOIEMENT.md etape 1 / deploy/README.md section 5.\n";
    exit(1);
}
echo "Environnement pret. Prochaine etape : php deploy/test-smtp.php\n";
echo "puis supprimer deploy/preflight.php et deploy/test-smtp.php du serveur.\n";
exit(0);
