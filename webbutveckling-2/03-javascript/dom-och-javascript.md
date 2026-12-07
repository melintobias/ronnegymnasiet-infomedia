---
titel: DOM och JavaScript
kurs: webbutveckling-2
moment: 03-javascript
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [javascript, dom, händelser]
---

# DOM och JavaScript

_Webbutveckling 2 · Moment 3 · DOM, API och JavaScript · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

## Dokumentet som ett träd

Webbläsaren representerar ett HTML-dokument som ett träd av noder. `window` representerar webbläsarfönstret och ger tillgång till `document`. Under dokumentet finns bland annat `html`, `head` och `body`. I DOM kan JavaScript läsa, skapa, flytta och ta bort noder. Se [DOM-standarden](https://dom.spec.whatwg.org/).

[Se ett DOM-träd med en tabell](js-grunder.md#dokumentobjektmodellen-dom).

## Skript, värden och funktioner

JavaScript kan köras i webbläsaren och i andra miljöer, till exempel Node.js. Ett skript kan finnas direkt i HTML eller länkas som en separat fil. `<script src="script.js" defer></script>` laddar filen och kör den när dokumentet är läst. `console.log()` skriver till utvecklarkonsolen, `alert()` öppnar en dialogruta och `textContent` ändrar texten i ett element. Använd en CSS-klass för att växla flera stilar samtidigt.[^dom]

Deklarera variabler med `const` när de behåller sin tilldelning och `let` när de får ett nytt värde. `0 === "0"` är falskt eftersom värdena har olika typer. En array kan skapas med `[]`, utökas med `push()` och läsas med `for...of`. En funktion kan ta emot parametrar och lämna tillbaka ett värde med `return`.

## Händelser och nya element

`addEventListener()` kopplar en funktion till en händelse. Prova detta genom att lägga blocket nedan i en HTML-fil.

```html
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="utf-8" />
    <title>Lägg till ett stycke</title>
  </head>
  <body>
    <button id="add">Lägg till</button>
    <main></main>
    <script>
      const button = document.querySelector("#add");
      const main = document.querySelector("main");
      button.addEventListener("click", () => {
        const paragraph = document.createElement("p");
        paragraph.textContent = "Nytt stycke";
        main.append(paragraph);
      });
    </script>
  </body>
</html>
```

Använd `prepend()` när den nya noden ska ligga först. En tabell kan byggas på samma sätt genom att skapa en `table`, fylla raderna (`tr`) med celler (`td`) och sedan lägga in tabellen i dokumentet. För data från ett API kan en `async`-funktion vänta på både `fetch()` och `response.json()` innan den lägger till innehållet. [JavaScript och API](js-api.md) visar det steget.

## Läs mer

### Filmer

- [Dokumentobjekt med JavaScript](https://youtu.be/ucU108qjASI): Hur du hämtar, ändrar och skapar dokumentobjekt med JavaScript.
- [Anonyma- och arrowfunktioner](https://youtu.be/SH6tnJ3QTWg): Hur du skriver anonyma funktioner och arrow-funktioner.
- [For-of, Map och forEach](https://www.youtube.com/watch?v=ztEEKq9Ut-g): Hur du loopar igenom arrayer med `for...of`, `map` och `forEach`.
- [async-await](https://youtu.be/PRpX2Knmu_w): Hur du väntar på asynkrona anrop med `async` och `await`.
- [import och export](https://youtu.be/uqo9-xX9rnc): Hur du delar upp JavaScript-kod i moduler med `import` och `export`.
- [JSON – Ett utbytesformat](https://youtu.be/n_tHmCSW2FA): Vad JSON är och hur formatet används för att utbyta data.
- [API och JavaScript (teori)](https://youtu.be/5oGJNbdprVc): Vad ett API är och hur JavaScript hämtar data från det.
- [API och JavaScript (praktiskt)](https://youtu.be/zGtKbI0pFS0): Ett praktiskt exempel där JavaScript hämtar och visar data från ett API.

### Dokument

- [Grunder i JavaScript](js-grunder.md). Teorin har fler exempel på DOM, händelser och formulär.
- [Fördjupning i JavaScript](js-fordjupning.md). Genomgången behandlar asynkrona funktioner och moduler.
- [Uppgifter i DOM, API och JavaScript](uppgifter.md). Öva på att bygga ett DOM-träd från JavaScript.

[^dom]: Se MDN:s referenser för [script](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/script), [addEventListener](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget/addEventListener) och [textContent](https://developer.mozilla.org/en-US/docs/Web/API/Node/textContent). Originalets exempel använde bland annat `document.write()` och `innerHTML` för att visa vanlig text.
