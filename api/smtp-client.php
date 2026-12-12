<?php
/**
 * TECHZEN — client SMTP minimal, sans bibliotheque externe.
 *
 * Supporte :
 *   - SSL implicite (port 465, "ssl") : correspond aux parametres de la capture
 *   - STARTTLS    (port 587, "tls")
 *   - AUTH LOGIN avec utilisateur / mot de passe
 *
 * PHP >= 7.3 avec l'extension OpenSSL. Ce fichier ne fait rien seul : il est
 * inclus par api/contact.php et par deploy/test-smtp.php.
 */
declare(strict_types=1);

/** Lit une reponse SMTP (eventuellement sur plusieurs lignes "250-..."). */
function techzen_smtp_response($socket): array
{
    $response = '';
    stream_set_timeout($socket, 15);
    while (($line = fgets($socket, 515)) !== false) {
        $response .= $line;
        if (strlen($line) < 4 || $line[3] !== '-') {
            break;
        }
    }
    if ($response === '') {
        throw new RuntimeException('Connexion SMTP interrompue (aucune reponse).');
    }
    return [(int) substr($response, 0, 3), trim($response)];
}

function techzen_smtp_expect($socket, array $codes): void
{
    [$code, $raw] = techzen_smtp_response($socket);
    if (!in_array($code, $codes, true)) {
        throw new RuntimeException('Reponse SMTP inattendue : ' . $raw);
    }
}

function techzen_smtp_command($socket, string $command, array $codes): void
{
    if (fwrite($socket, $command . "\r\n") === false) {
        throw new RuntimeException('Ecriture SMTP impossible.');
    }
    techzen_smtp_expect($socket, $codes);
}

/**
 * Envoie un message texte UTF-8.
 * Retourne ['ok' => bool, 'error' => string] : ne jamais afficher l'erreur
 * brute au visiteur (elle peut contenir des details serveur).
 */
function techzen_send_mail(array $cfg, string $to, string $subject, string $textBody, string $replyTo = '', string $replyToName = ''): array
{
    $socket = null;
    try {
        $host = (string) $cfg['smtp_host'];
        $port = (int) $cfg['smtp_port'];
        $secure = (string) $cfg['smtp_secure'];
        $verify = !empty($cfg['smtp_verify_peer']);
        $serverName = parse_url((string) $cfg['site_url'], PHP_URL_HOST);
        if (!is_string($serverName) || $serverName === '') {
            $serverName = 'localhost';
        }

        $remote = ($secure === 'ssl' ? 'ssl://' : 'tcp://') . $host . ':' . $port;
        $context = stream_context_create([
            'ssl' => [
                'verify_peer' => $verify,
                'verify_peer_name' => $verify,
                'allow_self_signed' => false,
                'SNI_enabled' => true,
                'peer_name' => $host,
            ],
        ]);

        $errno = 0;
        $errstr = '';
        $socket = @stream_socket_client($remote, $errno, $errstr, 15, STREAM_CLIENT_CONNECT, $context);
        if ($socket === false) {
            throw new RuntimeException('Connexion au serveur SMTP impossible : ' . $errstr);
        }
        stream_set_timeout($socket, 15);

        techzen_smtp_expect($socket, [220]);
        techzen_smtp_command($socket, 'EHLO ' . $serverName, [250]);

        if ($secure === 'tls') {
            techzen_smtp_command($socket, 'STARTTLS', [220]);
            if (!@stream_socket_enable_crypto($socket, true, STREAM_CRYPTO_METHOD_TLS_CLIENT)) {
                throw new RuntimeException('Negociation STARTTLS impossible.');
            }
            techzen_smtp_command($socket, 'EHLO ' . $serverName, [250]);
        }

        techzen_smtp_command($socket, 'AUTH LOGIN', [334]);
        techzen_smtp_command($socket, base64_encode((string) $cfg['smtp_user']), [334]);
        techzen_smtp_command($socket, base64_encode((string) $cfg['smtp_pass']), [235]);

        $from = (string) $cfg['mail_from'];
        techzen_smtp_command($socket, 'MAIL FROM:<' . $from . '>', [250]);
        techzen_smtp_command($socket, 'RCPT TO:<' . $to . '>', [250, 251]);
        techzen_smtp_command($socket, 'DATA', [354]);

        $encoded = function (string $value): string {
            return '=?UTF-8?B?' . base64_encode($value) . '?=';
        };

        $headers = [
            'Date: ' . date(DATE_RFC2822),
            'From: ' . $encoded((string) $cfg['mail_from_name']) . ' <' . $from . '>',
            'To: <' . $to . '>',
            'Subject: ' . $encoded($subject),
            'Message-ID: <' . bin2hex(random_bytes(16)) . '@' . $serverName . '>',
            'MIME-Version: 1.0',
            'Content-Type: text/plain; charset=UTF-8',
            'Content-Transfer-Encoding: base64',
            'X-Mailer: TECHZEN-Website/1.0',
        ];
        if ($replyTo !== '') {
            $display = $replyToName !== '' ? $encoded($replyToName) . ' ' : '';
            $headers[] = 'Reply-To: ' . $display . '<' . $replyTo . '>';
        }

        $body = chunk_split(base64_encode($textBody), 76, "\r\n");
        $message = implode("\r\n", $headers) . "\r\n\r\n" . $body;
        $message = preg_replace('/(?m)^\./', '..', $message); // protection "dot-stuffing"

        fwrite($socket, $message . "\r\n.\r\n");
        techzen_smtp_expect($socket, [250]);
        techzen_smtp_command($socket, 'QUIT', [221, 250]);
        fclose($socket);

        return ['ok' => true, 'error' => ''];
    } catch (Throwable $e) {
        if (is_resource($socket)) {
            @fclose($socket);
        }
        return ['ok' => false, 'error' => $e->getMessage()];
    }
}
