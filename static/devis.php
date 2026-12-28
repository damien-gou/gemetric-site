<?php
/**
 * Formulaire de devis GE Metric : reçoit la demande de contact.html et l'envoie par e-mail au cabinet.
 *
 * Anti-spam : champ piège invisible (site_web), délai minimal de remplissage (t, rempli par site.js),
 * contrôle de l'origine, limite de 5 envois par heure et par IP, plafond global de 40 envois par jour
 * (Hostinger n'autorise que 100 mails par jour via mail() : une rafale de spam ne doit pas bloquer les vraies demandes).
 * Filet de sécurité : chaque demande valide est aussi ajoutée à un journal HORS du dossier public
 * (../devis-demandes/), pour ne rien perdre si l'e-mail n'arrive pas.
 */

// ------------------------------------------------------------------ réglages
const DESTINATAIRE   = 'contact@gemetric.fr';
const EXPEDITEUR     = 'site@gemetric.fr';          // adresse du domaine (SPF/DKIM) ; la réponse part vers le client via Reply-To
const DOMAINES_OK    = ['gemetric.fr', 'www.gemetric.fr'];
const DELAI_MINI_S   = 3;                            // un humain met plus de 3 s à remplir le formulaire
const MAX_PAR_HEURE  = 5;                            // par adresse IP
const MAX_PAR_JOUR   = 40;                           // tous visiteurs confondus

date_default_timezone_set('Europe/Paris');
header_remove('X-Powered-By');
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

$contactDirect = 'Vous pouvez nous écrire à ' . DESTINATAIRE . ' ou appeler le 06 32 23 33 44.';

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') {
    header('Allow: POST');
    repondre(false, 'Méthode non autorisée.', 405);
}

// Origine : le formulaire doit venir du site. Les navigateurs actuels envoient toujours Origin (ou Referer)
// sur un POST ; une requête qui n'en a aucun vient d'un script, on la refuse.
$origine = $_SERVER['HTTP_ORIGIN'] ?? '';
if ($origine === '' || $origine === 'null') { $origine = $_SERVER['HTTP_REFERER'] ?? ''; }
$hoteOrigine = $origine !== '' ? strtolower((string) parse_url($origine, PHP_URL_HOST)) : '';
$hoteServeur = strtolower(preg_replace('/:\d+$/', '', $_SERVER['HTTP_HOST'] ?? ''));
if ($hoteOrigine === '' || (!in_array($hoteOrigine, DOMAINES_OK, true) && $hoteOrigine !== $hoteServeur)) {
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
$nettoyer = function (string $v, int $max) {
    $v = trim($v);
    $v = preg_replace('/[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]/u', '', $v) ?? '';
    return mb_substr($v, 0, $max, 'UTF-8');
};
$champ = fn(string $nom, int $max) => $nettoyer(is_string($_POST[$nom] ?? null) ? $_POST[$nom] : '', $max);
$ligne = fn(string $v) => trim(preg_replace('/[\r\n]+/', ' ', $v));

$nom     = $ligne($champ('nom', 120));
$tel     = $ligne($champ('tel', 40));
$email   = $ligne($champ('email', 160));
// Besoin : plusieurs boutons cochés (service[]) sur Contact, valeur unique sur les landing pages
$services = [];
foreach (array_slice((array) ($_POST['service'] ?? []), 0, 15) as $valeur) {
    $valeur = is_string($valeur) ? $ligne($nettoyer($valeur, 120)) : '';
    if ($valeur !== '' && !in_array($valeur, $services, true)) { $services[] = $valeur; }
}
$service = $services ? implode(', ', $services) : 'Non précisé';
$autres  = count($services) - 1;
$serviceObjet = ($services[0] ?? 'Besoin non précisé') . ($autres > 0 ? " + $autres autre" . ($autres > 1 ? 's' : '') : '');
$adresse = $ligne($champ('adresse', 250));
$delai   = $ligne($champ('delai', 60)) ?: 'Non précisée';
$message = $champ('message', 5000);

// Un seul moyen de contact suffit ; sans e-mail, le téléphone doit compter au moins 8 chiffres
if ($nom === '' || ($tel === '' && $email === '')) {
    repondre(false, 'Merci de renseigner votre nom et un téléphone ou un e-mail.', 422);
}
if ($email === '' && strlen(preg_replace('/\D/', '', $tel)) < 8) {
    repondre(false, 'Le numéro de téléphone semble incomplet.', 422);
}
if ($email !== '' && !filter_var($email, FILTER_VALIDATE_EMAIL)) {
    repondre(false, 'L’adresse e-mail semble incorrecte.', 422);
}
if (preg_match_all('#https?://#i', $message) > 3) {
    repondre(true, 'Votre demande a bien été envoyée.');   // spam à liens : ignoré silencieusement
}

// Limites d'envoi : par IP (5 par heure) et globale (40 par jour). Compteurs rangés hors du dossier public,
// dans ../devis-demandes/limites/, avec repli sur le dossier temporaire du serveur.
$dossierJournal = dirname(__DIR__) . '/devis-demandes';
$dossierLimites = $dossierJournal . '/limites';
if (!is_dir($dossierLimites)) { @mkdir($dossierLimites, 0700, true); }
if (!is_dir($dossierLimites) || !is_writable($dossierLimites)) { $dossierLimites = sys_get_temp_dir(); }

$lireCompteur = function (string $fichier, int $fenetre): array {
    if (!is_file($fichier)) { return []; }
    $valeurs = array_map('intval', explode(',', (string) @file_get_contents($fichier)));
    return array_values(array_filter($valeurs, fn($x) => $x > time() - $fenetre));
};
$ecrireCompteur = function (string $fichier, array $horodatages): void {
    @file_put_contents($fichier, implode(',', $horodatages), LOCK_EX);
    @chmod($fichier, 0600);
};

$ip = $_SERVER['REMOTE_ADDR'] ?? '0.0.0.0';
$fichierIp = $dossierLimites . '/gemetric-devis-' . hash('sha256', $ip . __FILE__);
$fichierGlobal = $dossierLimites . '/gemetric-devis-global';
$parIp = $lireCompteur($fichierIp, 3600);
$global = $lireCompteur($fichierGlobal, 86400);
if (count($parIp) >= MAX_PAR_HEURE) {
    repondre(false, 'Trop de demandes envoyées depuis votre connexion. ' . $contactDirect, 429);
}
if (count($global) >= MAX_PAR_JOUR) {
    repondre(false, 'Le formulaire est momentanément saturé. ' . $contactDirect, 503);
}
$parIp[] = time();
$global[] = time();
$ecrireCompteur($fichierIp, $parIp);
$ecrireCompteur($fichierGlobal, $global);

// Message
$date = date('d/m/Y H:i');
$emailAffiche = $email !== '' ? $email : 'Non renseigné';
$telAffiche   = $tel !== '' ? $tel : 'Non renseigné';
$consigne     = $email !== '' ? 'Répondez directement à cet e-mail pour écrire au client.'
                              : "Le client n’a pas laissé d’e-mail : rappelez-le au $tel (une réponse à ce message ne lui parviendrait pas).";
$corps = "Nouvelle demande de devis reçue par le site gemetric.fr le $date\n\n"
       . "Nom : $nom\nE-mail : $emailAffiche\nTéléphone : $telAffiche\n"
       . "Besoin : $service\nAdresse du bien : $adresse\nÉchéance : $delai\n\n"
       . "Message :\n$message\n\n"
       . "-- \n$consigne\n";

$sujet = '=?UTF-8?B?' . base64_encode("Demande de devis — $serviceObjet — $nom") . '?=';
$entetes = [
    'From: =?UTF-8?B?' . base64_encode('Site GE Metric') . '?= <' . EXPEDITEUR . '>',
    'MIME-Version: 1.0',
    'Content-Type: text/plain; charset=UTF-8',
    'Content-Transfer-Encoding: 8bit',
    'X-Mailer: gemetric.fr',
];
if ($email !== '') { $entetes[] = 'Reply-To: ' . $email; }

// Journal hors du dossier public (../devis-demandes/), lisible seulement par le compte d'hébergement
if (!is_dir($dossierJournal)) { @mkdir($dossierJournal, 0700, true); }
if (is_dir($dossierJournal) && is_writable($dossierJournal)) {
    $entree = json_encode(compact('date', 'nom', 'email', 'tel', 'service', 'adresse', 'delai', 'message'), JSON_UNESCAPED_UNICODE);
    $fichierJournal = $dossierJournal . '/demandes-' . date('Y-m') . '.jsonl';
    @file_put_contents($fichierJournal, $entree . "\n", FILE_APPEND | LOCK_EX);
    @chmod($fichierJournal, 0600);
}

$envoye = @mail(DESTINATAIRE, $sujet, $corps, implode("\r\n", $entetes), '-f' . EXPEDITEUR);

if (!$envoye) {
    repondre(false, 'L’envoi a échoué. ' . $contactDirect, 500);
}
repondre(true, 'Votre demande a bien été envoyée. Nous vous répondons rapidement.');
