---
titel: Praktiska uppgifter i interaktiv grafik
kurs: webbutveckling-2
moment: 04-interaktiv-grafik
typ: uppgift
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [javascript, canvas, spel, klasser]
---

# Praktiska uppgifter i interaktiv grafik

_Webbutveckling 2 · Moment 4 · Interaktiv grafik · Uppgift · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

## Efter film 1

### Uppgift 1

1. Gå igenom koden till film 4.1. Ersätt `var` med `const` där variabeln behåller samma värde och med `let` där den tilldelas ett nytt värde.[^variabler]
2. Begränsa fågelns position så att hela bilden stannar inom ritytans kanter.
3. Läs ritytans mått från `canvas.width` och `canvas.height`. Ändra båda måtten i HTML och kontrollera att begränsningen fungerar även med de nya måtten.

## Efter film 3

### Uppgift 2

Gör ett eget enkelt spel där figurer försvinner när de kolliderar. Använd `const` och `let` när du skriver eller bearbetar spelkoden.

### Uppgift 3

Skriv om konstruktorfunktionerna i `model.js` till `class`-deklarationer. Flytta in metoderna i klasserna och testa att spelet fungerar efter ändringen. Se [exemplet med klassen Sprite](interaktiv-grafik.md#film-2-och-3).

## Efter film 4 eller 5

Utgå från spelet som du byggt efter filmerna. Kursens [AlienAttack-mall](kod/alienattack/index.html) innehåller tomma funktioner för bland annat uppdatering och rendering. Om du börjar med den behöver du först lägga till figurerna, rita dem och få uppdateringen att fungera.

### Uppgift 4

Gör det enkelt att ändra antalet rymdfigurer och ritytans mått. Prova att ändra båda och kontrollera att figurerna fortfarande ryms på spelytan.

### Uppgift 5 – fördjupning

1. Byt ut `var` mot `const` eller `let` i spelkoden.
2. Lägg till möjlighet att starta om spelet.
3. Visa en animation när en fiende träffas.
4. Utveckla spelet med till exempel nya rörelser, ljud eller figurer.
5. Skriv om konstruktorfunktionerna till `class`-deklarationer.

## För dig som också läser Programmering 2

Utgå från kursens kodmall för AlienAttack 2040.

### Uppgift 6

Använd arv för att samla gemensam kod för spelfigurer i en basklass. Se [exemplet med klassen Box](interaktiv-grafik.md#film-4-och-5).

### Uppgift 7

Ge `Sprite` de publika egenskaperna `dx` och `dy` i konstruktorn. De anger rörelseriktningen i x- respektive y-led. Lägg sedan till två metoder.

| Metod             | Uppgift                                                                          |
| ----------------- | -------------------------------------------------------------------------------- |
| `draw(ctx)`       | Ritar figuren på ritytan med den angivna 2D-kontexten.                           |
| `move(deltaTime)` | Uppdaterar figurens position utifrån riktningen och antalet sekunder sedan förra bildrutan. |

Ändra `load.js` så att bildrutans tidsstämpel tas emot av återanropet till `requestAnimationFrame`. Beräkna skillnaden mot föregående tidsstämpel och dela millisekunderna med 1 000 före anropet till `move`. Anropa `draw` när spelloopen ritar om figurerna. [HTML-standarden om animationsbildrutor](https://html.spec.whatwg.org/multipage/imagebitmap-and-animations.html#animation-frames).

## Läs mer

### Filmer

- [4.1 Spelprogrammering](https://youtu.be/kmw2MtPcq7U). Genomgången introducerar spelytan och spelets grundstruktur.
- [4.2 Spelprogrammering](https://youtu.be/MmHF8cY_40Q). Genomgången fortsätter med en spriteklass.
- [4.3 Spelprogrammering](https://youtu.be/t7ZFo37ItxQ). Genomgången bygger vidare på spelets spritekod.
- [4.4 Fullständigt spel](https://youtu.be/e-MUVRBjutg). Filmen går igenom det färdiga spelet.
- [4.5 Snabbgenomgång av AlienAttack](https://youtu.be/_YBgQP0uGjs). Filmen visar hur AlienAttack är uppbyggt.

### Dokument

- [Interaktiv grafik med JavaScript](interaktiv-grafik.md). Teorin visar hur canvas, tangentbordshändelser, spellopen och klasser fungerar.

### Kod och filer

- [Kod till film 4.1](kod/film-41/index.html). Här finns startkoden till den första filmen.
- [Kod till film 4.2](kod/film-42/index.html). Här finns koden till den andra filmen.
- [Kod till film 4.3](kod/film-43/view.html). Här finns koden till den tredje filmen.
- [Kodmall till AlienAttack](kod/alienattack/index.html). Mallen är utgångspunkt för de senare speluppgifterna.

[^variabler]: Originalet föreslog `let` för alla tidigare `var`-deklarationer. Se [MDN:s guide om deklarationer](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Grammar_and_types#declarations) för hur `let`, `const` och `var` skiljer sig.
