---
titel: Uppgifter i DOM, API och JavaScript
kurs: webbutveckling-2
moment: 03-javascript
typ: uppgift
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [javascript, dom, api, fetch]
---

# Uppgifter i DOM, API och JavaScript

_Webbutveckling 2 · Moment 3 · DOM, API och JavaScript · Uppgift · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

## Grunder i JavaScript

Uppgift 1–5 är repetition. Du kan gå direkt till uppgift 6.

### Uppgift 1

Skapa en array med fem namn. Skapa ett `p`-element med JavaScript för varje namn och visa namnet i elementet. Du kan placera skriptet där styckena ska visas.

### Uppgift 2

Visa början av en text i ett `aside`-element. Använd `mouseenter` för att visa hela texten när pekaren är över elementet och `mouseleave` för att återställa den. Prova sedan att byta ut `mouseenter` mot `mouseover`. Vad händer när pekaren går över ett underordnat element? Se [händelsehantering i teorin](js-grunder.md#händelsehantering-och-inläsning-av-data).[^mouse]

### Uppgift 3

Skapa ett formulär med två inmatningsfält för heltal och en knapp. Visa summan när användaren skickar formuläret.

### Uppgift 4

Skapa ett formulär med ett textfält och två lösenordsfält. Kontrollera vid `submit` att alla fält är ifyllda och att lösenorden matchar. Visa felet med `alert()` och stoppa formuläret från att skickas om kontrollen misslyckas.

### Uppgift 5

1. Skapa fem `p`-element med valfri text. Använd `mouseenter` och `mouseleave` för att ge det stycke som pekaren är över grå bakgrund och återställa färgen när pekaren lämnar stycket.
2. Skriv koden så att nya `p`-element i HTML-filen omfattas automatiskt.
3. Använd anonyma pilfunktioner som händelsehanterare.

## Fördjupning i JavaScript

### Uppgift 6

Skapa en sida enligt DOM-trädet. Bygg noder med heldragen kant i HTML. Lägg till noder med prickad kant med JavaScript och ge varje nytt element textinnehåll. Använd gärna `prepend()` för `h2`-elementet. Se [Skapa HTML-element dynamiskt med JavaScript](js-grunder.md#skapa-html-element-dynamiskt-med-javascript).

![DOM-trä för uppgift 6. Heldragna rutor visar HTML-element och prickade rutor visar element som läggs till med JavaScript.](../.img/03-javascript/uppgifter-dom-trad.png)

### Uppgift 7

Bygg sidan enligt det andra DOM-trädet. Skapa noder med heldragen kant i HTML och noder med prickad kant med JavaScript. Ge alla nya element textinnehåll och lägg till dem först när användaren klickar på ett element på sidan.

![DOM-trä för uppgift 7. Heldragna rutor visar HTML-element och prickade rutor visar element som läggs till vid klick.](../.img/03-javascript/uppgifter-dom-trad-klick.png)

### Uppgift 8

Skapa en meny och samla dess `li`- eller `a`-element i en array med `Array.from()`. Använd `for...of` eller `forEach()` för att lägga till händelselyssnare som ger varje menyalternativ grön bakgrund när pekaren är över det.

### Uppgift 9

Exportera den asynkrona funktionen `sum` från `summa.js`. Den ska ta emot två tal och returnera summan. Exportera sedan en anonym asynkron funktion från `multiply.js` som returnerar produkten av två tal. Importera båda funktionerna i ett modulskript och invänta resultatet med `await`. Utgå från mallen och lägg till en knapp för multiplikation.

```html
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Räkna med JavaScript</title>
  </head>
  <body>
    <main>
      <label for="n1">Första talet</label>
      <input type="number" id="n1" />
      <label for="n2">Andra talet</label>
      <input type="number" id="n2" />
      <button type="button" id="calcBtn">Summera</button>
      <output id="result" for="n1 n2"></output>
    </main>
    <script type="module">
      // Importera funktionerna och lägg till händelselyssnare här.
    </script>
  </body>
</html>
```

## JavaScript och API

### Uppgift 10

Skriv JavaScript-anrop för att läsa, skapa, uppdatera och ta bort en kund med kursens kund-API. Följ [Kund-API:ets dokumentation](https://data.egyweb.se/api/company/doc.html) och exemplen i [JavaScript och API](js-api.md#kund-apiet). Använd egna testposter när du övar på att uppdatera och ta bort kunder.

### Uppgift 11

Öppna <https://data.egyweb.se/api/getCountry.php?name=s> i webbläsaren. Hämta sedan samma data med `fetch()` och visa namn (`Name`) och invånarantal (`Population`) för länder vars namn börjar på S.

### Uppgift 12

Skapa en tabell med ställningen i [SHL](https://data.egyweb.se/api/shl/) eller [SDHL](https://data.egyweb.se/api/sdhl/). Se [exempel för SHL](https://data.egyweb.se/api/shl/exampleView.php) eller [exempel för SDHL](https://data.egyweb.se/api/sdhl/exampleView.php). Hämta JSON-svaret och skapa en tabellrad per lag. Lägg textvärden i cellerna med `textContent`.[^celler]

```html
<!DOCTYPE html>
<html lang="sv">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>SHL eller SDHL Tabell</title>
    <style>
      body {
        font-family: Arial, sans-serif;
        margin: 20px;
      }
      table {
        width: 100%;
        border-collapse: collapse;
        margin-top: 20px;
      }
      th,
      td {
        border: 1px solid #ddd;
        padding: 8px;
        text-align: center;
      }
      th {
        background-color: #f2f2f2;
        font-weight: bold;
      }
      tr:nth-child(even) {
        background-color: #f9f9f9;
      }
      tr:hover {
        background-color: #f5f5f5;
      }
      .team-logo {
        width: 30px;
        height: 30px;
        vertical-align: middle;
        margin-right: 5px;
      }
      .team {
        text-align: left;
      }
    </style>
  </head>
  <body>
    <h1>SHL eller SDHL Tabell</h1>
    <h2></h2>
    <table id="standingsTable">
      <thead>
        <tr>
          <th>Rank</th>
          <th class="team">Lag</th>
          <th>GP</th>
          <th>W</th>
          <th>OTW</th>
          <th>L</th>
          <th>OTL</th>
          <th>G</th>
          <th>GA</th>
          <th>Diff</th>
          <th>Poäng</th>
        </tr>
      </thead>
      <tbody id="standingsBody"></tbody>
    </table>
    <script>
      // Lägg till din kod här.
    </script>
  </body>
</html>
```

### Uppgift 13

Kör exemplet under [Inloggning med POST](js-api.md#inloggning-med-post) i teorin. Undersök vilka fält formuläret skickar och vad svarets fält `success` visar.

## Läs mer

### Filmer

- [Dokumentobjekt med JavaScript](https://youtu.be/ucU108qjASI): Hur du hämtar, ändrar och skapar dokumentobjekt med JavaScript.
- [Funktioner](https://youtu.be/SH6tnJ3QTWg): Anonyma funktioner, arrow-funktioner och loopar med `for...of`, `map` och `forEach`.
- [Map och forEach](https://youtu.be/ztEEKq9Ut-g): En äldre genomgång av hur `map` och `forEach` loopar igenom arrayer.
- [async-await](https://youtu.be/PRpX2Knmu_w): Hur du väntar på asynkrona anrop med `async` och `await`.
- [import och export](https://youtu.be/uqo9-xX9rnc): Hur du delar upp JavaScript-kod i moduler med `import` och `export`.
- [JSON – Ett utbytesformat](https://youtu.be/n_tHmCSW2FA): Vad JSON är och hur formatet används för att utbyta data.
- [API och JavaScript (teori)](https://youtu.be/5oGJNbdprVc): Vad ett API är och hur JavaScript hämtar data från det.
- [API och JavaScript (praktiskt)](https://youtu.be/zGtKbI0pFS0): Ett praktiskt exempel där JavaScript hämtar och visar data från ett API.

### Presentationer

- [DOM och JavaScript](https://docs.google.com/presentation/d/1WLkgCvgCVxAsC8AqoacwS4cW5bXYGOdZE8YPyQRXLko/edit?usp=sharing): DOM-trädet och hur JavaScript läser in, ändrar och skapar dokumentobjekt.
- [JSON – Ett utbytesformat](https://docs.google.com/presentation/d/1FDQFDQ5pydA4xGzXOxI7mLnHzjK8surR7yzN7M7MRoQ/edit?usp=sharing): JSON-formatets uppbyggnad och användning.
- [API och JavaScript](https://docs.google.com/presentation/d/1AAeMybPMkRPOjlBs-o0_D9v7UDFoMszZAG7Za6OXYuU/edit?usp=sharing): Hur JavaScript hämtar data från API:er.

### Dokument

- [Grunder i JavaScript](js-grunder.md). Genomgången visar hur du arbetar med DOM, formulär och händelser.
- [Fördjupning i JavaScript](js-fordjupning.md). Genomgången tar upp asynkrona funktioner och moduler.
- [JavaScript och API](js-api.md). Genomgången innehåller exempel med JSON och `fetch()`.

[^mouse]: `mouseover` bubblar och kan utlösas när pekaren rör sig mellan underordnade element. Se [MDN:s jämförelse av mushändelser](https://developer.mozilla.org/en-US/docs/Web/API/Element/mouseenter_event#usage_notes).

[^celler]: Ursprungsmallen föreslog `innerHTML`. `textContent` behandlar data från API:et som text. Se [MDN om textContent](https://developer.mozilla.org/en-US/docs/Web/API/Node/textContent#differences_from_innerhtml).
