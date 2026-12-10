---
titel: Grunderna i HTML
kurs: webbutveckling-1
moment: 02-html-grunder
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [html, semantik, tillgänglighet, validering]
---

# Grunderna i HTML

_Webbutveckling 1 · Moment 2 · HTML-grunder · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

HTML beskriver innehållet på en webbsida. CSS styr hur innehållet presenteras. Med **semantisk HTML** väljer du element efter innehållets betydelse. Använd till exempel ett rubrikelement för en rubrik och ett länkelement för en länk. 📖 [WHATWG:s HTML-standard](https://html.spec.whatwg.org/multipage/).

## Element, taggar och attribut

I `<p>Text i ett stycke.</p>` är `<p>` starttaggen och `</p>` sluttaggen. Taggarna och texten bildar tillsammans styckeelementet. Vissa element, exempelvis `img`, `br` och `hr`, är tomma element och har ingen sluttagg.[^xhtml] `br` gör en radbrytning inom ett textblock och `hr` anger ett tematiskt avbrott. En kommentar skrivs `<!-- Kommentar -->` och visas i källkoden.

Attribut anges i starttaggen. I `<a href="https://www.dn.se/">Dagens Nyheter</a>` anger `href` länkens mål. `id` identifierar ett enskilt element och ska vara unikt i dokumentet. `class` kan delas av flera element, till exempel för att ge dem samma stil med CSS. 📖 [HTML-syntaxen](https://html.spec.whatwg.org/multipage/syntax.html).

## Dokumentets grundstruktur

Börja dokumentet med `<!doctype html>`. Deklarationen får webbläsaren att använda standardläget.[^doctype] Ange sidans språk i `html`. Lägg titel och andra uppgifter om dokumentet i `head` och sidans innehåll i `body`.

Ange `<meta charset="utf-8">` tidigt i `head` och spara filen som UTF-8. Läs mer i [Teckenkodning](#teckenkodning). 📖 [HTML-standarden om kodning](https://html.spec.whatwg.org/multipage/semantics.html#charset).

Öppna 💻 [exempelsidan](kod/semantisk-webbsida/index.html) i webbläsaren. Här är sidans HTML.

```html
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>Webbklubben</title>
  </head>
  <body>
    <header>
      <h1>Webbklubben</h1>
      <nav aria-label="Huvudmeny">
        <ul>
          <li><a href="#traffar">Träffar</a></li>
          <li><a href="sidor/om-klubben.html">Om klubben</a></li>
        </ul>
      </nav>
    </header>
    <main>
      <section id="traffar">
        <h2>Träffar</h2>
        <p>Ta med din dator. <strong>Anmäl dig i förväg.</strong></p>
        <table>
          <caption>
            Kommande träffar
          </caption>
          <thead>
            <tr>
              <th scope="col">Dag</th>
              <th scope="col">Ämne</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td>Måndag</td>
              <td>HTML</td>
            </tr>
            <tr>
              <td>Onsdag</td>
              <td>CSS</td>
            </tr>
          </tbody>
        </table>
      </section>
    </main>
    <footer>
      <p>Webbklubben</p>
    </footer>
  </body>
</html>
```

Spara HTML-filer med ändelsen `.html`. Det är vanligt att döpa startsidan till `index.html`. Webbserverns inställningar avgör vilken fil som öppnas automatiskt. Välj korta, beskrivande filnamn som `om-klubben.html`.

## Teckenkodning

En teckenkodning anger hur text representeras som byte. I UTF-8 kodas bokstaven **Z** som en byte. Samma byte kan skrivas `01011010` med binära siffror, `5A` hexadecimalt eller `90` decimalt.

| Kodning | Egenskaper |
| --- | --- |
| ASCII | 128 möjliga värden med sju bitar, bland annat engelska bokstäver, siffror och styrtecken. Å, Ä och Ö saknas. |
| ISO-8859-1 | En byte per kodposition. Innehåller västeuropeiska bokstäver som Å, Ä och Ö. Eurotecknet saknas. |
| Windows-1252 | En byte per kodposition. Många värden motsvarar ISO-8859-1. Vissa byte står för andra tecken, exempelvis `85` hexadecimalt för ellipstecknet. |
| UTF-8 | En till fyra byte per Unicode-kodpunkt. Värdena för ASCII är desamma som i UTF-8. |

### När fel kodning används

| Tecken | UTF-8 i hexadecimala byte | Samma byte lästa som Windows-1252 |
| --- | --- | --- |
| Z | `5A` | Z |
| Ä | `C3 84` | Ã„ |
| Å | `C3 85` | Ã… |
| € | `E2 82 AC` | â‚¬ |

Om en sida visar **Ã…** där du väntar dig **Å** kan programmet ha läst UTF-8 som Windows-1252. Kontrollera filens sparade kodning och vad servern och HTML-dokumentet anger.[^kodning] 📖 [WHATWG:s kodningsstandard](https://encoding.spec.whatwg.org/).

## Vanliga element

- **Rubriker.** Använd `h1` för sidans huvudrubrik och `h2` till `h6` för undernivåer. Välj nivå efter innehållets struktur.
- **Text.** Använd `p` för stycken, `em` för betoning och `strong` för viktiga uppgifter. `sup` och `sub` används exempelvis i uttrycken x² och H₂O.
- **Listor.** Använd `ul` när ordningen saknar betydelse och `ol` när ordningen hör till innehållet. Varje punkt är ett `li`. CSS kan styra hur listtecknen visas.
- **Tabeller.** Använd `table` för data i rader och kolumner. `caption` namnger tabellen. `tr` skapar en rad. `th` markerar en rubrikcell och `td` innehåller data. `scope="col"` eller `scope="row"` anger vilka celler en rubrik gäller. `colspan` och `rowspan` låter en cell täcka flera kolumner eller rader. 📖 [W3C:s tabellguide](https://www.w3.org/WAI/tutorials/tables/).
- **Gruppering.** Använd `div` för att gruppera delar av sidan eller `span` för att gruppera en del av en text när det saknas ett mer beskrivande element.

### Länkar

Använd en länktext som säger vart länken leder. En absolut adress som `https://www.dn.se/` anger hela adressen. En relativ adress utgår från den aktuella sidan. `sidor/om-klubben.html` går in i mappen `sidor`, medan `../index.html` går upp en nivå. I exemplet leder `href="#traffar"` till elementet med `id="traffar"`. En länk med ett `tel:`-nummer kan öppna en telefonapp på en enhet som stöder det. 📖 [HTML-standarden om länkar](https://html.spec.whatwg.org/multipage/links.html) och 📖 [RFC 3966](https://www.rfc-editor.org/rfc/rfc3966).

### Bilder

Använd `img` med `src` för bildens sökväg. Skriv ett kort `alt`-värde som förmedlar bildens innehåll eller syfte. Sätt `alt=""` på rent dekorativa bilder. Ange `width` och `height` utan enhet för att ge webbläsaren bildens proportioner innan bilden laddas. CSS kan sedan anpassa storleken till sidans layout. 📖 [W3C:s vägledning om bilder](https://www.w3.org/WAI/tutorials/images/).

| Format | Vanlig användning |
| --- | --- |
| JPEG | Fotografier med förlustkomprimering. |
| PNG | Skärmbilder och annan grafik som behöver förlustfri komprimering eller transparens. |
| WebP | Fotografier och annan grafik i ett format som kan komprimeras med eller utan förlust. |
| SVG | Logotyper, ikoner och annan vektorgrafik som behöver kunna skalas. |

Exportera bilden i en lämplig storlek och jämför filstorlek och kvalitet. 📖 [MDN:s guide till bildformat](https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Formats/Image_types).

## Bygg sidans struktur

`header` samlar inledande innehåll. `nav` samlar viktiga navigeringslänkar och kan innehålla en lista. `main` markerar huvudinnehållet och `footer` avslutar sidan eller en avgränsad del av den.

En `section` grupperar innehåll under ett tema och har normalt en rubrik. En `article` är ett självständigt innehåll, till exempel ett inlägg. En `aside` innehåller något som hör till omgivningen men ligger vid sidan av huvudämnet, till exempel en faktaruta. `figure` samlar exempelvis en bild och dess bildtext, som skrivs i `figcaption`. 📖 [HTML-standarden om avsnitt](https://html.spec.whatwg.org/multipage/sections.html) och 📖 [figure](https://html.spec.whatwg.org/multipage/grouping-content.html#the-figure-element).

![Sidhuvud, navigation och sidfot ramar in ett huvudinnehåll med två artiklar. En faktaruta ingår i den första artikeln.](../.img/02-html-grunder/html-grunder-artiklar.svg)

![Huvudinnehållet har två sektioner och en faktaruta. Den första sektionen innehåller två artiklar.](../.img/02-html-grunder/html-grunder-sektioner.svg)

![En sidospalt innehåller navigering och kompletterande innehåll. Huvudinnehållet innehåller en artikel med två sektioner.](../.img/02-html-grunder/html-grunder-sidospalt.svg)

Använd CSS för placering, mellanrum, färg och typografi.[^aldre] Använd indrag för att visa vilka element som ligger inuti andra.

## Ljud, video och grafik

| Element | Användning |
| --- | --- |
| `audio` och `video` | Spelar upp ljud och video. Lägg till `controls` för att visa uppspelningskontroller. Med `source` kan du ange alternativa filer och med `track` kan du lägga till en WebVTT-fil för textning. |
| `embed` | Bäddar in externt innehåll som webbläsaren kan visa. Ge en vanlig länk till innehållet om besökaren behöver kunna öppna det separat.[^flash] |
| `canvas` | En pixelyta där JavaScript kan rita exempelvis en figur. Ge ett textalternativ när grafiken förmedlar information. |
| `svg` | Skapar skalbar vektorgrafik. SVG kan skrivas i HTML-filen eller sparas separat och användas som en bild. |

📖 [HTML-standarden om inbäddat innehåll](https://html.spec.whatwg.org/multipage/embedded-content.html) och 📖 [Canvas](https://html.spec.whatwg.org/multipage/canvas.html).

## Validera och testa

1. Kontrollera HTML-koden med 🌐 [Nu Html Checker](https://validator.w3.org/nu/). Öppna sidan och kontrollera att text, bilder och länkar fungerar.
2. Prova navigeringen med tangentbordet. Kontrollera att fokus syns och att sidans länkar går att nå.
3. Prova sidan i olika webbläsare och i olika fönsterbredder. Utvecklarverktygens enhetsläge hjälper dig att prova olika bredder. Komplettera med prov på en riktig enhet när det går.
4. Använd automatiska kontroller för sådant som går att testa upprepade gånger. Läs felmeddelandena och kontrollera manuellt att sidan fungerar för besökaren.

Bearbetningen av originalet delas under 🌐 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Filmer

- 🎞️ [HTML5, grunderna](https://youtu.be/Gjsn_MmFMjc) och 🎞️ [HTML5, grundstommen](https://youtu.be/4LOmMS1dlRI) visar hur ett HTML-dokument byggs upp.
- 🎞️ [Länkar](https://youtu.be/LakyrNUYHBk), 🎞️ [menyer och listor](https://youtu.be/7ll8fVQgZlo) och 🎞️ [tabeller](https://youtu.be/S1kDdK4jrcQ) visar hur elementen används.
- 🎞️ [HTML5, gott och blandat](https://youtu.be/bRu0TpZSewM) tar upp fler HTML-element.
- 🎞️ [Validering och automatiserade tester](https://youtu.be/-ELQ53nf_rM) visar hur du kan kontrollera en webbsida.
- 🎞️ [Bildoptimering](https://youtu.be/-ks7nzAyv-4) går igenom hur bilder kan anpassas för webben.

### Externa resurser

- 🌐 [W3Schools HTML-handledning](https://www.w3schools.com/html/default.asp) innehåller exempel på vanliga element och attribut.
- 📖 [WHATWG:s elementindex](https://html.spec.whatwg.org/multipage/indices.html#elements-3) listar aktuella HTML-element och länkar till deras definitioner.
- 🌐 [W3C:s CSS-validering](https://jigsaw.w3.org/css-validator/) kontrollerar syntaxen i en stilmall.

[^xhtml]: XHTML följde XML-syntax och skrev exempelvis `<br />`. I HTML är snedstrecket tillåtet på tomma HTML-element men har ingen funktion där.
[^doctype]: Äldre HTML-versioner använde längre deklarationer som kunde hänvisa till en dokumenttypsdefinition. Saknad eller olämplig deklaration kan få webbläsaren att använda ett kompatibilitetsläge.
[^kodning]: Äldre västeuropeiska sidor kan använda Windows-1252 eller ange ISO-8859-1. Webbläsare behandlar etiketten `iso-8859-1` som Windows-1252 av kompatibilitetsskäl. 📖 [Etiketter i WHATWG:s kodningsstandard](https://encoding.spec.whatwg.org/#names-and-labels).
[^aldre]: Äldre HTML använde exempelvis `center` och `font` för formgivning. De är föråldrade. Använd en stilmall för motsvarande presentation.
[^flash]: Äldre sidor använde bland annat `embed` för Flash. Flash är utfasat och vanlig video spelas i dag upp med `video`.
