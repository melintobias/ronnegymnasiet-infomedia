---
titel: JavaScript från DOM till händelser
kurs: webbutveckling-1
moment: 06-javascript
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

# JavaScript från DOM till händelser

_Webbutveckling 1 · Moment 6 · DOM och JavaScript · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

## Koppling till ämnesplanen

Momentet behandlar orienteringen om JavaScript och DOM i ämnesplanen för Webbutveckling nivå 1. Det tar också delvis upp grundläggande terminologi, samspelet mellan klient och server samt riktlinjer för god praxis.[^gy11] [Skolverkets ämnesplan för Webbutveckling nivå 1 (WEBB1000X)](https://syllabuswebb.skolverket.se/subject/WEBB/1/pdf).

## Vad är DOM?

- DOM står för *Document Object Model*, dokumentobjektmodellen.
- DOM beskriver alla HTML-element som objekt med egenskaper och metoder.
- DOM standardiseras av WHATWG.[^w3c]
- DOM är oberoende av programspråk och plattform.
- Med DOM kan ett skript ändra, ta bort och lägga till HTML-element.

`window` representerar webbläsarfönstret och ger tillgång till `document`, som är roten i dokumentets träd. Dokumentet nedan ger trädet i bilden. [DOM-standarden](https://dom.spec.whatwg.org/).

```html
<!doctype html>
<html lang="sv">
  <head>
    <title>Tabell</title>
  </head>
  <body>
    <h1>Rubrik</h1>
    <table>
      <tr>
        <td>A</td>
        <td>B</td>
      </tr>
      <tr>
        <td>C</td>
        <td>D</td>
      </tr>
    </table>
  </body>
</html>
```

![DOM-träd där document är roten. Under html finns head med title och body med h1 och table. Tabellen har två tr med två td vardera.](../.img/06-javascript/javascript-bildspel-dom-trad.png)

Webbläsaren lägger automatiskt till ett `tbody`-element mellan `table` och `tr` i DOM, även om det inte står i HTML-koden. [HTML-standarden om tbody](https://html.spec.whatwg.org/multipage/tables.html#the-tbody-element).

## Vad är JavaScript?

- JavaScript är ett programspråk som webbläsaren kör.[^klient]
- Med JavaScript kan du ändra egenskaperna hos objekten i DOM medan sidan visas.
- JavaScript följer standarden ECMAScript. [ECMAScript-specifikationen](https://tc39.es/ecma262/).

| Språk | Roll |
| --- | --- |
| HTML | Beskriver sidans innehåll. |
| CSS | Bestämmer utseendet. |
| JavaScript | Ger sidan beteende med hjälp av programmering. |

Webbläsaren tolkar HTML och CSS och kör JavaScript-koden.

## Var placeras JavaScript?

Precis som CSS kan JavaScript skrivas

- i ett `script`-element i `body`,
- i ett `script`-element i `head`,
- i en separat fil som läses in med `src`.

En separat fil är oftast bäst. Lägg `<script src="script.js" defer></script>` i `head`. `defer` gör att skriptet körs när hela HTML-dokumentet är inläst och alla element finns i DOM.[^placering] Attributet `type="text/javascript"` behövs inte.[^type] [MDN om script](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/script).

### I head

Ett skript i `head` körs innan `body` har lästs in. Lyssna då efter händelsen `DOMContentLoaded` innan skriptet hämtar element från sidan.

```html
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="utf-8" />
    <title>JavaScript</title>
    <script>
      function init() {
        const element = document.querySelector("#headOne");
        element.addEventListener("click", changeText);
      }

      function changeText() {
        document.querySelector("#headOne").textContent = "Ny text";
      }

      document.addEventListener("DOMContentLoaded", init);
    </script>
  </head>
  <body>
    <h2 id="headOne">Klicka på den här rubriken</h2>
    <p>Bla bla ...</p>
  </body>
</html>
```

### Direkt i body

Ett skript i `body` kan bara hämta element som står före skriptet. Skriptet nedan skriver en text i ett element som redan finns.

```html
<body>
  <h1>JavaScript direkt i koden</h1>
  <p id="output"></p>
  <script>
    document.querySelector("#output").textContent = "Hej JavaScript";
  </script>
</body>
```

### I en separat fil

**index.html**

```html
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="utf-8" />
    <title>JavaScript</title>
    <script src="script/script.js" defer></script>
  </head>
  <body>
    <h2 id="headOne">För muspekaren över den här rubriken</h2>
    <p>Bla bla ...</p>
  </body>
</html>
```

**script/script.js**

```js
function over(e) {
  e.target.style.backgroundColor = "red";
}

function out(e) {
  e.target.style.backgroundColor = "white";
}

const element = document.querySelector("#headOne");
element.addEventListener("mouseover", over);
element.addEventListener("mouseout", out);
```

## Visa resultat

| Sätt | Kod | Användning |
| --- | --- | --- |
| Konsolen | `console.log("Summan = " + sum);` | Tester och felsökning. Sidan påverkas inte. |
| Dialogruta | `alert("Meddelandefönster");` | Ett kort meddelande som användaren måste stänga. |
| Ett element på sidan | `element.textContent = "JavaScript skriver ut!";` | Text som ska visas på sidan. |

Öppna konsolen genom att högerklicka på sidan, välja *Inspektera* och sedan fliken *Console* (*Konsol*). I Chromium-baserade webbläsare och Firefox fungerar också F12.[^write] [MDN om console.log](https://developer.mozilla.org/en-US/docs/Web/API/console/log_static).

```html
<body>
  <h1>textContent</h1>
  <p id="txtOne">Lite text ...</p>

  <script>
    const sum = 4 + 3;
    console.log("Summan = " + sum); // Visar Summan = 7 i konsolen
    document.querySelector("#txtOne").textContent = "JavaScript skriver ut!";
  </script>
</body>
```

## Ändra stil

```html
<body>
  <h1>style</h1>
  <p id="textOne">Lite text 1</p>

  <script>
    const textOne = document.querySelector("#textOne");
    textOne.style.color = "red";
    textOne.style.backgroundColor = "green";
    textOne.style.fontFamily = "Arial, sans-serif";
    document.querySelector("h1").style.fontSize = "small";
  </script>
</body>
```

## Variabler, villkor och loopar

Deklarera variabler med `let` eller `const`. Använd `const` när variabeln inte ska få ett nytt värde. En variabel som tilldelas utan deklaration blir global eller ger ett fel, och det bör undvikas.[^var] [MDN om let](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/let) och [const](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/const).

Jämför med `===`. Operatorn kontrollerar även att båda sidorna har samma datatyp. `0 === "0"` är falskt, medan `0 == "0"` är sant eftersom `==` först gör om strängen till ett tal. [MDN om strikt likhet](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Strict_equality).

```js
let x = 5;
const z = 15;

if (x === 5) {
  console.log("x är 5");
} else {
  console.log("x är inte 5");
}

for (let i = 0; i < 5; i++) {
  console.log("i är " + i);
}
```

## Arrayer

```js
const arrayOne = []; // Skapar en tom array
const arrayTwo = [1, 2, 3, 4, 5]; // Skapar en array med värden

arrayOne.push(1); // Lägger till värden sist
arrayOne.push(2);
arrayOne.push(3);
arrayOne[0] = 5; // Nytt värde på position 0

const words = ["Hello", " ", "World", "!"];

for (let i = 0; i < words.length; i++) {
  console.log(words[i]);
}

for (const word of words) {
  console.log(word);
}
```

Både loopen med räknare och `for...of` går igenom alla värden i arrayen. `const` hindrar inte att innehållet i arrayen ändras, bara att variabeln får en ny array.[^array] [MDN om Array](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array).

## Funktioner

En funktion är ett kodblock som körs när funktionen anropas. Om funktionen ska lämna tillbaka ett värde skriver du `return` följt av värdet. Funktioner behövs för händelsehantering.

```js
function functionName() {
  // Kod ...
  return 42;
}

functionName(); // Anropar funktionen

const x = functionName(); // Sparar värdet som funktionen returnerar
```

## Händelser

Alla element på sidan kan utlösa händelser som anropar en funktion. Här är några vanliga händelser:

| Händelse | Inträffar när |
| --- | --- |
| `click` | någon klickar på elementet |
| `dblclick` | någon dubbelklickar på elementet |
| `keydown` | en tangent trycks ned |
| `keyup` | en tangent släpps upp |
| `submit` | ett formulär skickas |
| `mouseover` | muspekaren förs in över elementet |
| `mouseout` | muspekaren lämnar elementet |
| `load` | sidan eller objektet har laddats klart |

`mouseout` inträffar även när muspekaren går från elementet till ett element inuti det. Använd `mouseleave` när det bara ska räknas när muspekaren lämnar hela elementet. [MDN om mouseleave](https://developer.mozilla.org/en-US/docs/Web/API/Element/mouseleave_event).

### Skapa en händelselyssnare

1. Skapa den funktion som ska anropas när händelsen inträffar.
2. Registrera funktionen på rätt element med `addEventListener()`.

```js
function functionName() {
  // Det som ska hända
}

element.addEventListener("click", functionName);
```

Ange funktionens namn utan parenteser. Webbläsaren anropar funktionen när händelsen inträffar och skickar med ett händelseobjekt.[^capture] [MDN om addEventListener](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget/addEventListener).

### Exempel

Elementet med `id="headOne"` får en händelselyssnare som anropar `changeText` när någon klickar på det. Skriptet ligger i undermappen `script`.

**index.html**

```html
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="utf-8" />
    <title>JavaScript</title>
    <script src="script/script.js" defer></script>
  </head>
  <body>
    <h2 id="headOne">Klicka på rubriken</h2>
    <p>Bla bla ...</p>
  </body>
</html>
```

**script/script.js**

```js
/**
 * Anropas när någon klickar på elementet med id="headOne".
 */
function changeText(e) {
  document.querySelector("#headOne").textContent = "Nytt innehåll";

  // Det här fungerar också och är bra om flera element delar funktionen:
  // e.target.textContent = "Nytt innehåll";
}

// Registrerar händelselyssnaren. Skriptet körs när sidan är inläst, tack vare defer.
const element = document.querySelector("#headOne");
element.addEventListener("click", changeText);
```

Bearbetningen av originalet delas under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

## Läs mer

Fler filmer och länkar för momentet finns i [momentets README](README.md#läs-mer).

### Externa resurser

- [MDN:s introduktion till händelser](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/Events) förklarar händelser och händelselyssnare med fler exempel.

[^gy11]: Bildspelet hänvisade till den tidigare kursplanen för Webbutveckling 1 (WEUWEB01), där det centrala innehållet bland annat var ”orientering om Ecmaskript och dokumentobjektsmodellen (DOM)”.
[^w3c]: DOM standardiserades tidigare av W3C. Sedan 2019 utvecklas DOM och HTML av WHATWG enligt ett avtal med W3C; se [avtalet mellan W3C och WHATWG](https://www.w3.org/2019/04/WHATWG-W3C-MOU.html).
[^klient]: Bildspelet kallade JavaScript ett klientskriptspråk, alltså ett språk som körs hos klienten. I dag körs JavaScript även på servrar, till exempel med Node.js.
[^placering]: Bildspelet nämnde även placering mellan `</body>` och `</html>`. Där får inget innehåll stå enligt HTML-standarden, och webbläsaren flyttar i så fall in elementet i `body`. Bildspelet registrerade också funktionen `init` med `window.addEventListener("load", init, false)`, som väntar tills även bilder och stilmallar har laddats.
[^type]: Utan `type` tolkas skriptet som JavaScript. MDN rekommenderar att utelämna attributet för vanliga skript.
[^write]: Bildspelet visade även `document.write()`. MDN avråder från metoden eftersom den kan skriva över hela sidan; se [MDN om document.write](https://developer.mozilla.org/en-US/docs/Web/API/Document/write). Bildspelet använde dessutom `innerHTML`, som tolkar texten som HTML. Använd `textContent` för vanlig text.
[^var]: Bildspelet använde `var` i flera exempel. `var` gäller i hela funktionen i stället för i blocket och används inte i ny kod; se [MDN om var](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/var). I strikt läge, som gäller i moduler, ger en tilldelning utan deklaration ett `ReferenceError`.
[^array]: Bildspelet skapade även en tom array med `new Array()`. Det fungerar, men `[]` är kortare och vanligare.
[^capture]: Bildspelet skrev `addEventListener("click", changeTxt, false)`. Det tredje argumentet anger om lyssnaren ska anropas i fångstfasen. `false` är standardvärdet och kan utelämnas.
