---
titel: Mer om PHP
kurs: webbserverprogrammering-1
moment: 02-mer-om-php
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [php, utf-8, arrayer, funktioner, objekt, json]
---

# Mer om PHP

_Webbserverprogrammering 1 · Moment 2 · Mer om PHP · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

I [Formulär och PHP](../01-formular-och-php/formular-och-php.md) skickade du värden från HTML till PHP. Här arbetar du vidare med text, upprepningar, villkor och funktioner. Sist får du skapa objekt och spara deras data i en fil.

## Teckenkodning

En teckenkodning bestämmer hur text representeras som byte. ASCII omfattar 128 värden, bland annat engelska bokstäver, siffror och styrtecken. ISO-8859-1 och Windows-1252 är äldre kodningar som rymmer västeuropeiska bokstäver. De skiljer sig bland annat i området där Windows-1252 innehåller eurotecknet och typografiska citattecken. UTF-8 kodar Unicode och använder en till fyra byte per kodpunkt. ASCII-tecknen har samma representation i UTF-8. [WHATWG:s kodningsstandard](https://encoding.spec.whatwg.org/) beskriver hur webbläsare tolkar kodningar.

Spara källfiler som UTF-8, ange `<meta charset="utf-8">` i HTML och använd samma kodning när du läser eller skriver textfiler. Om PHP skickar HTML direkt kan du ange kodningen i HTTP-svaret med `header('Content-Type: text/html; charset=UTF-8')` före all utskrift.

`strlen()` räknar byte. `mb_strlen()` räknar tecken enligt den kodning du anger och kräver PHP-tillägget [mbstring](https://www.php.net/manual/en/book.mbstring.php).[^tecken]

```php
<?php

$text = 'ööö';
echo strlen($text), PHP_EOL;             // 6 byte
echo mb_strlen($text, 'UTF-8'), PHP_EOL; // 3 tecken
```

## Loopar

Använd `for` när du vill kontrollera startvärde, villkor och ändring för varje varv. En `while` upprepar sin kod så länge villkoret är sant. Kontrollera att något i loopen kan få villkoret att bli falskt.

```php
<?php

for ($tal = 1; $tal <= 3; $tal++) {
    echo $tal, PHP_EOL;
}

$antal = 3;
while ($antal > 0) {
    echo $antal, PHP_EOL;
    $antal--;
}
```

## Funktioner

En funktion samlar kod som kan anropas flera gånger. Parametrar tar emot argument från anropet. `return` lämnar tillbaka ett värde. När funktionen ska användas i flera filer kan du lägga definitionen i en egen fil och läsa in den med `require_once`. Utgå då från den aktuella filens katalog med `__DIR__`.

```php
<?php

function raknaOmTillKronor(float $dollar, float $kurs): float
{
    return $dollar * $kurs;
}

echo raknaOmTillKronor(10, 9.70), PHP_EOL;
```

## Arrayer

En [array i PHP](https://www.php.net/manual/en/language.types.array.php) lagrar en samling värden under nycklar. I en indexerad array har elementen normalt heltalsnycklar som börjar på 0. I en associativ array kan du ge värdena beskrivande strängnycklar. Använd `foreach` för att gå igenom elementen.

```php
<?php

$farger = ['röd', 'grön', 'blå'];
echo $farger[0], PHP_EOL;
$farger[] = 'gul';

foreach ($farger as $farg) {
    echo $farg, PHP_EOL;
}

$person = ['namn' => 'Kim', 'alder' => 17];
foreach ($person as $egenskap => $varde) {
    echo $egenskap, ': ', $varde, PHP_EOL;
}
```

## Villkor

Med `if`, `elseif` och `else` väljer PHP vilken kod som ska köras. Använd `switch` när flera fall jämförs med samma uttryck. `break` avslutar fallet så att PHP inte fortsätter till nästa. `switch` gör lösa jämförelser, så håll värdena av samma typ i exemplen. Se [PHP:s dokumentation om kontrollstrukturer](https://www.php.net/manual/en/language.control-structures.php).

```php
<?php

$poang = 4;
if ($poang >= 5) {
    echo 'Du klarade de flesta frågorna.';
} elseif ($poang >= 3) {
    echo 'Du klarade flera frågor.';
} else {
    echo 'Prova igen.';
}

$val = 'lista';
switch ($val) {
    case 'lista':
        echo 'Visa listan.';
        break;
    case 'hjalp':
        echo 'Visa hjälp.';
        break;
    default:
        echo 'Okänt val.';
}
```

## Kontrollera formulärdata

Kontrollera indata på servern även om HTML-formuläret har egna kontroller. Ett namnfält kan exempelvis kräva en sträng som innehåller minst ett tecken efter att omgivande blanksteg tagits bort. Kontrollera UTF-8 när du behöver säkerställa att texten följer kodningen. När värdet skrivs i HTML-text kodar du det med `htmlspecialchars()`.[^indata]

Spara följande som `namn.php` och öppna sidan via webbservern. Prova att skicka ett namn med å, ä eller ö.

```php
<?php

header('Content-Type: text/html; charset=UTF-8');
$namn = null;

if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    $varde = $_POST['namn'] ?? null;
    if (is_string($varde) && mb_check_encoding($varde, 'UTF-8')) {
        $namn = trim($varde);
    }

    if ($namn === null || $namn === '') {
        http_response_code(400);
        $namn = '';
    }
}
?>
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="utf-8">
    <title>Namn</title>
  </head>
  <body>
    <form method="post">
      <label for="namn">Namn</label>
      <input id="namn" name="namn" required>
      <button type="submit">Skicka</button>
    </form>
    <?php if ($namn === ''): ?>
      <p>Skriv ett namn.</p>
    <?php elseif ($namn !== null): ?>
      <p>Hej <?= htmlspecialchars($namn, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8') ?>!</p>
    <?php endif; ?>
  </body>
</html>
```

Servern kan se vilken HTTP-metod klienten använde och kontrollera att rätt fält finns. För funktioner som ändrar en inloggad användares data används även skydd mot förfalskade anrop, till exempel en CSRF-token.[^csrf]

## Klasser och objekt

En klass beskriver egenskaper och metoder som flera objekt kan ha. `new` skapar ett objekt och anropar klassens konstruktor. Inuti en metod syftar `$this` på objektet som metoden körs för. [PHP:s dokumentation om klasser och objekt](https://www.php.net/manual/en/language.oop5.php) visar fler exempel.

```php
<?php

class Person
{
    private string $namn;

    public function __construct(string $namn)
    {
        $this->namn = $namn;
    }

    public function namn(): string
    {
        return $this->namn;
    }
}

$person = new Person('Kim');
echo $person->namn(), PHP_EOL;
```

### Spara och läsa objektens data

Spara de värden du behöver som JSON. När du läser filen kan du skapa nya objekt från värdena. Spara klassdefinitionen från föregående exempel, utan den avslutande provkörningen, som `www/Person.php` i kursens Docker-projekt. Spara koden nedan som `www/personer.php`. Kör `docker compose exec php php /var/www/personer.php` från projektkatalogen med Docker-miljön igång. JSON-filen sparas bredvid skriptet, utanför webbserverns publika katalog.[^json] [Docker Compose exec](https://docs.docker.com/reference/cli/docker/compose/exec/).

```php
<?php

require_once __DIR__ . '/Person.php';

$fil = __DIR__ . '/personer.json';
$personer = [new Person('Kim'), new Person('Lo')];
$poster = [];

foreach ($personer as $person) {
    $poster[] = ['namn' => $person->namn()];
}

$json = json_encode($poster, JSON_THROW_ON_ERROR | JSON_UNESCAPED_UNICODE);
if (file_put_contents($fil, $json, LOCK_EX) === false) {
    throw new RuntimeException('Kunde inte spara personerna.');
}

$sparadText = file_get_contents($fil);
if ($sparadText === false) {
    throw new RuntimeException('Kunde inte läsa filen.');
}

$sparadePoster = json_decode($sparadText, true, 512, JSON_THROW_ON_ERROR);
foreach ($sparadePoster as $post) {
    $person = new Person($post['namn']);
    echo $person->namn(), PHP_EOL;
}
```

Exemplet skriver över JSON-filen varje gång det körs. För en separat övning där du lägger till en person i en befintlig fil, läs först den sparade listan, lägg till en post och spara den uppdaterade listan. Övningen är avsedd att köras av en person i taget. Använd en databas om flera webbanrop behöver kunna uppdatera samma lista samtidigt. [PHP:s dokumentation om `file_put_contents()`](https://www.php.net/manual/en/function.file-put-contents.php).

## Läs mer

### Filmer

- [Teckenkodning](https://youtu.be/k-_79Ip7ZGc) går igenom vanliga teckenkodningar.
- [Mer om PHP](https://youtu.be/Lg2JRA-rMGI) tar upp bland annat associativa arrayer.
- [Funktioner i separat fil](https://youtu.be/yczBtIb0RQo) visar hur funktioner kan delas mellan filer.
- [Säkerhet](https://youtu.be/rvcIzzxI8CY) introducerar säkerhet i PHP.
- [Kontroll av formulärdata](https://youtu.be/-_OSbr5Zgq0) visar hur du kan kontrollera inskickade värden.
- [Inloggning med PHP](https://youtu.be/w87N5kpxzvQ) introducerar inloggning.

### Presentationer

- [Teckenkodning](https://drive.google.com/open?id=1gmzcPTs4kku6X8W771ITPu7vG-leqaZpffmkyc5BGcw) går igenom kodningar och hur de används.

[^tecken]: Ett synligt tecken kan bestå av flera Unicode-kodpunkter. Använd [`grapheme_strlen()`](https://www.php.net/manual/en/function.grapheme-strlen.php) om du behöver räkna sådana grupper.
[^indata]: Se [`mb_check_encoding()`](https://www.php.net/manual/en/function.mb-check-encoding.php) och [`htmlspecialchars()`](https://www.php.net/manual/en/function.htmlspecialchars.php) i PHP:s dokumentation. Originalet använde också `strip_tags()`. PHP:s dokumentation om [`strip_tags()`](https://www.php.net/manual/en/function.strip-tags.php) hänvisar till kontextanpassad kodning för skydd mot XSS.
[^csrf]: Se [OWASP:s vägledning om CSRF](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html).
[^json]: Originalet sparade PHP-objekt med `serialize()`. PHP:s dokumentation för [`unserialize()`](https://www.php.net/manual/en/function.unserialize.php) rekommenderar JSON när data utbyts med användare. Se även [`json_decode()`](https://www.php.net/manual/en/function.json-decode.php).
