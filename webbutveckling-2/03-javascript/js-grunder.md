---
titel: Grunder i JavaScript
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
taggar: [javascript, dom, händelser, funktioner, array]
---

# Grunder i JavaScript

_Webbutveckling 2 · Moment 3 · JavaScript · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Momentet börjar med repetition av JavaScript från Webbutveckling 1. Behöver du repetera mer finns det i [planeringen för Webbutveckling 1](https://docs.google.com/document/d/e/2PACX-1vRLJW7HpWTz_s5udj12GiLSgeEBowSaVVRnwsAGxxpaQylvYAtn6U5AnHQ5OowWJ50SsCoYmjGJc1Uo/pub).

Utöver det vi lärde oss i Webbutveckling 1 ska vi kunna:

- skapa dokumentobjekt med JavaScript
- använda anonyma funktioner
- använda arrow-funktioner
- loopa med `for...of`, `forEach` och `map`.

Exempel som du bör testa själv är markerade med 🛠️.

## Dokumentobjektmodellen (DOM)

Filmer:

- [DOM och JavaScript 1, teori](https://youtu.be/4nuiKkSSUn4)
- [DOM och JavaScript 2, teori + exempel 1](https://youtu.be/8c-hbmegwSw)
- [DOM och JavaScript grunder 3, exempel 2](https://youtu.be/_dKXdbX5xHM)
- [DOM och JavaScript grunder 4, exempel 3](https://youtu.be/Wwjssi5-3rA)
- [DOM och JavaScript grunder 5, exempel 4](https://youtu.be/btifa98wKoQ)
- [DOM och JavaScript grunder 6, exempel 5](https://youtu.be/-CJXgfZgN0k)
- [DOM och JavaScript grunder 7, exempel 6](https://youtu.be/pL8FTzOWpfU)

Ett HTML-dokument består av ett antal så kallade dokumentobjekt. Objekten kan beskrivas med en trädstruktur, DOM-trädet.[^dom]

![DOM-trädet för ett dokument med head, title, body, h1 och en tabell med två rader](../.img/03-javascript/js-grunder-dom-trad.png)

Så här ser den förenklade HTML-koden ut som DOM-trädet ovan beskriver:

```html
<html>
  <head>
    <title></title>
  </head>
  <body>
    <h1></h1>
    <table>
      <tr>
        <td></td>
        <td></td>
      </tr>
      <tr>
        <td></td>
        <td></td>
      </tr>
    </table>
  </body>
</html>
```

## Programmera i JavaScript

### Variabler

#### let

Variabler i JavaScript deklareras med nyckelordet `let`. Det går att skapa variabler utan nyckelord, men då blir de globala. Det ska du undvika.[^global]

```js
let x = 5;
y = 3; // Undvik!
```

Tidigare användes bara `var` för att deklarera variabler. Det orsakade många fel, eftersom en variabel som deklareras med `var` gäller i hela funktionen och inte bara i blocket där den deklareras. `let` fungerar mer som man förväntar sig.[^let]

#### const

Om variabelns värde inte ska ändras efter tilldelningen använder du `const` i stället för `let`. Det är vanligt i JavaScript.

```js
const x = 5;
x = 3; // Fel: en konstant kan inte tilldelas ett nytt värde.
```

### Villkor, operatorer och loopar

Villkor, operatorer och loopar fungerar på samma sätt som i PHP och Java.

**if-satsen**

```js
if (x === 5) {
  alert("x är 5");
} else {
  alert("x är inte 5");
}
```

**for-loopen**

```js
for (let i = 0; i < 5; i++) {
  alert("i = " + i);
}
```

**while-loopen**

```js
let i = 0;
while (i < 5) {
  alert("i = " + i);
  i++;
}
```

#### Jämförelseoperatorerna == och ===

Med `===` testar du även att båda sidor har samma datatyp. `0 === "0"` är falskt, men `0 == "0"` är sant. Använd `===` och `!==` om du inte har ett särskilt skäl att låta JavaScript omvandla datatyperna.[^jamforelse]

## Utskrifter med JavaScript

JavaScript kan skriva ut på flera sätt. Här går vi igenom några.

### I konsolen

Konsolen används ofta för att testa utan att webbsidan påverkas. Du ser den i Chromium och Firefox genom att högerklicka på sidan, välja **Inspektera** och sedan fliken **Console** (Konsol).

![Konsolen i Chromium med utskriften Summan = 7](../.img/03-javascript/js-grunder-konsol.png)

```html
<script>
  const sum = 4 + 3;
  console.log("Summan = " + sum);
</script>
```

### Meddelandefönster

Här öppnas ett separat fönster som användaren måste stänga.

```js
alert("Meddelandefönster");
```

### I ett element

Oftast skriver man ut i ett befintligt HTML-element. Då läser man först in elementet (dokumentobjektet) och ändrar sedan dess innehåll.[^document-write]

## Läsa in och ändra dokumentobjekt

### Med unikt id: document.getElementById

Du kan skriva in eller ersätta text i ett HTML-element som har ett unikt `id`.

#### Exempel 🛠️

```html
<body>
  <h1>innerHTML</h1>
  <p id="txtOne">Lite text ...</p>
  <script>
    const element = document.getElementById("txtOne");
    element.innerHTML = "JavaScript skriver ut!";
  </script>
</body>
```

Skriptet ligger sist i `body` eftersom elementet `<p id="txtOne">` måste vara inläst innan koden körs. Senare lägger vi JavaScript-koden i separata filer och löser problemet på ett annat sätt.

#### innerHTML, textContent och innerText

`innerHTML` tolkar texten som HTML, så den kan även innehålla HTML-element. `textContent` och `innerText` skriver bara text. Oftast är de att föredra, eftersom text som kommer från användaren annars kan innehålla skadlig HTML-kod.[^innerhtml]

```js
const element = document.getElementById("txtOne");
element.textContent = "JavaScript skriver ut!"; // Version 1
element.innerText = "JavaScript skriver ut!"; // Version 2
```

### Element av viss typ: document.getElementsByTagName

Lägg märke till plural-s:et i metodens namn.

Eftersom en tagg kan förekomma flera gånger på sidan returnerar metoden alltid en samling av element, även om det bara finns ett element av den valda typen. Samlingen fungerar ungefär som en array: elementen har index från 0, och antalet finns i `length`.[^htmlcollection]

#### Exempel 🛠️

```html
<body>
  <h1>innerHTML</h1>
  <p>Lite text 1</p>
  <p>Lite text 2</p>
  <script>
    const elements = document.getElementsByTagName("p");
    elements[0].textContent = "Första p-elementet";
    elements[1].textContent = "Andra p-elementet";
  </script>
</body>
```

### Andra sätt att hämta element

| Metod                                  | Returnerar                                                                                                    |
| -------------------------------------- | ------------------------------------------------------------------------------------------------------------- |
| `document.getElementsByClassName("x")` | En samling med alla element som har klassen `x`.                                                              |
| `document.getElementsByTagName("x")`   | En samling med alla element av typen `x`, till exempel `h1`, `p`, `section` eller `div`.                      |
| `document.querySelector("x")`          | Det första elementet som matchar CSS-selektorn `x`, till exempel `"p"`, `".klass"`, `"#id"` eller `"main p"`. |
| `document.querySelectorAll("x")`       | En samling med alla element som matchar CSS-selektorn `x`.                                                    |

### Skapa ett nytt element

Med JavaScript kan du skapa helt nya HTML-element. Här lägger vi till ett nytt barnelement (_child_) i ett befintligt element (_parent_).

Vi utgår från en numrerad lista, `ol`, med några listelement, `li`, och lägger till ett nytt `li` sist i listan.

#### Exempel 🛠️

```html
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="UTF-8" />
    <title>Lägg till element</title>
  </head>
  <body>
    <main>
      <h2>Lägg till element</h2>
      <ol id="letterList">
        <li>AAAA</li>
        <li>BBBB</li>
        <li>CCCC</li>
        <li>DDDD</li>
        <li>EEEE</li>
      </ol>
    </main>
    <script>
      const parent = document.querySelector("ol");
      const newChild = document.createElement("li");
      const content = document.createTextNode("FFFF Nytt!"); // Texten till li
      newChild.appendChild(content); // Lägger till texten i li
      parent.appendChild(newChild); // Lägger till li sist i ol
    </script>
  </body>
</html>
```

`document.querySelector("ol")` hämtar den första förekomsten av elementet `ol`. Då slipper vi använda ett id eller hämta elementet på index 0 i en samling.

Här är `ol` förälder (_parent_) till `li`. Man säger att `li` är barn (_child_) till `ol`. På samma sätt blir textnoden `content` ett barn till `li`.

Längre ner i dokumentet fördjupar vi oss i hur man skapar dokumentobjekt. Det kan kännas lite omständligt i JavaScript, och det är något som många front-end-ramverk har förenklat.

### Ändra stilen för ett element

Med JavaScript kan du ändra stilen för HTML-element.

#### Exempel 🛠️

```html
<body>
  <h1>style</h1>
  <p id="textOne">Lite text 1</p>
  <script>
    document.getElementById("textOne").style.color = "red";
    document.getElementById("textOne").style.background = "green";
    document.getElementById("textOne").style.fontFamily = "Arial";
    document.getElementsByTagName("h1")[0].style.fontSize = "small";
  </script>
</body>
```

En CSS-egenskap med bindestreck, som `font-family`, skrivs i JavaScript i camelCase: `fontFamily`.

Det blir enklare om du sparar elementet i en variabel:

```html
<body>
  <h1>style</h1>
  <p id="textOne">Lite text 1</p>
  <script>
    const element = document.getElementById("textOne");
    element.style.color = "red";
    element.style.background = "green";
    element.style.fontFamily = "Arial";
    document.getElementsByTagName("h1")[0].style.fontSize = "small";
  </script>
</body>
```

## Arrayer och loopar

### Array

Arrayer fungerar ungefär som i PHP. En array kan deklareras på olika sätt:

```js
const arrayOne = new Array(); // Skapar en tom array
const arrayTwo = []; // Skapar en tom array (vanligast)
const arrayThree = [1, 2, 3, 4]; // Skapar en array med tal
```

Lägg till värden sist i en array:

```js
arrayTwo.push(1);
arrayTwo.push(2);
arrayTwo.push(3);
```

Skriv ut värdet på en viss position i arrayen:

```js
console.log(arrayTwo[2]); // 3
```

Arrayen deklareras med `const` trots att innehållet ändras. `const` hindrar bara att variabeln tilldelas en ny array, inte att arrayens innehåll ändras.

### Loopar med arrayer

`document.getElementsByTagName` returnerar alltid en samling av HTML-element, eftersom ett element kan förekomma flera gånger på samma sida. Om det bara finns ett element av typen ligger det på index 0, och samlingens längd (`length`) är 1.

### for-loopen

#### Exempel 🛠️

```html
<script>
  const words = ["hello", "-", "world", "!"];
  for (let i = 0; i < words.length; i++) {
    console.log(words[i]);
  }
</script>
```

### for...of-loopen

Om du gillar `foreach` i PHP finns något liknande i JavaScript:

```html
<script>
  const words = ["hello", "-", "world", "!"];
  for (const word of words) {
    console.log(word);
  }
</script>
```

#### Exempel 🛠️

Här kombineras `for...of` med `document.getElementsByTagName`. Koden ändrar textfärgen på alla `p`-element på sidan.

```html
<body>
  <h1>for...of</h1>
  <p>Lite text 1</p>
  <p>Lite text 2</p>
  <p>Lite text 3</p>
  <script>
    const elements = document.getElementsByTagName("p");
    for (const element of elements) {
      element.style.color = "red";
    }
  </script>
</body>
```

### Loopar med forEach och map

Arrayer har metoden `forEach`, som är en kortare variant av for-loopen. Metoden `map` loopar också igenom en array, men skapar en ny array av de värden som funktionen returnerar. Båda tar en funktion som parameter, och funktionen anropas med varje element i arrayen.[^foreach-map]

`map` används mycket i ramverk och bibliotek som React.

#### Exempel med forEach och map 🛠️

Exemplet bygger upp en `ul`-lista med namn som ligger i en array. Funktionerna skrivs som arrow-funktioner, som vi går igenom i avsnittet [Anonyma funktioner och arrow-funktioner](#anonyma-funktioner-och-arrow-funktioner).

**test.html**

```html
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Funktioner i JS</title>
  </head>
  <body>
    <!-- ul där JavaScript lägger till fem namn i li-element -->
    <ul></ul>
    <script>
      const names = ["Henrik", "Eva", "Jan", "Lisa", "René"];

      // ------------ map ------------
      const listItems = names.map((name) => {
        const li = document.createElement("li");
        li.textContent = name;
        return li;
      });

      // ------------ forEach ------------
      const ul = document.querySelector("ul");
      listItems.forEach((li) => ul.appendChild(li));
    </script>
  </body>
</html>
```

Samma exempel med `for...of`:

```html
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Funktioner i JS</title>
  </head>
  <body>
    <!-- ul där JavaScript lägger till fem namn i li-element -->
    <ul></ul>
    <script>
      const names = ["Henrik", "Eva", "Jan", "Lisa", "René"];
      const ul = document.querySelector("ul");

      // ------------ for...of ------------
      for (const name of names) {
        const li = document.createElement("li");
        li.textContent = name;
        ul.appendChild(li);
      }
    </script>
  </body>
</html>
```

## Funktioner

Vi tittar på funktioner för att kunna använda dem i händelsehanteringen.

En funktion är ett kodavsnitt som körs när funktionen anropas. Om funktionen ska returnera ett värde använder du nyckelordet `return`.

```js
function myFunction() {
  // Kod ...
  return 42; // Bara om funktionen ska returnera något
}
```

Funktionen anropas med sitt namn följt av parenteser:

```js
myFunction();
```

### Exempel 🛠️

Funktionen `sum(x, y)` returnerar summan av de två tal som skickas till den. Funktionen ligger i en separat fil.

**calc.js**

```js
function sum(x, y) {
  return x + y;
}
```

HTML-filen läser in `calc.js` i `head`. I `body` anropar ett skript funktionen `sum` med talen 3 och 5. Resultatet sparas i variabeln `result` och skrivs sedan ut på sidan.

**index.html**

```html
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="UTF-8" />
    <title>Kalk</title>
    <script src="calc.js"></script>
    <!-- Läser in js-filen -->
  </head>
  <body>
    <h1>Kalkylator</h1>
    <p id="output"></p>
    <script>
      const result = sum(3, 5);
      document.getElementById("output").textContent = "Summan = " + result;
    </script>
  </body>
</html>
```

## Händelsehantering och inläsning av data

Alla dokumentobjekt (HTML-element) kan utlösa händelser som sedan anropar en JavaScript-funktion. Här är några vanliga händelser. Fler finns i MDN:s [lista över händelser](https://developer.mozilla.org/en-US/docs/Web/API/Element#events).

| Händelse    | Inträffar när                            |
| ----------- | ---------------------------------------- |
| `click`     | man klickar med musen                    |
| `dblclick`  | man dubbelklickar med musen              |
| `keydown`   | en tangent trycks ned                    |
| `keyup`     | en tangent släpps upp                    |
| `input`     | värdet i ett formulärfält ändras         |
| `submit`    | ett formulär ska skickas                 |
| `mouseover` | muspekaren förs in över elementet        |
| `mouseout`  | muspekaren lämnar elementet              |
| `load`      | sidan eller objektet har laddats färdigt |

En händelselyssnare skapas i två steg:

1. Skapa den funktion som ska anropas när händelsen inträffar.
2. Registrera händelsen på rätt element med `addEventListener` och ange funktionen:

   ```js
   element.addEventListener("händelse", funktionensNamn);
   ```

Händelser kan bara registreras på element som redan finns. Om JavaScript-koden ligger i en separat fil som läses in i `head` körs den innan resten av sidan har lästs in. Lös det genom att lägga till attributet `defer` på `script`-elementet. Då väntar webbläsaren med att köra skriptet tills hela HTML-dokumentet är inläst:[^defer]

```html
<script src="script/script.js" defer></script>
```

> [!NOTE]
> I exemplen reagerar även rubriker, stycken och bilder på klick. Det fungerar med mus, men inte med tangentbord. I riktiga projekt bör det man ska klicka på vara en knapp (`button`) eller en länk (`a`).

### Praktiska exempel med händelsehantering

#### Exempel 1 🛠️

Rubriken reagerar på ett klick och byter innehåll.

Skapa först HTML-sidan:

```html
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="UTF-8" />
    <title>JavaScript</title>
    <script src="script/script.js" defer></script>
  </head>
  <body>
    <h2 id="headOne">Klicka på rubriken</h2>
    <p>bla bla ...</p>
  </body>
</html>
```

Skapa sedan JavaScript-filen `script.js` i underkatalogen `script`:

```js
/**
 * Anropas när man klickar på elementet med id="headOne".
 */
function changeText(e) {
  document.getElementById("headOne").textContent = "Nytt innehåll";
  // Alternativ lösning. Bra om flera element delar samma funktion.
  e.currentTarget.textContent = "Nytt innehåll";
}

const heading = document.getElementById("headOne");
heading.addEventListener("click", changeText);
```

Parametern `e` är ett händelseobjekt med information om händelsen. `e.currentTarget` är elementet som händelselyssnaren sitter på.

#### Exempel 2 🛠️

Ett formulär där man skriver in ett tal. När man klickar på knappen beräknas kvadraten på talet och skrivs ut i ett `div`-element.

![Textrutan med talet 12, knappen Kvadrera och resultatet 144](../.img/03-javascript/js-grunder-kvadrera.png)

**HTML-sidan**

```html
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="UTF-8" />
    <title>JavaScript</title>
    <script src="script/script.js" defer></script>
  </head>
  <body>
    <form>
      <input type="text" size="10" id="digit" value="10" aria-label="Tal" />
      <button type="button" id="calc">Kvadrera</button>
    </form>
    <div id="result"></div>
  </body>
</html>
```

Värdet i textrutan hämtas med:

```js
document.getElementById("digit").value;
```

Allt som läses in från en textruta är text, så värdet måste omvandlas till ett tal. Det gör du med funktionen `Number()`:[^number]

```js
let number = Number(document.getElementById("digit").value);
```

Hela JavaScript-filen:

```js
/**
 * Anropas när man klickar på knappen med id="calc".
 */
function calculate() {
  let number = Number(document.getElementById("digit").value);
  number *= number;
  document.getElementById("result").textContent = number;
}

document.getElementById("calc").addEventListener("click", calculate);
```

#### Exempel 3 🛠️

Exemplet visar hur man kontrollerar ett inmatningsfält i ett formulär. Om fältet är felaktigt ifyllt skickas inte formuläret. I stället blir fältets bakgrund röd och ett meddelande visas. Vi kontrollerar bara om fältet för e-post innehåller ett `@`.[^email]

![Formuläret med fältet E-post och knappen Skicka](../.img/03-javascript/js-grunder-epost.png)

![Fältet E-post med röd bakgrund efter en felaktig adress](../.img/03-javascript/js-grunder-epost-fel.png)

**HTML-sidan**

```html
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="UTF-8" />
    <title>JavaScript</title>
    <script src="script/script.js" defer></script>
  </head>
  <body>
    <form id="myForm" method="get" action="nySida.php">
      <label for="mail">E-post:</label>
      <input type="text" size="10" id="mail" name="mail" />
      <button type="submit">Skicka</button>
    </form>
  </body>
</html>
```

Formuläret skickar e-postadressen till `nySida.php`. Om du har tillgång till PHP kan du skapa sidan för att se vad som skickas:

```php
<?php
header("Content-Type: text/plain; charset=utf-8");
echo "Din e-post: " . ($_GET["mail"] ?? "");
```

Nu använder vi parametern `e` i funktionen.

**JavaScript-filen**

```js
/**
 * Anropas när formuläret med id="myForm" ska skickas.
 * Om textfältet med id="mail" inte innehåller @ stannar
 * man kvar på sidan och textfältet får röd bakgrund.
 */
function validate(e) {
  const field = document.getElementById("mail");
  if (!field.value.includes("@")) {
    alert("Felaktig e-post!");
    e.preventDefault(); // Stoppar formuläret, så att vi stannar kvar på sidan
    field.style.background = "red";
  }
}

document.getElementById("myForm").addEventListener("submit", validate);
```

Vill du testa om ett fält är tomt kan du skriva så här i `validate()`:

```js
if (field.value.trim().length === 0) {
  // Fältet är tomt eller innehåller bara blanksteg
}
```

#### Exempel 4 🛠️

Flera element kopplas till samma händelsehanterare. När man klickar på ett av styckena visas stycket text i `div`-elementet, inuti ett `h1`–`h4`-element.

**HTML-filen**

```html
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="UTF-8" />
    <title>JavaScript</title>
    <script src="script/script.js" defer></script>
  </head>
  <body>
    <p id="p1">Text 1</p>
    <p id="p2">Text 2</p>
    <p id="p3">Text 3</p>
    <p id="p4">Text 4</p>
    <div id="display"></div>
  </body>
</html>
```

JavaScript-filen använder lite stränghantering för att välja rubriknivå. Registreringen av händelserna skulle kunna göras bättre med en loop.

**JavaScript-filen**

```js
/**
 * Anropas när man klickar på p-elementen med id="p1" till id="p4".
 */
function display(e) {
  const text = e.currentTarget.textContent;
  const nr = Number(e.currentTarget.id.slice(1)); // "p3" ger 3
  document.getElementById("display").innerHTML =
    "<h" + nr + ">" + text + "</h" + nr + ">";
}

document.getElementById("p1").addEventListener("click", display);
document.getElementById("p2").addEventListener("click", display);
document.getElementById("p3").addEventListener("click", display);
document.getElementById("p4").addEventListener("click", display);
```

Här fungerar `innerHTML` eftersom texten kommer från vår egen sida och vi vill skapa ett rubrikelement.

#### Exempel 5 🛠️

En mycket enkel bildvisare. När man klickar på miniatyrbilden visas en större bild på sidan.

- Döp en valfri bild till `b1.png`. JPG går också bra, men döp den då till `b1.jpg` och ändra i koden.
- Skapa en miniatyr av bilden och döp den till `b1thumb.png`.
- Spara bilderna i underkatalogen `.img`.

**HTML-filen**

```html
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="UTF-8" />
    <title>JavaScript</title>
    <script src="script/script.js" defer></script>
  </head>
  <body>
    <h1>Enkel bildvisare</h1>
    <img id="i1" src=".img/b1thumb.png" alt="Skidåkare" />
    <div><img id="imgView" alt="" /></div>
  </body>
</html>
```

**JavaScript-filen**

```js
// Läser in den stora bilden i förväg, så att den visas direkt
const imageNormal = new Image();
imageNormal.src = ".img/b1.png";

/**
 * Anropas när man klickar på elementet med id="i1".
 */
function changeImg() {
  const view = document.getElementById("imgView");
  view.src = imageNormal.src;
  view.alt = "Skidåkare i stort format";
}

document.getElementById("i1").addEventListener("click", changeImg);
```

#### Exempel 6A 🛠️

Exemplet visar hur man kan expandera och minimera ett textavsnitt, ungefär som på nyhetssajten [Omni](https://omni.se/). När sidan öppnas är artiklarna (`article`) avklippta på höjden, i exemplet till 100 pixlar. När man klickar på den översta artikeln expanderas den så att hela texten visas. När man klickar igen minimeras den.

Det gör vi enklast genom att ändra stilen för artikeln med `id="a_1"`, så att `height` växlar mellan `100px` och `auto`.

Vi gör det bara i den första artikeln. Exempel 6B visar hur det fungerar för alla artiklar.

**HTML-filen**

```html
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="UTF-8" />
    <title>Nyhetsflöde</title>
    <script src="js/script.js" defer></script>
  </head>
  <body>
    <main>
      <h1>Mer eller mindre text</h1>
      <article
        id="a_1"
        style="border: 1px solid black; height: 100px; overflow: hidden; width: 650px; margin: 5px"
      >
        <h3 style="margin: 0">Lorem ipsum</h3>
        <p>
          Lorem ipsum dolor sit amet, consectetur adipiscing elit. Cras et
          luctus augue. Mauris facilisis dui non velit aliquet pretium. Aliquam
          ornare enim eget libero fringilla consectetur. In hac habitasse platea
          dictumst. Morbi nibh orci, condimentum in nibh id, tincidunt imperdiet
          metus.
        </p>
        <p>
          Suspendisse vulputate vitae erat dapibus posuere. Mauris facilisis dui
          non velit aliquet pretium. Aliquam ornare enim eget libero fringilla
          consectetur.
        </p>
      </article>
      <article
        style="border: 1px solid black; height: 100px; overflow: hidden; width: 650px; margin: 5px"
      >
        <h3 style="margin: 0">Suspendisse vulputate</h3>
        <p>
          Suspendisse vulputate vitae erat dapibus posuere. Lorem ipsum dolor
          sit amet, consectetur adipiscing elit. Cras et luctus augue. Mauris
          facilisis dui non velit aliquet pretium. Aliquam ornare enim eget
          libero fringilla consectetur. In hac habitasse platea dictumst. Morbi
          nibh orci, condimentum in nibh id, tincidunt imperdiet metus.
        </p>
        <p>
          Suspendisse vulputate vitae erat dapibus posuere. Mauris facilisis dui
          non velit aliquet pretium. Aliquam ornare enim eget libero fringilla
          consectetur.
        </p>
      </article>
      <article
        style="border: 1px solid black; height: 100px; overflow: hidden; width: 650px; margin: 5px"
      >
        <h3 style="margin: 0">Mauris facilisis</h3>
        <p>
          Mauris facilisis dui non velit aliquet pretium. Suspendisse vulputate
          vitae erat dapibus posuere. Lorem ipsum dolor sit amet, consectetur
          adipiscing elit. Cras et luctus augue. Mauris facilisis dui non velit
          aliquet pretium. Aliquam ornare enim eget libero fringilla
          consectetur. In hac habitasse platea dictumst. Morbi nibh orci,
          condimentum in nibh id, tincidunt imperdiet metus.
        </p>
        <p>
          Suspendisse vulputate vitae erat dapibus posuere. Mauris facilisis dui
          non velit aliquet pretium. Aliquam ornare enim eget libero fringilla
          consectetur.
        </p>
      </article>
    </main>
  </body>
</html>
```

**JavaScript-filen**

```js
function expandCollapse(e) {
  /**
   * currentTarget är elementet som händelselyssnaren sitter på.
   * target är elementet som man faktiskt klickade på.
   * Prova att byta currentTarget mot target.
   */
  const article = e.currentTarget;
  if (article.style.height === "100px") {
    article.style.height = "auto";
  } else {
    article.style.height = "100px";
  }
}

document.getElementById("a_1").addEventListener("click", expandCollapse);
```

#### Exempel 6B 🛠️

Nu ska alla artiklar fungera på samma sätt. Det blir ohållbart att använda ett id för varje artikel. I stället läser vi in alla `article`-element och ger dem samma händelselyssnare.

Ersätt den sista raden i JavaScript-filen med:

```js
// getElementsByTagName returnerar alltid en samling.
const articles = document.getElementsByTagName("article");

// Ger alla artiklar samma händelselyssnare.
for (const article of articles) {
  article.addEventListener("click", expandCollapse);
}
```

#### Exempel 6C 🛠️

Nu står CSS-reglerna för artiklarna i varje tagg, vilket känns fel eftersom alla har samma regler. Flytta reglerna till en separat stilmall, till exempel:

```css
article {
  border: 1px solid black;
  height: 100px;
  overflow: hidden;
  width: 650px;
  margin: 5px;
}
```

Testa! Du upptäcker att du måste klicka två gånger innan en artikel expanderas första gången. Det beror på att `article.style` bara innehåller stilen i elementets `style`-attribut, inte reglerna i stilmallen.

Lös det med funktionen `getComputedStyle()`, som returnerar den stil som faktiskt gäller för elementet:

```js
function expandCollapse(e) {
  const article = e.currentTarget;
  // Tar reda på vilka CSS-regler som gäller för elementet
  const elementStyle = getComputedStyle(article);
  if (elementStyle.height === "100px") {
    article.style.height = "auto";
  } else {
    article.style.height = "100px";
  }
}
```

## Skapa HTML-element dynamiskt med JavaScript

Film: [Dynamiska dokumentobjekt med JavaScript](https://youtu.be/qu3SCeSV6oI)

Rubriken skulle även kunna vara ”Skapa _dokumentobjekt_ dynamiskt med JavaScript”, vilket tydligare visar kopplingen till DOM.

_Dynamiskt_ innebär att HTML-elementen skapas när JavaScript-koden körs. Sidan uppdateras alltså med nytt innehåll och nya HTML-element (dokumentobjekt).

### Exempel 1 🛠️

Vi ska skapa tre nya `p`-element i `main`. Bilden visar sidans DOM-träd. De streckade `p`-elementen är de som ska skapas.

![DOM-trädet med header, main och footer, där main får tre nya p-element runt h2](../.img/03-javascript/js-grunder-dom-main.png)

`main` blir förälder (_parent_) till de tre `p`-elementen, som blir dess barn (_children_). Vi lägger två `p`-element sist i `main` och ett först.

Så här gör vi, i pseudokod:

1. Läs in `main`-elementet i variabeln `parent`.
2. Skapa tre `p`-element (`document.createElement`).
3. Lägg till innehåll i `p`-elementen (`textContent`, `innerText` eller `createTextNode`).
4. Lägg till `p`-elementen i `main` (`appendChild` och `prepend`).

**HTML**

```html
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="UTF-8" />
    <title>DOM</title>
    <script src="createDOM.js" defer></script>
  </head>
  <body>
    <header>
      <h1>Dynamisk DOM med JavaScript</h1>
    </header>
    <main>
      <h2>DOM med JavaScript</h2>
    </main>
    <footer></footer>
  </body>
</html>
```

**createDOM.js**

```js
function createDOM() {
  const parent = document.querySelector("main");

  // Skapar tre p-element
  const p1 = document.createElement("p");
  const p2 = document.createElement("p");
  const p3 = document.createElement("p");

  // Innehåll, version 1
  p1.innerText = "Henrik";
  // Innehåll, version 2
  p2.textContent = "Bygren";
  // Innehåll, version 3
  const textNode = document.createTextNode("Lisa");
  p3.appendChild(textNode);

  // Lägger till p-elementen i main
  parent.appendChild(p1); // sist
  parent.appendChild(p2); // sist
  parent.prepend(p3); // först
}

createDOM();
```

När skriptet har körts innehåller `main`:

```html
<main>
  <p>Lisa</p>
  <h2>DOM med JavaScript</h2>
  <p>Henrik</p>
  <p>Bygren</p>
</main>
```

### Exempel 2 🛠️

Nu skapar vi en tabell med två rader och tre kolumner i `main`. Tabellen ska se ut så här:

![En tabell med bokstäverna A, B och C på första raden och D, E och F på andra](../.img/03-javascript/js-grunder-tabell.png)

Så här ser DOM-trädet ut från `main`. De streckade elementen ska skapas:

![DOM-trädet från main med h1 och en table med två tr som har tre td vardera](../.img/03-javascript/js-grunder-dom-tabell.png)

Först skapar vi en `table` som barn till `main`. `table` blir förälder till två barn, `tr`, som i sin tur får tre barn vardera, `td`.

Kortfattat gör vi så här:

1. Skapa ett nytt element, `table`.
2. Skapa ett nytt element, `tr`.
3. Skapa tre nya element, `td`.
4. Lägg till de tre `td` i `tr`.
5. Lägg till `tr` i `table`.
6. Upprepa steg 2–5 en gång till.
7. Lägg till `table` i `main`.

**HTML**

```html
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="UTF-8" />
    <title>Tabell med JS</title>
    <script src="createTable.js" defer></script>
    <style>
      table {
        border-collapse: collapse;
      }

      td {
        border: 1px solid black;
      }
    </style>
  </head>
  <body>
    <main>
      <h1>Tabell med JavaScript</h1>
    </main>
  </body>
</html>
```

**createTable.js, version 1**

En bättre version följer nedan.

```js
function createTable() {
  const main = document.querySelector("main");
  const table = document.createElement("table");

  // Rad 1
  let tr = document.createElement("tr");
  let td1 = document.createElement("td");
  td1.textContent = "A";
  let td2 = document.createElement("td");
  td2.textContent = "B";
  let td3 = document.createElement("td");
  td3.textContent = "C";
  tr.appendChild(td1);
  tr.appendChild(td2);
  tr.appendChild(td3);
  table.appendChild(tr);

  // Rad 2
  tr = document.createElement("tr");
  td1 = document.createElement("td");
  td1.textContent = "D";
  td2 = document.createElement("td");
  td2.textContent = "E";
  td3 = document.createElement("td");
  td3.textContent = "F";
  tr.appendChild(td1);
  tr.appendChild(td2);
  tr.appendChild(td3);
  table.appendChild(tr);

  // table till main
  main.appendChild(table);
}

createTable();
```

**createTable.js, version 2**

En bättre version med loopar:

```js
function createTable() {
  const main = document.querySelector("main");
  const table = document.createElement("table");
  const content = ["A", "B", "C", "D", "E", "F"];
  let i = 0;

  for (let row = 0; row < 2; row++) {
    const tr = document.createElement("tr");
    for (let cell = 0; cell < 3; cell++) {
      const td = document.createElement("td");
      td.textContent = content[i];
      tr.appendChild(td);
      i++;
    }
    table.appendChild(tr);
  }

  main.appendChild(table);
}

createTable();
```

## Mer om funktioner i JavaScript

Film: [Anonyma- och arrowfunktioner](https://youtu.be/0dW2bfmRoR4)

### Olika sätt att skriva funktioner

Funktioner kan skapas på flera sätt i JavaScript. Här är fyra funktioner som gör samma sak men är skrivna på olika sätt. Resultatet skrivs ut i konsolen.

```js
// Traditionell funktion
function add1(t1, t2) {
  const sum = t1 + t2;
  return sum;
}

// Variabel som refererar till en anonym funktion
const add2 = function (t1, t2) {
  const sum = t1 + t2;
  return sum;
};

// Variabel som refererar till en arrow-funktion
const add3 = (t1, t2) => {
  const sum = t1 + t2;
  return sum;
};

// Kortare variant när funktionen bara returnerar ett uttryck.
// Då behövs varken {} eller return.
const add4 = (t1, t2) => t1 + t2;

const sum1 = add1(3, 4);
const sum2 = add2(2, 3);
const sum3 = add3(1, 1);
const sum4 = add4(4, 5);
console.log(sum1 + ", " + sum2 + ", " + sum3 + ", " + sum4); // 7, 5, 2, 9
```

En funktion som är kopplad till en händelse kan skrivas på samma sätt. Här är ett praktiskt exempel.

**script.js**

```js
/** Så här har vi skapat funktioner hittills */
function clickP1(e) {
  e.currentTarget.textContent = "Test 1";
}

/** NY! En variabel tilldelas en anonym funktion */
const clickP2 = function (e) {
  e.currentTarget.textContent = "Test 2";
};

/** NY! En variabel tilldelas en arrow-funktion */
const clickP3 = (e) => {
  e.currentTarget.textContent = "Test 3";
};

document.getElementById("p1").addEventListener("click", clickP1);
document.getElementById("p2").addEventListener("click", clickP2);
document.getElementById("p3").addEventListener("click", clickP3);

/** NY! Vanligt bland JavaScript-programmerare: en anonym funktion */
document.getElementById("p4").addEventListener("click", function (e) {
  e.currentTarget.textContent = "Test 4";
});

/** NY! Vanligt bland JavaScript-programmerare: en anonym arrow-funktion */
document.getElementById("p5").addEventListener("click", (e) => {
  e.currentTarget.textContent = "Test 5";
});
```

Funktionerna `clickP2` och `clickP3` måste deklareras innan de används. En vanlig funktionsdeklaration, som `clickP1`, kan däremot anropas var som helst i filen.[^hoisting]

**test.html**

```html
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>JS-funktioner</title>
    <script src="script.js" defer></script>
  </head>
  <body>
    <p id="p1">Klicka här!</p>
    <p id="p2">Klicka här!</p>
    <p id="p3">Klicka här!</p>
    <p id="p4">Klicka här!</p>
    <p id="p5">Klicka här!</p>
  </body>
</html>
```

### Anonyma funktioner och arrow-funktioner

En anonym funktion är en funktion utan namn som skrivs där den ska användas.

När du skapar en händelselyssnare kopplar du en funktion som ska köras när händelsen inträffar. Hittills har vi angett namnet på en funktion:

```html
<p id="p1">Klicka här!</p>
<script>
  document.getElementById("p1").addEventListener("click", clickP);

  function clickP(e) {
    e.currentTarget.textContent = "Test";
  }
</script>
```

Det är vanligt att i stället skriva en anonym funktion direkt i anropet. Fördelen är att koden hör ihop med just den händelselyssnaren.

```html
<p id="p1">Klicka här!</p>
<script>
  document.getElementById("p1").addEventListener("click", function (e) {
    e.currentTarget.textContent = "Test";
  });
</script>
```

Med en _arrow-funktion_ blir koden ännu kortare:

```html
<p id="p1">Klicka här!</p>
<script>
  document.getElementById("p1").addEventListener("click", (e) => {
    e.currentTarget.textContent = "Test";
  });
</script>
```

Om arrow-funktionen har exakt **en** parameter behövs inga parenteser: `e => { }` i stället för `(e) => { }`. Har den flera parametrar eller inga alls krävs parenteser.[^arrow]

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

- [Fördjupning i JavaScript](js-fordjupning.md): Variabler, funktioner och loopar i sammandrag samt asynkrona funktioner med `async` och `await` och moduler med `import` och `export`.
- [JavaScript och API](https://docs.google.com/document/d/1EVsSkZIowF5_T2PBduB0D9ndsEmvBg2bnTgP-qXI-rA/edit?usp=sharing): Hur JavaScript hämtar och visar data från API:er.
- [Uppgifter att redovisa](https://docs.google.com/document/d/1UpEI155W1vLpgj5NJ5kb9sVVYBR2cXtdqmnDqQMPKQ4/edit?usp=sharing): Momentets uppgifter i JavaScript.

### Externa resurser

- [JavaScript på MDN](https://developer.mozilla.org/en-US/docs/Web/JavaScript): Mozillas guider och referens för JavaScript.
- [Introduktion till DOM](https://developer.mozilla.org/en-US/docs/Web/API/Document_Object_Model/Introduction): MDN:s förklaring av dokumentobjektmodellen.

[^dom]: MDN, [Introduction to the DOM](https://developer.mozilla.org/en-US/docs/Web/API/Document_Object_Model/Introduction).

[^global]: I _strict mode_, som gäller automatiskt i bland annat JavaScript-moduler, blir det i stället ett fel. Se MDN, [Strict mode](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Strict_mode).

[^let]: MDN, [let](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/let). Tidigare länkade materialet till W3Schools.

[^jamforelse]: MDN, [Equality comparisons and sameness](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Equality_comparisons_and_sameness).

[^document-write]: Tidigare visade materialet även `document.write()`, som skriver ut där skriptet står. Metoden avråds från eftersom den kan skriva över hela sidan och bryter mot hur moderna sidor laddas. Se MDN, [Document: write()](https://developer.mozilla.org/en-US/docs/Web/API/Document/write).

[^innerhtml]: MDN, [Element: innerHTML](https://developer.mozilla.org/en-US/docs/Web/API/Element/innerHTML#security_considerations). `innerText` tar hänsyn till CSS och visar bara synlig text, medan `textContent` ger all text. Se MDN, [Node: textContent](https://developer.mozilla.org/en-US/docs/Web/API/Node/textContent#differences_from_innertext).

[^htmlcollection]: Samlingen är en `HTMLCollection` och inte en riktig array. Den går att loopa igenom med `for` och `for...of`, men saknar array-metoder som `forEach` och `map`. `querySelectorAll` returnerar i stället en `NodeList`, som har `forEach`. Se MDN, [HTMLCollection](https://developer.mozilla.org/en-US/docs/Web/API/HTMLCollection) och [NodeList](https://developer.mozilla.org/en-US/docs/Web/API/NodeList).

[^foreach-map]: MDN, [Array.prototype.forEach()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/forEach) och [Array.prototype.map()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/map). Tidigare samlade exemplet listelementen i ett `DocumentFragment` innan de lades till i listan. Det behövs inte för några få element.

[^defer]: MDN, [The script element: defer](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/script#defer). Filmerna och tidigare versioner av materialet registrerar i stället händelserna i en funktion, `init()`, som anropas med `window.addEventListener("load", init)`. Det fungerar fortfarande, men `load` väntar även på att alla bilder har laddats.

[^number]: Tidigare användes `parseInt()`, som bara ger heltal och ignorerar text efter talet, så att `"12abc"` blir 12. `Number()` ger `NaN` (_not a number_) om texten inte är ett tal. Se MDN, [Number() constructor](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/Number).

[^email]: HTML har inbyggd kontroll av e-postadresser med `<input type="email">`, och med attributet `required` får fältet inte vara tomt. Här använder vi `type="text"` för att öva på JavaScript. Se MDN, [input type="email"](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/email).

[^hoisting]: Funktionsdeklarationer lyfts upp (_hoisting_) och finns i hela filen, men variabler som deklareras med `const` och `let` går inte att använda före deklarationen. Se MDN, [Hoisting](https://developer.mozilla.org/en-US/docs/Glossary/Hoisting).

[^arrow]: MDN, [Arrow function expressions](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Functions/Arrow_functions). Prettier och många kodstandarder skriver ändå alltid parenteser, `(e) => { }`, vilket exemplen här också gör.
