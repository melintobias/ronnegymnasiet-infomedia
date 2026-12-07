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

I exemplet styr du en fågel på en rityta med piltangenterna. Öppna [index.html](kod/canvas-fagel/index.html) i en webbläsare och klicka på spelytan eller fokusera den med Tab. Exemplet består av HTML-filen, [game.js](kod/canvas-fagel/game.js) och `img/bird.png`, som ska ligga kvar i sina respektive mappar.

## Spelytan

Elementet `canvas` är spelets rityta. Attributen `width` och `height` anger ritytans mått. Skriptet hämtar dess 2D-kontext med `getContext("2d")` och använder kontexten för att rensa och rita. `defer` låter webbläsaren läsa in HTML-dokumentet innan skriptet körs.[^canvas]

## Spelfigur och tangentbord

`new Image()` skapar ett bildobjekt. Registrera lyssnarna för `load` och `error` innan du sätter `src`. När fågelbilden är laddad startar spelloopen. Fågelns position anges med `x` och `y` i pixlar från ritytans övre vänstra hörn.

En `Set` håller reda på de piltangenter som är nedtryckta. Händelsen `keydown` lägger in tangenten och `keyup` tar bort den. Ändringar i positionen sker sedan i samma spelloop, även när två tangenter hålls nere samtidigt. `preventDefault()` hindrar sidan från att rulla när spelytan har fokus och spelaren använder pilarna. Tangenterna nollställs när fokus lämnar spelet.[^tangenter]

## Spellopen

`requestAnimationFrame()` ber webbläsaren köra funktionen inför nästa omritning. Funktionen får en tidsstämpel i millisekunder. Skillnaden mellan två tidsstämplar delad med 1 000 ger tiden i sekunder. Multiplicera den med hastigheten i pixlar per sekund för att få hur långt fågeln ska flyttas under bildrutan. Exemplet begränsar tidssteget till 0,1 sekunder så att fågeln inte hoppar långt efter en paus.[^animation]

1. `update()` räknar ut den nya positionen utifrån nedtryckta tangenter, hastigheten och tidssteget. Positionen begränsas till ritytan med hänsyn till bildens storlek.
2. `render()` rensar den föregående bildrutan med `clearRect()` och ritar fågeln på den nya positionen med `drawImage()`.
3. `gameLoop()` begär nästa bildruta med `requestAnimationFrame()`.

![Översikt från originalet över hur initiering, tangentbordshändelser, uppdatering och rendering samverkar.](../.img/04-interaktiv-grafik/interaktiv-grafik-spelloop.png)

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

### Filmer

- [4.1 Spelprogrammering](https://youtu.be/kmw2MtPcq7U). Genomgången introducerar spelytan och spelets grundstruktur.
- [4.2 Spelprogrammering](https://youtu.be/MmHF8cY_40Q). Genomgången fortsätter med en spriteklass.
- [4.3 Spelprogrammering](https://youtu.be/t7ZFo37ItxQ). Genomgången bygger vidare på spelets spritekod.
- [4.4 Fullständigt spel](https://youtu.be/e-MUVRBjutg). Filmen går igenom det färdiga spelet.
- [4.5 Snabbgenomgång av AlienAttack](https://youtu.be/_YBgQP0uGjs). Filmen visar hur AlienAttack är uppbyggt.

### Dokument

- [Praktiska uppgifter i interaktiv grafik](uppgifter.md). Uppgifterna följer filmerna och går från rörelse på en canvas till ett spel med spelfigurer.

### Kod och filer

- [Canvasexemplet](kod/canvas-fagel/index.html). Öppna exemplet och styr fågeln med piltangenterna.
- [Originalbilder till canvasexemplet](https://drive.google.com/file/d/0BwuO1EwfSGcNeFd3bzFib0RHYVk/view?usp=sharing&resourcekey=0-3KdN0kFzwBUFMrsUmDtsRg). Arkivet innehåller fågel- och kattbilder.

### Externa resurser

- [Canvas på MDN](https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API). Läs mer om hur du ritar och animerar grafik med JavaScript.

[^canvas]: Se MDN:s referenser för [canvas](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/canvas), [script](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/script#defer) och [drawImage](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/drawImage).

[^tangenter]: Se MDN:s referenser för [KeyboardEvent.key](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/key) och [den utfasade egenskapen keyCode](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/keyCode).

[^animation]: Se [requestAnimationFrame på MDN](https://developer.mozilla.org/en-US/docs/Web/API/Window/requestAnimationFrame) för tidsstämpeln och hur den används vid animation.

[^klasser]: Se [klasser i MDN:s JavaScript-guide](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Classes) för konstruktorer, metoder, `extends` och `super`.
