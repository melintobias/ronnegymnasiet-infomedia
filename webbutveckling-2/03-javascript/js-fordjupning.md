---
titel: Fördjupning i JavaScript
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
taggar: [javascript, dom, async, fetch, moduler]
licens: CC-BY-NC-SA-4.0
---

# Fördjupning i JavaScript

_Webbutveckling 2 · Moment 3 · DOM, API och JavaScript · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Utöver det vi lärde oss i Webbutveckling 1 ska vi kunna:

- skapa dokumentobjekt med JavaScript
- använda anonyma funktioner och arrow-funktioner
- använda asynkrona funktioner (_promise_) med `async` och `await` för att hämta data med `fetch`
- använda JSON
- loopa med `for...of`, `forEach` och `map`
- exportera och importera moduler.

Flera av avsnitten förklaras utförligare i [Grunder i JavaScript](js-grunder.md). Exempel som du bör testa själv är markerade med 🛠️.

## Deklarera variabler

Regel: Använd `const` i första hand, `let` i andra hand och aldrig `var`.

**const** deklarerar en variabel som inte kan tilldelas ett nytt värde efter den första tilldelningen. Värdet som variabeln pekar på kan ändå ändras. Innehållet i ett objekt eller en array som deklarerats med `const` kan till exempel ändras, men variabeln kan inte peka på ett nytt objekt eller en ny array.

**let** tillåter att variabeln tilldelas nya värden efter deklarationen. Använd bara `let` när variabeln ska kunna få ett nytt värde eller peka på ett nytt objekt eller en ny array.

```js
const parent = document.querySelector("ol"); // Bäst, om parent inte ska ändras
let list = document.querySelector("ol"); // Om list ska kunna tilldelas igen
var old = document.querySelector("ol"); // Undvik
```

Variabeln med `var` gäller i hela funktionen och inte bara i blocket där den deklareras, vilket lätt orsakar fel.[^var]

## Skapa dokumentobjekt med JavaScript

### Läsa in dokumentobjekt

Ett nytt dokumentobjekt måste placeras inuti ett annat dokumentobjekt, föräldern (_parent_). Det nya objektet kallas då barn (_child_) till det objekt det placeras i.

Det här är metoder för att läsa in dokumentobjekt från en webbsida. Nästan alltid läser man in ett enskilt objekt, med någon av de två första.

| Metod                                  | Returnerar                                                                                                    |
| -------------------------------------- | ------------------------------------------------------------------------------------------------------------- |
| `document.getElementById("x")`         | Elementet med `id="x"`.                                                                                       |
| `document.querySelector("x")`          | Det första elementet som matchar CSS-selektorn `x`, till exempel `"p"`, `".klass"`, `"#id"` eller `"main p"`. |
| `document.getElementsByClassName("x")` | En samling med alla element som har klassen `x`.[^samling]                                                    |
| `document.getElementsByTagName("x")`   | En samling med alla element av typen `x`, till exempel `h1`, `p`, `section` eller `div`.                      |

### Skapa ett nytt element

Med JavaScript kan du skapa helt nya HTML-element. Här lägger vi till ett nytt barnelement i ett befintligt element.

Vi utgår från en numrerad lista, `ol`, med några listelement, `li`, och lägger till ett nytt `li` sist i listan. Skriptet ligger sist i `body`, så att listan är inläst när koden körs.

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

`document.querySelector("ol")` hämtar den första förekomsten av elementet `ol`. Då slipper vi ge listan ett id och använda `document.getElementById("letterList")`.

Här är `ol` förälder till `li`. Man säger att `li` är barn till `ol`. På samma sätt blir textnoden `content` ett barn till `li`.

### Praktiska exempel med DOM och JavaScript

I exemplen läses JavaScript-filen in i `head` med attributet `defer`. Då körs skriptet först när hela HTML-dokumentet är inläst.[^defer]

#### Exempel 1 🛠️

Vi ska skapa tre nya `p`-element i `main`. I DOM-trädet har de nya `p`-elementen prickad kant.

```mermaid
flowchart TD
    html --- head
    html --- body
    body --- header
    body --- main
    body --- footer
    header --- h1
    main --- p1[p]
    main --- h2
    main --- p2[p]
    main --- p3[p]
    classDef prickad stroke-dasharray:2 2
    class p1,p2,p3 prickad
```

`main` blir förälder till de tre `p`-elementen, som blir dess barn. Vi lägger två `p`-element sist i `main` och ett först.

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
    <script src="js/createDOM.js" defer></script>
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
  p1.innerText = "Henrik med JS";
  // Innehåll, version 2
  p2.textContent = "Bygren med JS";
  // Innehåll, version 3
  const textNode = document.createTextNode("Lisa med JS");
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
  <p>Lisa med JS</p>
  <h2>DOM med JavaScript</h2>
  <p>Henrik med JS</p>
  <p>Bygren med JS</p>
</main>
```

#### Exempel 2 🛠️

Nu skapar vi en tabell med två rader och tre kolumner i `main`. Tabellen ska se ut så här:

![En tabell med bokstäverna A, B och C på första raden och D, E och F på andra](../.img/03-javascript/js-grunder-tabell.png)

I DOM-trädet nedan har de nya elementen streckad eller prickad kant.

```mermaid
flowchart TD
    main --- h1
    main --- table
    table --- tr1[tr]
    table --- tr2[tr]
    tr1 --- td1[td]
    tr1 --- td2[td]
    tr1 --- td3[td]
    tr2 --- td4[td]
    tr2 --- td5[td]
    tr2 --- td6[td]
    classDef streckad stroke-dasharray:6 4
    classDef prickad stroke-dasharray:2 2
    class table,tr1,tr2 streckad
    class td1,td2,td3,td4,td5,td6 prickad
```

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
    <!-- Testa även med createTable2.js -->
    <script src="js/createTable.js" defer></script>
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
  let tr = document.createElement("tr"); // let eftersom tr tilldelas igen nedan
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

**createTable2.js, version 2**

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

## Funktioner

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

Funktionerna `clickP2` och `clickP3` måste deklareras innan de används. En vanlig funktionsdeklaration, som `clickP1`, kan däremot anropas var som helst i filen.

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
  const p1 = document.getElementById("p1");
  p1.addEventListener("click", function (e) {
    e.currentTarget.textContent = "Test";
  });
</script>
```

Med en _arrow-funktion_ blir koden ännu kortare:

```html
<p id="p1">Klicka här!</p>
<script>
  const p1 = document.getElementById("p1");
  p1.addEventListener("click", (e) => {
    e.currentTarget.textContent = "Test";
  });
</script>
```

Om arrow-funktionen har exakt **en** parameter behövs inga parenteser: `e => { }` i stället för `(e) => { }`. Har den flera parametrar eller inga alls krävs parenteser.

Består funktionen av en enda sats kan även klammerparenteserna utelämnas:

```html
<p id="p1">Klicka här!</p>
<script>
  const p1 = document.getElementById("p1");
  p1.addEventListener("click", (e) => (e.currentTarget.textContent = "Test"));
</script>
```

Utan klammerparenteser returnerar arrow-funktionen värdet av uttrycket. När uttrycket är en tilldelning skrivs det därför ofta inom parenteser för att visa att tilldelningen är avsiktlig.[^arrow]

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

### Loopar med arrayer

`document.getElementsByTagName` returnerar alltid en samling av HTML-element, eftersom ett element kan förekomma flera gånger på samma sida. Om det bara finns ett element av typen ligger det på index 0, och samlingens längd (`length`) är 1.

#### for-loopen 🛠️

```html
<script>
  const words = ["hello", "-", "world", "!"];
  for (let i = 0; i < words.length; i++) {
    console.log(words[i]);
  }
</script>
```

#### for...of-loopen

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

Arrayer har metoden `forEach`, som är en kortare variant av for-loopen. Metoden `map` loopar också igenom en array, men skapar en ny array av de värden som funktionen returnerar. Båda tar en funktion som parameter, och funktionen anropas med varje element i arrayen.

`map` används mycket i ramverk och bibliotek som React.

#### Exempel med forEach och map 🛠️

Exemplet bygger upp en `ul`-lista med namn som ligger i en array.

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

## Asynkrona funktioner

### Synkront och asynkront

Vid ett **synkront** anrop stannar programmet och väntar på resultatet. Det kan ta tid, och under tiden kan applikationen upplevas som att den har hängt sig. Det kallas _blocking_.

Vid ett **asynkront** anrop fortsätter programmet att köra annan kod medan det väntar. När resultatet kommer tas det om hand, och programmet upplevs inte som att det hänger sig. Det kallas _non-blocking_.

I det synkrona flödet väntar programmet efter anropet i steg 3 tills steg 4–7 är klara. I det asynkrona flödet fortsätter programmet med steg 8 och 9 och tar emot resultatet i steg 10.

```mermaid
flowchart TB
    synkront["`**Synkront**`"] ~~~ s1
    asynkront["`**Asynkront**`"] ~~~ y1
    s1[1] --- s2[2] --- s3[3 Anrop]
    s3 == Väntar === s8[8]
    s8 --- s9[9] --- s10[10]
    s3 --> a4[4]
    a4 --- a5[5] --- a6[6] --- a7[7]
    a7 --> s8
    y1[1] --- y2[2] --- y3[3 Anrop]
    y3 --> a4
    y3 -- Fortsätter --> y8[8]
    y8 --- y9[9] --- y10[10]
    a7 --> y10
    classDef rubrik fill:none,stroke:none
    classDef synk fill:#cfe2f3,color:#000
    classDef asynk fill:#d9ead3,color:#000
    classDef anrop fill:#eeeeee,color:#000
    class synkront,asynkront rubrik
    class s1,s2,s3,s8,s9,s10 synk
    class y1,y2,y3,y8,y9,y10 asynk
    class a4,a5,a6,a7 anrop
```

### Promise

Ett **promise** är ett objekt som representerar resultatet av en asynkron operation som ännu inte är klar. Ett promise uppfylls antingen med ett resultat eller avvisas med ett fel (_error_).[^promise]

### async och await

JavaScript har den inbyggda funktionen `fetch`, som hämtar data från till exempel ett API. `fetch` är asynkron och returnerar ett promise. Det arbetar vi med i [JavaScript och API](js-api.md).

Med `await` väntar den aktuella funktionen på resultatet innan den fortsätter. Under tiden kan resten av sidan fortsätta fungera. Använd `await` i en `async`-funktion eller på toppnivån i en JavaScript-modul.[^await]

```js
async function fetchCustomers() {
  const url = "https://data.egyweb.se/api/company/readCustomer.php";
  const response = await fetch(url);
}

fetchCustomers(); // Anropar API:et
```

`fetch` ger dock inte själva datan direkt, utan ett svar (_response_). Datan läses ut med ett nytt asynkront anrop, `response.json()`, som också returnerar ett promise:

```js
async function fetchCustomers() {
  const url = "https://data.egyweb.se/api/company/readCustomer.php";
  const response = await fetch(url);
  if (!response.ok) throw new Error(`HTTP ${response.status}`);
  const customers = await response.json();
  for (const customer of customers) {
    console.log(customer.name);
  }
}

fetchCustomers().catch((error) => console.error("Kunde inte läsa kunderna.", error));
```

Resultatet skrivs ut i webbläsarens konsol (högerklicka, välj **Inspektera** och sedan **Console**).[^fel]

Varför vi skriver `console.log(customer.name)` går vi igenom i [JavaScript och API](js-api.md).

## Moduler, export och import

I JavaScript delar man upp koden i filer med hjälp av **moduler**. En modul är en JavaScript-fil som exporterar variabler och funktioner med `export`. Andra filer importerar dem med `import`.[^moduler]

Det finns två sorters export: namngiven export och standardexport. En modul kan ha flera namngivna exporter men bara en standardexport.

### Namngiven export och import

**data.js**

```js
export const data = [3, 4, 5, 6];

export function max(arr) {
  let max = arr[0];
  for (let i = 1; i < arr.length; i++) {
    if (max < arr[i]) {
      max = arr[i];
    }
  }
  return max;
}
```

Importera variabeln och funktionen ovan från en fil i samma katalog:

```js
import { data, max } from "./data.js";
```

Namnen måste vara desamma i båda filerna.[^max]

### Standardexport och import

En standardexport skrivs med nyckelordet `default` efter `export`.

**data.js**

```js
export default function max(arr) {
  let max = arr[0];
  for (let i = 1; i < arr.length; i++) {
    if (max < arr[i]) {
      max = arr[i];
    }
  }
  return max;
}
```

Funktionen som exporteras kan vara anonym:

```js
export default function (arr) {
  // ...
}
```

Vid importen väljer du själv vilket namn funktionen ska få, och namnet skrivs utan klammerparenteser:

```js
import maximum from "./data.js";
```

### Moduler i HTML

För att kunna använda `import` måste `script`-elementet ha attributet `type="module"`:

```html
<script type="module">
  import { data, max } from "./js/data.js";

  for (const nr of data) {
    console.log(nr);
  }
  console.log("Max: " + max(data));
</script>
```

Moduler fungerar inte när du öppnar HTML-filen direkt från datorn (`file://`). Sidan måste visas via en webbserver, till exempel tillägget Live Server i VS Code eller `npx serve`.[^webbserver] Moduler körs också automatiskt först när HTML-dokumentet är inläst, precis som skript med `defer`.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Externa resurser

- 📖 [Using promises](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Using_promises): MDN:s guide till promise, `async` och `await`.
- 📖 [JavaScript modules](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules): MDN:s guide till moduler med `import` och `export`.

[^var]: MDN, 📖 [var](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/var) och 📖 [let](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/let).

[^samling]: Samlingen är en `HTMLCollection` och inte en riktig array. Se [Grunder i JavaScript](js-grunder.md#element-av-viss-typ-documentgetelementsbytagname).

[^defer]: MDN, 📖 [The script element: defer](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/script#defer). Tidigare anropades koden i stället från en funktion, `init()`, med `window.addEventListener("load", init)`.

[^arrow]: MDN, 📖 [Arrow function expressions](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Functions/Arrow_functions). Tidigare skrev exemplet `e => e.currentTarget.innerText = "Test"`, vilket fungerar men lätt kan förväxlas med en jämförelse.

[^promise]: MDN, 📖 [Promise](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise). Tidigare beskrev materialet `Promise` som en klass vars instans utför den asynkrona operationen. Själva operationen, till exempel en nätverksförfrågan, utförs av webbläsaren. Ett promise håller bara reda på resultatet.

[^await]: 📖 [ECMAScript-standarden om moduler](https://tc39.es/ecma262/#sec-module-semantics).

[^fel]: `fetch()` kan uppfylla sitt promise även vid HTTP-fel. `response.ok` skiljer lyckade HTTP-svar från sådana fel. Det avslutande `catch` hanterar även nätverksfel. 📖 [Fetch-standarden](https://fetch.spec.whatwg.org/#fetch-method).

[^moduler]: MDN, 📖 [JavaScript modules](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules).

[^max]: Funktionen visar hur en loop hittar det största talet. JavaScript har också den inbyggda funktionen `Math.max()`, som ger samma resultat med `Math.max(...data)`. Se MDN, 📖 [Math.max()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math/max).

[^webbserver]: MDN, 📖 [JavaScript modules: Other differences between modules and classic scripts](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules#other_differences_between_modules_and_classic_scripts). Frivillig fördjupning: npm är inte den enda pakethanteraren för JavaScript. 🌐⭐ [pnpm](https://pnpm.io/motivation) sparar varje paketversion en gång på datorn och delar den mellan projekten, vilket sparar tid och diskutrymme. 🌐⭐ [Yarn](https://yarnpkg.com/) är ett äldre alternativ som många befintliga projekt använder. 🌐⭐ [Bun](https://bun.sh/) och 🌐⭐ [Deno](https://deno.com/) är egna JavaScript-körmiljöer med inbyggd pakethanterare. Alla läser `package.json` men har egna kommandon och låsfiler, till exempel `pnpm-lock.yaml` i stället för `package-lock.json`. Motsvarigheten till `npx` heter `pnpm dlx` i pnpm och `bunx` i Bun. Kursen använder npm eftersom det följer med Node.js.
