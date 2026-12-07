---
titel: Formulär och PHP
kurs: webbserverprogrammering-1
moment: 01-formular-och-php
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [php, formulär, html, post, get, variabler]
---

# Formulär och PHP

_Webbserverprogrammering 1 · Moment 1 · Formulär och PHP · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

PHP är ett serverskriptspråk: koden körs på webbservern. PHP kan ta emot och behandla data från formulär, filer och databaser. I det här momentet använder vi PHP för att ta emot och behandla formulärdata.

Du kör PHP-koden i webbservermiljön [docker-lemp](https://github.com/ByHe/docker-lemp), se [Introduktion till PHP och Docker](../00-introduktion/php-och-docker.md).[^xampp]

## Formulär

Ett formulär består oftast av några [inmatningselement](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input) och en skicka-knapp.

![Ett formulär med en textruta, en textyta, en kryssruta, två radioknappar och knappen Skicka.](../.img/01-formular-och-php/formular-och-php-formularelement.png)

### Textrutor

Alla formulär i exemplen har en skicka-knapp, även om den inte gör något än. Placera koden där formuläret ska ligga på sidan. Utseendet styr du med CSS.

```html
<form>
  <label for="namn">Namn</label><br>
  <input type="text" id="namn">
  <br>
  <input type="submit" value="Skicka">
</form>
```

Attributet `for` kopplar etiketten till fältet med samma `id`. Klickar användaren på etiketten hamnar markören i fältet, och skärmläsare läser upp etiketten.[^label]

I nästa exempel får fälten attributet `name`. Med det skiljer PHP-koden senare på data från de två textrutorna.

```html
<form>
  <label for="namn">Namn</label><br>
  <input type="text" id="namn" name="namn">
  <br>
  <label for="telefon">Telefon</label><br>
  <input type="tel" id="telefon" name="telefon">
  <br>
  <input type="submit" value="Skicka">
</form>
```

### Textyta

I en textyta, `textarea`, skriver användaren längre texter på flera rader, till exempel ett meddelande.

```html
<form>
  <label for="namn">Namn</label><br>
  <input type="text" id="namn" name="namn">
  <br>
  <label for="meddelande">Meddelande</label><br>
  <textarea id="meddelande" name="meddelande" cols="45" rows="5"></textarea>
  <br>
  <input type="submit" value="Skicka">
</form>
```

### Skicka formulärdata

När användaren klickar på **Skicka** ska formulärets data skickas och behandlas. I `form`-taggen anger du vart data ska skickas och med vilken metod:

```html
<form action="sidor/nysida.php" method="post">
```

Nu anropas sidan `nysida.php` i undermappen `sidor`, och data skickas med metoden `post`. Formulärdata kan skickas med metoderna `get` och `post`:

- **`get`** lägger data i adressen, till exempel `nysida.php?namn=Kalle`. Adressen kan sparas som bokmärke, men data syns i adressfältet och i webbserverns loggar.
- **`post`** skickar data i anropets innehåll. Använd `post` för formulär som ändrar något, till exempel sparar ett meddelande. Använd POST över HTTPS för riktiga lösenord. POST i sig krypterar inga uppgifter.[^get-post]

Prova att byta metod till `get` och skicka formuläret. Hur skiljer sig adressen i adressfältet mot när du använder `post`?

## PHP

PHP:s syntax påminner om C++ och Java, vilket underlättar om du har programmerat i något av de språken. Dokumentationen finns på [php.net](https://www.php.net/manual/en/).

En PHP-sida fungerar så här:

1. Klienten begär PHP-sidan från servern.
2. Servern kör all PHP-kod på sidan.
3. Servern skickar resultatet till klienten.

Klienten ser alltså aldrig PHP-koden, bara resultatet.

### Kom igång

En sida med PHP-kod ska ha ändelsen `.php`, till exempel `index.php`. PHP-koden skrivs mellan `<?php` och `?>`. Varje sats avslutas med semikolon, `;`. Kommentarer skrivs efter `//` på samma rad eller mellan `/*` och `*/`.

Den vanligaste utskriften är `echo`. Även `print` och, för den som programmerat C, `printf` fungerar.[^echo]

```php
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="utf-8">
    <title>PHP-test</title>
  </head>
  <body>
    <h1>PHP-kod</h1>
    <p>Det går bra att blanda HTML-kod med PHP-kod!</p>
    <?php
    /* Mitt första PHP-program */
    echo "<h2>Hej PHP</h2>";
    ?>
  </body>
</html>
```

Spara filen som `phptest.php` i webbserverns publika mapp och öppna den i webbläsaren. Visa sidans källkod och jämför med filen.

### Variabler

En variabel kan liknas vid minnet på en miniräknare. Den lagrar ett värde, till exempel ett heltal, ett decimaltal eller en text. Samma variabel kan innehålla text vid ett tillfälle och ett tal vid ett annat.

- Variabler börjar med `$`.
- Decimaltal skrivs med punkt: 3,34 skrivs `3.34`.
- PHP skiljer på stora och små bokstäver: `$nr1` och `$Nr1` är olika variabler.
- Strängar sätts ihop med punkt, `.`, och **inte** med `+` som i Java.

```php
<?php
$namn = "Kalle";
echo "Hej " . $namn; // Sätter ihop "Hej " och $namn
echo "<br><br>";     // Två radbrytningar för luftens skull

$nr1 = 5;
$nr2 = 3;
$summa = $nr1 + $nr2;
echo "Summan av " . $nr1 . " och " . $nr2 . " är " . $summa;
echo "<br><br>";

$kvot = $nr1 / $nr2;
echo "Kvoten av " . $nr1 . " och " . $nr2 . " är " . $kvot;
```

Ofta vill du öka eller minska en variabels värde:

| Operation               | Alternativ 1   | Alternativ 2 |
| ----------------------- | -------------- | ------------ |
| Variabeln ökar med 1    | `$x = $x + 1;` | `$x++;`      |
| Variabeln minskar med 1 | `$x = $x - 1;` | `$x--;`      |
| Variabeln ökar med 5    | `$x = $x + 5;` | `$x += 5;`   |
| Variabeln fördubblas    | `$x = 2 * $x;` | `$x *= 2;`   |

## Formulär och PHP

Nu skapar vi ett formulär som anropar en PHP-sida när användaren klickar på **Skicka**. PHP-sidan skriver ut det den har tagit emot.

`namn.html`:

```html
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="utf-8">
    <title>Formulär och PHP</title>
  </head>
  <body>
    <h1>Namntest</h1>
    <form action="valkommen.php" method="post">
      <label for="fornamn">Förnamn</label><br>
      <input type="text" id="fornamn" name="fornamn" size="20"><br>
      <label for="efternamn">Efternamn</label><br>
      <input type="text" id="efternamn" name="efternamn" size="20"><br>
      <input type="submit" value="Skicka">
    </form>
  </body>
</html>
```

Formuläret anropar `valkommen.php`. PHP-sidan måste därför heta så och ligga i samma mapp, eftersom ingen sökväg anges.

`valkommen.php`:

```php
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="utf-8">
    <title>Formulär och PHP</title>
  </head>
  <body>
    <h1>Välkommen</h1>
    <?php
    // fornamn och efternamn kommer från formulärets name-attribut
    $fornamn = $_POST["fornamn"] ?? null;
    $efternamn = $_POST["efternamn"] ?? null;

    if (is_string($fornamn) && is_string($efternamn)) {
        echo "<p>Hej " . htmlspecialchars($fornamn) . " " . htmlspecialchars($efternamn) . "!</p>";
    } else {
        echo "<p>Ange både förnamn och efternamn.</p>";
    }
    ?>
  </body>
</html>
```

`$_POST` innehåller fält som PHP läser från POST-formulär med `application/x-www-form-urlencoded` eller `multipart/form-data`. Operatorn `??` ger `null` när ett fält saknas. Kontrollera typen före användning, eftersom ett fält också kan komma in som en array. [PHP:s dokumentation om `$_POST`](https://www.php.net/manual/en/reserved.variables.post.php) och [externa variabler](https://www.php.net/manual/en/language.variables.external.php).

Använd `htmlspecialchars()` när du skriver användartext i HTML eller i citerade HTML-attribut. Funktionen kodar till exempel `<` så att tecknet visas som text. Andra sammanhang, som JavaScript eller en webbadress, kräver anpassad hantering.[^xss]

### Exempel: quiz

Exemplet använder radioknappar. Radioknappar med samma `name` bildar en grupp där bara en knapp kan vara vald.

`quiz.html`:

```html
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="utf-8">
    <title>Quiz med formulär och PHP</title>
  </head>
  <body>
    <h1>Quiz</h1>
    <form action="resultat.php" method="post">
      <fieldset>
        <legend>Vilket språk programmerar vi i på kursen?</legend>
        <label><input type="radio" name="fraga1" value="php"> PHP</label><br>
        <label><input type="radio" name="fraga1" value="asp"> ASP</label><br>
        <label><input type="radio" name="fraga1" value="jsp"> JSP</label>
      </fieldset>
      <fieldset>
        <legend>Vilket språk är ett klientskriptspråk?</legend>
        <label><input type="radio" name="fraga2" value="jsp"> JSP</label><br>
        <label><input type="radio" name="fraga2" value="js"> JavaScript</label><br>
        <label><input type="radio" name="fraga2" value="basic"> Basic</label>
      </fieldset>
      <input type="submit" value="Skicka">
    </form>
  </body>
</html>
```

Attributen `name="fraga1"` och `name="fraga2"` håller ihop grupperna. Elementen `fieldset` och `legend` ramar in varje fråga. Formuläret anropar `resultat.php`.

`resultat.php`:

```php
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="utf-8">
    <title>Quiz med formulär och PHP</title>
  </head>
  <body>
    <h1>Resultat</h1>
    <?php
    $poang = 0;
    $svar1 = $_POST["fraga1"] ?? "";
    $svar2 = $_POST["fraga2"] ?? "";

    if ($svar1 === "php") {
        $poang++;
    }
    if ($svar2 === "js") {
        $poang++;
    }

    echo "<p><strong>Du fick " . $poang . " av 2 möjliga.</strong></p>";
    ?>
  </body>
</html>
```

`===` jämför både värde och typ. Svarar användaren inte på en fråga finns ingen radioknapp i `$_POST`, och då ger `??` en tom sträng.[^jamforelse]

## Skicka data via länkar

Ibland är formulär opraktiska. Med metoden `get` kan du i stället skicka data till en ny sida via en länk. Skriv ett frågetecken efter adressen, följt av ett namn och ett värde:

```html
<a href="sida.php?id=21">Nästa</a>
```

Flera värden skiljs åt med `&`:

```html
<a href="sida.php?id=21&amp;namn=kalle&amp;alder=13">Nästa</a>
```

Här skickas tre värden: `id`, `namn` och `alder` med värdena `"21"`, `"kalle"` och `"13"`. Alla värden kommer fram som text.[^urlencode]

PHP-sidan hittar frågeparametrarna i `$_GET`. Det gäller värden i URL:en även om anropet använder en annan HTTP-metod. [PHP:s dokumentation om `$_GET`](https://www.php.net/manual/en/reserved.variables.get.php).

`index.php`:

```html
<a href="sida.php?id=21">Nästa</a>
```

`sida.php`:

```php
<?php
$id = $_GET["id"] ?? null;
echo is_string($id) ? "id = " . htmlspecialchars($id) : "Ange ett id.";
```

## Mer om utskrifter

### Specialtecken

Vill du skriva ut texten _Detta är ett "citat", eller?_ fungerar inte följande:

```php
<?php
// echo "Detta är ett "citat", eller?"; // Syntaxfel
```

Citattecknen talar om för PHP var strängen börjar och slutar. Ska ett `"` ingå i strängen skriver du `\"`:

```php
<?php
echo "Detta är ett \"citat\", eller?";
```

Bakåtsnedstrecket, `\`, talar om att ett specialtecken kommer. Ska ett dollartecken skrivas ut skriver du `\$`, eftersom `$` annars tolkas som början på en variabel. Ett bakåtsnedstreck skrivs `\\`, till exempel i en sökväg i Windows:

```php
<?php
echo "C:\\Users\\elev\\Dokument";
```

Ett viktigt specialtecken är radbrytning, `\n`. Den gör HTML-koden lättare att läsa:

```php
<?php
echo "Hej alla\n";
echo "Kom hem till mig";
```

På sidan blir resultatet `Hej alla Kom hem till mig`, eftersom webbläsaren normalt återger radbrytningen som ett mellanslag i löptext. Visar du sidans källkod ser du däremot två rader:

```text
Hej alla
Kom hem till mig
```

Vill du ha en radbrytning på sidan använder du `<br>`.

### Dubbla eller enkla citattecken

Text kan skrivas mellan dubbla (`"`) eller enkla (`'`) citattecken:

- Mellan dubbla citattecken tolkas specialtecken och variabler.
- Mellan enkla citattecken skrivs texten ut som den är.

Prova koden nedan för att se skillnaden:

```php
<?php
$nr = 3;
echo "talet är \n $nr";
echo 'talet är \n $nr';
```

Ska text skrivas direkt efter en variabel utan mellanrum, omger du variabeln med klammerparenteser:

```php
<?php
$temp = 23;
echo "Temperaturen är {$temp}°"; // Gradtecknet direkt efter $temp
```

## Läs mer

### Filmer

- [Formulär med HTML](https://youtu.be/0AOymXC5G-Y): Hur du bygger formulär med olika inmatningselement.
- [Formulär och PHP](https://youtu.be/TbNNz0YjPSY): Hur en PHP-sida tar emot och behandlar data från ett formulär.
- [Länk med data](https://youtu.be/270OtV6w6bo): Hur du skickar data till en PHP-sida via en länk och läser den med `$_GET`.

### Presentationer

- [Formulär → PHP](https://docs.google.com/presentation/d/1tBi-bIxIX1mlXs64a4rLrsys1Y30zWhtnLW-5sH4bdc/edit?usp=sharing): Hur formulärdata skickas från webbläsaren till en PHP-sida.

[^xampp]: Tidigare användes programpaketet XAMPP för att köra PHP lokalt.

[^label]: Se [`<label>`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/label) på MDN.

[^get-post]: Se [HTML-standarden om formulärinlämning](https://html.spec.whatwg.org/multipage/form-control-infrastructure.html#form-submission-2) och [RFC 9110 om HTTPS](https://www.rfc-editor.org/rfc/rfc9110.html#name-https-uri-scheme).

[^echo]: `echo` och `print` är språkkonstruktioner, inte funktioner, så parenteser behövs inte. Se [echo](https://www.php.net/manual/en/function.echo.php).

[^xss]: Attacken kallas _cross-site scripting_ (XSS) och tas upp i momenten om säkerhet. Se [htmlspecialchars](https://www.php.net/manual/en/function.htmlspecialchars.php).

[^jamforelse]: `==` jämför bara värdet och gör om typerna vid behov. Se [Comparison Operators](https://www.php.net/manual/en/language.operators.comparison.php).

[^urlencode]: Innehåller ett värde mellanslag, `&` eller andra specialtecken måste det kodas, till exempel med PHP-funktionen [`urlencode()`](https://www.php.net/manual/en/function.urlencode.php).
