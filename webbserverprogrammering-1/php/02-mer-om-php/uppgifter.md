---
titel: Uppgifter i Mer om PHP
kurs: webbserverprogrammering-1
moment: 02-mer-om-php
typ: uppgift
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [php, utf-8, arrayer, funktioner, formulär, klasser, inloggning]
licens: CC-BY-NC-SA-4.0
---

# Uppgifter i Mer om PHP

_Webbserverprogrammering 1 · Moment 2 · Mer om PHP · Uppgift · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Läs [Mer om PHP](mer-om-php.md) innan du börjar. Lämna in teorisvaren och redovisa de praktiska uppgifterna enligt lärarens instruktioner. Uppgifter märkta **C-nivå** eller **A-nivå** ger möjlighet att visa kunnande på motsvarande betygsnivå.

## Teoriuppgifter

1. Beskriv likheter och skillnader mellan UTF-8 och ASCII.
2. Vad är `mb_`-funktionerna i PHP, och när behöver du dem?
3. Visa med exempel hur du
   1. skapar en associativ array och lägger till värden i den
   2. skriver ut alla nycklar och värden i en associativ array.
4. Vad gör funktionen `htmlspecialchars()`, och när ska du använda den?
5. Om du bara skriver ut siffror, behöver du då ange vilken teckenkodning sidan använder? Motivera ditt svar. Undersök gärna på egen hand.

## Praktiska uppgifter

### Uppgift 1

Visa hur funktionen 📖 [`strip_tags()`](https://www.php.net/manual/en/function.strip-tags.php) fungerar när du tillåter vissa taggar. Vilka nackdelar finns det med att tillåta vissa taggar?[^strip-tags]

### Uppgift 2

Skriv ett PHP-program som skriver ut talen 1.0 till 5.0 i steg om 0.1, alltså 1.0, 1.1, 1.2 … 5.0. Gör det två gånger: en gång med `for` och en gång med `while`.[^flyttal]

### Uppgift 3

Skapa en PHP-sida som skriver ut allt innehåll i den associativa arrayen nedan med en `foreach`-loop.

```php
<?php
$sida["head"] = "<h1>Välkommen</h1>";
$sida["main"] = "<p>Detta är innehållet på min sida</p>";
$sida["footer"] = "<hr><p>Min sidfot</p>";
```

### Uppgift 4

Utgå från funktionen `raknaOmTillKronor()` i [genomgången](mer-om-php.md#funktioner). Skriv funktioner för addition, subtraktion, multiplikation och division. Lägg alla funktioner i en egen fil. Skapa sedan en PHP-sida som läser in filen med `require_once` och använder funktionerna.

### Uppgift 5

Skapa ett formulär där en person registrerar ett tänkt konto på din webbplats med:

- förnamn
- efternamn
- användarnamn
- lösenord.

Formuläret skickar uppgifterna med POST till en PHP-sida som

- kontrollerar att sidan anropades med POST och att alla fält finns, till exempel med `$_SERVER["REQUEST_METHOD"]` och `isset()`
- tar bort mellanslag i början och slutet med `trim()`
- skickar tillbaka användaren till formuläret med `header("Location: formular.html")` och `exit` om något saknas
- skriver ut förnamn, efternamn och användarnamn med `htmlspecialchars()`.

Skriv inte ut lösenordet.[^losenord]

### Uppgift 6

Skriv funktionen `cleanData($data)` i en egen fil. Funktionen tar bort mellanslag i början och slutet av `$data` och returnerar resultatet. Använd funktionen i uppgift 5 i stället för att rensa värdena direkt i koden.[^cleandata]

### Uppgift 7

Gör samma sida som i uppgift 5 och 6, men lägg PHP-koden på samma sida som formuläret. När användaren klickar på skicka-knappen anropar sidan sig själv. Läs fortfarande in `cleanData()` från den separata filen.

Tips: Utelämnar du `action` i `form`-taggen skickas formuläret till samma sida.

### Uppgift 8

_Gör den här uppgiften om du inte vill göra de svårare uppgifterna 9 och 10._

Bygg exemplet i filmen 🎞️ [Login med PHP](https://youtu.be/w87N5kpxzvQ). Ta bort mellanslag i början och slutet av användarnamnet, och skriv ut det med `htmlspecialchars()`.

### Uppgift 9

**C-nivå.** Gör samma sida som i uppgift 8, men skapa en klass `User` som lagrar användarens uppgifter.

### Uppgift 10

**A-nivå.** Här väljer du själv hur du löser uppgiften.

- Använd klassen `Person` från genomgången eller en egen klass. Användarnamn och lösenord ska vara egenskaper.
- Spara några användare i en JSON-fil; se [Spara och läsa objektens data](mer-om-php.md#spara-och-läsa-objektens-data). Blir det för svårt kan du i stället skapa användarna i en array direkt i PHP-koden, som i filmen 🎞️ [Login med PHP](https://youtu.be/w87N5kpxzvQ).
- Skapa ett inloggningsformulär med användarnamn och lösenord.
- Kontrollera uppgifterna mot användarna. Finns användaren och stämmer lösenordet skriver du ut användarens uppgifter, utom lösenordet. Annars skickas användaren tillbaka till formuläret.
- Tänk på säkerheten.[^hash]

#### Frivilligt för betygen C och A

- Lägg filen med användare utanför webbroten, alltså i `www` men inte i `www/public`.
- Lägg till ett formulär där nya användare kan registreras och sparas i filen:
  1. Läs in uppgifterna från formuläret.
  2. Läs in användarna från filen till en array.
  3. Skapa ett nytt objekt av din klass.
  4. Lägg till objektet i arrayen.
  5. Spara arrayen i filen igen.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

[^strip-tags]: `strip_tags()` kontrollerar inte attributen i de taggar du tillåter, så till exempel `onclick` följer med. PHP:s dokumentation avråder därför från att använda funktionen som skydd mot XSS. Använd `htmlspecialchars()` när du skriver ut text.

[^flyttal]: Decimaltal lagras inte exakt i datorn. Lägger du till 0.1 upprepade gånger kan värdet bli 4.999999… i stället för 5. Räkna därför med heltal (10 till 50) och dela med 10, eller formatera utskriften med `number_format()`. Se 📖 [Floating point numbers](https://www.php.net/manual/en/language.types.float.php).

[^losenord]: Tidigare skulle även lösenordet skrivas ut. Ett lösenord ska aldrig visas eller sparas i klartext.

[^cleandata]: Tidigare tog funktionen även bort bakåtsnedstreck och HTML-taggar. Det förstör giltig text och skyddar inte på rätt ställe. Koda i stället texten med `htmlspecialchars()` när den skrivs ut.

[^hash]: Spara lösenord med 📖 [`password_hash()`](https://www.php.net/manual/en/function.password-hash.php) och kontrollera dem med 📖 [`password_verify()`](https://www.php.net/manual/en/function.password-verify.php), aldrig i klartext. Se 📖 [OWASP Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html).
