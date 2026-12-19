---
titel: Tillgänglighet i praktiken
kurs: webbutveckling-1
moment: 04-responsiv-webbdesign
typ: genomgång
författare:
  - namn: Tobias Melin
    github: melintobias
    roll: original
taggar: [tillgänglighet, html, css, testning]
licens: CC-BY-NC-SA-4.0
---

# Tillgänglighet i praktiken

_Webbutveckling 1 · Moment 4 · Responsiv webbdesign · Genomgång · [Tobias Melin](https://github.com/melintobias)_

En **tillgänglig** webbplats går att använda även för den som ser, hör, rör sig eller läser på ett annat sätt än du. Här lär du dig de vanligaste anpassningarna och hur du granskar en sida. Granskningen använder du sedan i [miniprojekt 2](miniprojekt-2.md#granska-tillgängligheten).

Riktlinjerna kommer från WCAG, som är en internationell standard. Principerna bakom den och lagkraven finns i [Lagar, bestämmelser och etik](../08-lagar-och-bestammelser/lagar-och-bestammelser.md#digital-tillgänglighet).

## Vem behöver en tillgänglig webbplats?

Ett hinder kan vara varaktigt, tillfälligt eller bero på situationen. Samma anpassning hjälper ofta flera grupper. 📖 [W3C:s introduktion till tillgänglighet](https://www.w3.org/WAI/fundamentals/accessibility-intro/).

| Anpassning | Varaktigt hinder | Tillfälligt hinder | Hinder i situationen |
| --- | --- | --- | --- |
| Sidan går att styra med tangentbord | Nedsatt rörlighet i händerna | Bruten arm | Datorns styrplatta fungerar inte |
| Videon är textad | Dövhet | Öroninflammation | Bullrig buss |
| Texten har god kontrast | Nedsatt syn | Borttappade glasögon | Starkt solljus på skärmen |

## Struktur och länkar

En **skärmläsare** läser upp sidan och låter användaren hoppa mellan till exempel rubriker, länkar och sidans delar. Det fungerar bara om HTML-koden beskriver strukturen.

- Ge varje sida en egen titel i `title` och rätt språk i `lang`.
- Välj rubriknivå efter innehållets struktur och hoppa inte över nivåer. Ändra storleken med CSS. 📖 [W3C om rubriker](https://www.w3.org/WAI/tutorials/page-structure/headings/).
- Använd `header`, `nav`, `main` och `footer` för sidans delar.
- Skriv länktexter som säger vart länken leder. 📖 [W3C om länkars syfte](https://www.w3.org/WAI/WCAG22/Understanding/link-purpose-in-context.html).

```html
<!-- Undvik: länktexten säger inget om målet. -->
<p>Klicka <a href="oppettider.html">här</a> för att se när vi har öppet.</p>

<!-- Bättre: länktexten går att förstå för sig själv. -->
<p>Se <a href="oppettider.html">klubbens öppettider</a>.</p>
```

Använd `a` för det som leder till en annan sida och `button` för det som utför något på sidan. En `div` med en klickhändelse får inte fokus från tangentbordet, och en skärmläsare får inte veta att den ska fungera som en knapp. 📖 [MDN om button](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/button).

```html
<!-- Undvik: går inte att nå med tangentbordet. -->
<div class="knapp" onclick="window.print()">Skriv ut</div>

<!-- Bättre: får fokus och fungerar med Enter och mellanslag. -->
<button type="button" onclick="window.print()">Skriv ut</button>
```

Exemplet har JavaScript direkt i HTML för att vara kort. I moment 6 lär du dig att lägga koden i en egen fil.

## Bilder och media

Fråga vad besökaren går miste om utan bilden. Svaret är bildens alternativtext. 📖 [W3C:s beslutsträd för alternativtexter](https://www.w3.org/WAI/tutorials/images/decision-tree/).

| Bild | Alternativtext | Exempel |
| --- | --- | --- |
| Ger information | Beskriv informationen kort | `alt="Två kanoter vid en brygga."` |
| Är en länk | Beskriv vart länken leder | `alt="Kanotklubbens startsida"` |
| Är bara dekoration | Lämna värdet tomt | `alt=""` |

Skriv alltid ut attributet `alt`, även när värdet är tomt. Det tomma värdet talar om att bilden kan hoppas över.

Välj ett format som besökarnas webbläsare kan spela upp.

| Format | Vanlig användning |
| --- | --- |
| MP4 | Video. Fungerar i de flesta webbläsare och på de flesta enheter. |
| WebM | Video med effektiv komprimering i ett öppet format. Kan erbjudas tillsammans med MP4. |
| MP3 | Ljud, till exempel en podd. |

MP4 och WebM är behållarformat som kan innehålla ljud och bild. En **kodek** komprimerar ljudet eller bilden. Därför kan två MP4-filer fungera olika i samma webbläsare. Prova filen i flera webbläsare och ange flera `source`-element om det behövs. Webbläsaren använder det första som den kan spela upp. 📖 [MDN om format för ljud och video](https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Formats/Containers).

En video behöver textning för den som inte hör ljudet. Textningen återger både tal och andra ljud som har betydelse. Har filen bara ljud, till exempel en podd, skriver du en utskrift av innehållet. 📖 [W3C om textning](https://www.w3.org/WAI/media/av/captions/) och 📖 [MDN om track](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/track).

```html
<video controls width="640" height="360">
  <source src="media/kanotkurs.mp4" type="video/mp4" />
  <track
    kind="captions"
    src="media/kanotkurs-sv.vtt"
    srclang="sv"
    label="Svenska"
    default
  />
</video>
```

Lägg till följande regler i stilmallen. Videon ryms då på en smal skärm och behåller sina proportioner.

```css
video {
  max-width: 100%;
  height: auto;
}
```

Byt filnamnen mot dina egna. Filen `kanotkurs-sv.vtt` är en textfil i formatet WebVTT. Varje textblock har en starttid och en sluttid.

```text
WEBVTT

00:00:01.000 --> 00:00:04.000
Välkommen till nybörjarkursen!

00:00:04.500 --> 00:00:07.000
[En visselpipa ljuder]
```

Låt inte ljud eller video starta av sig själv. Ljudet kan överrösta skärmläsaren.

Prova textningen via en lokal webbserver, till exempel Live Server.[^live] Webbläsaren läser normalt inte in textfilen om du öppnar sidan direkt från en mapp.

## Tangentbord, fokus och zoom

Med Tab flyttar du **fokus** till nästa länk, knapp eller formulärfält. Webbläsaren visar en ram runt elementet som har fokus. Ta inte bort ramen med `outline: none` utan att ersätta den, eftersom den som använder tangentbordet då inte ser var på sidan fokus är. 📖 [W3C om synligt fokus](https://www.w3.org/WAI/WCAG22/Understanding/focus-visible.html).

```css
a:focus-visible,
button:focus-visible {
  outline: 0.2rem solid #1f2933;
  outline-offset: 0.2rem;
}
```

Många förstorar texten för att kunna läsa. Innehåll och funktioner ska finnas kvar när texten är dubbelt så stor. Sidan ska också gå att läsa utan att rulla i sidled när fönstret är 320 pixlar brett. Det motsvarar 400 procents zoom i ett fönster som är 1280 pixlar brett. Innehåll som behöver två dimensioner, till exempel en stor tabell, är undantaget. 📖 [W3C om textstorlek](https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html) och 📖 [W3C om anpassning till smala fönster](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html).

Den responsiva layouten hjälper dig här. När besökaren zoomar in blir fönstret smalare räknat i CSS-pixlar, och dina regler för mindre skärmar börjar gälla.

## Granska en sida

Kontrollistan bygger på 📖 [W3C:s enkla kontroller](https://www.w3.org/WAI/test-evaluate/easy-checks/). Den hittar vanliga brister, men en sida kan ha hinder även om alla kontroller är godkända.

| Kontroll | Så gör du | Godkänt när |
| --- | --- | --- |
| Titel och språk | Läs fliken och `lang` i koden | Titeln beskriver sidan och språket stämmer |
| Rubriker | Läs bara rubrikerna, uppifrån och ned | De ger en rättvisande innehållsförteckning |
| Alternativtexter | Läs `alt` för varje bild | Texten ersätter bilden, eller är tom för dekoration |
| Länktexter | Läs bara länkarna | Varje länk går att förstå |
| Kontrast | Mät text och bakgrund enligt [avsnittet om kontrast](../03-css-grunder/css-grunder.md#kontrast) | Kraven på 4,5:1 eller 3:1 är uppfyllda |
| Tangentbord | Lägg undan musen och använd Tab, Enter och mellanslag | Allt går att nå och fokus syns hela tiden |
| Zoom | Zooma till 200 och 400 procent i ett fönster som är 1280 pixlar brett | Inget innehåll försvinner och du slipper rulla i sidled |
| Formulär | Klicka på varje etikett | Rätt fält får fokus |
| Video | Spela upp med ljudet avstängt | Textningen återger talet och viktiga ljud |
| Ljud utan bild | Läs textutskriften utan att lyssna | Utskriften finns intill ljudet och återger innehållet |

Komplettera med ett automatiskt verktyg, till exempel 📖 [Lighthouse](https://developer.chrome.com/docs/lighthouse/accessibility/scoring) i Chromes utvecklarverktyg.[^axe] Verktyget ser om en bild saknar `alt`, men kan inte avgöra om texten beskriver rätt sak. Därför behövs både verktyget och din egen granskning. 📖 [W3C om vad verktygen klarar](https://www.w3.org/WAI/test-evaluate/tools/selecting/).

Du kan också prova sidan med en skärmläsare. 🌐 [NVDA](https://www.nvaccess.org/download/) är gratis för Windows, Orca finns till Linux och VoiceOver ingår i macOS och iOS. Blunda och försök hitta en viss uppgift på sidan.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Externa resurser

- 📖 [W3C:s handledningar om tillgänglighet](https://www.w3.org/WAI/tutorials/) visar tillgänglig kod för bland annat bilder, tabeller, menyer och formulär.

[^live]: Frivillig fördjupning: 🌐⭐ [Live Preview](https://marketplace.visualstudio.com/items?itemName=ms-vscode.live-server) är ett alternativ som visar sidan inne i VS Code.
[^axe]: Frivillig fördjupning: 🌐⭐ [axe DevTools](https://www.deque.com/axe/devtools/) är ett alternativ som installeras som ett webbläsartillägg.
