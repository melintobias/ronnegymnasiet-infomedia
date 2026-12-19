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
    roll: original
taggar: [javascript, canvas, animation, spel, ljud, video]
licens: CC-BY-NC-SA-4.0
---

# Interaktiv grafik med JavaScript

_Webbutveckling 2 · Moment 4 · Interaktiv grafik · Genomgång · [Henrik Bygren](https://github.com/ByHe) och [Tobias Melin](https://github.com/melintobias)_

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

## Ljud och video

Ljud gör ett spel tydligare och roligare, och en film kan visa hur det fungerar. Båda måste gå att använda även för den som inte hör eller inte vill ha ljud. 💻 [Exemplet om ljud och video](kod/ljud-och-video/index.html) visar båda delarna. Undertexterna i exemplet kräver en lokal webbserver, till exempel tillägget Live Server i VS Code. Starta servern i katalogen `kod/` eller högre upp så att den även kan läsa ljudfilen i `film-43/`. Chrome läser inte in undertexterna om du öppnar filen direkt.

### Ljudeffekter

Skapa ett ljudobjekt med `new Audio()` och spela upp det med `play()`:

```js
const hitSound = new Audio("../film-43/fire.mp3");
const status = document.querySelector("#status");
let muted = false;

async function playHit() {
  if (muted) return;
  // En kopia gör att flera ljud kan höras samtidigt.
  const sound = hitSound.cloneNode();
  try {
    await sound.play();
    status.textContent = "";
  } catch {
    status.textContent = "Webbläsaren kunde inte spela upp ljudet.";
  }
}
```

Metoden `play()` returnerar ett promise, som avvisas om ljudet inte får eller kan spelas.[^play] Webbläsare brukar blockera ljud tills användaren har klickat eller tryckt på en tangent på sidan.[^autoplay] Starta därför spelet med en knapp, så att ljudet får spelas.

Låt spelaren stänga av ljudet med en knapp som visar läget:

```html
<button type="button" id="mute" aria-pressed="false">Stäng av ljudet</button>
```

```js
const muteButton = document.querySelector("#mute");

muteButton.addEventListener("click", () => {
  muted = !muted;
  muteButton.setAttribute("aria-pressed", String(muted));
});
```

Ljud som startar av sig självt och låter längre än tre sekunder måste gå att pausa eller stänga av.[^ljudkontroll] Visa också det viktigaste på skärmen. Om bara ett ljud berättar att spelaren har tappat ett liv får den som inte hör aldrig veta det.

### Video med undertexter

```html
<video controls width="550" height="450" poster="fagel.jpg" preload="metadata">
  <source src="fagel.webm" type="video/webm" />
  <source src="fagel.mp4" type="video/mp4" />
  <track
    kind="captions"
    src="fagel.vtt"
    srclang="sv"
    label="Svenska"
    default
  />
  <a href="fagel.mp4">Ladda ner filmen om fågelspelet</a>
</video>
```

- `controls` visar knappar för uppspelning, ljud och undertexter.
- Webbläsaren väljer den första `source` som den kan spela upp. WebM ger ofta en mindre fil. MP4 med H.264 fungerar i stort sett överallt.
- `poster` visas innan filmen startar, och `preload="metadata"` ber webbläsaren att i förväg bara hämta metadata, till exempel filmens längd och mått.
- `track` pekar på en textfil i formatet WebVTT.[^webvtt]

En WebVTT-fil börjar med `WEBVTT`. Varje text har en start- och en sluttid:

```text
WEBVTT

00:00.000 --> 00:02.500
Fågeln styrs med piltangenterna.
```

Undertexter återger det som sägs och viktiga ljud, till exempel ”[träff]”. De behövs för all inspelad video med ljud som hör till innehållet.[^undertexter] Automatiskt skapade undertexter måste du läsa igenom och rätta.

### Filer och rättigheter

Spela in i den storlek som ska visas. Korta filmer och ljud i lagom kvalitet laddas snabbare, särskilt på mobilen. Använd bara musik, ljud och bilder som du har gjort själv eller har tillåtelse att använda. Skriv upp upphovsperson, länk och licens för varje fil.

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
- 💻 [Exemplet om ljud och video](kod/ljud-och-video/index.html). Spela en ljudeffekt och se en film med undertexter.
- 💻 [Bilderna till canvasexemplet](kod/canvas-fagel/img/). Mappen innehåller en fågel och en katt.

### Externa resurser

- 📖 [Canvas på MDN](https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API). Läs mer om hur du ritar och animerar grafik med JavaScript.

[^canvas]: Se MDN:s referenser för 📖 [canvas](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/canvas), 📖 [script](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/script#defer) och 📖 [drawImage](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/drawImage).

[^tangenter]: Se MDN:s referenser för 📖 [KeyboardEvent.key](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/key) och 📖 [den utfasade egenskapen keyCode](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/keyCode).

[^animation]: Se 📖 [requestAnimationFrame på MDN](https://developer.mozilla.org/en-US/docs/Web/API/Window/requestAnimationFrame) för tidsstämpeln och hur den används vid animation.

[^play]: MDN, 📖 [HTMLMediaElement: play()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/play).

[^autoplay]: MDN, 📖 [Autoplay guide for media and Web Audio APIs](https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Autoplay).

[^ljudkontroll]: W3C, 📖 [WCAG 2.2, kriterium 1.4.2 Audio Control](https://www.w3.org/TR/WCAG22/#audio-control).

[^webvtt]: MDN, 📖 [WebVTT API](https://developer.mozilla.org/en-US/docs/Web/API/WebVTT_API).

[^undertexter]: W3C, 📖 [WCAG 2.2, kriterium 1.2.2 Captions (Prerecorded)](https://www.w3.org/TR/WCAG22/#captions-prerecorded) och 📖 [Captions/Subtitles](https://www.w3.org/WAI/media/av/captions/).

[^klasser]: Se 📖 [klasser i MDN:s JavaScript-guide](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Classes) för konstruktorer, metoder, `extends` och `super`.
