---
titel: "Miniprojekt 1: Formge en webbplats med CSS"
kurs: webbutveckling-1
moment: 03-css-grunder
typ: uppgift
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [css, html, validering, miniprojekt]
---

# Miniprojekt 1: Formge en webbplats med CSS

_Webbutveckling 1 · Moment 3 · CSS-grunder · Uppgift · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

## Projektbeskrivning

Webbplatsen består av en startsida och tre undersidor: `html5.html`, `css3.html` och `about.html`. All HTML-kod är redan skriven och får inte ändras, utom på sidan `about.html`, tabellen på sidan `html5.html` och de fel du rättar i uppgift 4. Miniprojektet görs vecka 45–46 och lämnas in vecka 47.

Utgå från 💻 [kodmallen](kod/miniprojekt-1-mall/index.html). Mallen innehåller HTML-sidorna, en tom stilmall i `css/style.css` och bilderna `img/logo.svg` och `img/bg-header.jpg`.[^mall]

![Startsidan har ett sidhuvud med logotyp och bakgrundsbild, en svart meny, tre lådor med röd, grön och blå kantlinje samt en svart sidfot med adress till vänster och meny till höger.](../.img/03-css-grunder/miniprojekt-1-startsida.png)

## Uppgift 1

Skriv CSS-regler i stilmallen `css/style.css` så att webbplatsen ser ut och fungerar som i filmen 🎞️ [Miniprojekt 1](https://youtu.be/n-b9wqV2vKQ).

Sidfoten innehåller en adress och en meny som ska ligga till vänster respektive höger. Om du låter delarna flyta med `float`, se till att sidfoten omsluter dem, till exempel med `display: flow-root`. Du kan också använda flexbox; se [genomgången](css-grunder.md#flytande-element).

## Uppgift 2

Lägg in en tabell med följande innehåll på sidan `html5.html`. Varannan rad ska ha grå bakgrund. Går det att använda pseudoklasser för det?

| Version | År |
| --- | --- |
| HTML | 1991 |
| HTML 2.0 | 1995 |
| HTML 3.2 | 1997 |
| HTML 4.01 | 1999 |
| XHTML | 2000 |
| HTML5 | 2014 |

I förlagan har rubrikraden och varannan rad, med början på HTML 2.0, en ljusgrå bakgrund. Alla celler har en tunn grå kantlinje och luftig utfyllnad.[^html-versioner]

## Uppgift 3

Skriv HTML-kod i filen `about.html` och nya CSS-regler så att sidan ser ut som bilden nedan. Bilden och texten ska handla om dig. Om du inte vill publicera ett foto av dig själv kan du använda en avatar, och uppgifterna i faktarutan får vara påhittade.

![Om-sidan har en porträttbild, här en avatar, till vänster, en rubrik och två stycken om personen i mitten och en faktaruta med rundade hörn till höger. Faktarutan anger namn, yrke, e-postadress och mobilnummer.](../.img/03-css-grunder/miniprojekt-1-om-sidan.png)

## Uppgift 4

Validera HTML-koden med 🌐 [Nu Html Checker](https://validator.w3.org/nu/) och CSS-koden med 🌐 [W3C:s CSS-validering](https://jigsaw.w3.org/css-validator/). Rätta de fel och varningar som verktygen hittar. Även den HTML-kod som redan är skriven innehåller ett par medvetna fel.

Skriv en kommentar i koden vid varje fel du rättar i kod som du inte har skrivit själv. Beskriv felet och förklara varför det uppstår.

## Tänk på

Mycket är redan gjort, men tänk ändå på följande:

- Strukturera koden enligt standarder med bra namn, indrag och lagom med tomrader. Formatera koden med 🌐 [Prettier](https://prettier.io/docs/install) eller med VS Code:s kommando **Format Document** (Shift+Alt+F i Windows); se 📖 [VS Code om formatering](https://code.visualstudio.com/docs/editing/codebasics#_formatting).[^formatering]
- Namnge kodfiler, bilder och mappar med gemener och utan mellanslag; se 📖 [MDN om filnamn](https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Environment_setup/Dealing_with_files).
- Skapa en tydlig mappstruktur.
- Minska bilderna till en lämplig storlek i ett bildbehandlingsprogram vid behov.
- Använd `class` och `id` bara när de behövs. Annars kan koden bli rörig.
- Bedömningen gäller hur effektivt du har skrivit koden, inte bara hur sidan ser ut. Koden ska gå att vidareutveckla.

## Betygskriterier

Miniprojektet bedöms mot följande delar av betygskriterierna för Webbutveckling nivå 1.[^kriterier]

### Betyget E

Eleven skapar webblösningar med **viss** anpassning till syfte, användare och tillgänglighet.

Eleven planerar och genomför webbutvecklingsprojekt med **viss säkerhet**. Eleven utvärderar process och resultat med **enkla** omdömen.

Eleven gör med **viss säkerhet** etiska överväganden samt arbetar i enlighet med lagar och andra bestämmelser inom webbutveckling.

### Betyget D

Elevens kunskaper bedöms sammantaget vara mellan C och E.

### Betyget C

Eleven skapar webblösningar med **god** anpassning till syfte, användare och tillgänglighet.

Eleven planerar och genomför webbutvecklingsprojekt med **säkerhet**. Eleven utvärderar process och resultat med **utvecklade** omdömen.

Eleven gör med **säkerhet** etiska överväganden samt arbetar i enlighet med lagar och andra bestämmelser inom webbutveckling.

### Betyget B

Elevens kunskaper bedöms sammantaget vara mellan A och C.

### Betyget A

Eleven skapar webblösningar med **mycket god** anpassning till syfte, användare och tillgänglighet.

Eleven planerar och genomför webbutvecklingsprojekt med **god säkerhet**. Eleven utvärderar process och resultat med **välutvecklade** omdömen.

Eleven gör med **god säkerhet** etiska överväganden samt arbetar i enlighet med lagar och andra bestämmelser inom webbutveckling.

Bearbetningen av originalet delas under 🌐 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

[^mall]: Mallen är en moderniserad kopia av 💻 [originalmallen på GitHub](https://github.com/ByHe/wu1-mp-1-mall). Stilmallen `styleSheet.css` har bytt namn, skolans logotyp `egyLogo.webp` är utbytt mot en neutral logotyp och namnet och adressen i sidfoten är påhittade. Originalets bakgrundsbild `bgHeader.jpg` saknade känd licens. Den är utbytt mot ett beskuret och mörkat utsnitt av 🌐 [Fog and Mountains Panorama](https://commons.wikimedia.org/wiki/File:Fog_and_Mountains_Panorama_(30024633995).jpg) av N. Lewis, National Park Service, som är allmän egendom. Originalet hade också ett `br`-element med `style="clear: both"` sist i varje sidfot, som höll ihop de flytande delarna. I den här versionen löser du det med CSS.
[^html-versioner]: Åren gäller när respektive version publicerades: 📖 [HTML 2.0 (RFC 1866)](https://www.rfc-editor.org/rfc/rfc1866), 📖 [HTML 3.2](https://www.w3.org/TR/2018/SPSD-html32-20180315/), 📖 [HTML 4.01](https://www.w3.org/TR/html401/), 📖 [XHTML 1.0](https://www.w3.org/TR/xhtml1/) och 📖 [HTML5](https://www.w3.org/TR/2014/REC-html5-20141028/). I dag utvecklas HTML av WHATWG som en 📖 [levande standard](https://html.spec.whatwg.org/multipage/) utan versionsnummer.
[^formatering]: I Linux är kortkommandot Ctrl+Shift+I. Tidigare angavs det kortkommandot efter att all kod markerats med Ctrl+A.
[^kriterier]: Skolverket, 🌐 [SKOLFS 2024:263](https://skolfs.skolverket.se/api/document/GRUNDFORFATTNING/2024:263/pdf), ämnesplan för webbutveckling.
