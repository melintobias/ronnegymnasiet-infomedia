---
titel: Uppgifter i formulär och PHP
kurs: webbserverprogrammering-1
moment: 01-formular-och-php
typ: uppgift
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [html, php, formulär, get, post]
---

# Uppgifter i formulär och PHP

_Webbserverprogrammering 1 · Moment 1 · Formulär och PHP · Uppgift · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Läs [Formulär och PHP](formular-och-php.md) innan du börjar. Lämna in teorisvaren och redovisa de praktiska uppgifterna enligt lärarens instruktioner.

## Teoriuppgifter

1. Vad är ett formulär?
2. Vilka HTTP-metoder kan du använda för att skicka formulärdata till en server?
3. Mellan vilka taggar skriver du PHP-kod i en HTML-sida?
4. Visa hur du tilldelar en PHP-variabel värdet 12,5.
5. Hur läser en PHP-sida data som skickats från ett formulär med GET respektive POST?
6. Hur anger du i formuläret vilken sida som ska ta emot uppgifterna?
7. Skriv en HTML-länk som skickar värdena Henrik och 12,6 till en PHP-sida.
8. Vilken HTTP-metod används när du följer länken, och var hittar PHP värdena?

## Praktiska uppgifter

### Uppgift 1 · Räkna om dollar till kronor

Skapa ett formulär med ett beloppsfält som heter `currency`. Använd `type="number"`, `step="any"`, `min="0"` och `max="1000000"`. Webbläsaren skickar talvärdet med punkt som decimaltecken. Skicka beloppet med POST till `valuta.php`. Använd 9,70 kronor per dollar som fast kurs i övningen. [HTML-standarden om numeriska fält](https://html.spec.whatwg.org/multipage/input.html#number-state-(type=number)).

Spara följande kod som `valuta.php` i samma mapp som formuläret. [PHP:s filter för tal](https://www.php.net/manual/en/filter.constants.php) används för att kontrollera beloppet innan uträkningen.

```php
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="utf-8">
    <title>Valuta</title>
  </head>
  <body>
    <h1>Belopp i kronor</h1>
    <?php
    $dollar = filter_input(INPUT_POST, 'currency', FILTER_VALIDATE_FLOAT);
    $kurs = 9.70;

    if ($dollar === null || $dollar === false || !is_finite($dollar) || $dollar < 0 || $dollar > 1000000) {
        echo '<p>Ange ett belopp mellan 0 och 1 000 000 dollar.</p>';
    } else {
        $kronor = number_format($dollar * $kurs, 2, ',', ' ');
        echo "<p>Beloppet motsvarar $kronor kr.</p>";
    }
    ?>
  </body>
</html>
```

### Uppgift 2a · Namn och ålder

Bygg ett formulär med ett fält för namn och ett för ålder.

### Uppgift 2b · År kvar till pension

Låt formuläret från uppgift 2a anropa en PHP-sida. Kontrollera att namnet är en sträng och att åldern är ett giltigt heltal. HTML-koda namnet före utskrift. Beräkna hur många år som återstår till 67 års ålder. Använd 67 som pensionsålder i övningen. Visa 0 år om personen redan har fyllt 67.

### Uppgift 3 · Addera två tal

Spara formuläret som en HTML-fil. Skapa sedan `calculate.php` i samma mapp. PHP-sidan ska läsa de två talen, beräkna summan och skriva ut den.

```html
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="utf-8">
    <title>Kalkylator</title>
  </head>
  <body>
    <h1>Kalkylator</h1>
    <form action="calculate.php" method="post">
      <label for="n1">Första talet</label>
      <input type="number" id="n1" name="n1" step="any" required>
      <label for="n2">Andra talet</label>
      <input type="number" id="n2" name="n2" step="any" required>
      <button type="submit">Beräkna</button>
    </form>
  </body>
</html>
```

### Uppgift 4 · Skicka uppgifter via en länk

Skapa en länk som skickar namn och födelseår till en PHP-sida. Kontrollera att namnet är en sträng och att födelseåret är ett giltigt årtal. Skriv ut det HTML-kodade namnet och hur gammal personen fyller i år.

### Uppgift 5 · Quiz

Gör ett eget quiz med minst fyra frågor. Utgå från [quizexemplet i genomgången](formular-och-php.md#exempel-quiz).

### Uppgift 6 · Olika återkoppling beroende på poäng

Lägg till två frågor i quizet från uppgift 5. Använd villkor i PHP för att visa olika återkoppling beroende på antalet rätt.

| Antal rätt | Exempel på återkoppling |
| --- | --- |
| 0–2 | Läs på och försök igen. |
| 3–4 | Du har koll på flera av frågorna. |
| 5 eller fler | Du behärskar det mesta. |

## Läs mer

### Filmer

- [Formulär med HTML](https://youtu.be/0AOymXC5G-Y) visar hur du bygger formulär med olika inmatningselement.
- [Formulär och PHP](https://youtu.be/TbNNz0YjPSY) visar hur PHP tar emot data från formulär.
- [Länk med data](https://youtu.be/270OtV6w6bo) visar hur en länk skickar värden till en PHP-sida.

### Presentationer

- [Formulär → PHP](https://docs.google.com/presentation/d/1tBi-bIxIX1mlXs64a4rLrsys1Y30zWhtnLW-5sH4bdc/edit?usp=sharing) visar hur formulärdata skickas från webbläsaren till PHP.
