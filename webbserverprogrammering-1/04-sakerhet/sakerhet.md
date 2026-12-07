---
titel: Mer säkerhet
kurs: webbserverprogrammering-1
moment: 04-sakerhet
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [php, säkerhet, xss, csrf, lfi, sessioner, lösenord, https]
---

# Mer säkerhet

_Webbserverprogrammering 1 · Moment 4 · Mer säkerhet · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Momentet behövs för att nå betygen C och A på förmågan att identifiera hot och sårbarheter.

## Säkerhet i allmänhet

Att säkra en webbplats handlar inte bara om att skydda sig mot attacker. Applikationen ska också fungera och inte krascha när en användare gör fel.

> [!TIP]
> Tänk alltid: vad får skickas till webbplatsen, och i vilket format?
>
> I stället för: vad får _inte_ komma in?

### Placera filer utanför webbroten

Filer som besökare inte ska kunna öppna direkt bör ligga utanför webbroten. I docker-lemp är webbroten `www/public`, så sådana filer kan ligga i `www`. Det gäller till exempel filerna du länkar in i PHP-mallen och filer med data eller lösenord. De kan då bara nås via PHP-koden.

```php
// Från www/public/index.php till www/inc/header.php
include __DIR__ . '/../inc/header.php';
```

### Kontrollera och koda data

Kontrollera i första hand att indata har rätt form, och koda den när den skrivs ut.

- **Validera indata:** Ett e-postfält ska innehålla en giltig e-postadress, och ett fält för ålder ska innehålla ett heltal. Stämmer det inte avvisar du värdet i stället för att försöka rensa det.
- **Koda utdata:** När text skrivs ut i HTML kodar du den med `htmlspecialchars()`. Då tolkas `<` och `>` som vanlig text och inte som HTML.

Funktionen `filter_input()` läser och kontrollerar ett värde från till exempel `$_GET` eller `$_POST`. `filter_var()` gör samma sak med en vanlig variabel.[^filter]

```php
<?php
// Kontrollerar $_POST['epost']. För $_GET, använd INPUT_GET.
$epost = filter_input(INPUT_POST, 'epost', FILTER_VALIDATE_EMAIL);

if ($epost === false || $epost === null) {
    echo 'Ange en giltig e-postadress.';
} else {
    echo 'Tack! Vi skickar till ' . htmlspecialchars($epost);
}

// Ett heltal mellan 0 och 130
$alder = filter_var('17', FILTER_VALIDATE_INT, ['options' => ['min_range' => 0, 'max_range' => 130]]);
var_dump($alder); // int(17)
```

`filter_input()` returnerar `null` om fältet saknas och `false` om värdet inte klarar kontrollen.

Filtret `FILTER_SANITIZE_FULL_SPECIAL_CHARS` kodar ett värde på samma sätt som `htmlspecialchars()` med `ENT_QUOTES`. Innehåller värdet ogiltig teckenkodning returneras en tom sträng.[^sanitize-string]

```php
<?php
// Kodar $_GET['info'] för utskrift i HTML
$info = filter_input(INPUT_GET, 'info', FILTER_SANITIZE_FULL_SPECIAL_CHARS);
echo $info;
```

### Hasha lösenord

Lösenord ska aldrig sparas i klartext. Spara i stället en _hash_ med `password_hash()` och kontrollera lösenord med `password_verify()`. En hash kan inte räknas tillbaka till lösenordet.[^hash-kryptering]

Hasha lösenordet `12345`:

```php
<?php
echo password_hash('12345', PASSWORD_DEFAULT);
```

Resultatet blir olika varje gång, eftersom ett slumpat _salt_ ingår i hashen. Till exempel:

```text
$2y$12$zguIb9Tsy4kxnY23C/84v.b2KLmLTcJcg3vG7PNyYWW70MshQKkMO
```

Kontrollera ett lösenord:

```php
<?php
// Hashen för lösenordet 12345
$hash = '$2y$12$zguIb9Tsy4kxnY23C/84v.b2KLmLTcJcg3vG7PNyYWW70MshQKkMO';

if (password_verify('12345', $hash)) {
    echo 'Rätt lösenord';
}
```

`PASSWORD_DEFAULT` använder i dag algoritmen bcrypt. `$2y$` i början anger algoritmen och `12` hur mycket arbete beräkningen kräver.[^bcrypt]

### Sessionskapning

Vid sessionskapning kommer en utomstående över sessions-id:t som servern använder för att känna igen besökaren. Byt därför id vid in- och utloggning med `session_regenerate_id(true)`.[^kapning]

Inloggning:

```php
if ($_POST['username'] === 'admin' && password_verify($_POST['password'], $hash)) {
    session_regenerate_id(true);
    $_SESSION['inloggad'] = true;
    $_SESSION['user'] = $_POST['username'];
}
```

Utloggning:

```php
<?php
session_start();

$_SESSION = [];              // Tömmer sessionsarrayen
session_regenerate_id(true); // Nytt id, den gamla sessionen raderas

header('Location: index.php');
exit;
```

`true` gör att den gamla sessionen raderas på servern.[^regenerate]

Du kan också göra sessionscookien svårare att komma åt genom att ange inställningar när sessionen startar:

```php
<?php
session_start([
    'cookie_httponly' => true,  // JavaScript kan inte läsa cookien
    'cookie_samesite' => 'Lax', // Cookien skickas inte med formulär från andra webbplatser
    'use_strict_mode' => true,  // Servern godtar bara sessions-id som den själv har skapat
]);
```

Lägg till `'cookie_secure' => true` när webbplatsen använder HTTPS. Då skickas cookien bara över krypterade anslutningar.[^cookie-installningar]

### Krypterad kommunikation (TLS)

När någon skriver ett lösenord i ett formulär skickas det okrypterat till servern, om inte anslutningen är krypterad. Därför ska webbplatser använda HTTPS, där protokollet TLS (_Transport Layer Security_) krypterar trafiken mellan webbläsaren och servern.[^ssl]

För HTTPS behöver servern ett certifikat. Gratis certifikat finns till exempel från [Let's Encrypt](https://letsencrypt.org/getting-started/). Installationen ligger utanför den här kursen.

En sida med krypterad anslutning har en adress som börjar med `https` i stället för `http`.

## Attacker

### XSS (cross-site scripting)

Vid XSS skriver angriparen in skadlig kod, oftast JavaScript, i till exempel ett formulär på klotterplanket. Sparas koden och skrivs ut utan kodning körs den i webbläsaren hos alla som besöker klotterplanket. Koden kan till exempel skicka besökaren vidare till en annan webbplats, ändra sidans innehåll eller göra saker i besökarens namn.[^xss]

Skydda dig genom att koda all text från användare med `htmlspecialchars()` när den skrivs ut, se [Klotterplank](../03-mallar-och-sessioner/mallar-och-sessioner.md#klotterplank).

Se filmen [XSS i praktiken](https://youtu.be/fkz5Knm9w08).

### CSRF (cross-site request forgery)

Vid CSRF luras en inloggad användare att skicka ett anrop till webbplatsen hen är inloggad på, utan att veta om det. Webbläsaren skickar med sessionscookien, så servern tror att anropet är äkta.

#### Exempel

Medan du är inloggad på en webbplats får du ett mejl med en länk till "nya funktioner". Länken leder till en sida på en annan server. Sidan innehåller ett dolt formulär som skickas automatiskt och postar ett inlägg på klotterplanket i ditt namn.

#### Åtgärd

Skapa en slumpad sträng, en _token_, och spara den i sessionen. Skapa den bara om den inte redan finns:

```php
$_SESSION['csrf_token'] ??= bin2hex(random_bytes(32));
```

Lägg token i ett dolt fält i formuläret:

```php
<input type="hidden" name="csrf_token" value="<?= htmlspecialchars($_SESSION['csrf_token']) ?>">
```

När formuläret skickas kontrollerar du att det postade värdet stämmer med sessionens:

```php
if (hash_equals($_SESSION['csrf_token'] ?? '', $_POST['csrf_token'] ?? '')) {
    echo 'OK!';
} else {
    echo 'Inte OK!';
}
```

En annan webbplats kan inte läsa din sida och vet därför inte vilket värde fältet måste ha. `hash_equals()` jämför strängarna på konstant tid, så att svarstiden inte avslöjar hur många tecken som stämmer.[^csrf]

Ett komplett exempel:

`klotter.php`:

```php
<?php
session_start();
$_SESSION['csrf_token'] ??= bin2hex(random_bytes(32));

$meddelande = '';
if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    if (!hash_equals($_SESSION['csrf_token'], $_POST['csrf_token'] ?? '')) {
        http_response_code(403);
        exit('Ogiltig token.');
    }
    $meddelande = trim($_POST['message'] ?? '');
    // Här sparas meddelandet, se klotterplanket i moment 3
}
?>
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="utf-8">
    <title>Klotterplank</title>
  </head>
  <body>
    <form method="post">
      <input type="hidden" name="csrf_token" value="<?= htmlspecialchars($_SESSION['csrf_token']) ?>">
      <label for="message">Meddelande</label>
      <textarea id="message" name="message" required></textarea>
      <input type="submit" value="Skicka">
    </form>
    <?php if ($meddelande !== ''): ?>
      <p>Sparat: <?= htmlspecialchars($meddelande) ?></p>
    <?php endif; ?>
  </body>
</html>
```

Se filmen [CSRF i praktiken](https://youtu.be/J-1_ltgLKow).[^favicon]

### LFI (local file inclusion)

Vid LFI kommer angriparen åt filer på servern genom att få PHP att läsa in dem. Tänk dig att PHP-mallen läser in sidan så här:

```php
<main>
  <section>
    <?php
    $sida = $_GET['page'] ?? 'start.php';
    include $sida; // Farligt!
    ?>
  </section>
</main>
```

Anropar någon `index.php?page=../../inc/losenord.php` läses lösenordsfilen in, trots att den ligger utanför webbroten. Låt därför aldrig ett värde från besökaren bestämma vilken fil som läses in. Använd i stället en lista över tillåtna sidor, till exempel med `switch` som i [page controllern](../03-mallar-och-sessioner/mallar-och-sessioner.md#så-fungerar-page-controllern).[^lfi]

## Läs mer

### Filmer

- [Mer om säkerhet](https://youtu.be/pUbR_tMvb68): Översikt över säkerhet i webbapplikationer med PHP.
- [XSS i praktiken](https://youtu.be/fkz5Knm9w08): Hur en XSS-attack går till och hur du skyddar dig.
- [CSRF i praktiken](https://youtu.be/J-1_ltgLKow): Hur en CSRF-attack går till och hur en token skyddar formulär.
- [LFI i praktiken](https://youtu.be/o7XnFn-3Um8): Hur en LFI-attack går till och hur du skyddar dig.

### Externa resurser

- [OWASP Top 10](https://owasp.org/www-project-top-ten/): De vanligaste säkerhetsriskerna i webbapplikationer.

[^filter]: Se [`filter_input()`](https://www.php.net/manual/en/function.filter-input.php) och [listan över filter](https://www.php.net/manual/en/filter.constants.php).

[^sanitize-string]: Tidigare användes även `FILTER_SANITIZE_STRING`. Filtret är föråldrat sedan PHP 8.1, och PHP rekommenderar `htmlspecialchars()` i stället. Se [PHP 8.1: Deprecated Features](https://www.php.net/manual/en/migration81.deprecated.php).

[^hash-kryptering]: Tidigare kallades det att kryptera lösenord. Kryptering går att dekryptera med rätt nyckel, men en hash är envägs. Se [`password_hash()`](https://www.php.net/manual/en/function.password-hash.php) och [OWASP Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html).

[^bcrypt]: Kostnaden höjdes från 10 till 12 i PHP 8.4. Äldre hashar börjar därför ofta med `$2y$10$`. Se [PHP 8.4: Other changes](https://www.php.net/manual/en/migration84.other-changes.php).

[^kapning]: Se [OWASP Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html).

[^regenerate]: Tidigare angavs att `session_regenerate_id(true)` även kör `session_destroy()`. Funktionen raderar den gamla sessionens data men startar en ny, tom session. Vill du avsluta sessionen helt använder du `session_destroy()`, se [moment 3](../03-mallar-och-sessioner/mallar-och-sessioner.md#exempel-2-sidor-för-in--och-utloggning). Se [`session_regenerate_id()`](https://www.php.net/manual/en/function.session-regenerate-id.php).

[^cookie-installningar]: Se [Sessions and Security](https://www.php.net/manual/en/session.security.ini.php) och [`Set-Cookie`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie) på MDN.

[^ssl]: TLS ersatte det äldre protokollet SSL, som inte längre anses säkert. Namnet SSL används ändå ofta i dagligt tal. Se [Transport Layer Security](https://developer.mozilla.org/en-US/docs/Web/Security/Defenses/Transport_Layer_Security) på MDN.

[^xss]: Tidigare angavs att XSS kan radera filer på servern. Koden körs i besökarens webbläsare, inte på servern. Se [Cross Site Scripting (XSS)](https://owasp.org/www-community/attacks/xss/) och [OWASP XSS Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html).

[^csrf]: Se [OWASP CSRF Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html) och [`hash_equals()`](https://www.php.net/manual/en/function.hash-equals.php).

[^favicon]: Tidigare skapades en ny token vid varje sidvisning. Då kunde webbläsarens automatiska anrop efter `favicon.ico` byta token i bakgrunden, så att kontrollen misslyckades. En token per session, som ovan, undviker problemet. OWASP anser att en token per session räcker för de flesta webbplatser.

[^lfi]: Se [OWASP: Testing for File Inclusion](https://owasp.org/www-project-web-security-testing-guide/latest/4-Web_Application_Security_Testing/07-Input_Validation_Testing/11.1-Testing_for_File_Inclusion).
