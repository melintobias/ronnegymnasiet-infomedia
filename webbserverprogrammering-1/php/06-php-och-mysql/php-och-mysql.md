---
titel: PHP och MySQL
kurs: webbserverprogrammering-1
moment: 06-php-och-mysql
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: original
taggar: [php, pdo, mariadb, sql-injektion, api, json, mvc]
licens: CC-BY-NC-SA-4.0
---

# PHP och MySQL

I det här momentet kopplar du PHP till databaserna från [moment 5](../05-databashantering/databashantering.md). Exemplen är avskalade så att du kan fokusera på databaskoden. Lägg själv till den HTML som behövs. När du bygger en riktig webbplats behöver du strukturera koden och dela upp den i flera filer.

Webbapplikationen byggs i tre skikt. Klienten, alltså webbläsaren, visar gränssnittet med HTML, CSS och JavaScript. Servern innehåller logiken i PHP. Databashanteraren MariaDB lagrar data. Klienten kommunicerar bara med servern, och servern ansluter till databasen med ett eget databaskonto.

```mermaid
flowchart LR
    K["Klient<br/>HTML, CSS, JavaScript"] <--> S["Server<br/>PHP"] <--> D[("Databas<br/>MariaDB")]
```

Du kommer att

- hämta och söka efter data i databasen
- lägga databaskoden i en egen fil
- lägga till användare via ett formulär
- logga in användare och visa inlägg
- skapa API:er som skickar data som JSON
- dela upp koden enligt MVC.

PHP ansluter till databasen med _PDO_ (_PHP Data Objects_). PDO fungerar på samma sätt med flera olika databashanterare. Byter du databashanterare behöver du därför bara ändra anslutningen och de SQL-frågor som är skrivna för just den gamla databashanteraren. PDO skyddar mot SQL-injektioner när du använder förberedda frågor med platshållare, som du lär dig nedan.[^pdo]

Exemplen utgår från mappstrukturen i 💻 [docker-lemp-v-2.x](https://github.com/ByHe/docker-lemp-v-2.x). Bara filerna i `public` kan nås från webbläsaren. Fortsätt i samma projektmapp som i [moment 5](../05-databashantering/README.md), så att databaserna och databasanvändarna finns kvar.

```mermaid
flowchart LR
    n0["www/"]
    n0 --- n1["inc/<br/>filer som bara inkluderas, till exempel inloggning till databasen"]
    n0 --- n2["model/<br/>filer med databaskod, alltså modellen i MVC"]
    n0 --- n3["public/<br/>webbroten"]
    n3 --- n4["api/<br/>API:erna"]
```

Exempel som du bör testa själv är markerade med 🛠️.

## Kommunikation mellan PHP och MariaDB

### Ansluta till databasen

Skapa först en fil som ansluter till databasen `world`. Du inkluderar den i de flesta exemplen. Spara filen som `www/inc/db.inc.php`, utanför webbroten.

**www/inc/db.inc.php**

```php
<?php
// Uppgifter för att logga in i databasen
const DB_USER = 'world';
const DB_PASSWORD = '12345';
const DB_HOST = 'mariadb'; // Databastjänstens namn i docker-lemp-v-2.x
const DB_NAME = 'world';

// Ansluter till MariaDB och databasen world
$dsn = 'mysql:host=' . DB_HOST . ';dbname=' . DB_NAME . ';charset=utf8mb4';
$db = new PDO($dsn, DB_USER, DB_PASSWORD);
```

Använd samma användarnamn och lösenord som när du skapade användaren `world` i [moment 5](../05-databashantering/databashantering.md#användare-och-rättigheter-️). I docker-lemp-v-2.x heter databasservern `mariadb`.[^localhost]

Anslut aldrig som `root` från PHP. Användarnamnet och lösenordet står i klartext i filen. Om någon kommer åt dem blir skadan mindre när användaren bara har rättigheter till en databas.

`charset=utf8mb4` gör att Å, Ä, Ö och andra tecken skickas rätt mellan PHP och databasen.[^utf8mb4] Om anslutningen eller en fråga misslyckas kastar PDO ett undantag (_exception_) med ett felmeddelande.[^errmode]

### Hämta data från databasen

Exemplet hämtar namn och antal invånare för alla länder i Europa som börjar på S, sorterade efter namn.

**www/public/getCountries.php**

```php
<?php
require __DIR__ . '/../inc/db.inc.php';

// Frågan som ska köras
$sql = "SELECT Name, Population FROM country
        WHERE Name LIKE 'S%' AND Continent = 'Europe'
        ORDER BY Name";

// Förbereder och kör frågan
$stmt = $db->prepare($sql);
$stmt->execute();

// Skriver ut resultatet
while ($row = $stmt->fetch(PDO::FETCH_ASSOC)) {
    echo '<p><strong>Land:</strong> ' . htmlspecialchars($row['Name']);
    echo ' <strong>Antal invånare:</strong> ' . $row['Population'] . '</p>';
}
```

Koden gör så här:

1. `require` läser in `db.inc.php`, som skapar anslutningen `$db`. `__DIR__` är mappen som filen ligger i.
2. `$sql` innehåller frågan.
3. `prepare()` förbereder frågan och `execute()` kör den mot databasen.
4. `while`-loopen körs en gång för varje post i resultatet. `fetch()` hämtar nästa post som en associativ array, där `$row['Name']` innehåller fältet `Name`.

Namnet skrivs ut med `htmlspecialchars()`, som i [moment 4](../04-sakerhet/sakerhet.md#kontrollera-och-koda-data).[^header]

Du kan också hämta alla poster på en gång med `fetchAll()` och loopa igenom dem med `foreach`. Byt ut `while`-loopen mot:

```php
$result = $stmt->fetchAll(PDO::FETCH_ASSOC);

foreach ($result as $row) {
    echo '<p><strong>Land:</strong> ' . htmlspecialchars($row['Name']);
    echo ' <strong>Antal invånare:</strong> ' . $row['Population'] . '</p>';
}
```

Båda sätten används i genomgången. `fetchAll()` är ofta tydligast när du vill skicka resultatet vidare, till exempel till ett API.

### Söka i databasen

Nu skapar du ett formulär där besökaren skriver ett sökord. Formuläret skickar sökordet till en sida som söker efter länder som börjar på det.

**www/public/showForm.html**

```html
<!DOCTYPE html>
<html lang="sv">
<head>
    <meta charset="utf-8">
    <title>Sök länder</title>
</head>
<body>
    <form method="post" action="showCountries.php">
        <label for="country">Land:</label>
        <input type="text" id="country" name="country">
        <button>Sök</button>
    </form>
</body>
</html>
```

**www/public/showCountries.php**

```php
<?php
require __DIR__ . '/../inc/db.inc.php';

$country = is_string($_POST['country'] ?? null) ? trim($_POST['country']) : '';

if ($country !== '') {
    // ? är en platshållare som får sitt värde på nästa rad
    $stmt = $db->prepare('SELECT Name, Population FROM country WHERE Name LIKE ? ORDER BY Name');
    $stmt->bindValue(1, "$country%", PDO::PARAM_STR);
    $stmt->execute();

    while ($row = $stmt->fetch(PDO::FETCH_ASSOC)) {
        echo '<p><strong>Land:</strong> ' . htmlspecialchars($row['Name']);
        echo ' <strong>Antal invånare:</strong> ' . $row['Population'] . '</p>';
    }
}
```

Två saker skiljer sig från förra exemplet:

- Frågan innehåller ett frågetecken, `?`. Det är en _platshållare_ som ersätts med värdet i `bindValue()`.
- `bindValue(1, "$country%", PDO::PARAM_STR)` kopplar sökordet följt av `%` till den första platshållaren. Det kan finnas flera. `PDO::PARAM_STR` anger att värdet är en sträng. Det är standardvärdet och kan utelämnas, men för heltal anger du `PDO::PARAM_INT`.

Det blir tydligare med en namngiven platshållare i stället för `?`:

```php
$stmt = $db->prepare('SELECT Name, Population FROM country WHERE Name LIKE :country ORDER BY Name');
$stmt->bindValue(':country', "$country%", PDO::PARAM_STR);
```

Det här kallas _förberedda frågor_ (_prepared statements_). Du skriver frågan och värdena var för sig, så värdet tolkas alltid som data och aldrig som SQL.[^emulering] Det förhindrar _SQL-injektioner_, där en angripare skriver SQL-kod i ett formulär för att ändra frågan. Filmen om interaktivitet och SQL-injektioner under [Läs mer](#läs-mer) visar hur en attack går till.[^sanitize]

Sätt aldrig ihop en fråga med text från besökaren, som `"... WHERE Name LIKE '$country%'"`. Använd alltid platshållare.

### Lägg databaskoden i en egen fil 🛠️

I `showCountries.php` ligger SQL-frågan och utskriften i samma fil. Behöver en annan sida samma sökning måste du kopiera frågan, och ändras tabellen måste du rätta på flera ställen. Därför samlar du databaskoden i egna filer och anropar den med funktioner.

Skapa mappen `www/model` och lägg frågan i en funktion där.

**www/model/worldFunctions.php**

```php
<?php

/**
 * Hämtar länder vars namn börjar på en viss text.
 *
 * @param PDO $db Anslutningen till databasen
 * @param string $name Början av landets namn
 * @return array Ländernas namn och antal invånare
 */
function getCountriesByName(PDO $db, string $name): array
{
    $stmt = $db->prepare('SELECT Name, Population FROM country WHERE Name LIKE :name ORDER BY Name');
    $stmt->bindValue(':name', "$name%");
    $stmt->execute();

    return $stmt->fetchAll(PDO::FETCH_ASSOC);
}
```

Ändra sedan sidan så att den anropar funktionen.

**www/public/showCountries.php**

```php
<?php
require __DIR__ . '/../inc/db.inc.php';
require __DIR__ . '/../model/worldFunctions.php';

$country = is_string($_POST['country'] ?? null) ? trim($_POST['country']) : '';

if ($country !== '') {
    foreach (getCountriesByName($db, $country) as $row) {
        echo '<p><strong>Land:</strong> ' . htmlspecialchars($row['Name']);
        echo ' <strong>Antal invånare:</strong> ' . $row['Population'] . '</p>';
    }
}
```

Nu har filerna olika ansvar:

| Fil | Ansvar |
| --- | --- |
| `www/inc/db.inc.php` | Ansluter till databasen. |
| `www/model/worldFunctions.php` | Kör SQL-frågor och returnerar data, men skriver inte ut någon HTML. |
| `www/public/showCountries.php` | Tar emot sökordet, anropar funktionen och skriver ut resultatet. Filen innehåller ingen SQL. |

Att hålla isär olika slags logik kallas _separation av logik_ och gör koden lättare att ändra, testa och återanvända. Filen i `www/model` motsvarar modellen i _Model-View-Controller_ (MVC), ett vanligt sätt att bygga upp webbapplikationer. Slutet av genomgången visar ⭐ [MVC](#mvc-separera-logiken-fördjupning) i sin helhet.

De följande exemplen har SQL-frågorna direkt i sidorna för att vara korta. Lägg dem i funktioner när du bygger en egen webbplats.

### Lägga till data i en tabell

Nu byter du till databasen `egytalk` från [moment 5](../05-databashantering/README.md). Säkerheten är avskalad så att du kan fokusera på databaskoden. På en riktig webbplats skyddar du också formulären mot CSRF; se [moment 4](../04-sakerhet/sakerhet.md#csrf-cross-site-request-forgery).

Skapa en användare `egytalk` med rättigheter till databasen `egytalk`, på samma sätt som du skapade `world` i [moment 5](../05-databashantering/README.md). Kopiera `db.inc.php` till `www/inc/egytalk.inc.php` och byt användare, lösenord och databas:

```php
const DB_USER = 'egytalk';
const DB_PASSWORD = '12345';
const DB_HOST = 'mariadb';
const DB_NAME = 'egytalk';
```

Exemplet lägger till en ny användare i tabellen `user`. I kursens PHP-version använder 📖 [`password_hash()`](https://www.php.net/manual/en/function.password-hash.php) med `PASSWORD_DEFAULT` algoritmen bcrypt. Den ignorerar den del av lösenordet som kommer efter 72 byte. Därför kontrollerar vi längden med `strlen()` både vid registrering och vid inloggning. Ett tecken kan ta flera byte i UTF-8.

Vi kontrollerar också om lösenordet innehåller tecknet `\0` (en byte med värdet noll) innan vi hashar det. Annars kastar PHP ett `ValueError` om tecknet finns i lösenordet. Se 💻 [PHP:s källkod för bcrypt](https://github.com/php/php-src/blob/PHP-8.5/ext/standard/password.c).

Först behövs ett formulär.

**www/public/addUserForm.html**

```html
<!DOCTYPE html>
<html lang="sv">
<head>
    <meta charset="utf-8">
    <title>Lägg till användare</title>
</head>
<body>
    <form method="post" action="addUser.php">
        <p><label for="firstname">Förnamn:</label> <input type="text" id="firstname" name="firstname" required></p>
        <p><label for="surname">Efternamn:</label> <input type="text" id="surname" name="surname" required></p>
        <p><label for="username">Användarnamn:</label> <input type="text" id="username" name="username" required></p>
        <p><label for="password">Lösenord:</label> <input type="password" id="password" name="password" required></p>
        <button>Lägg till</button>
    </form>
</body>
</html>
```

**www/public/addUser.php**

```php
<?php
require __DIR__ . '/../inc/egytalk.inc.php';

$firstname = is_string($_POST['firstname'] ?? null) ? trim($_POST['firstname']) : '';
$surname = is_string($_POST['surname'] ?? null) ? trim($_POST['surname']) : '';
$username = is_string($_POST['username'] ?? null) ? trim($_POST['username']) : '';
$password = is_string($_POST['password'] ?? null) ? $_POST['password'] : '';

// Skicka tillbaka besökaren till formuläret om något fält är tomt
if ($firstname === '' || $surname === '' || $username === '' || $password === '') {
    header('Location: addUserForm.html');
    exit;
}

if (str_contains($password, "\0")) {
    http_response_code(400);
    exit('Lösenordet innehåller ett otillåtet tecken.');
}

if (strlen($password) > 72) {
    http_response_code(400);
    exit('Lösenordet får vara högst 72 byte långt.');
}

$stmt = $db->prepare('INSERT INTO user (uid, firstname, surname, username, password)
                      VALUES (UUID(), :firstname, :surname, :username, :password)');
$stmt->bindValue(':firstname', $firstname);
$stmt->bindValue(':surname', $surname);
$stmt->bindValue(':username', $username);
$stmt->bindValue(':password', password_hash($password, PASSWORD_DEFAULT));

try {
    $stmt->execute();
} catch (PDOException $e) {
    // username är UNIQUE, så INSERT misslyckas om användarnamnet är upptaget
    echo '<p>Kunde inte lägga till användaren. Användarnamnet kan vara upptaget.</p>';
    echo '<p><a href="addUserForm.html">Försök igen</a></p>';
    exit;
}

header('Location: addUserForm.html');
exit;
```

`UUID()` i frågan låter MariaDB skapa användarens `uid`. Lösenordet sparas som en hash, som i [moment 4](../04-sakerhet/sakerhet.md#hasha-lösenord). Om användarnamnet redan finns misslyckas `execute()` eftersom fältet är `UNIQUE`. Då fångar `catch` undantaget och visar ett meddelande.

## Inloggning med MariaDB

Startsidan visar olika innehåll beroende på om besökaren är inloggad eller inte. Innehållet ligger i två filer i `www/inc`, som bara kan nås genom startsidan.

Har du redan en `index.php` från [moment 3](../03-mallar-och-sessioner/README.md) ersätter du den. Du ska redovisa momentet senare, så spara först en commit eller en kopia av projektmappen.

Sessionen startas i en egen fil, så att alla sidor får samma skydd för sessionscookien som i [moment 4](../04-sakerhet/sakerhet.md#sessionskapning).

**www/inc/session.php**

```php
<?php
// Startar sessionen om den inte redan är igång
if (session_status() === PHP_SESSION_NONE) {
    session_start([
        'cookie_httponly' => true,  // JavaScript kan inte läsa cookien
        'cookie_samesite' => 'Lax', // Cookien skickas inte med POST-anrop från andra webbplatser
        'use_strict_mode' => true,  // Servern godtar bara sessions-id som den själv har skapat
    ]);
}
```

**www/public/index.php**

```php
<?php
require __DIR__ . '/../inc/session.php';
?>
<!DOCTYPE html>
<html lang="sv">
<head>
    <meta charset="utf-8">
    <title>EGY Talk</title>
</head>
<body>
<?php
if (isset($_SESSION['uid'])) {
    include __DIR__ . '/../inc/private.php';
} else {
    include __DIR__ . '/../inc/public.php';
}
?>
</body>
</html>
```

**www/inc/public.php**

```html
<h1>EGY Talk</h1>
<p>Det här kan alla se.</p>
<p><a href="login.php">Logga in</a></p>
```

Den publika sidan länkar till inloggningen.

**www/public/login.php**

```php
<?php
require __DIR__ . '/../inc/session.php';

if (is_string($_POST['username'] ?? null) && is_string($_POST['password'] ?? null)) {
    require __DIR__ . '/../inc/egytalk.inc.php';

    $stmt = $db->prepare('SELECT * FROM user WHERE username = :username');
    $stmt->bindValue(':username', trim($_POST['username']));
    $stmt->execute();

    // username är UNIQUE, så frågan ger högst en användare
    $user = $stmt->fetch(PDO::FETCH_ASSOC);

    if ($user && strlen($_POST['password']) <= 72
        && !str_contains($_POST['password'], "\0")
        && password_verify($_POST['password'], $user['password'])) {
        session_regenerate_id(true);
        $_SESSION['uid'] = $user['uid'];
        $_SESSION['username'] = $user['username'];
        $_SESSION['name'] = $user['firstname'] . ' ' . $user['surname'];
        header('Location: index.php');
        exit;
    }
}
?>
<!DOCTYPE html>
<html lang="sv">
<head>
    <meta charset="utf-8">
    <title>Logga in</title>
</head>
<body>
    <form method="post">
        <p><label for="username">Användarnamn:</label> <input type="text" id="username" name="username" required></p>
        <p><label for="password">Lösenord:</label> <input type="password" id="password" name="password" required></p>
        <button>Logga in</button>
    </form>
</body>
</html>
```

Här ligger formuläret i samma fil som koden som loggar in. Egentligen bör PHP-koden och formuläret separeras. Om inloggningen lyckas sparas tre sessionsvariabler med uppgifter om användaren, och besökaren skickas till `index.php`. Annars visas formuläret igen.

Ta bort `logga-in.php` och `logga-ut.php` om du har dem kvar från [moment 3](../03-mallar-och-sessioner/README.md). Annars går det fortfarande att logga in med det gamla kontot, som inte finns i databasen. Länka till `login.php` i stället för `logga-in.php`, och byt länkar till `logga-ut.php` mot utloggningsformuläret i `private.php` nedan. Har du gjort uppgift 6 i [moment 3](../03-mallar-och-sessioner/README.md) tar du även bort registreringssidan och länkarna till den. Nya användare registreras med `addUserForm.html`.

Sidorna från [moment 3](../03-mallar-och-sessioner/README.md) och [4](../04-sakerhet/README.md) läser `$_SESSION['inloggad']` och `$_SESSION['user']`. Har du kvar sådana sidor, till exempel klotterplanket, lägger du till de här raderna efter `$_SESSION['name']` i `login.php`. Annars räknas användaren som utloggad på de sidorna:

```php
$_SESSION['inloggad'] = true;
$_SESSION['user'] = $user['username'];
```

Byt också `session_start()` på de sidorna mot `require __DIR__ . '/../inc/session.php';`, så att de får samma skydd för sessionscookien. Sökvägen gäller sidor som ligger direkt i `www/public`.

`fetch()` returnerar `false` om ingen användare har det användarnamnet. Därför fungerar `$user && password_verify(...)` både när användaren saknas och när lösenordet är fel.[^rowcount]

**www/inc/private.php**

```php
<?php
require __DIR__ . '/egytalk.inc.php';

echo '<p>Namn: ' . htmlspecialchars($_SESSION['name']) . '</p>';
echo '<p>Användarnamn: ' . htmlspecialchars($_SESSION['username']) . '</p>';
echo '<p>Användar-id: ' . htmlspecialchars($_SESSION['uid']) . '</p>';
echo '<form action="logout.php" method="post"><button>Logga ut</button></form>';

$sql = 'SELECT post.*, user.firstname, user.surname, user.username
        FROM post
        JOIN user ON post.uid = user.uid
        WHERE post.uid = :uid
        ORDER BY post.date DESC
        LIMIT 30';

$stmt = $db->prepare($sql);
$stmt->bindValue(':uid', $_SESSION['uid']);
$stmt->execute();

while ($row = $stmt->fetch(PDO::FETCH_ASSOC)) {
    echo '<article>';
    echo '<p><strong>' . htmlspecialchars($row['firstname'] . ' ' . $row['surname']) . '</strong></p>';
    echo '<p>' . htmlspecialchars($row['post_txt']) . '</p>';
    echo '<p class="time"><time>' . $row['date'] . '</time></p>';

    echo '<section>';
    // Hämta och visa kommentarerna till inlägget här.
    // Lägg varje kommentar i ett eget article-element.
    echo '</section>';

    include __DIR__ . '/commentForm.php';
    echo '</article>';
}
```

Först visas sessionsvariablerna och en knapp för att logga ut. Sedan visas den inloggade användarens inlägg, med det senaste först.[^natural-join]

Knappen skickar ett formulär till `logout.php`, som tömmer sessionen och skickar besökaren till den publika startsidan.

**www/public/logout.php**

```php
<?php
require __DIR__ . '/../inc/session.php';

// Logga bara ut när formuläret har skickats
if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    $_SESSION = [];
    session_destroy();
}

header('Location: index.php');
exit;
```

Det svåra är att visa kommentarerna. För varje inlägg behöver du hämta kommentarerna med inläggets `pid`. Filmen om inloggning under [Läs mer](#läs-mer) går igenom hur koden fungerar.

Efter varje inlägg inkluderas ett formulär för att kommentera inlägget.

**www/inc/commentForm.php**

```php
<form action="addComment.php" method="post">
    <textarea name="comment" rows="2" cols="35" placeholder="Skriv något här …" required></textarea>
    <input type="hidden" name="pid" value="<?= $row['pid'] ?>">
    <button>Kommentera</button>
</form>
```

Det dolda fältet `pid` får värdet `$row['pid']`. Så skickar formuläret med vilket inlägg kommentaren gäller.

Formuläret skickar kommentaren till `addComment.php`.

**www/public/addComment.php**

```php
<?php
require __DIR__ . '/../inc/session.php';

// pid är INT UNSIGNED i databasen och kan vara högst 4294967295
$pid = filter_input(INPUT_POST, 'pid', FILTER_VALIDATE_INT, [
    'options' => ['min_range' => 1, 'max_range' => 4294967295]
]);
$comment = is_string($_POST['comment'] ?? null) ? trim($_POST['comment']) : '';

// Bara inloggade får kommentera, och kommentaren får inte vara tom
if (isset($_SESSION['uid']) && $pid && $comment !== '') {
    require __DIR__ . '/../inc/egytalk.inc.php';

    $stmt = $db->prepare('INSERT INTO comment (pid, uid, comment_txt, date)
                          VALUES (:pid, :uid, :comment, NOW())');
    $stmt->bindValue(':pid', $pid, PDO::PARAM_INT);
    $stmt->bindValue(':uid', $_SESSION['uid']);
    $stmt->bindValue(':comment', $comment);

    try {
        $stmt->execute();
    } catch (PDOException $e) {
        if (($e->errorInfo[1] ?? null) === 1406) {
            http_response_code(400);
            exit('Kommentaren är för lång.');
        }
        // 1452: inlägget finns inte (främmande nyckel)
        if ($e->errorInfo[1] === 1452) {
            http_response_code(400);
            exit('Inlägget finns inte.');
        }
        throw $e;
    }
}

header('Location: index.php');
exit;
```

`FILTER_VALIDATE_INT` ger `false` om `pid` inte är ett heltal inom intervallet. Har inlägget tagits bort stoppar den främmande nyckeln kommentaren, och sidan svarar med ett felmeddelande. `NOW()` låter databasen sätta datum och tid.[^addcomment]

## REST API (fördjupning)

Ett REST API låter program kommunicera med webbens protokoll, alltså med HTTP-anrop. Du kan testa ett API direkt i webbläsaren genom att skriva anropet i adressfältet. Ibland krävs en nyckel för att förhindra otillåten användning.

API:erna i momentet svarar med 📖 [JSON](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/JSON). Tanken är att du ska kunna använda dem i kursen Webbutveckling 2.

### Ett API skiljer front-end från back-end

Med API:er kan du helt separera front-end och back-end. I Webbutveckling 2 skriver du webbsidorna med HTML, CSS och JavaScript. JavaScript eller ett ramverk som SvelteKit hämtar data och bygger sidan i stället för PHP. PHP skickar bara rådata som JSON via API:er.

### Göra om en sida till ett API 🛠️

Exemplet hämtar alla länder i databasen `world`. I stället för att skriva ut HTML gör API:et om resultatet till JSON med `json_encode()`. `JSON_UNESCAPED_UNICODE` gör att Å, Ä och Ö skrivs som de är.

**www/public/api/countries.php**

```php
<?php
require __DIR__ . '/../../inc/db.inc.php';

$stmt = $db->prepare('SELECT * FROM country ORDER BY Name');
$stmt->execute();
$result = $stmt->fetchAll(PDO::FETCH_ASSOC);

// Anger att svaret är JSON
header('Content-Type: application/json');
// Gör om arrayen till JSON
echo json_encode($result, JSON_UNESCAPED_UNICODE);
```

Testa genom att öppna `http://localhost/api/countries.php` i webbläsaren.

### API med GET 🛠️

Ett API kan ta emot parametrar med GET. Exemplet returnerar alla länder som börjar på en eller flera bokstäver.

**www/public/api/countries.php**

```php
<?php
require __DIR__ . '/../../inc/db.inc.php';

// Läser parametern country i adressen
$country = is_string($_GET['country'] ?? null) ? trim($_GET['country']) : '';

$stmt = $db->prepare('SELECT * FROM country WHERE Name LIKE :country ORDER BY Name');
$stmt->bindValue(':country', "$country%");
$stmt->execute();
$result = $stmt->fetchAll(PDO::FETCH_ASSOC);

header('Content-Type: application/json');
echo json_encode($result, JSON_UNESCAPED_UNICODE);
```

Testa med `http://localhost/api/countries.php?country=sw`.

### API med POST

Med POST byter du `$_GET` mot `$_POST` i koden. Du kan inte testa ett POST-anrop i adressfältet, men du kan använda `curl` i terminalen:[^curl]

```bash
curl -d "country=sw" http://localhost/api/countries.php
```

Du kan också anropa API:et från JavaScript med `fetch()` eller från ett formulär.

## MVC: separera logiken (fördjupning)

_Model-View-Controller_ (MVC) är ett sätt att dela upp ett program i tre delar.[^mvc] Data (_model_, modell) och gränssnittet mot användaren (_view_, vy) hålls isär. Då kan gränssnittet ändras, eller se olika ut för olika användare, utan att databasens struktur behöver ändras. Ett mellanliggande lager (_controller_) sköter kommunikationen mellan modellen och vyn.

I webbserverprogrammering blir uppdelningen naturlig. HTML-sidan med ett formulär är vyn. Formuläret skickar data till en PHP-fil, kontrollern, som bearbetar den och anropar modellen. Modellen hämtar data från databasen och lämnar tillbaka den till kontrollern, som presenterar den som HTML eller JSON.

- **Model:** programmets bild av verkligheten. I webbserverprogrammering är det oftast databasen och PHP-koden som hämtar, ändrar och tar bort data i den. Ändringar i databasen ska inte kräva ändringar i de andra delarna.
- **View:** gränssnittet mot användaren, alltså HTML, CSS och JavaScript. PHP kan också användas för att presentera ett resultat.
- **Controller:** programmets logik, som sköter samspelet mellan modellen och vyn. I webbserverprogrammering är det oftast PHP-kod som tar emot anrop från vyn, kontrollerar data och anropar modellen.

### Steg 1: dela upp det tidigare exemplet

Först skapar du en fil med funktioner som fungerar som modell. Spara den som `www/model/dbFunctions.php`, utanför webbroten. Du kan också samla funktionerna i en klass; se steg 2.

**www/model/dbFunctions.php**

```php
<?php
// Uppgifter för att logga in i databasen
const DB_USER = 'egytalk';
const DB_PASSWORD = '12345';
const DB_HOST = 'mariadb';
const DB_NAME = 'egytalk';

/**
 * Ansluter till databasen egytalk.
 *
 * @return PDO Anslutningen till databasen
 */
function connectToDb(): PDO
{
    $dsn = 'mysql:host=' . DB_HOST . ';dbname=' . DB_NAME . ';charset=utf8mb4';
    return new PDO($dsn, DB_USER, DB_PASSWORD);
}

/**
 * Hämtar de 30 senaste inläggen och namnet på den som skrev dem.
 *
 * @param PDO $db Anslutningen till databasen
 * @return array Inläggen
 */
function getAllPosts(PDO $db): array
{
    $sql = 'SELECT post.*, user.firstname, user.surname, user.username
            FROM post
            JOIN user ON post.uid = user.uid
            ORDER BY post.date DESC
            LIMIT 30';

    $stmt = $db->prepare($sql);
    $stmt->execute();

    return $stmt->fetchAll(PDO::FETCH_ASSOC);
}
```

Ändra sedan `private.php`, som nu är både vy och kontroller. Den visar inlägg från alla användare. Uppgifterna om den inloggade användaren och formuläret för kommentarer är borttagna.

**www/inc/private.php**

```php
<?php
require_once __DIR__ . '/../model/dbFunctions.php';

$db = connectToDb();
$posts = getAllPosts($db);

echo '<form action="logout.php" method="post"><button>Logga ut</button></form>';

foreach ($posts as $row) {
    echo '<article>';
    echo '<p><strong>' . htmlspecialchars($row['firstname'] . ' ' . $row['surname']) . '</strong></p>';
    echo '<p>' . htmlspecialchars($row['post_txt']) . '</p>';
    echo '<p class="time"><time>' . $row['date'] . '</time></p>';

    // Skapa funktionen getComments() i dbFunctions.php:
    // $comments = getComments($db, $row['pid']);

    echo '<section>';
    // Lägg varje kommentar i ett eget article-element.
    echo '</section>';
    echo '</article>';
}
```

### Steg 2: PHP som renodlad back-end

Det här avsnittet visar hur PHP kan användas som renodlad back-end. Front-end består då av HTML, CSS och JavaScript, och den kopplar du till API:erna i Webbutveckling 2. Avsnittet visar ingen front-end.

Du väljer själv om du arbetar objektorienterat med klassen `DbEgyTalk` eller med funktionerna i `dbFunctions.php`. Skillnaderna i koden är små.

I steg 1 var vyn och kontrollern ihopslagna. Oftast är vyn en HTML-sida med JavaScript, som hämtar data från servern och bygger sidan utifrån den. Ramverk som SvelteKit och React förenklar arbetet med vyn. Kontrollern blir då serverns gränssnitt mot front-end, alltså ett API.

![Vyn är en sida i EGY Talk med inlägg och kommentarer, byggd med HTML och JavaScript. Den kommunicerar med kontrollern på servern, som är skriven i PHP. Kontrollern anropar modellen, som består av dbFunctions eller DbEgyTalk och databasen egytalk.](../../.img/06-php-och-mysql/php-och-mysql-mvc.png)

#### Ett första API 🛠️

Skapa mappen `api` i webbroten och lägg API:et där.

**www/public/api/getposts.php**

```php
<?php
require_once __DIR__ . '/../../model/dbFunctions.php';

$db = connectToDb();
$result = getAllPosts($db);

header('Content-Type: application/json');
echo json_encode($result, JSON_UNESCAPED_UNICODE);
```

Testa API:et i webbläsaren.

Skillnaden mellan API:et och modellen är inte bara att API:et gör om resultatet till JSON och använder `echo` i stället för `return`. API:et, alltså kontrollern, kontrollerar också att data som skickas med GET eller POST är korrekt. Vid fel returnerar det ett felmeddelande som JSON.[^cors]

#### Autentisering

Det här exemplet använder en modell i form av en klass, som visas efter API:et. API:et loggar in en användare.

**www/public/api/auth.php**

```php
<?php
require __DIR__ . '/../../inc/session.php';
require_once __DIR__ . '/../../model/DbEgyTalk.php';

$db = new DbEgyTalk();
$response = ['auth' => false, 'userdata' => null];
$user = [];

if (isset($_SESSION['uid'])) {
    // Redan inloggad
    $user = $db->getUserFromUid($_SESSION['uid']);
} elseif (is_string($_POST['username'] ?? null) && is_string($_POST['password'] ?? null)) {
    $user = $db->auth($_POST['username'], $_POST['password']);

    if ($user) {
        session_regenerate_id(true);
        $_SESSION['uid'] = $user['uid'];
        $_SESSION['username'] = $user['username'];
        $_SESSION['name'] = $user['firstname'] . ' ' . $user['surname'];
    }
}

if ($user) {
    $response['auth'] = true;
    $response['userdata'] = $user;
}

header('Content-Type: application/json');
echo json_encode($response, JSON_UNESCAPED_UNICODE);
```

Har du lagt till `inloggad` och `user` i `login.php` lägger du till dem även här, efter `$_SESSION['name']`.

Klassen `DbEgyTalk` har en konstruktor och metoderna `auth()` och `getAllPosts()`. Du kan också lägga `auth()` som en funktion i `dbFunctions.php` om du inte vill arbeta objektorienterat.

Attributet 📖 [`#[SensitiveParameter]`](https://www.php.net/manual/en/class.sensitiveparameter.php) döljer lösenordet i listan över funktionsanrop vid ett fel. Märk lösenordsparametern i varje funktion som tar emot lösenordet.

**www/model/DbEgyTalk.php**

```php
<?php
/**
 * Ansluter till databasen egytalk och har metoder för att hämta
 * och ändra data i databasen.
 */
class DbEgyTalk
{
    private const DB_USER = 'egytalk';
    private const DB_PASSWORD = '12345';
    private const DB_HOST = 'mariadb';
    private const DB_NAME = 'egytalk';

    /** Anslutningen, som metoderna når med $this->db */
    private PDO $db;

    public function __construct()
    {
        $dsn = 'mysql:host=' . self::DB_HOST . ';dbname=' . self::DB_NAME . ';charset=utf8mb4';
        $this->db = new PDO($dsn, self::DB_USER, self::DB_PASSWORD);
    }

    /**
     * Kontrollerar användarnamn och lösenord.
     *
     * @param string $username Användarnamnet
     * @param string $password Lösenordet
     * @return array Användarens uppgifter, eller en tom array om inloggningen misslyckas
     */
    public function auth(string $username, #[SensitiveParameter] string $password): array
    {
        $stmt = $this->db->prepare('SELECT * FROM user WHERE username = :username');
        $stmt->bindValue(':username', trim($username));
        $stmt->execute();
        $user = $stmt->fetch(PDO::FETCH_ASSOC);

        if ($user && strlen($password) <= 72
            && !str_contains($password, "\0")
            && password_verify($password, $user['password'])) {
            // Skicka aldrig hashen vidare
            unset($user['password']);
            return $user;
        }

        return [];
    }

    /**
     * Hämtar de 30 senaste inläggen och namnet på den som skrev dem.
     *
     * @return array Inläggen
     */
    public function getAllPosts(): array
    {
        $sql = 'SELECT post.*, user.firstname, user.surname, user.username
                FROM post
                JOIN user ON post.uid = user.uid
                ORDER BY post.date DESC
                LIMIT 30';

        $stmt = $this->db->prepare($sql);
        $stmt->execute();

        return $stmt->fetchAll(PDO::FETCH_ASSOC);
    }
}
```

Skapa själv metoden `getUserFromUid()`, som `auth.php` använder. Den ska hämta användaren med ett visst `uid`, utan lösenordshashen. Lägg gärna till fler metoder för ett kommande projekt. I Webbutveckling 2 är tanken att du använder dem och skapar en front-end.

Skydda alla API:er som bara inloggade ska komma åt. Du kan utgå från den här mallen. Den svarar med statuskoden 401 om användaren inte är inloggad:

```php
<?php
require __DIR__ . '/../../inc/session.php';

$response = ['auth' => false, 'userdata' => null];

if (isset($_SESSION['uid'])) {
    $response['auth'] = true;
    // Din kod här. Lägg resultatet i $response['userdata'].
} else {
    http_response_code(401);
}

header('Content-Type: application/json');
echo json_encode($response, JSON_UNESCAPED_UNICODE);
```

#### API som returnerar alla inlägg till inloggade

**www/public/api/getposts.php**

```php
<?php
require __DIR__ . '/../../inc/session.php';

$response = ['auth' => false, 'userdata' => null];

if (isset($_SESSION['uid'])) {
    require_once __DIR__ . '/../../model/DbEgyTalk.php';

    $db = new DbEgyTalk();
    $response['auth'] = true;
    $response['userdata'] = $db->getAllPosts();
} else {
    http_response_code(401);
}

header('Content-Type: application/json');
echo json_encode($response, JSON_UNESCAPED_UNICODE);
```

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Externa resurser

- 📖 [Prepared statements and stored procedures](https://www.php.net/manual/en/pdo.prepared-statements.php) i PHP:s manual.
- 📖 [OWASP SQL Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html) beskriver hur du skyddar dig mot SQL-injektioner.
- 🌐 [SQL-injektion](https://sv.wikipedia.org/wiki/SQL-injektion) på Wikipedia.

[^pdo]: Tidigare stod det att PDO automatiskt skyddar mot SQL-injektioner. Skyddet gäller bara när värden skickas via platshållare. En fråga som sätts ihop med text från besökaren är lika sårbar med PDO. Se 📖 [Prepared statements and stored procedures](https://www.php.net/manual/en/pdo.prepared-statements.php).

[^localhost]: Tidigare beskrevs även XAMPP, där databasservern heter `localhost`.

[^utf8mb4]: Tidigare användes `charset=utf8`. I MariaDB betyder `utf8` en äldre variant, `utf8mb3`, som inte kan lagra alla tecken, till exempel emojier. Se 📖 [Unicode](https://mariadb.com/docs/server/reference/data-types/string-data-types/character-sets/unicode) i MariaDB:s dokumentation.

[^errmode]: Sedan PHP 8.0 kastar PDO undantag som standard. Tidigare misslyckades frågor tyst om du inte själv ändrade felhanteringen. Se 📖 [PHP 8.0: Backward Incompatible Changes](https://www.php.net/manual/en/migration80.incompatible.php).

[^header]: Tidigare angav exemplen teckenkodningen med `header('Content-Type: text/html; charset=utf-8')`. PHP skickar UTF-8 som standard sedan version 5.6, så raden behövs inte. Se 📖 [`default_charset`](https://www.php.net/manual/en/ini.core.php#ini.default-charset).

[^emulering]: PDO skickar som standard inte frågan och värdena var för sig till MariaDB. PDO sätter själv in värdena i frågan och skyddar då specialtecken, så att de inte kan ändra den. Ange `charset=utf8mb4` i anslutningen, så att det görs med rätt teckenkodning. Se 📖 [PDO MySQL](https://www.php.net/manual/en/ref.pdo-mysql.php).

[^sanitize]: Tidigare filtrerades sökordet med `FILTER_SANITIZE_SPECIAL_CHARS` innan det användes i frågan. Filtret gör om tecken som `'` och `&` till HTML-koder, så sökningar på sådana tecken slutar fungera. Platshållare skyddar databasen, och `htmlspecialchars()` vid utskrift skyddar mot XSS. Se 📖 [OWASP SQL Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html).

[^rowcount]: Tidigare kontrollerades resultatet med `rowCount() == 1`. Enligt PHP:s manual ger `rowCount()` inte alltid antalet poster för `SELECT` i alla databashanterare. Se 📖 [`PDOStatement::rowCount()`](https://www.php.net/manual/en/pdostatement.rowcount.php).

[^natural-join]: Tidigare användes `NATURAL JOIN`, som kopplar ihop tabellerna på alla fält med samma namn. Om du senare lägger till ett fält med samma namn i båda tabellerna ändras frågan utan att det syns. `JOIN ... ON` visar tydligt vilka fält som kopplas ihop. Se 📖 [JOIN Syntax](https://mariadb.com/docs/server/reference/sql-statements/data-manipulation/selecting-data/joins/join-syntax) i MariaDB:s dokumentation.

[^addcomment]: Tidigare låg `addComment.php` i mappen `inc`. I docker-lemp-v-2.x ligger `inc` utanför webbroten, så formuläret kan inte skicka data dit. Datumet skapades med `date("Y-m-d h:i:s")`, där `h` ger timmar från 1 till 12, så eftermiddagar sparades fel. `H` ger 0–23. Filen kontrollerade inte heller att besökaren var inloggad. Se 📖 [DateTimeInterface::format](https://www.php.net/manual/en/datetime.format.php).

[^curl]: `curl` finns i Windows 10 och 11, macOS och de flesta Linuxdistributioner. I Windows PowerShell 5.1 är `curl` ett alias för `Invoke-WebRequest`, så skriv `curl.exe` där. Se 📖 [curl shipped by Microsoft](https://curl.se/windows/microsoft.html).

[^mvc]: Se 📖 [MVC](https://developer.mozilla.org/en-US/docs/Glossary/MVC) på MDN.

[^cors]: Tidigare skickade API:erna även `Access-Control-Allow-Credentials: true`. Rubriken behövs bara när front-end ligger på en annan adress (_origin_) än API:et, och då krävs även `Access-Control-Allow-Origin`. Se 📖 [Cross-Origin Resource Sharing (CORS)](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS) på MDN.
