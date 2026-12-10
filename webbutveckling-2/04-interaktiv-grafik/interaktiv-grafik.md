---
titel: Interaktiv grafik med JavaScript
kurs: webbutveckling-2
moment: 04-interaktiv-grafik
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [javascript, canvas, animation, spel]
---

# Interaktiv grafik med JavaScript

_Webbutveckling 2 · Moment 4 · Interaktiv grafik · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

I exemplet styr du en fågel på en rityta med piltangenterna. Öppna 💻 [index.html](kod/canvas-fagel/index.html) i en webbläsare och klicka på spelytan eller fokusera den med Tab. Exemplet består av HTML-filen, 💻 [game.js](kod/canvas-fagel/game.js) och `img/bird.png`, som ska ligga kvar i sina respektive mappar.

## Spelytan

Elementet `canvas` är spelets rityta. Attributen `width` och `height` anger ritytans mått. Skriptet hämtar dess 2D-kontext med `getContext("2d")` och använder kontexten för att rensa och rita. `defer` låter webbläsaren läsa in HTML-dokumentet innan skriptet körs.[^canvas]

## Spelfigur och tangentbord

`new Image()` skapar ett bildobjekt. Registrera lyssnarna för `load` och `error` innan du sätter `src`. När fågelbilden är laddad startar spelloopen. Fågelns position anges med `x` och `y` i pixlar från ritytans övre vänstra hörn.

En `Set` håller reda på de piltangenter som är nedtryckta. Händelsen `keydown` lägger in tangenten och `keyup` tar bort den. Ändringar i positionen sker sedan i samma spelloop, även när två tangenter hålls nere samtidigt. `preventDefault()` hindrar sidan från att rulla när spelytan har fokus och spelaren använder pilarna. Tangenterna nollställs när fokus lämnar spelet.[^tangenter]

## Spelloopen

`requestAnimationFrame()` ber webbläsaren köra funktionen inför nästa omritning. Funktionen får en tidsstämpel i millisekunder. Skillnaden mellan två tidsstämplar delad med 1 000 ger tiden i sekunder. Multiplicera den med hastigheten i pixlar per sekund för att få hur långt fågeln ska flyttas under bildrutan. Exemplet begränsar tidssteget till 0,1 sekunder så att fågeln inte hoppar långt efter en paus.[^animation]

1. `update()` räknar ut den nya positionen utifrån nedtryckta tangenter, hastigheten och tidssteget. Positionen begränsas till ritytan med hänsyn till bildens storlek.
2. `render()` rensar den föregående bildrutan med `clearRect()` och ritar fågeln på den nya positionen med `drawImage()`.
3. `gameLoop()` begär nästa bildruta med `requestAnimationFrame()`.

```mermaid
flowchart TD
    start["Initiera rityta, fågel och händelselyssnare"] --> laddning{"Läs in fågelbilden"}
    laddning -->|error| fel["Visa felmeddelande"]
    laddning -->|load| begar["requestAnimationFrame(gameLoop)"]
    begar --> tid{"Finns en föregående tidsstämpel?"}
    tid -->|Ja| delta["Beräkna tidssteget, högst 0,1 sekunder"]
    delta --> uppdatera["update(): flytta fågeln inom ritytan"]
    tid -->|Nej| spara["Spara tidsstämpeln"]
    uppdatera --> spara
    spara --> rita["render(): rensa ritytan och rita fågeln"]
    rita --> begar
    tangenter["keydown lägger till, keyup tar bort<br/>blur tömmer mängden"] --> keys["Nedtryckta piltangenter"]
    keys -.-> uppdatera
```

## Kommentarer till filmerna

### Film 1

Använd `event.key` för att läsa av piltangenter som `"ArrowLeft"` och `"ArrowRight"`. I filmen används den äldre egenskapen `keyCode`.[^tangenter]

### Film 2 och 3

En _sprite_ samlar spelfigurens position, bild och hastighet. Filmerna skapar typen med en konstruktorfunktion och lägger till metoder via `prototype`. Samma struktur kan skrivas med `class`, där `constructor()` tar emot startvärdena och `draw()` definieras tillsammans med konstruktorn.[^klasser]

```js
class Sprite {
  constructor(x, y, image, speed) {
    this.x = x;
    this.y = y;
    this.image = image;
    this.speed = speed;
  }

  draw(context) {
    context.drawImage(this.image, this.x, this.y);
  }
}
```

### Film 4 och 5

En `Box` kan representera en rektangel med position, mått och färg. Den kan rita rektangeln med `fillRect()`. Om både sprites och rektanglar behöver samma positionslogik går det att samla den i en basklass. Använd då `extends` för underklassen och anropa `super()` innan du använder `this` i dess konstruktor.[^klasser]

```js
class Position {
  constructor(x, y) {
    this.x = x;
    this.y = y;
  }
}

class Box extends Position {
  constructor(x, y, width, height, color) {
    super(x, y);
    this.width = width;
    this.height = height;
    this.color = color;
  }

  draw(context) {
    context.fillStyle = this.color;
    context.fillRect(this.x, this.y, this.width, this.height);
  }
}
```

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Kod och filer

- 💻 [Canvasexemplet](kod/canvas-fagel/index.html). Öppna exemplet och styr fågeln med piltangenterna.
- 💻 [Originalbilder till canvasexemplet](https://drive.google.com/file/d/0BwuO1EwfSGcNeFd3bzFib0RHYVk/view?usp=sharing&resourcekey=0-3KdN0kFzwBUFMrsUmDtsRg). Arkivet innehåller fågel- och kattbilder.

### Externa resurser

- 📖 [Canvas på MDN](https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API). Läs mer om hur du ritar och animerar grafik med JavaScript.

[^canvas]: Se MDN:s referenser för 📖 [canvas](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/canvas), 📖 [script](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/script#defer) och 📖 [drawImage](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/drawImage).

[^tangenter]: Se MDN:s referenser för 📖 [KeyboardEvent.key](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/key) och 📖 [den utfasade egenskapen keyCode](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/keyCode).

[^animation]: Se 📖 [requestAnimationFrame på MDN](https://developer.mozilla.org/en-US/docs/Web/API/Window/requestAnimationFrame) för tidsstämpeln och hur den används vid animation.

[^klasser]: Se 📖 [klasser i MDN:s JavaScript-guide](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Classes) för konstruktorer, metoder, `extends` och `super`.
