<?php
/**
 * Formulaire de devis GE Metric : reçoit la demande de contact.html et l'envoie par e-mail au cabinet.
 *
 * Anti-spam : champ piège invisible (site_web), délai minimal de remplissage (t, rempli par site.js),
 * contrôle de l'origine, limite de 5 envois par heure et par IP.
 * Filet de sécurité : chaque demande valide est aussi ajoutée à un journal HORS du dossier public
 * (../devis-demandes/), pour ne rien perdre si l'e-mail n'arrive pas.
 */

// ------------------------------------------------------------------ réglages
const DESTINATAIRE   = 'contact@gemetric.fr';
const EXPEDITEUR     = 'site@gemetric.fr';          // adresse du domaine (SPF/DKIM) ; la réponse part vers le client via Reply-To
const DOMAINES_OK    = ['gemetric.fr', 'www.gemetric.fr'];
const DELAI_MINI_S   = 3;                            // un humain met plus de 3 s à remplir le formulaire
const MAX_PAR_HEURE  = 5;

date_default_timezone_set('Europe/Paris');
header('X-Content-Type-Options: nosniff');
header('Cache-Control: no-store');

$veutJson = stripos($_SERVER['HTTP_ACCEPT'] ?? '', 'application/json') !== false;

function repondre(bool $ok, string $message, int $code = 200): void {
    global $veutJson;
    http_response_code($code);
    if ($veutJson) {
        header('Content-Type: application/json; charset=utf-8');
        echo json_encode(['ok' => $ok, 'message' => $message], JSON_UNESCAPED_UNICODE);
    } else {
        header('Content-Type: text/html; charset=utf-8');
        $m = htmlspecialchars($message, ENT_QUOTES, 'UTF-8');
        echo "<!doctype html><html lang=\"fr\"><head><meta charset=\"utf-8\"><meta name=\"robots\" content=\"noindex\">"
           . "<meta name=\"viewport\" content=\"width=device-width,initial-scale=1\"><title>Demande de devis | GE Metric</title>"
           . "<link rel=\"stylesheet\" href=\"/assets/site.css\"></head><body><main class=\"wrap\" style=\"padding:4rem 1rem\">"
           . "<h1>" . ($ok ? 'Merci' : 'Envoi impossible') . "</h1><p>$m</p>"
           . "<p><a class=\"btn btn-red\" href=\"/\">Retour au site</a></p></main></body></html>";
    }
    exit;
}

$contactDirect = 'Vous pouvez nous écrire à ' . DESTINATAIRE . ' ou appeler le 04 93 16 29 60.';

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') {
    header('Allow: POST');
    repondre(false, 'Méthode non autorisée.', 405);
}

// Origine : le formulaire doit venir du site (les navigateurs envoient Origin sur un POST)
$origine = $_SERVER['HTTP_ORIGIN'] ?? ($_SERVER['HTTP_REFERER'] ?? '');
$hoteOrigine = $origine !== '' ? strtolower((string) parse_url($origine, PHP_URL_HOST)) : '';
$hoteServeur = strtolower(preg_replace('/:\d+$/', '', $_SERVER['HTTP_HOST'] ?? ''));
if ($hoteOrigine !== '' && !in_array($hoteOrigine, DOMAINES_OK, true) && $hoteOrigine !== $hoteServeur) {
    repondre(false, 'Origine non reconnue. ' . $contactDirect, 403);
}

// Pièges : un robot remplit le champ caché ou envoie instantanément. On lui répond « OK » sans rien envoyer.
if (trim($_POST['site_web'] ?? '') !== '') {
    repondre(true, 'Votre demande a bien été envoyée.');
}
$duree = $_POST['t'] ?? '';
if ($duree === '' || !ctype_digit((string) $duree)) {
    repondre(false, 'Le formulaire nécessite JavaScript. ' . $contactDirect, 400);
}
if ((int) $duree < DELAI_MINI_S) {
    repondre(true, 'Votre demande a bien été envoyée.');
}

// Champs
$champ = function (string $nom, int $max) {
    $v = trim((string) ($_POST[$nom] ?? ''));
    $v = preg_replace('/[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]/u', '', $v) ?? '';
    return mb_substr($v, 0, $max, 'UTF-8');
};
$ligne = fn(string $v) => trim(preg_replace('/[\r\n]+/', ' ', $v));

$nom     = $ligne($champ('nom', 120));
$tel     = $ligne($champ('tel', 40));
$email   = $ligne($champ('email', 160));
$service = $ligne($champ('service', 120));
$adresse = $ligne($champ('adresse', 250));
$delai   = $ligne($champ('delai', 60));
$message = $champ('message', 5000);

if ($nom === '' || $tel === '' || $email === '') {
    repondre(false, 'Merci de renseigner votre nom, votre téléphone et votre e-mail.', 422);
}
if (!filter_var($email, FILTER_VALIDATE_EMAIL)) {
    repondre(false, 'L’adresse e-mail semble incorrecte.', 422);
}
if (preg_match_all('#https?://#i', $message) > 3) {
    repondre(true, 'Votre demande a bien été envoyée.');   // spam à liens : ignoré silencieusement
}

// Limite par IP (fichiers dans le dossier temporaire du serveur)
$ip = $_SERVER['REMOTE_ADDR'] ?? '0.0.0.0';
$fichierIp = sys_get_temp_dir() . '/gemetric-devis-' . hash('sha256', $ip . __FILE__);
$horodatages = [];
if (is_file($fichierIp)) {
    $horodatages = array_filter(array_map('intval', explode(',', (string) @file_get_contents($fichierIp))), fn($x) => $x > time() - 3600);
}
if (count($horodatages) >= MAX_PAR_HEURE) {
    repondre(false, 'Trop de demandes envoyées depuis votre connexion. ' . $contactDirect, 429);
}
$horodatages[] = time();
@file_put_contents($fichierIp, implode(',', $horodatages), LOCK_EX);

// Message
$date = date('d/m/Y H:i');
$corps = "Nouvelle demande de devis reçue par le site gemetric.fr le $date\n\n"
       . "Nom : $nom\nE-mail : $email\nTéléphone : $tel\n"
       . "Intéressé pour : $service\nAdresse du bien : $adresse\nÉchéance : $delai\n\n"
       . "Message :\n$message\n\n"
       . "-- \nRépondez directement à cet e-mail pour écrire au client.\n";

$sujet = '=?UTF-8?B?' . base64_encode("Demande de devis — $service — $nom") . '?=';
$entetes = [
    'From: =?UTF-8?B?' . base64_encode('Site GE Metric') . '?= <' . EXPEDITEUR . '>',
    'Reply-To: ' . $email,
    'MIME-Version: 1.0',
    'Content-Type: text/plain; charset=UTF-8',
    'Content-Transfer-Encoding: 8bit',
    'X-Mailer: gemetric.fr',
];

// Journal hors du dossier public (../devis-demandes/), lisible seulement par le compte d'hébergement
$dossierJournal = dirname(__DIR__) . '/devis-demandes';
if (!is_dir($dossierJournal)) { @mkdir($dossierJournal, 0700, true); }
if (is_dir($dossierJournal) && is_writable($dossierJournal)) {
    $entree = json_encode(compact('date', 'nom', 'email', 'tel', 'service', 'adresse', 'delai', 'message'), JSON_UNESCAPED_UNICODE);
    @file_put_contents($dossierJournal . '/demandes-' . date('Y-m') . '.jsonl', $entree . "\n", FILE_APPEND | LOCK_EX);
}

$envoye = @mail(DESTINATAIRE, $sujet, $corps, implode("\r\n", $entetes), '-f' . EXPEDITEUR);

if (!$envoye) {
    repondre(false, 'L’envoi a échoué. ' . $contactDirect, 500);
}
repondre(true, 'Votre demande a bien été envoyée. Nous vous répondons rapidement.');
