---
titel: Extrauppgifter om DOM och JavaScript
kurs: webbutveckling-1
moment: 06-javascript
typ: uppgift
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [javascript, dom, händelser]
---

# Extrauppgifter om DOM och JavaScript

_Webbutveckling 1 · Moment 6 · DOM och JavaScript · Uppgift · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Uppgifterna ger extra träning på det som tas upp i [genomgången](dom-och-javascript.md). Skapa en HTML-fil, `index.html`, och en JavaScript-fil, `script.js`, för varje uppgift. Läs in skriptet med `<script src="script.js" defer></script>` i `head`.[^aldre]

## Uppgift 1: Färgväljare för text

**Beskrivning:** Skapa en webbsida där användaren kan ändra textfärgen i ett stycke genom att klicka på olika färgknappar.

1. Skapa `index.html` med
   - ett `p`-element med lite text, till exempel ”Det här är en testtext”,
   - tre `button`-element med texten ”Röd”, ”Blå” och ”Grön”.
2. Skriv i `script.js` en händelselyssnare för `click` till varje knapp. När användaren klickar på en knapp får texten i stycket motsvarande färg med `style.color`.
3. Hämta elementen med `document.querySelector()`.

**Tips:** Ge stycket och knapparna unika `id`, så att du enkelt kan hämta dem med JavaScript.

**Förväntat resultat:** När användaren klickar på ”Röd” blir texten röd, och på samma sätt för de andra färgerna.

## Uppgift 2: Räknare med plus och minus

**Beskrivning:** Bygg en räknare där användaren kan öka eller minska ett tal genom att klicka på knappar.

1. Skapa `index.html` med
   - ett `p`-element som visar ett tal, från början 0,
   - två `button`-element, ett med texten ”+” och ett med texten ”−”.
2. I `script.js`
   - deklarerar du en variabel för det aktuella talet, till exempel `let count = 0;`,
   - lägger du till en händelselyssnare för `click` på båda knapparna,
   - ökar du talet med 1 vid klick på ”+” och minskar det med 1 vid klick på ”−”,
   - visar du det nya värdet i stycket med `textContent`.
3. Se till att talet inte kan bli negativt.

**Tips:** Hämta stycket och knapparna med `document.querySelector()`.

**Förväntat resultat:** Stycket visar 0 från början. Ett klick på ”+” ändrar talet till 1 och ett klick på ”−” ändrar det tillbaka till 0, men inte lägre.

## Uppgift 3: Dynamisk lista

**Beskrivning:** Skapa en webbsida där användaren kan skriva in en text och lägga till den som en ny punkt i en punktlista (`ul`).

1. Skapa `index.html` med
   - ett textfält (`<input type="text">`) med en etikett (`label`),
   - ett `button`-element med texten ”Lägg till”,
   - ett tomt `ul`-element.
2. I `script.js`
   - lägger du till en händelselyssnare för `click` på knappen,
   - hämtar du texten från textfältet med `value` när användaren klickar,
   - skapar du ett nytt `li`-element med `document.createElement("li")`,
   - sätter du texten från textfältet i `li`-elementet med `textContent`,
   - lägger du till `li`-elementet i listan med `append()`,
   - tömmer du textfältet.

**Tips:** Ge elementen unika `id`, så att du enkelt kan hämta dem.

**Förväntat resultat:** Om användaren skriver ”Handla mat” och klickar på ”Lägg till” får listan en ny punkt med texten ”Handla mat”.

## Uppgift 4: Byt bild med en knapp

**Beskrivning:** Skapa en enkel bildvisare där användaren kan växla mellan två bilder med en knapp.

1. Skapa `index.html` med
   - ett `img`-element som visar en startbild, till exempel `bild1.png`, och har en alternativtext,
   - ett `button`-element med texten ”Byt bild”.
2. I `script.js`
   - deklarerar du en variabel som håller reda på vilken bild som visas, till exempel `let isFirstImage = true;`,
   - lägger du till en händelselyssnare för `click` på knappen,
   - växlar du bildens `src` mellan två bildfiler, till exempel `bild1.png` och `bild2.png`, beroende på variabelns värde,
   - uppdaterar du variabeln och bildens `alt` efter varje klick.
3. Hämta `img`-elementet med `document.querySelector()`.

## Uppgift 5: Visa och dölj text

**Beskrivning:** Skapa en webbsida där användaren kan visa eller dölja ett stycke genom att klicka på en knapp.

1. Skapa `index.html` med
   - ett `p`-element med lite text, till exempel ”Det här är en hemlig text”,
   - ett `button`-element med texten ”Visa/Dölj”.
2. I `script.js`
   - deklarerar du en variabel som håller reda på om texten visas, till exempel `let isVisible = false;`,
   - lägger du till en händelselyssnare för `click` på knappen,
   - växlar du styckets `style.display` mellan `"block"` (synlig) och `"none"` (dold) beroende på variabelns värde,
   - uppdaterar du variabeln efter varje klick.
3. Dölj stycket från början med `style="display: none;"` i HTML-koden.

**Tips:** Hämta stycket och knappen med `document.querySelector()`.

**Förväntat resultat:** Det första klicket visar texten. Nästa klick döljer den och så vidare.

Bearbetningen av originalet delas under 🌐 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Externa resurser

- 📖 [MDN om attributet hidden](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/hidden) visar ett annat sätt att dölja och visa element med JavaScript.

[^aldre]: Originalet byggde uppgifterna på `getElementById()`, egenskaper som `onclick`, `innerHTML` och `innerText`. [Genomgången](dom-och-javascript.md) förklarar varför uppgifterna nu använder `querySelector()`, `addEventListener()` och `textContent`.
