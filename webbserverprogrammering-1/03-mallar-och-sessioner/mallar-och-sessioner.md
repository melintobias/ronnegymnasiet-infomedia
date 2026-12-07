---
titel: Mallar, sessioner och filhantering
kurs: webbserverprogrammering-1
moment: 03-mallar-och-sessioner
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [php, include, page-controller, sessioner, inloggning, filhantering]
---

# Mallar, sessioner och filhantering

_Webbserverprogrammering 1 · Moment 3 · Mallar, sessioner och filhantering · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

## Länka in sidor i en mall

Utgå från startmallen [pagecontroller](kod/pagecontroller/README.md). Mallen är en vanlig webbplats där varje sida innehåller hela layouten. Du gör om den så att `index.php` blir en mall som länkar in sidhuvud, meny, sidfot och sidinnehåll med `include`.

Menyn skickar med vilken sida som ska visas, och `index.php` anropar sig själv med den informationen.

`index.php`:

```php
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="utf-8">
    <title>Länka in sidor med PHP</title>
    <link href="css/styleSheet.css" rel="stylesheet">
  </head>
  <body>
    <div id="wrapper">
      <header>
        <?php include __DIR__ . '/inc/header.php'; ?>
      </header>

      <section id="leftColumn">
        <nav>
          <?php include __DIR__ . '/inc/meny.php'; ?>
        </nav>
        <aside>
          <?php include __DIR__ . '/inc/aside.php'; ?>
        </aside>
      </section>

      <main>
        <section>
          <?php
          $sida = $_GET['page'] ?? 'start';

          switch ($sida) {
              case 'blogg':
                  include __DIR__ . '/pages/blogg.php';
                  break;
              case 'bilder':
                  include __DIR__ . '/pages/bilder.php';
                  break;
              case 'kontakt':
                  include __DIR__ . '/pages/kontakt.php';
                  break;
              default:
                  include __DIR__ . '/pages/start.php';
          }
          ?>
        </section>
      </main>

      <footer>
        <?php include __DIR__ . '/inc/footer.php'; ?>
      </footer>
    </div>
  </body>
</html>
```

`__DIR__` är mappen där den aktuella filen ligger. Med den hittar PHP filerna oavsett varifrån sidan anropas.[^dir]

Skapa sedan filerna:

- `header.php`, `footer.php`, `meny.php` och `aside.php` i mappen `inc`
- `start.php`, `blogg.php`, `bilder.php` och `kontakt.php` i mappen `pages`.

Filer utan PHP-kod kan lika gärna sluta på `.html`, men då måste namnen i `index.php` ändras. Några exempel:

`inc/header.php`:

```php
<h1>Webbserverprogrammering 1</h1>
<time datetime="<?= date('Y-m-d') ?>"><?= date('Y-m-d') ?></time>
```

`<?= … ?>` är en kortform av `<?php echo …; ?>`.[^kort-echo]

`inc/meny.php`:

```html
<h1>Innehåll</h1>
<ul>
  <li><a href="index.php">Hem</a></li>
  <li><a href="index.php?page=blogg">Blogg</a></li>
  <li><a href="index.php?page=bilder">Bilder</a></li>
  <li><a href="index.php?page=kontakt">Kontakt</a></li>
</ul>
```

`pages/start.php`:

```html
<h1>Välkommen till Webbserverprogrammering 1</h1>
<p>Vi använder <code>include</code> för att länka in sidor i vår mall.</p>
```

Filerna länkas in i `index.php`, så de behöver inga `html`-, `head`- eller `body`-taggar. Sökvägar till bilder och stilmallar i de inlänkade filerna utgår från `index.php`, eftersom det är den sidan webbläsaren har hämtat.

### Så fungerar page controllern

Länkarna i menyn anropar `index.php` och skickar med information med metoden `get`. Besökaren lämnar alltså aldrig `index.php`.

```html
<li><a href="index.php?page=blogg">Blogg</a></li>
```

Länken skickar värdet `blogg` med nyckeln `page`. När `index.php` laddas finns värdet i `$_GET['page']`. Koden som väljer innehåll utifrån värdet kallas _page controller_ och ligger i `main`.

```php
$sida = $_GET['page'] ?? 'start';
```

Första gången sidan besöks finns inget `$_GET['page']`. Då får `$sida` värdet `start`. Annars får den värdet från länken, här `blogg`.

```php
switch ($sida) {
    case 'blogg':
        include __DIR__ . '/pages/blogg.php';
        break;
```

`switch` avgör vilken fil som länkas in. Är `$sida` lika med `blogg` länkas `pages/blogg.php` in i `main`. Alla andra värden ger startsidan.

> [!WARNING]
> Använd aldrig värdet från adressen direkt i `include`, till exempel `include $_GET['page'] . '.php'`. Då kan en angripare få servern att läsa in andra filer. Låt `switch` bestämma vilka sidor som är tillåtna.[^lfi]

## Inloggning med sessioner

Allt som sparas i variabler försvinner när en PHP-sida har körts klart. Nästa sida vet alltså inte vad besökaren gjorde tidigare, till exempel om hen loggade in. Det löser du med _sessioner_.

`$_SESSION` är en superglobal array vars innehåll finns kvar mellan sidorna under besöket. PHP sparar innehållet på servern och skickar en cookie med ett slumpmässigt sessions-id till webbläsaren. Med id:t känner servern igen besökaren vid nästa anrop.[^session]

### Exempel 1: inloggning på samma sida

1. Starta sessionen med `session_start()`.
2. Kontrollera inloggningsuppgifterna. Stämmer de sätter du `$_SESSION['inloggad'] = true`.
3. Visa olika innehåll beroende på om `$_SESSION['inloggad']` är satt.

```php
<?php
// 1. Starta sessionen
session_start();

// Lösenordet 12345, hashat med password_hash()
$anvandare = 'admin';
$losenordshash = '$2y$12$SdlEXm8psSGHQjbvntNnyuW.NzUjm2Ungg0zJPo4BY4zZhXR78id.';

// 2. Kontrollera inloggningen
if (isset($_POST['username'], $_POST['password'])) {
    if ($_POST['username'] === $anvandare && password_verify($_POST['password'], $losenordshash)) {
        session_regenerate_id(true);
        $_SESSION['inloggad'] = true;
    }
}
?>
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="utf-8">
    <title>Sessioner</title>
  </head>
  <body>
    <?php if (isset($_SESSION['inloggad'])): ?>
      <!-- 3. Sidan för inloggade -->
      <p>Du är inloggad.</p>
    <?php else: ?>
      <form method="post">
        <label>Användarnamn <input type="text" name="username"></label>
        <label>Lösenord <input type="password" name="password"></label>
        <input type="submit" value="Logga in">
      </form>
      <!-- Här kommer resten av sidan som vanliga besökare ser -->
    <?php endif; ?>
  </body>
</html>
```

> [!IMPORTANT]
> `session_start()` måste köras innan sidan skickar något till webbläsaren, även ett blanksteg eller en tom rad före `<?php`.

Exemplet sparar lösenordet som en _hash_ i stället för i klartext. `password_hash()` skapar hashen och `password_verify()` kontrollerar ett lösenord mot den.[^hash] Du skapar en hash med kommandot `php -r 'echo password_hash("ditt-lösenord", PASSWORD_DEFAULT);'`. `session_regenerate_id(true)` byter sessions-id vid inloggningen, så att ett id som någon annan känner till slutar fungera.[^regenerate]

Lägg märke till att PHP-koden kan avbrytas mitt i en `if`-sats och fortsätta efter lite HTML. Med `if (…):`, `else:` och `endif;` blir det lättare att se var blocken börjar och slutar.[^alternativ-syntax]

### Exempel 2: sidor för in- och utloggning

`index.php` länkar in olika sidor beroende på om besökaren är inloggad. `publik.php` bör länka till `logga-in.php` och `privat.php` till `logga-ut.php`.

`index.php`:

```php
<?php session_start(); ?>
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="utf-8">
    <title>Sessioner</title>
  </head>
  <body>
    <?php
    if (isset($_SESSION['inloggad'])) {
        include __DIR__ . '/privat.php';
    } else {
        include __DIR__ . '/publik.php';
    }
    ?>
  </body>
</html>
```

`logga-in.php`:

```php
<?php
session_start();

$anvandare = 'admin';
$losenordshash = '$2y$12$SdlEXm8psSGHQjbvntNnyuW.NzUjm2Ungg0zJPo4BY4zZhXR78id.';

if (isset($_POST['username'], $_POST['password'])) {
    if ($_POST['username'] === $anvandare && password_verify($_POST['password'], $losenordshash)) {
        session_regenerate_id(true);
        $_SESSION['inloggad'] = true; // Användaren har angett rätt uppgifter
        $_SESSION['user'] = $_POST['username'];
    }
}

// Gå till index.php om inloggningen lyckades. Annars visas formuläret.
if (isset($_SESSION['inloggad'])) {
    header('Location: index.php');
    exit;
}
?>
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="utf-8">
    <title>Logga in</title>
  </head>
  <body>
    <form method="post">
      <label>Användarnamn <input type="text" name="username"></label><br>
      <label>Lösenord <input type="password" name="password"></label><br>
      <input type="submit" value="Logga in">
    </form>
  </body>
</html>
```

`exit` efter `header('Location: …')` ser till att resten av sidan inte körs.[^exit]

`logga-ut.php` tömmer sessionen och skickar besökaren till inloggningssidan:

```php
<?php
session_start();

$_SESSION = []; // Tömmer sessionsarrayen
session_destroy();

header('Location: logga-in.php');
exit;
```

`privat.php` skriver även ut namnet på den inloggade användaren:

```php
<h1>Det här ser bara inloggade</h1>
<p>Hemligt värre!</p>
<p>Inloggad som <?= htmlspecialchars($_SESSION['user']) ?></p>
<a href="logga-ut.php">Logga ut</a>
```

### En session åt gången

`session_start()` kan bara starta en session per anrop. Anropas den igen, till exempel i en fil som länkas in, ger PHP meddelandet _Ignoring session_start() because a session is already active_. Det händer ofta när flera inlänkade filer använder sessioner. Kontrollera då först om en session redan är igång:

```php
<?php
if (session_status() === PHP_SESSION_NONE) {
    session_start();
}
```

## Enkel filhantering

### Besöksräknare

En enkel besöksräknare sparar antalet besök i en fil. Förklaringen står i kommentarerna.

`count.php`:

```php
<?php
/**
 * Besöksräknare som sparar antalet besök i filen hit.dat.
 *
 * Länka in filen där antalet besök ska skrivas ut:
 * include_once __DIR__ . '/count.php';
 *
 * @author Henrik Bygren
 */

$fil = __DIR__ . '/hit.dat'; // Filen ligger i samma mapp som count.php
$besok = 0;

// Finns filen hämtas antalet besök från den
if (file_exists($fil)) {
    $besok = (int) file_get_contents($fil);
}

$besok++; // Ökar antalet besök med 1

// Skriver över filen med det nya antalet. LOCK_EX låser filen medan den skrivs.
file_put_contents($fil, $besok, LOCK_EX);

echo $besok;
```

Första gången skapar PHP filen `hit.dat` i samma mapp som `count.php`. Kan filen inte skapas saknar webbservern skrivrättighet i mappen.[^rattigheter]

### Klotterplank

Ett enkelt klotterplank där besökaren skriver sitt namn och en kommentar. Kommentarerna sparas i en fil på servern. Först gör vi sidan som visar formuläret och kommentarerna, `klotter.php`, och sedan sidan som sparar, `spara.php`.

`klotter.php`:

```php
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="utf-8">
    <title>Klotterplank</title>
  </head>
  <body>
    <h1>Klotterplanket</h1>

    <form action="spara.php" method="post">
      <label for="namn">Namn</label><br>
      <input type="text" id="namn" name="name" required><br>
      <label for="meddelande">Meddelande</label><br>
      <textarea id="meddelande" name="message" cols="45" rows="5" required></textarea><br>
      <input type="submit" value="Skicka">
    </form>

    <?php
    $fil = __DIR__ . '/msg.dat';

    // Varje rad i filen är ett meddelande sparat som JSON
    if (file_exists($fil)) {
        foreach (file($fil, FILE_IGNORE_NEW_LINES | FILE_SKIP_EMPTY_LINES) as $rad) {
            $post = json_decode($rad, true);
            echo '<hr><p>Från: ' . htmlspecialchars($post['namn']) . '</p>';
            echo '<p>' . nl2br(htmlspecialchars($post['meddelande'])) . '</p>';
        }
    }
    ?>
  </body>
</html>
```

`spara.php`:

```php
<?php
/**
 * Sparar namn och meddelande som en rad JSON i filen msg.dat.
 *
 * @author Henrik Bygren
 */

$namn = trim($_POST['name'] ?? '');
$meddelande = trim($_POST['message'] ?? '');

if ($namn !== '' && $meddelande !== '') {
    $post = ['namn' => $namn, 'meddelande' => $meddelande];
    $rad = json_encode($post, JSON_UNESCAPED_UNICODE) . "\n";
    file_put_contents(__DIR__ . '/msg.dat', $rad, FILE_APPEND | LOCK_EX);
}

header('Location: klotter.php'); // Skickar tillbaka besökaren till klotterplanket
exit;
```

Meddelandena sparas som de skrevs och kodas med `htmlspecialchars()` först när de skrivs ut. Då kan ingen skriva in HTML eller JavaScript som körs hos andra besökare.[^klotter-xss] `nl2br()` gör om radbrytningarna i meddelandet till `<br>`.

## Läs mer

### Filmer

- [Länka in i mall med PHP (Page Controller)](https://youtu.be/mVemrJfW8-4): Hur du gör om en webbplats till en mall med page controller.
- [Sessioner och inloggning](https://youtu.be/5mtn6e3dNPs): Hur sessioner fungerar och hur du bygger en inloggning.
- [Inloggning till vår PHP-mall](https://youtu.be/gg9n_I4GrFg): Hur du lägger till inloggning i mallen.
- [Filhantering](https://youtu.be/uqRAFbYKpHU): Hur du läser och skriver filer med PHP.

### Presentationer

- [Mallar och PageController](https://docs.google.com/presentation/d/1SGRiKESwdkWx8q5UX6tj-pxmtMeRnDuOCGTT5u3OyFY/edit?usp=sharing): Hur en page controller länkar in sidor i en mall.
- [Sessioner med PHP](https://docs.google.com/presentation/d/119Ejw3WRkT-WEk3_R8tSv12Xm3T3ZcqpprTkXdUgE-4/edit?usp=sharing): Hur sessioner håller reda på besökaren mellan sidorna.

### Kod och filer

- [pagecontroller](kod/pagecontroller/README.md): Startmallen som genomgången och uppgifterna bygger på.

[^dir]: Se [Magic constants](https://www.php.net/manual/en/language.constants.magic.php). Tidigare skrevs sökvägarna utan `__DIR__`, till exempel `include('inc/header.php')`. Det fungerar så länge sidan anropas från samma mapp.

[^kort-echo]: Se [PHP tags](https://www.php.net/manual/en/language.basic-syntax.phptags.php).

[^lfi]: Attacken kallas _local file inclusion_ (LFI) och tas upp i moment 4. Se [OWASP: Testing for File Inclusion](https://owasp.org/www-project-web-security-testing-guide/latest/4-Web_Application_Security_Testing/07-Input_Validation_Testing/11.1-Testing_for_File_Inclusion).

[^session]: Se [Sessions](https://www.php.net/manual/en/book.session.php) i PHP:s dokumentation.

[^hash]: Tidigare jämfördes lösenordet direkt i koden, till exempel `$_POST['password'] == '12345'`. Se [`password_hash()`](https://www.php.net/manual/en/function.password-hash.php), [`password_verify()`](https://www.php.net/manual/en/function.password-verify.php) och [OWASP Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html).

[^regenerate]: Attacken kallas _session fixation_. Se [`session_regenerate_id()`](https://www.php.net/manual/en/function.session-regenerate-id.php) och [OWASP Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html).

[^alternativ-syntax]: Se [Alternative syntax for control structures](https://www.php.net/manual/en/control-structures.alternative-syntax.php).

[^exit]: Se [`header()`](https://www.php.net/manual/en/function.header.php).

[^rattigheter]: Tidigare fick filen ofta skapas för hand på skolans Mac-datorer, med ändrade rättigheter. I docker-lemp har PHP skrivrättighet i projektmappen. Filer som inte ska kunna hämtas av besökare bör ligga utanför webbroten, till exempel i `www` i stället för `www/public`.

[^klotter-xss]: Tidigare sparades meddelandena som färdig HTML utan kontroll, och en kommentar i koden påpekade att programmet saknade nödvändiga kontroller. Attacken kallas _cross-site scripting_ (XSS) och tas upp i moment 4.
