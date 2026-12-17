---
titel: DOM och JavaScript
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
taggar: [javascript, dom, händelser, formulär]
---

# DOM och JavaScript

_Webbutveckling 1 · Moment 6 · DOM och JavaScript · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Momentet ger en orientering om hur JavaScript fungerar och kan användas på en webbsida. Filmen 🎞️ [JavaScript och DOM, introduktion](https://youtu.be/BuRAzVTySSs) ger en överblick.

Exempel som du bör testa själv är markerade med 🛠️.

## DOM

**DOM** (*Document Object Model*, dokumentobjektsmodellen) beskriver ett HTML-dokument som objekt med egenskaper och metoder. När webbläsaren läser in en sida bygger den ett träd av noder där varje element är en nod. DOM standardiseras av WHATWG.[^w3c] 📖 [DOM-standarden](https://dom.spec.whatwg.org/) och 📖 [MDN om DOM](https://developer.mozilla.org/en-US/docs/Web/API/Document_Object_Model).

```html
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="utf-8" />
    <title>JavaScript och DOM</title>
  </head>
  <body>
    <h1>Rubrik 1</h1>
    <p>Lite text i ett stycke</p>
    <p>Lite mer text</p>
  </body>
</html>
```

Sidan ovan ger följande träd. Mellanrum mellan taggarna blir också textnoder, men de är utelämnade här.

```mermaid
flowchart TD
    document --- html
    html --- head
    html --- body
    head --- meta
    head --- title
    title --- t1(["#quot;JavaScript och DOM#quot;"])
    body --- h1
    body --- p1[p]
    body --- p2[p]
    h1 --- t2(["#quot;Rubrik 1#quot;"])
    p1 --- t3(["#quot;Lite text i ett stycke#quot;"])
    p2 --- t4(["#quot;Lite mer text#quot;"])
```

I webbläsaren representerar `window` fönstret och ger tillgång till `document`. DOM beskriver dokumentet oberoende av vilket programspråk som använder modellen. Ett skript kan läsa noder, ändra dem, lägga till nya och ta bort befintliga.

### Så blir en HTML-tabell till DOM-noder

När webbläsaren läser en tabell kan DOM-trädet innehålla element som inte står i källkoden. I det här exemplet skrivs raderna direkt i `table`.

```html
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
```

Webbläsaren placerar raderna i ett automatiskt skapat `tbody`. Diagrammet visar element och text utan noderna för mellanrum. 📖 [HTML-standarden om tabellens rader](https://html.spec.whatwg.org/multipage/tables.html#the-tbody-element).

```mermaid
flowchart TD
    table --- tbody
    tbody --- rad1[tr] & rad2[tr]
    rad1 --- cell1[td] & cell2[td]
    rad2 --- cell3[td] & cell4[td]
    cell1 --- A
    cell2 --- B
    cell3 --- C
    cell4 --- D
```

## JavaScript

**JavaScript** är ett programspråk som webbläsaren kör. Med JavaScript kan du läsa och ändra objekten i DOM och reagera på händelser, till exempel när någon klickar på ett element. JavaScript följer standarden **ECMAScript** (ECMA-262).[^klient] 📖 [ECMAScript-specifikationen](https://tc39.es/ecma262/) och 📖 [MDN om JavaScript](https://developer.mozilla.org/en-US/docs/Web/JavaScript).

HTML beskriver innehållet, CSS styr utseendet och JavaScript ger sidan beteende. [Introduktionen till webbteknikerna](../01-introduktion/introduktion-till-webbutveckling.md#så-hänger-webbteknikerna-ihop) visar hur språken samverkar.

### Villkor och loopar

Använd `===` när både värde och datatyp ska stämma. Uttrycket `0 === "0"` är falskt eftersom det jämför ett tal med en sträng. `0 == "0"` är sant eftersom operatorn först omvandlar strängen till ett tal. 📖 [MDN om strikt likhet](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Strict_equality).

```js
const antal = 5;

if (antal === 5) {
  console.log("Antalet är fem.");
} else {
  console.log("Antalet är något annat.");
}

for (let i = 0; i < antal; i++) {
  console.log(i);
}
```

### Arrayer

En array kan börja tom med `[]` och växa när du lägger till värden med `push()`.[^array] Positionerna börjar på noll. Du kan läsa och ändra ett värde via dess position eller gå igenom alla värden med `for...of`. `const` hindrar dig från att tilldela variabeln en annan array. Innehållet i arrayen kan fortfarande ändras. 📖 [MDN om Array](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array).

```js
const ord = ["Hej", "webben"];
ord.push("!");
ord[0] = "Hallå";

// Använd en räknare när du också behöver positionen.
for (let i = 0; i < ord.length; i++) {
  console.log(i, ord[i]);
}

// Använd for...of när du bara behöver värdet.
for (const ordDel of ord) {
  console.log(ordDel);
}
```

## Funktioner

En **funktion** är ett namngivet kodblock som körs först när den anropas. Den kan ta emot **parametrar** och lämna tillbaka ett värde med `return`.[^java] Filmen 🎞️ [Praktisk JavaScript 1, Funktioner](https://youtu.be/cGwtrT4RTlE) visar exemplen i praktiken. `console.log()` skriver till konsolen i webbläsarens utvecklarverktyg, som du oftast öppnar med F12.[^write] 📖 [MDN om funktioner](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/Functions).

```js
/**
 * Skriver ut ett namn.
 */
function printMyName() {
  console.log("Henrik Bygren");
}

printMyName(); // Anropar funktionen printMyName
```

```js
/**
 * Skriver ut namnet som skickas med i parametern name.
 */
function printName(name) {
  console.log(name);
}

printName("Lisa Larsson"); // Anropar funktionen printName
```

```js
/**
 * Adderar talen t1 och t2 och returnerar summan.
 */
function add(t1, t2) {
  const sum = t1 + t2;
  return sum;
}

// Anropar add med talen 4 och 3 och sparar resultatet i summa
const summa = add(4, 3);
console.log(summa); // Skriver ut 7
```

Deklarera variabler med `const` när de behåller sitt värde och med `let` när de ska få nya värden.[^var] 📖 [MDN om const](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/const) och 📖 [let](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/let).

### Visa resultat

| Sätt | När det passar |
| --- | --- |
| `console.log()` | Visa testvärden i utvecklarverktygens konsol utan att ändra innehållet på sidan. |
| `alert("Meddelande")` | Visa ett kort meddelande i en dialogruta som behöver stängas. |
| `textContent` | Visa resultatet för besökaren i ett element på sidan. |

Högerklicka på sidan och välj **Inspektera** och sedan **Konsol** för att se meddelanden från `console.log()`.

## JavaScript som påverkar DOM

Filmen 🎞️ [Praktisk JavaScript 2, DOM](https://youtu.be/Q_q3p4p-Ywg) visar avsnittet i praktiken.

Precis som CSS kan JavaScript läsas in från en separat fil. Skapa en mapp för dina tester och en fil `index.html`. Använd gärna sidan i [avsnittet om DOM](#dom) och se till att den har minst två `p`-element. Lägg till följande rad i `head`:

```html
<script src="script.js" defer></script>
```

`defer` gör att skriptet körs först när webbläsaren har läst in hela HTML-dokumentet. Annars skulle skriptet köras innan elementen i `body` finns.[^onload] Webbläsaren tolkar skriptet som JavaScript även om du utelämnar `type="text/javascript"`. 📖 [MDN om script](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/script).

### Skript direkt i HTML

Ett kort skript kan ligga direkt i `body`. Placera det efter de element det ska hämta.

```html
<p id="resultat"></p>
<script>
  document.querySelector("#resultat").textContent = "Hej JavaScript";
</script>
```

Ett skript inuti `head` kan i stället vänta på `DOMContentLoaded` innan det söker efter element i `body`. Använd ett `script`-element med koden nedan i `head` tillsammans med stycket från föregående exempel.

```html
<script>
  document.addEventListener("DOMContentLoaded", () => {
    document.querySelector("#resultat").textContent = "Hej JavaScript";
  });
</script>
```

### Ändra ett elements innehåll

Skapa filen `script.js` med följande innehåll:

```js
document.querySelectorAll("p")[0].textContent = "Punkt saknades...";
```

`querySelectorAll("p")` hämtar alla `p`-element med en CSS-väljare. Resultatet är en lista där `[0]` är det första elementet. Raden ändrar alltså texten i det första stycket till ”Punkt saknades...”.[^gebtn] `textContent` ändrar elementets text. 📖 [MDN om querySelectorAll](https://developer.mozilla.org/en-US/docs/Web/API/Document/querySelectorAll) och 📖 [textContent](https://developer.mozilla.org/en-US/docs/Web/API/Node/textContent).

Ändra till `[1]` på samma rad. Vad händer, och varför?

Det är vanligt att ge det element du vill påverka ett `id`. Sätt `id="p1"` på det första stycket:

```html
<p id="p1">Lite text i ett stycke</p>
```

Hämta sedan elementet med `#` före namnet, som i CSS:

```js
document.querySelector("#p1").textContent = "Punkt saknades...";
```

Ett `id` får bara förekomma en gång på sidan. `querySelector()` returnerar därför ett enda element och inte en lista. Metoden `document.getElementById("p1")` ger samma resultat.

`innerHTML` tolkar texten som HTML. Använd `textContent` när du bara vill visa text. Om texten kommer från en användare kan `innerHTML` göra det möjligt att föra in skadlig kod.[^xss] 📖 [MDN om innerHTML](https://developer.mozilla.org/en-US/docs/Web/API/Element/innerHTML).

### Ändra ett elements stil

JavaScript kan ändra ett elements stil med egenskapen `style`. Skriv in följande i `script.js` och testa sidan:

```js
document.querySelector("#p1").style.color = "red";
document.querySelector("#p1").style.backgroundColor = "green";
document.querySelector("#p1").style.fontFamily = "Arial, sans-serif";
document.querySelector("h1").style.fontSize = "small";
```

CSS-egenskaper med bindestreck skrivs utan bindestreck och med stor bokstav, till exempel `background-color` som `backgroundColor`. Du slipper hämta elementet flera gånger om du sparar det i en variabel:

```js
const element = document.querySelector("#p1");
element.style.color = "red";
element.style.backgroundColor = "green";
element.style.fontFamily = "Arial, sans-serif";
```

📖 [MDN om style](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/style). Exemplen i avsnittet finns samlade i 💻 [dom-exempel](kod/dom-exempel/index.html).

## Händelselyssnare

Filmen 🎞️ [Praktisk JavaScript 3, Händelselyssnare](https://youtu.be/7TFl8qlUtuE) visar avsnittet i praktiken.

När något sker på sidan, till exempel ett klick, utlöser webbläsaren en **händelse** (*event*). Med en **händelselyssnare** kan du låta en funktion köras när händelsen inträffar. Hittills har du bara använt händelser i form av länkar som visar en ny sida.

### Vanliga händelser

| Händelse | Inträffar när |
| --- | --- |
| `click` | någon klickar på elementet |
| `dblclick` | någon dubbelklickar på elementet |
| `keydown` | en tangent trycks ned |
| `keyup` | en tangent släpps upp |
| `input` | värdet i ett formulärfält ändras |
| `change` | ett ändrat värde bekräftas, till exempel ett nytt val i en lista |
| `submit` | ett formulär skickas |
| `mouseover` | muspekaren förs in över elementet eller över ett barnelement |
| `mouseenter` | muspekaren förs in över elementet |
| `mouseout` | muspekaren lämnar elementet eller går in över ett barnelement |
| `mouseleave` | muspekaren lämnar elementet |
| `load` | sidan eller objektet har laddats klart |

📖 [MDN:s introduktion till händelser](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/Events).

### Reagera på ett klick

Programmet nedan ändrar textfärgen på elementet med `id="p1"` när någon klickar på rubriken. Ge rubriken `id="h1"`.

```js
function click() {
  document.querySelector("#p1").style.color = "blue";
}

document.querySelector("#h1").addEventListener("click", click);
```

`addEventListener()` tar emot händelsens namn och den funktion som ska anropas. Skriv funktionens namn utan parenteser, eftersom funktionen ska anropas först när händelsen inträffar.[^onclick] 📖 [MDN om addEventListener](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget/addEventListener).

### Använd händelseobjektet 🛠️

Webbläsaren skickar ett händelseobjekt till funktionen. `event.currentTarget` är elementet som lyssnaren sitter på. `event.target` är elementet där händelsen började och kan till exempel vara en länk eller en bild inuti det.[^capture] 📖 [MDN om currentTarget](https://developer.mozilla.org/en-US/docs/Web/API/Event/currentTarget).

Prova att lägga till koden i `script.js` från 💻 [DOM-exemplet](kod/dom-exempel/index.html). Rubrikens bakgrund ändras när muspekaren går in över den och återställs när pekaren lämnar hela rubriken.

```js
const rubrik = document.querySelector("#h1");

rubrik.addEventListener("mouseenter", (event) => {
  event.currentTarget.style.backgroundColor = "yellow";
});

rubrik.addEventListener("mouseleave", (event) => {
  event.currentTarget.style.backgroundColor = "";
});
```

### Dynamisk meny

I [momentet om responsiv webbdesign](../04-responsiv-webbdesign/responsiv-webbdesign.md#menyn) byggde du en meny med HTML-attributet `popover`. Här är en avskalad variant med JavaScript, där menyn visas när någon klickar på en knapp och döljs vid nästa klick. Hela exemplet finns i 💻 [dynamisk-meny](kod/dynamisk-meny/index.html).

**index.html**

```html
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>Dynamisk meny</title>
    <link rel="stylesheet" href="css/style.css" />
    <script src="script.js" defer></script>
  </head>
  <body>
    <header>
      <h1>Dynamisk meny</h1>
      <nav aria-label="Huvudmeny">
        <button
          id="topMenuButton"
          type="button"
          aria-label="Meny"
          aria-controls="topMenu"
          aria-expanded="false"
        >
          ☰
        </button>
        <ul id="topMenu">
          <li><a href="#">Hem</a></li>
          <li><a href="#">HTML</a></li>
          <li><a href="#">CSS</a></li>
          <li><a href="#">Responsiv webbdesign</a></li>
          <li><a href="#">Kontakt</a></li>
        </ul>
      </nav>
    </header>
    <main>
      <p>Klicka på knappen för att visa eller dölja menyn.</p>
    </main>
  </body>
</html>
```

**css/style.css**

```css
header nav ul {
  display: none;
  position: absolute;
  margin: 0;
  padding: 0.5rem 1rem;
  background-color: white;
  border: 1px solid gray;
}

header nav ul li {
  list-style-type: none;
}
```

**script.js**

```js
let showMenu = true; // Ska menyn visas vid nästa klick?

const button = document.querySelector("#topMenuButton");
const menu = document.querySelector("#topMenu");

function showHideMenu() {
  if (showMenu) {
    menu.style.display = "block";
  } else {
    menu.style.display = "none";
  }
  button.setAttribute("aria-expanded", showMenu);
  showMenu = !showMenu; // Byter tillstånd
}

button.addEventListener("click", showHideMenu);
```

I CSS-filen är listan dold med `display: none`. Menyknappen är ett `button`-element, eftersom den utför en handling på sidan i stället för att leda till en ny sida.[^knapp]

Överst i skriptet deklareras variabeln `showMenu` med värdet `true`. Den håller reda på om menyn ska visas eller döljas vid nästa klick. Konstanterna `button` och `menu` refererar till knappen och listan. Sista raden registrerar en händelselyssnare som anropar `showHideMenu` när någon klickar på knappen.

I `showHideMenu` kontrollerar `if`-satsen om `showMenu` är `true` eller `false` och visar eller döljer listan därefter. `aria-expanded` berättar för skärmläsare om menyn är öppen. Sist byter `showMenu` värde med `!`, som betyder *inte*. 📖 [MDN om aria-expanded](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-expanded).

### Bildvisare

Filmen 🎞️ [Praktisk JavaScript 3, Bildvisare](https://youtu.be/GZfYuJ4o-n0) visar exemplet i praktiken.

Bildvisaren visar en stor bild. När muspekaren förs över en av de små bilderna under den visas motsvarande bild i stort format. Varje liten bild har samma namn som den stora men slutar på `_thumb.png`, till exempel `sol.png` och `sol_thumb.png`. Hela exemplet med bilder finns i 💻 [bildvisare](kod/bildvisare/index.html).

![Bildvisaren visar en stor bild av en sol över en grön äng. Under den finns två små bilder, en av solen och en av två berg.](../.img/06-javascript/dom-och-javascript-bildvisare.png)

**index.html**

```html
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>Bildvisare</title>
    <link rel="stylesheet" href="css/style.css" />
    <script src="script.js" defer></script>
  </head>
  <body>
    <header>
      <h1>Bildvisare</h1>
    </header>
    <main>
      <div id="imgViewer">
        <img
          src="images/sol.png"
          id="largeImg"
          alt="En sol på en blå himmel ovanför en grön äng"
          width="400"
          height="400"
        />
        <ul id="thumbs">
          <li>
            <img
              src="images/sol_thumb.png"
              alt="En sol på en blå himmel ovanför en grön äng"
              width="100"
              height="100"
            />
          </li>
          <li>
            <img
              src="images/berg_thumb.png"
              alt="Två grå berg, det högra med snö på toppen"
              width="100"
              height="100"
            />
          </li>
        </ul>
      </div>
    </main>
  </body>
</html>
```

**css/style.css**

```css
#largeImg {
  display: block;
  max-width: 100%;
  height: auto;
  border: 2px solid gray;
}

ul#thumbs {
  padding: 0;
}

ul#thumbs li {
  list-style-type: none;
  display: inline-block;
  border: 2px solid gray;
}

ul#thumbs li img {
  display: block; /* Tar bort utrymmet under bilden */
}
```

**script.js**

```js
const largeImg = document.querySelector("#largeImg");
const thumbs = document.querySelectorAll("#thumbs img");

function overImg(e) {
  const thumb = e.target;
  // images/berg_thumb.png blir images/berg.png
  largeImg.src = thumb.getAttribute("src").replace("_thumb.png", ".png");
  largeImg.alt = thumb.alt;
}

for (const thumb of thumbs) {
  thumb.addEventListener("mouseover", overImg);
}
```

Först sparas en referens till den stora bilden i `largeImg`. `querySelectorAll("#thumbs img")` hämtar sedan alla bilder i listan med `id="thumbs"`. Andra bilder på sidan kommer alltså inte med. Loopen `for...of` går igenom bilderna och ger var och en en händelselyssnare för `mouseover`, som anropar `overImg`.[^hover]

Funktionen `overImg` tar emot händelsen i parametern `e`. `e.target` är elementet som utlöste händelsen, alltså den lilla bild som muspekaren är över. `getAttribute("src")` ger sökvägen som den står i HTML-koden, till exempel `images/berg_thumb.png`. `replace()` byter `_thumb.png` mot `.png`, så att sökvägen leder till den stora bilden.[^split] Till sist får den stora bilden den nya sökvägen och den lilla bildens alternativtext. 📖 [MDN om Event.target](https://developer.mozilla.org/en-US/docs/Web/API/Event/target) och 📖 [String.replace](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/replace).

## Formulär och JavaScript

Filmen 🎞️ [Praktisk JavaScript 4, Formulär](https://youtu.be/fVACfq265L4) visar avsnittet i praktiken.

Med formulär kan användaren mata in uppgifter. Att ta emot och behandla uppgifterna på en server ingår inte i kursen. Det tas upp i Webbserverprogrammering 1 och Webbutveckling 2. Som webbutvecklare behöver du ändå kunna skapa formulär med HTML och CSS.

### Formuläret

Ett formulär avgränsas med `<form>` och `</form>`. Inuti formuläret kan du ha olika fält för inmatning. `type="number"` ger ett fält för tal och `type="text"` ett fält för text.

```html
<input type="number" id="x" aria-label="Första talet" />
<input type="number" id="y" aria-label="Andra talet" />
```

Varje fält behöver ett namn som skärmläsare kan läsa upp. Här saknas synliga etiketter, så `aria-label` ger fälten ett namn.[^label] Fält som hör ihop kan grupperas med `fieldset`, som får en rubrik med `legend`. Båda elementen kan utelämnas.

```html
<form id="calcForm">
  <fieldset>
    <legend>Kalkylator</legend>
    <input type="number" id="x" aria-label="Första talet" /> +
    <input type="number" id="y" aria-label="Andra talet" /> =
    <output id="sum" for="x y"></output>
  </fieldset>
</form>
```

Elementet `output` visar resultatet av en beräkning. `for` anger vilka fält resultatet bygger på. 📖 [MDN om output](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/output).

### JavaScript till formuläret 🛠️

Skriptet lyssnar efter händelsen `input` på formuläret. Händelsen inträffar varje gång värdet i något av fälten ändras, så beräkningen görs direkt. Skriptet beräknar summan av de två talen.

**script.js**

```js
function calc() {
  const x = document.querySelector("#x").value;
  const y = document.querySelector("#y").value;
  const sum = x + y;
  document.querySelector("#sum").value = sum;
}

document.querySelector("#calcForm").addEventListener("input", calc);
```

Prova kalkylatorn med talen 2 och 3. Resultatet visar att något är fel, och det rättar du i [uppgift 6](uppgifter.md#uppgift-6-kalkylator-med-felsökning). Exemplet finns i 💻 [kalkylator-formular](kod/kalkylator-formular/index.html).

Bearbetningen av originalet delas under 🌐 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Externa resurser

- 📖 [MDN:s introduktion till JavaScript](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/What_is_JavaScript) förklarar vad JavaScript kan göra på en webbsida.
- 📖 [MDN om webbläsarens utvecklarverktyg](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Tools_and_setup/What_are_browser_developer_tools) visar hur du öppnar konsolen och granskar DOM-trädet.

[^w3c]: DOM standardiserades tidigare av W3C. Sedan 2019 utvecklas DOM och HTML av WHATWG enligt ett avtal med W3C; se 📖 [avtalet mellan W3C och WHATWG](https://www.w3.org/2019/04/WHATWG-W3C-MOU.html).
[^klient]: JavaScript beskrevs tidigare ofta som ett klientskriptspråk, alltså ett språk som bara körs i webbläsaren. I dag körs JavaScript även på servrar, till exempel med Node.js.
[^array]: Äldre exempel skapade också tomma arrayer med `new Array()`. Syntaxen `[]` är kortare.
[^java]: Originalet jämförde funktioner med metoder i Java. I Java hör metoder alltid till en klass. I JavaScript kan en funktion stå för sig själv, och en funktion som hör till ett objekt kallas metod, till exempel `console.log()`.
[^var]: Äldre exempel använde `var`, som har funktionsräckvidd. Variabler deklarerade med `let` och `const` har blockräckvidd. En tilldelning till en odeklarerad variabel ger `ReferenceError` i strikt läge. 📖 [MDN om var](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/var).
[^write]: Originalet skrev ut med `document.write()`. MDN avråder från metoden, eftersom den kan skriva över hela sidan och ge oväntade resultat; se 📖 [MDN om document.write](https://developer.mozilla.org/en-US/docs/Web/API/Document/write). Använd `console.log()` för tester och `textContent` för att visa text på sidan.
[^onload]: Äldre exempel samlade koden i en funktion `init` och använde `window.onload = init` eller `window.addEventListener("load", init)`. Händelsen `load` väntar också på resurser som bilder och stilmallar. Skript med `defer` körs när HTML-dokumentet är inläst. Skript med `type="module"` skjuts också upp, men moduler kan inte läsas in när sidan öppnas direkt som en fil från datorn. 📖 [MDN om moduler](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules).
[^gebtn]: Originalet använde `document.getElementsByTagName("p")[0].innerHTML`. `getElementsByTagName()` fungerar fortfarande men returnerar en levande `HTMLCollection`, som uppdateras när dokumentet ändras. Det är alltså ingen array; se 📖 [MDN om getElementsByTagName](https://developer.mozilla.org/en-US/docs/Web/API/Element/getElementsByTagName).
[^xss]: Angreppet kallas *cross-site scripting* (XSS); se 📖 [MDN om XSS](https://developer.mozilla.org/en-US/docs/Web/Security/Attacks/XSS).
[^onclick]: Originalet skrev `document.getElementById("h1").onclick = click;`. En sådan egenskap kan bara ha en funktion åt gången, medan `addEventListener()` kan registrera flera. Äldre kod sätter också ofta attribut som `onclick="click()"` direkt i HTML. Det blandar HTML och JavaScript och bör undvikas.
[^capture]: I äldre exempel anges ibland `false` som tredje argument till `addEventListener()`. Det betyder att lyssnaren inte anropas i fångstfasen. `false` är standardvärdet. 📖 [MDN om addEventListener](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget/addEventListener).
[^knapp]: Originalet använde en länk med `href="#"` som knapp. En sådan länk går inte att aktivera med mellanslagstangenten och presenteras som en länk för skärmläsare.
[^hover]: Händelsen `mouseover` kräver en mus eller pekskärm. För att bildvisaren även ska gå att använda med tangentbordet kan varje liten bild ligga i ett `button`-element som lyssnar efter `click`; se 📖 [WCAG om tangentbordsåtkomst](https://www.w3.org/WAI/WCAG22/Understanding/keyboard.html).
[^split]: Originalet använde `e.target.src.split("_")[0] + ".png"`. `src` ger hela adressen, och `split("_")` ger fel resultat om adressen innehåller fler understreck, till exempel i ett mappnamn.
[^label]: Ett synligt `label`-element är ofta bättre, eftersom det hjälper alla användare; se 📖 [MDN om label](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/label).
