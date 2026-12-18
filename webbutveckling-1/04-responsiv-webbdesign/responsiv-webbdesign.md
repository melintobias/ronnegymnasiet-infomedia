---
titel: Responsiv webbdesign
kurs: webbutveckling-1
moment: 04-responsiv-webbdesign
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: original
taggar: [css, responsiv-design, css-grid, media-queries, mobile-first]
---

# Responsiv webbdesign

_Webbutveckling 1 · Moment 4 · Responsiv webbdesign · Genomgång · [Henrik Bygren](https://github.com/ByHe) och [Tobias Melin](https://github.com/melintobias)_

**Responsiv webbdesign** innebär att en webbplats visas tydligt oavsett vilken skärm eller webbläsare besökaren använder. Sidan ska fungera på mobil, surfplatta och dator utan att funktionen eller användbarheten försämras nämnvärt. Begreppet myntades av Ethan Marcotte 2010 och bygger på flexibla rutnät, flexibla bilder och media queries. 📖 [MDN om responsiv design](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/CSS_layout/Responsive_Design).

Exempel som du bör testa själv är markerade med 🛠️.

## Responsiva tekniker

Ett **flytande rutnät** (*fluid grid*) låter sidan ändras efter skärmens bredd. Beroende på bredden placeras innehållet i olika många kolumner. Två centrala arbetssätt är ***mobile first*** och ***content first***: du gör först en sida som fungerar på en mobiltelefon och prioriterar innehållet.

### Flytande rutnät

Dela in sidan i ett antal lika breda kolumner, ofta 12. Varje del av sidan tar upp olika många kolumner beroende på skärmens bredd.

| Skärmbredd | Typ av skärm | Sektion 1 | Sektion 2 |
| --- | --- | --- | --- |
| under 768 px | mobil (grundläge) | 12 kolumner | 12 kolumner, under sektion 1 |
| minst 768 px | surfplatta eller större | 4 kolumner | 8 kolumner |
| minst 980 px | dator | 3 kolumner | 9 kolumner |

*Grid* betyder rutnät. Utgå gärna från ett rutnät när du planerar sidan och placera ut sidans delar i det. Det går bra att skissa med papper och penna eller i ett enkelt ritprogram. Lämna mellanrum mellan kolumnerna. Kolumnerna för olika skärmar skapar du sedan i CSS.

![Ett tomt rutnät med tolv numrerade kolumner och smala mellanrum mellan kolumnerna.](../.img/04-responsiv-webbdesign/responsiv-webbdesign-rutnat-12-kolumner.png)

### Mobile first

Med mobile first börjar du designarbetet med mobilen. Därefter anpassar du designen till större skärmar.

En liten skärm tvingar dig att bestämma vad som är viktigast och var fokus ska ligga. Det leder ofta till en renare och mer användbar design. Det är också lättare att bygga ut en mobil design till en större skärm än att krympa en design för datorn till en mobil. I CSS betyder mobile first att reglerna för mobilen är grundläget och att media queries med `min-width` lägger till regler för bredare skärmar. 📖 [MDN om responsiv design](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/CSS_layout/Responsive_Design).

### Desktop first

Med desktop first utgår du från datorskärmen. Alla anser inte att mobile first alltid är bäst. Desktop first kan passa när

- du vill pröva en mer kreativ design för stora skärmar
- webbplatsen främst används på datorer. Många tittar till exempel på produkter i mobilen men handlar på datorn.

### Designa för olika enheter

När du planerar en ny webbplats kan du utgå från 12, 16 eller 24 kolumner. Arbeta med papper och penna eller ett ritprogram med ett rutnät som har lika många kolumner som webbplatsens design. Det finns många mallar på nätet. Momentet har två enkla mallar med 12 kolumner som går att skriva ut: 💻 [dator](kod/rutnatsmallar/dator-12-kolumner.pdf) och 💻 [surfplatta och mobil](kod/rutnatsmallar/surfplatta-och-mobil-12-kolumner.pdf).

Skissa på hur många kolumner varje del ska ta upp på olika skärmbredder. På en smal skärm kan du behöva fördela en rad med flera bilder över flera rader.

![Handritad skiss på ett rutnät med tolv kolumner. Överst finns ett brett textfält med en bild och en mindre ruta. Därunder ligger sex lika stora bildrutor bredvid varandra. Längst ned finns en stor bild, ett textfält och två mindre rutor med text och bild.](../.img/04-responsiv-webbdesign/responsiv-webbdesign-skiss.jpg)

### CSS Grid

**CSS Grid** delar in en sida eller en del av en sida i rader och kolumner. Tekniken räcker till mycket mer än det här momentet visar. Här används den för att bygga ett flytande rutnät.[^float] 📖 [CSS Grid Layout Module](https://www.w3.org/TR/css-grid-1/) och 📖 [MDN om CSS Grid](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Grid_layout).

## Responsiv design genom ett exempel

Exemplet visar mobile first och ett flytande rutnät. Utgå från 💻 [startkoden](kod/responsiv-exempel/startkod/index.html) och jämför med det 💻 [färdiga exemplet](kod/responsiv-exempel/fardig/index.html).

All CSS som gäller rutnätet skrivs i en separat fil, `gridCSS.css`. Övrig formgivning ligger i `styleSheet.css`. Uppdelningen gör koden lättare att överblicka.

### Designen på olika enheter

Exemplet har en design för tre skärmtyper. Prova resultatet i webbläsaren efter varje ändring. Utvecklarverktygens enhetsläge gör det enkelt att växla mellan olika bredder.

![Mobilvyn under 768 pixlar. Sidhuvudet har en menyknapp och alla sektioner tar upp hela bredden, under varandra.](../.img/04-responsiv-webbdesign/responsiv-webbdesign-mobil.png)

![Surfplattevyn från 768 pixlar. Menyn ligger vågrätt under rubriken. Den röda sektionen tar upp en tredjedel av bredden och den grå två tredjedelar. Övriga sektioner ligger två och två.](../.img/04-responsiv-webbdesign/responsiv-webbdesign-surfplatta.png)

![Datorvyn från 980 pixlar. Den röda och den blå sektionen tar upp två tredjedelar av bredden och den grå sektionen sträcker sig över två rader till höger. Tre sektioner ligger bredvid varandra längst ned.](../.img/04-responsiv-webbdesign/responsiv-webbdesign-dator.png)

### Första steget: viewport

Utan särskild instruktion visar många mobiler sidan i ett virtuellt fönster som är bredare än skärmen, ofta 980 pixlar, och förminskar sedan resultatet. Texten blir mycket liten och media queries för smala skärmar slår aldrig till. Lägg därför till en `meta`-tagg för *viewport* i `head`.

```html
<head>
  <meta name="viewport" content="width=device-width, initial-scale=1" />
</head>
```

`width=device-width` gör fönstret lika brett som enheten och `initial-scale=1` visar sidan i 100 procents storlek. Prova sidan i mobilläget med och utan taggen. Hindra inte besökaren från att zooma med `user-scalable=no`, eftersom det försämrar tillgängligheten. 📖 [MDN om viewport](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta/name/viewport).

### Kolumner för mobilen

Exemplet bygger ett kolumnsystem med 6 kolumner för mobilen och för skärmar som är minst 768 och 980 pixlar breda. En riktig webbplats behöver ofta fler brytpunkter, till exempel för skärmar bredare än 1280 pixlar, och 12, 16 eller 24 kolumner. Principen är densamma, men exemplet blir lättare att följa.

#### main som rutnät

Elementet `main` ska bli ett rutnät där

- de 6 kolumnerna är lika breda
- varje rad är minst 10 rem hög och växer med innehållet
- avståndet mellan raderna och kolumnerna är 1 rem.

Skriv i `gridCSS.css`:

```css
main {
  display: grid;
  grid-template-columns: repeat(6, 1fr);
  grid-auto-rows: minmax(10rem, auto);
  gap: 1rem;
}
```

Enheten `fr` delar upp det lediga utrymmet, så `repeat(6, 1fr)` ger sex lika breda kolumner. `gap` anger mellanrummet.[^gap] 📖 [MDN om grundläggande grid-layout](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/CSS_layout/Grids).

#### Klasser för kolumnbredder

Skapa en klass för varje bredd. `grid-column: span 3` betyder att elementet tar upp tre kolumner.

```css
/* Mobil */
.col-1 { grid-column: span 1; }
.col-2 { grid-column: span 2; }
.col-3 { grid-column: span 3; }
.col-4 { grid-column: span 4; }
.col-5 { grid-column: span 5; }
.col-6 { grid-column: span 6; }
```

Sektionernas bakgrundsfärger finns i `styleSheet.css` som klasserna `red`, `silver`, `blue`, `yellow`, `green` och `orange`. De hör inte till rutnätet och ligger därför inte i `gridCSS.css`. Ett element kan ha flera klasser, åtskilda med mellanslag:

```html
<section class="col-3 red">
```

Sektionen tar upp 3 av 6 kolumner, alltså halva bredden, och får röd bakgrund.

Lägg också till klasser i `gridCSS.css` så att en sektion kan sträcka sig över flera rader:

```css
/* Radspann för alla skärmbredder */
.row-2 { grid-row: span 2; }
.row-3 { grid-row: span 3; }
.row-4 { grid-row: span 4; }
.row-5 { grid-row: span 5; }
```

Om den andra sektionen ska ta upp 3 kolumner och 2 rader skriver du:

```html
<section class="col-3 row-2 silver">
```

Anpassa de två följande sektionerna så att de passar in bredvid den:

```html
<section class="col-3 blue">
<section class="col-3 yellow">
```

Den grå sektionen hamnar då till vänster över två rader, med den blå och den gula sektionen under varandra till höger.

#### Grundläge för sektionerna

På mobilen ska en sektion normalt ta upp hela bredden. Skriv det i regeln för `section` i `main`:

```css
main section {
  grid-column: span 6; /* Grundläge för mobilen: hela bredden */
  padding: 0.5rem;
}
```

Nu behöver sektioner som ska ta upp alla 6 kolumner på mobilen ingen kolumnklass. En klass som `.col-3` vinner ändå över `main section`, eftersom en klass väger tyngre än två elementnamn. 📖 [MDN om specificitet](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Cascade/Specificity).

### Menyn

På mobilen visas menyn som en knapp med symbolen ☰. När besökaren trycker på knappen fälls listan med länkar ut. Det går att bygga utan JavaScript med HTML-attributet `popover`.[^hover]

```html
<nav aria-label="Huvudmeny">
  <button type="button" class="menyknapp" popovertarget="huvudmeny" aria-label="Meny">☰</button>
  <ul id="huvudmeny" popover>
    <li><a href="#">Hem</a></li>
    <li><a href="#">HTML</a></li>
    <li><a href="#">CSS</a></li>
    <li><a href="#">Responsiv webbdesign</a></li>
    <li><a href="#">Mobile first</a></li>
    <li><a href="#">Desktop first</a></li>
    <li><a href="#">Kontakt</a></li>
  </ul>
</nav>
```

Ett element med `popover` är dolt tills en knapp med `popovertarget` visar det. Listan döljs igen när besökaren trycker på knappen, trycker utanför menyn eller trycker på Esc. Knappen fungerar med mus, pekskärm och tangentbord. `aria-label="Meny"` ger knappen ett namn som skärmläsare kan läsa upp. 📖 [MDN om popover](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/popover).

Lägg till reglerna nedan i `styleSheet.css`, eftersom de inte hör till rutnätet.

#### Placering

Placera menyn i det övre högra hörnet. `position: absolute` placerar `nav` i förhållande till `header`, som har `position: relative`.

```css
nav {
  position: absolute;
  top: 1rem;
  right: 1rem;
}
```

#### Knappen

Ge knappen en kantlinje och rundade hörn. Bakgrunden blir grå när muspekaren är över knappen eller när knappen har fokus från tangentbordet.

```css
.menyknapp {
  font: inherit;
  font-size: 2rem;
  padding: 0.5rem 0.8rem;
  color: white;
  background-color: black;
  border: 0.1rem solid grey;
  border-radius: 0.4rem;
  cursor: pointer;
}

.menyknapp:hover,
.menyknapp:focus-visible {
  background-color: grey;
}
```

#### Den utfällda listan 🛠️

En öppen popover visas överst på sidan. Webbläsaren centrerar den med egna standardregler, så skriv över dem för att placera listan under knappen.

```css
#huvudmeny {
  inset: auto;
  top: 6rem;
  right: 1rem;
  margin: 0;
  padding: 0;
  border: 0;
  background-color: black;
  list-style: none;
}

#huvudmeny li {
  padding: 1rem;
}

#huvudmeny a {
  display: block;
  color: white;
  padding: 0.5rem;
  text-decoration: none;
}

#huvudmeny a:hover,
#huvudmeny a:focus-visible {
  background-color: grey;
}
```

Prova menyn med både mus och tangentbord.

![Mobilvyn med den utfällda menyn. En svart lista med sju länkar ligger under menyknappen.](../.img/04-responsiv-webbdesign/responsiv-webbdesign-mobil-meny.png)

### Designa för surfplattan

#### Media queries

Regeln `@media` låter dig skriva regler som bara gäller för vissa skärmar. Följande regler gäller när fönstret är minst 768 pixlar brett:

```css
@media (min-width: 768px) {
  /* Regler för surfplattor och större skärmar */
}
```

Skriv de nya reglerna inuti `@media`-blocket och placera blocket sist i CSS-filen. När två regler har samma specificitet vinner den som står sist, så reglerna för större skärmar skriver över reglerna för mobilen. 📖 [MDN om media queries](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Media_queries/Using).

#### Menyn på surfplattan

På surfplattan visas menyn vågrätt under sidans rubrik. Dölj knappen, återställ placeringen av `nav` och visa listan som en vanlig lista. Reglerna skrivs i `styleSheet.css`, eftersom de inte hör till rutnätet.

```css
@media (min-width: 768px) {
  .menyknapp {
    display: none;
  }

  nav {
    position: static;
  }

  /* Visa listan som en vanlig vågrät meny i stället för en popover. */
  #huvudmeny {
    display: flex;
    flex-wrap: wrap;
    gap: 1rem;
    position: static;
    padding: 1rem 0 0;
    background-color: transparent;
    overflow: visible;
  }

  #huvudmeny li {
    padding: 0;
  }

  #huvudmeny a {
    border: 0.1rem solid grey;
  }
}
```

`display: flex` lägger menyvalen på en rad och `flex-wrap: wrap` låter dem fortsätta på nästa rad när utrymmet tar slut. 📖 [MDN om flexbox](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/CSS_layout/Flexbox). Anpassa sedan menyn så att den passar din sida.

#### Sektioner, kolumner och rader

Reglerna nedan hör till rutnätet och skrivs i `gridCSS.css`. På surfplattan behöver inte varje sektion ta upp hela bredden. Skriv samma klasser som för mobilen, men med `t` för *tablet* i namnet. Nollställ först radspannet från mobilen för element som har en klass för surfplattan.

```css
@media (min-width: 768px) {
  [class*="col-t-"] {
    grid-row: span 1; /* Nollställ radspannet från mindre skärmar */
  }

  .col-t-1 { grid-column: span 1; }
  .col-t-2 { grid-column: span 2; }
  .col-t-3 { grid-column: span 3; }
  .col-t-4 { grid-column: span 4; }
  .col-t-5 { grid-column: span 5; }
  .col-t-6 { grid-column: span 6; }

  .row-t-2 { grid-row: span 2; }
  .row-t-3 { grid-row: span 3; }
  .row-t-4 { grid-row: span 4; }
  .row-t-5 { grid-row: span 5; }
}
```

Selektorn `[class*="col-t-"]` väljer alla element vars `class`-attribut innehåller texten `col-t-`. Ändra de två första sektionerna i `index.html`:

```html
<section class="col-6 col-t-2 red">
<section class="col-6 col-t-4 silver">
```

`col-6` behövs egentligen inte, eftersom hela bredden är grundläget på mobilen. Klassen står med för att visa tekniken. På mobilen ligger sektionerna fortfarande under varandra. På surfplattan tar den röda sektionen upp en tredjedel och den grå två tredjedelar av bredden.

### Designa för datorn

Skriv regler för skärmar som är minst 980 pixlar breda.[^datorbredd]

```css
@media (min-width: 980px) {
  /* Regler för datorer */
}
```

Menyn behöver inga nya regler. Reglerna för surfplattan gäller även för bredare skärmar, eftersom villkoret `min-width: 768px` fortfarande är uppfyllt. Bara det som ska ändras behöver skrivas om.

Kolumnklasserna för datorn skrivs i `gridCSS.css`. Den enda skillnaden mot surfplattan är att `t` byts mot `d` för *desktop*.

```css
@media (min-width: 980px) {
  [class*="col-d-"] {
    grid-row: span 1; /* Nollställ radspannet från mindre skärmar */
  }

  .col-d-1 { grid-column: span 1; }
  .col-d-2 { grid-column: span 2; }
  .col-d-3 { grid-column: span 3; }
  .col-d-4 { grid-column: span 4; }
  .col-d-5 { grid-column: span 5; }
  .col-d-6 { grid-column: span 6; }

  .row-d-2 { grid-row: span 2; }
  .row-d-3 { grid-row: span 3; }
  .row-d-4 { grid-row: span 4; }
  .row-d-5 { grid-row: span 5; }
}
```

Ändra sektionerna i `index.html`:

```html
<section class="col-6 col-t-2 col-d-4 red">
<section class="col-6 col-t-4 col-d-2 row-d-2 silver">
<section class="col-6 col-t-3 col-d-4 blue">
<section class="col-6 col-t-3 col-d-2 yellow">
<section class="col-6 col-t-3 col-d-2 green">
<section class="col-6 col-t-3 col-d-2 orange">
```

Varför behövs flera regler som gör samma sak? Ta `class="col-6 col-t-4 col-d-3"` som exempel. På en skärm som är minst 768 pixlar bred gäller `col-t-4`, och sektionen tar upp 4 kolumner i stället för 6. Regeln för `col-d-3` gäller bara när skärmen är minst 980 pixlar bred. Då står den efter `col-t-4` och skriver över antalet kolumner. Jämför resultatet med bilderna i [Designen på olika enheter](#designen-på-olika-enheter).

### Till slut

Det här var ett enkelt exempel på responsiv webbdesign. Svårigheten ökar inte när du går vidare, men du behöver fler klasser för att styra hur många kolumner varje del tar upp på olika skärmar.

## Mer om responsiv webbdesign

### Brytpunkter

En **brytpunkt** är en skärmbredd där layouten ändras. Välj brytpunkter efter var innehållet behöver en ny layout, inte efter en viss enhet. Med mobile first skrivs brytpunkterna med `min-width`, från den minsta till den största. Värdena nedan är samma som i ramverket Bootstrap 6.[^brytpunkter] 📖 [Bootstraps brytpunkter](https://getbootstrap.com/docs/6.0/layout/breakpoints/).

```css
/* Grundläge utan media query: mobiler under 576 px */

@media (min-width: 576px) {
  /* Stora mobiler */
}

@media (min-width: 768px) {
  /* Surfplattor */
}

@media (min-width: 1024px) {
  /* Stora surfplattor och små datorer */
}

@media (min-width: 1280px) {
  /* Datorer */
}

@media (min-width: 1536px) {
  /* Stora skärmar */
}
```

### CSS Grid

Exemplet använder CSS Grid för ett flytande rutnät, men tekniken kan mycket mer. Med `grid-template-areas` kan du namnge sidans delar och flytta dem i en media query. Med `repeat(auto-fit, minmax(15rem, 1fr))` får du ett rutnät som själv väljer antalet kolumner efter tillgänglig bredd, utan media queries. 📖 [MDN om grid-template-areas](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/grid-template-areas) och 📖 [MDN om repeat()](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/repeat).

### Flexbox

Flexbox ordnar element längs en rad eller en kolumn och stöds av alla moderna webbläsare. Använd flexbox när innehållet ska fördelas i en riktning, som menyn i exemplet. Använd grid när du styr både rader och kolumner. 📖 [MDN om flexbox](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/CSS_layout/Flexbox).

### Container queries

En media query utgår från fönstrets bredd. En **container query** utgår i stället från bredden på det element som innehåller komponenten. Samma kort kan då ha en layout i en smal sidospalt och en annan i huvudinnehållet. Container queries stöds av alla moderna webbläsare sedan februari 2023. 📖 [MDN om container queries](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Containment/Container_queries).

```css
.kort-yta {
  container-type: inline-size;
}

@container (min-width: 30rem) {
  .kort {
    display: flex;
    gap: 1rem;
  }
}
```

### Bootstrap

Bootstrap är ett ramverk för responsiva sidor med färdiga klasser för bland annat rutnät och komponenter. Mark Otto och Jacob Thornton skapade Bootstrap på Twitter, och ramverket publicerades som öppen källkod i augusti 2011. 📖 [Om Bootstrap](https://getbootstrap.com/docs/5.3/about/overview/).

I den här kursen arbetar vi inte med Bootstrap. Målet är att du lär dig skriva korrekt kod själv i stället för att sätta ihop färdig kod. En snickare lär sig först att bygga ett hus från grunden. I arbetet kan snickaren sedan sätta ihop färdiga moduler när det är mer ekonomiskt, men kan ändå lösa problem och göra anpassningar som kunden vill ha. I senare kurser kan ett ramverk vara en fördel.

### Bilder

Bilder behöver också anpassas efter skärmen. Med `max-width: 100%` och `height: auto` blir en bild aldrig bredare än sin behållare och behåller sina proportioner. Ange ändå `width` och `height` i HTML, så att webbläsaren kan reservera rätt utrymme innan bilden laddas.

```css
img {
  max-width: 100%;
  height: auto;
}
```

Med `srcset` och `sizes` kan du erbjuda samma bild i flera storlekar, så att webbläsaren hämtar en mindre fil till en liten skärm. Med `picture` kan du visa olika beskärningar av en bild beroende på skärmens bredd. 📖 [MDN om responsiva bilder](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Responsive_images).

```html
<img
  src="bilder/skog-800.jpg"
  srcset="bilder/skog-400.jpg 400w, bilder/skog-800.jpg 800w, bilder/skog-1600.jpg 1600w"
  sizes="(min-width: 980px) 50vw, 100vw"
  width="800"
  height="533"
  alt="Granskog i dimma."
/>
```

`sizes` säger att bilden tar halva fönsterbredden på skärmar som är minst 980 pixlar breda och hela bredden annars. Webbläsaren väljer sedan den minsta fil i `srcset` som räcker.

### Tänk på hur webbplatsen används

Fundera på vad som är viktigast att få med på varje enhet. Besökare har ofta olika syften beroende på vilken enhet de använder.

## Andra sätt att skapa webbsidor

I kursen skriver du koden själv. I arbetslivet väljer du metod efter uppdraget, och flera metoder kan kombineras. Resultatet är alltid HTML, CSS och ofta JavaScript som webbläsaren läser.

### Metoderna i översikt

| Metod | Så arbetar du | Fördelar | Nackdelar |
| --- | --- | --- | --- |
| Egen kod | Skriver HTML, CSS och JavaScript i en kodredigerare. | Full kontroll och bara den kod som behövs. | Tar tid och kräver kunskaper. |
| Ramverk, till exempel [Bootstrap](#bootstrap) | Skriver kod med färdiga klasser och komponenter. | Går snabbt och ger ett enhetligt utseende. | Webbplatser kan likna varandra, och ramverket behöver uppdateras. |
| Publiceringssystem (*content management system*, CMS), till exempel WordPress | Loggar in och redigerar innehållet i ett gränssnitt. Systemet bygger sidorna. | Flera personer kan uppdatera innehållet utan att kunna koda. | Systemet och dess tillägg behöver säkerhetsuppdateras. |
| Visuella verktyg | Drar och släpper färdiga delar på sidan. | Kräver små förkunskaper i kod. | Kan vara svårt att styra detaljer och att flytta webbplatsen till en annan leverantör. |
| Generator för statiska webbplatser | Skriver innehållet i till exempel Markdown. Verktyget skapar färdiga HTML-filer. | Snabba sidor som inte behöver någon serverkod. | Servern skickar samma innehåll till alla, och du behöver kunna använda verktyget. |
| AI-verktyg | Beskriver sidan i text och får ett förslag på kod. | Ger snabbt ett utkast att arbeta vidare med. | Koden kan vara fel, otillgänglig eller svår att underhålla. Du behöver kunna granska den. |

📖 [MDN om publiceringssystem](https://developer.mozilla.org/en-US/docs/Glossary/CMS), 🌐 [WordPress om systemet](https://wordpress.org/about/) och 📖 [MDN om generatorer för statiska webbplatser](https://developer.mozilla.org/en-US/docs/Glossary/SSG).

### Välj efter behov

Fråga vem som ska uppdatera innehållet, hur ofta det ändras, vad webbplatsen får kosta och vem som sköter den om två år.

- **En idrottsförening** där flera ledare skriver nyheter varje vecka kan ha nytta av ett publiceringssystem.
- **En kampanjsida** som ska finnas i en månad kan byggas med egen kod eller ett visuellt verktyg.
- **En kursbok på webben** med många sidor som sällan ändras passar för en generator för statiska webbplatser.

### Granska koden

Vilken metod du än väljer ansvarar du för resultatet. Ett verktyg kan ge kod som ser rätt ut på skärmen men saknar struktur.

```html
<!-- Kod som ett verktyg kan skapa -->
<div class="w-full p-4">
  <div class="text-xl bold">Öppettider</div>
  <div>Måndag–fredag 9–17</div>
</div>

<!-- Samma innehåll med semantisk HTML -->
<section class="oppettider">
  <h2>Öppettider</h2>
  <p>Måndag–fredag 9–17</p>
</section>
```

I den första versionen är ”Öppettider” ingen rubrik för en skärmläsare. Kontrollera därför koden på samma sätt som din egen: validera den, granska [tillgängligheten](tillganglighet.md) och prova den på olika enheter.

Bearbetningen av originalet delas under 🌐 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Externa resurser

- 🌐 [CSS-Tricks guide till CSS Grid](https://css-tricks.com/complete-guide-css-grid-layout/) sammanfattar egenskaperna för rutnätet och elementen i det med illustrationer.
- 📖 [MDN om media queries för responsiv design](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Media_queries/Using) visar syntaxen för `@media`, inklusive det kortare skrivsättet `(width >= 768px)`.

[^float]: Före CSS Grid och flexbox byggdes kolumner ofta med `float` och procentbredder, bland annat i äldre versioner av Bootstrap. `float` är i dag avsett för att låta text flyta runt exempelvis en bild.
[^gap]: Tidiga versioner av specifikationen kallade egenskapen `grid-gap`. Webbläsarna godtar fortfarande `grid-gap` som alias för `gap`. 📖 [MDN om gap](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/gap).
[^hover]: Originalet visade listan med `nav:hover ul` när muspekaren var över menyn och använde en länk med `href="#"` som knapp. En pekskärm har ingen muspekare och tangentbordet kan inte styra `:hover`, så menyn var svår att använda för många besökare. `popover` stöds av alla moderna webbläsare sedan april 2024. En webbläsare utan stöd visar listan hela tiden.
[^brytpunkter]: Originalet listade brytpunkter med `max-width` (320, 575, 768, 992 och 1200 pixlar), vilket passar desktop first. Med `max-width` skrivs reglerna för små skärmar i stället över reglerna för större skärmar. Därefter följde exemplet Bootstrap 5.3, som har brytpunkterna 576, 768, 992, 1200 och 1400 pixlar.
[^datorbredd]: En äldre variant av exemplet började tillämpa datorreglerna vid 1280 pixlar. Här används 980 pixlar för att stämma med exempelkoden.
