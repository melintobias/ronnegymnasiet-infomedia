---
titel: Grunderna i CSS
kurs: webbutveckling-1
moment: 03-css-grunder
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: original
taggar: [css, lådmodellen, selektorer, typografi, färg, layout]
---

# Grunderna i CSS

_Webbutveckling 1 · Moment 3 · CSS-grunder · Genomgång · [Henrik Bygren](https://github.com/ByHe) och [Tobias Melin](https://github.com/melintobias)_

CSS (*Cascading Style Sheets*) styr hur HTML-elementen presenteras, till exempel typsnitt, färger, mellanrum och layout.[^css3] På svenska kallas en fil med CSS för en **stilmall**. CSS kan också animera element. Många effekter och menyer som tidigare krävde JavaScript går i dag att göra med CSS. Animeringar av exempelvis `transform` kan ofta köras av grafikprocessorn, vilket ger jämnare rörelser; se 📖 [MDN om prestanda för animeringar](https://developer.mozilla.org/en-US/docs/Web/Performance/Guides/CSS_JavaScript_animation_performance).

Exempel som du bör testa själv är markerade med 🛠️.

## Progressiv förbättring

I förra momentet byggde du en webbplats med enbart HTML. Den fungerade men såg enkel ut. Det är ett bra sätt att börja. En sida med välstrukturerad HTML fungerar i alla webbläsare, även i äldre och textbaserade. Därefter kan du förbättra upplevelsen i moderna webbläsare och på olika enheter.

Arbetssättet kallas **progressiv förbättring** (*progressive enhancement*); se 📖 [MDN om progressiv förbättring](https://developer.mozilla.org/en-US/docs/Glossary/Progressive_Enhancement). CSS passar arbetssättet, eftersom webbläsaren hoppar över deklarationer som den inte förstår utan att visa något felmeddelande. Sidan fungerar då fortfarande, men utan just den effekten.

### Webbplatsens ikon

En **favicon** är en liten bild som representerar webbplatsen, bland annat i webbläsarens flik bredvid sidans titel. Den hör inte till CSS men påverkar helhetsintrycket.

Ange ikonen med ett `link`-element i `head`. Formatet kan vara ICO, PNG eller SVG.[^favicon]

```html
<head>
  <link rel="icon" href="favicon.ico" sizes="32x32" />
  <link rel="icon" href="img/ikon.svg" type="image/svg+xml" />
</head>
```

Om sidan saknar en ikonlänk kan webbläsaren i stället hämta `/favicon.ico` från webbplatsens rot; se 📖 [HTML-standarden om ikoner](https://html.spec.whatwg.org/multipage/links.html#rel-icon). Du kan skapa en ICO-fil i exempelvis GIMP eller med 🌐 [RealFaviconGenerator](https://realfavicongenerator.net/), som också tar fram ikoner i fler storlekar.

## Regler och deklarationer

En CSS-**regel** består av en **selektor** och ett **deklarationsblock** inom klammerparenteser. Selektorn väljer vilka element regeln gäller. Varje **deklaration** i blocket består av en **egenskap** och ett **värde**, åtskilda av kolon och avslutade med semikolon. 📖 [MDN om CSS-syntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Syntax/Introduction).

```css
p {
  font-family: Arial, sans-serif;
  font-size: 12px;
  color: blue;
}
```

Här väljer selektorn `p` alla stycken.

| Egenskap | Värde | Betydelse |
| --- | --- | --- |
| `font-family` | `Arial, sans-serif` | Typsnittet Arial, annars ett typsnitt utan seriffer. |
| `font-size` | `12px` | Teckenstorleken 12 pixlar. |
| `color` | `blue` | Blå textfärg. |

## Var CSS placeras

CSS kan läggas till på tre sätt:

- i en extern stilmall (rekommenderas)
- i ett `style`-element i `head`
- i ett `style`-attribut på ett enskilt element.

### Extern stilmall

En extern stilmall är det bästa alternativet. En ändring på ett ställe slår igenom på alla sidor som använder stilmallen. Lägg in följande rad i `head` på varje sida.

```html
<link rel="stylesheet" href="css/style.css" />
```

Här ligger stilmallen `style.css` i undermappen `css`. Ytterligare en fördel är att innehållet och presentationen hålls isär. HTML-filen beskriver innehållets betydelse och stilmallen dess utseende. Principen kallas **separation av ansvar** (*separation of concerns*).

### Stilmall i sidhuvudet

Ett `style`-element i `head` gäller bara den sidan. Det kan fungera på en webbplats med en enda sida, men på större webbplatser måste du ändra på flera ställen.

```html
<head>
  <style>
    h1 {
      font-family: "Courier New", Courier, monospace;
      font-size: 26px;
      color: blue;
    }

    p {
      font-family: Arial, Helvetica, sans-serif;
      font-size: 12px;
      color: black;
    }
  </style>
</head>
```

I `font-family` anger du flera typsnitt, åtskilda av kommatecken. Webbläsaren använder det första som finns på enheten.

### Stil som attribut

Undvik `style`-attribut. Stilen blandas då med innehållet och du måste ändra på många ställen. Använd dem bara i undantagsfall.

```html
<p style="color: green; font-size: 16px">Stycketext</p>
```

## Lådmodellen

Webbläsaren ritar varje element som en rektangulär låda. Lådan består av innehållet (*content*), utfyllnaden (*padding*), kantlinjen (*border*) och marginalen (*margin*) utanför kantlinjen. 📖 [MDN om lådmodellen](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Box_model/Introduction).

![Lådmodellen: innehållet omges av utfyllnad, kantlinje och marginal. Bredden och höjden mäts på innehållet.](../.img/03-css-grunder/css-grunder-ladmodellen.png)

Marginal, utfyllnad och kantlinje kan anges per sida.

```css
section {
  width: 200px;
  height: 30px;
  margin-top: 5px;
  margin-right: 8px;
  margin-bottom: 10px;
  margin-left: 12px;
  padding-top: 5px;
  padding-right: 8px;
  padding-bottom: 10px;
  padding-left: 12px;
  border: thin solid #060000; /* tjocklek, stil och färg */
}
```

De kan också anges i kortform. Värdena gäller då i ordningen överkant, höger, underkant och vänster, alltså medurs med början uppifrån. 📖 [MDN om margin](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/margin).

```css
section {
  width: 200px;
  height: 30px;
  margin: 5px 8px 10px 12px;
  padding: 5px 8px 10px 12px;
  border: thin solid #060000;
}
```

Med ett enda värde får alla sidor samma mått.

```css
section {
  margin: 5px;
  padding: 3px;
}
```

Marginalen ger avstånd till omgivande element eller till sidans kant. Rubriker (`h1`–`h6`) och stycken (`p`) har förinställda marginaler över och under. Ändra `margin-top` och `margin-bottom` om avstånden blir för stora.

### box-sizing

Som standard gäller `width` och `height` bara innehållet. Utfyllnad och kantlinje läggs till utanför. Två lådor med `width: 50%` och utfyllnad blir därför tillsammans bredare än föräldern. Den andra lådan hamnar då under den första, eller så måste besökaren rulla i sidled.

Med `box-sizing: border-box` ingår utfyllnad och kantlinje i den angivna bredden och höjden. 📖 [MDN om box-sizing](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/box-sizing).

```css
box-sizing: border-box;
```

### Nollställ alla element

Den universella selektorn `*` väljer alla element. Regeln nedan nollställer marginaler och utfyllnad och ger alla element `border-box`.

```css
* {
  box-sizing: border-box;
  margin: 0;
  padding: 0;
}
```

Efter nollställningen måste du själv ge marginal och utfyllnad till de element som ska ha det, till exempel rubriker, stycken och listor.

## Text och typsnitt

### Textfärg

Egenskapen `color` anger textfärgen.

```css
h1 {
  color: blue;
}
```

### Textstorlek

Storlekar kan anges med absoluta eller relativa enheter. I CSS är `px` en referenspixel: 1px är definierad som 1/96 tum och motsvarar inte nödvändigtvis en fysisk skärmpixel. En mobil med högupplöst skärm använder flera skärmpixlar för varje CSS-pixel; se 📖 [CSS Values om absoluta längder](https://drafts.csswg.org/css-values-4/#absolute-lengths). Använd ändå gärna relativa enheter för text. De följer besökarens inställda textstorlek och gör det lättare att skala hela sidan.

| Enhet | Betydelse |
| --- | --- |
| `px` | CSS-pixlar. Passar exempelvis för tunna linjer. |
| `pt` | Punkter. 1pt är 1/72 tum. Används främst för utskrift. |
| `em` | Relativ till elementets teckenstorlek. I `font-size` är den relativ till förälderns teckenstorlek. |
| `rem` | Relativ till rotelementets (`html`) teckenstorlek. |
| `%` | Procent. I `font-size` är den relativ till förälderns teckenstorlek. |

📖 [MDN om längdenheter](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/length).

Webbläsarnas förinställda teckenstorlek är vanligen 16 px. Med `rem` blir 12 px då 12/16 = 0,75rem. För att räkna enklare kan du sätta teckenstorleken till 62,5 % på `html`. Då motsvarar 1rem 10 px, så länge besökaren inte har ändrat sin förinställda storlek.

```css
html {
  font-size: 62.5%;
}

body {
  font-family: Arial, Helvetica, sans-serif;
  font-size: 1.4rem; /* 14px */
}

h1 {
  font-size: 3rem; /* 30px */
}

h2 {
  font-size: 2.6rem; /* 26px */
}

p {
  font-family: Georgia, Times, "Times New Roman", serif; /* storleken ärvs från body */
}
```

Observera att CSS skriver decimaltal med punkt, som i `1.4rem`.

### Typsnitt

Ange flera typsnitt i `font-family` och avsluta med en generisk typsnittsfamilj. Webbläsaren använder då familjens standardtypsnitt om inget av de namngivna typsnitten finns. 📖 [MDN om font-family](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-family).

| Generisk familj | Kännetecken | Exempel på typsnitt |
| --- | --- | --- |
| `serif` | Bokstäverna har seriffer, små klackar i ändarna av strecken. | Times New Roman, Georgia |
| `sans-serif` | Bokstäverna saknar seriffer. | Arial, Helvetica, Verdana, Tahoma |
| `monospace` | Alla tecken är lika breda. | Courier New, Consolas |

![Bokstaven F i ett typsnitt utan seriffer och i ett typsnitt med seriffer. I det tredje exemplet är serifferna markerade med rött.](../.img/03-css-grunder/css-grunder-serif-och-sans-serif.png)

Typsnitt utan seriffer har länge ansetts lättast att läsa på skärm. På dagens högupplösta skärmar fungerar även typsnitt med seriffer bra. Prova hur lättlästa dina typsnitt är på olika skärmar.

### Kursiv och fet text

`font-style` gör texten kursiv och `font-weight` gör den fet. 📖 [MDN om font-style](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-style) och 📖 [font-weight](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-weight).

```css
em {
  font-style: italic;
}

strong {
  font-weight: bold;
}
```

### Justering av text

```css
p {
  text-align: left; /* vänsterjusterad */
  text-align: right; /* högerjusterad */
  text-align: center; /* centrerad */
  text-align: justify; /* marginaljusterad */
}
```

Om samma egenskap anges flera gånger gäller den sista. Exemplet visar bara de möjliga värdena.

## Flera selektorer

### Gemensamma egenskaper

Ofta har många element samma egenskaper, till exempel typsnitt och färg. Skriv då selektorerna åtskilda av kommatecken och ange sedan det som skiljer elementen åt i egna regler.

```css
h1,
h2,
h3,
p {
  font-family: Verdana, Geneva, Arial, sans-serif;
  color: black;
}

h1 {
  font-size: 3rem;
  margin-bottom: 0.5rem;
}

p {
  font-size: 1rem;
  margin-bottom: 0.3rem;
}
```

### Element i element

Ibland ska ett element se annorlunda ut när det ligger i ett visst annat element, till exempel rubrikerna i en artikel. Skriv då det yttre elementet, ett mellanslag och det inre elementet. Selektorn kallas **ättlingskombinator** (*descendant combinator*). 📖 [MDN om ättlingskombinatorn](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Descendant_combinator).

```css
article h2 {
  font-family: Verdana, Geneva, sans-serif;
  font-size: 1em;
}
```

Här får alla `h2` i en `article` ett annat utseende än övriga `h2`.

### Kantlinjer i tabeller

Med `border-collapse: collapse` slås cellernas kantlinjer ihop till en enkel linje. 📖 [MDN om border-collapse](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-collapse).

```css
table {
  border-collapse: collapse;
}

table,
td,
th {
  border: 1px solid black;
}
```

## Bakgrunder

### Bakgrundsfärg

```css
body {
  background-color: #aeaeae;
}
```

Färgen anges här med `#` följt av ett sexsiffrigt hexadecimalt tal; se [Färger](#färger).

### Bakgrundsbilder

Anta att bilden heter `bg.jpg` och ligger i undermappen `img`. Sökvägen i `url()` utgår från stilmallens placering. Som standard upprepas bilden både vågrätt och lodrätt.

```css
body {
  background-image: url("img/bg.jpg");
}
```

![En bild på en dansande figur upprepas i rader och kolumner över hela bakgrunden.](../.img/03-css-grunder/css-grunder-bakgrund-upprepad.png)

Med `background-repeat: repeat-x` upprepas bilden bara vågrätt. `repeat-y` upprepar den bara lodrätt.

```css
body {
  background-image: url("img/bg.jpg");
  background-repeat: repeat-x;
}
```

Med `no-repeat` visas bilden en gång. `background-position` anger var den hamnar, här i nedre högra hörnet.

```css
body {
  background-image: url("img/bg.jpg");
  background-repeat: no-repeat;
  background-position: right bottom;
}
```

![Bakgrundsbilden placerad med värdena left top, right top, center center, left bottom och right bottom.](../.img/03-css-grunder/css-grunder-bakgrundsposition.png)

Kortformen `background` samlar egenskaperna i en deklaration. 📖 [MDN om background](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/background).

```css
body {
  background: #aeaeae url("img/bg.jpg") no-repeat right bottom;
}
```

## Klasser och id

### Klasser

En **klass** ger utvalda element ett eget utseende. Du väljer själv klassens namn. I stilmallen inleds klassens selektor med en punkt. 📖 [MDN om klasselektorer](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Class_selectors).

```css
.warning {
  font-weight: bold;
  color: red;
}
```

I HTML anger du klassnamnet utan punkt i attributet `class`.

```html
<body>
  <h1>Välkommen</h1>
  <p>Lite vanlig text.</p>
  <p class="warning">Varning för …</p>
</body>
```

Klassen kan användas på alla element. Om regeln bara ska gälla stycken med klassen skriver du elementnamnet före punkten.

```css
p.warning {
  font-weight: bold;
  color: red;
}
```

### Id

Ett **id** identifierar ett enda element och får bara förekomma en gång på sidan. Id används ofta för att hitta ett visst element med JavaScript eller för att länka till en del av sidan. I stilmallen inleds selektorn med `#`. 📖 [MDN om id-selektorer](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/ID_selectors).

```css
#warning {
  font-weight: bold;
  color: red;
}
```

```html
<body>
  <h1>Välkommen</h1>
  <p>Lite vanlig text.</p>
  <p id="warning">Varning 1 för …</p>
  <p id="warning">Varning 2 för …</p>
  <!-- Fel: samma id får inte användas två gånger. -->
</body>
```

Använd en klass om flera element ska se likadana ut.

## Pseudoklasser och pseudoelement

### Pseudoklasser

En **pseudoklass** väljer ett element i ett visst tillstånd, till exempel en länk som besökaren har besökt eller pekar på. Skriv elementnamnet, ett kolon och pseudoklassen. 📖 [MDN om pseudoklasser](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Pseudo-classes).

```css
a {
  font-family: Verdana, Geneva, Arial, sans-serif;
  font-size: 0.75rem;
  text-decoration: none; /* länken blir inte understruken */
}

a:link {
  color: blue;
}

a:visited {
  color: gray;
}

a:hover {
  color: red;
}

a:active {
  color: yellow;
}
```

Den första regeln anger det gemensamma utseendet för alla länkar. Länktexten byter sedan färg efter vad besökaren gör. Obesökta länkar är blå och besökta grå. Länken blir röd när muspekaren ligger över den och gul medan den klickas.

Ange länkens pseudoklasser i ordningen `:link`, `:visited`, `:hover`, `:active`. Annars kan en senare regel ta över en tidigare; se 📖 [MDN om :link](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:link).

Pseudoklasserna `:hover` och `:active` fungerar även på andra element. Till exempel blir en tabell lättare att läsa om raden under muspekaren får en annan bakgrundsfärg med `tr:hover`. Ge också länkar och knappar ett tydligt utseende när de har fokus från tangentbordet, till exempel med `:focus-visible`; se 📖 [MDN om :focus-visible](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:focus-visible).

```css
a:hover,
a:focus-visible {
  color: red;
}
```

### Pseudoelement

Ett **pseudoelement** formger en del av ett element, till exempel den första bokstaven eller den första raden. Skriv elementnamnet, två kolon och pseudoelementet.[^kolon] 📖 [MDN om pseudoelement](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Pseudo-elements).

```css
p {
  font-family: Verdana, Geneva, Arial, sans-serif;
  font-size: 1.2rem;
}

p::first-letter {
  font-size: 2.4rem;
}

p::first-line {
  color: gray;
}
```

Med reglerna ovan blir styckets första bokstav dubbelt så stor som den övriga texten och styckets första rad grå.

## Flytande element

Egenskapen `float` får text och andra element att flyta runt exempelvis en bild.[^float] I exemplet nedan ligger bilden till höger och texten flyter runt den. Bilden har en ram och en marginal, så att texten inte hamnar ända intill. Texten är marginaljusterad. 📖 [MDN om float](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/float).

![En platshållarbild ligger till höger i en artikel. Tre stycken marginaljusterad text flyter runt bilden.](../.img/03-css-grunder/css-grunder-float.png)

```css
img.pic-right {
  float: right;
  border: 0.1rem solid black;
  margin: 1rem;
}
```

Lägg bilden före de element som ska flyta runt den.

```html
<main>
  <article>
    <h2>Bild som flyter till höger</h2>
    <img src="img/bild.png" alt="Platshållarbild" class="pic-right" />
    <p>In auctor quam lacus, sit amet aliquet felis dapibus sit amet. …</p>
    <p>Cum sociis natoque penatibus et magnis dis parturient montes. …</p>
  </article>
</main>
```

### clear

Ett flytande element tas delvis ur det vanliga flödet. Om texten är kortare än bilden kan därför efterföljande element, som sidfoten nedan, hamna bakom bilden.

![Sidfoten börjar direkt efter texten och hamnar delvis bakom den flytande bilden.](../.img/03-css-grunder/css-grunder-float-utan-clear.png)

Ge sidfoten `clear: both`. Den hamnar då under alla flytande element. 📖 [MDN om clear](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/clear).

```css
footer {
  border: 0.1rem solid black;
  background-color: gray;
  clear: both;
}
```

![Sidfoten ligger nu under bilden.](../.img/03-css-grunder/css-grunder-float-med-clear.png)

Om en behållare i stället ska omsluta sina flytande element kan du ge behållaren `display: flow-root`; se 📖 [MDN om display](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/display).

## Block, inline och inline-block

Egenskapen `display` avgör hur ett element placeras i förhållande till andra element. Webbläsarens standardstilmall ger de flesta HTML-element antingen `display: block` eller `display: inline`. Du behöver känna till skillnaden för att kunna bygga en bra layout. 📖 [MDN om blocknivåinnehåll](https://developer.mozilla.org/en-US/docs/Glossary/Block-level_content) och 📖 [inlinenivåinnehåll](https://developer.mozilla.org/en-US/docs/Glossary/Inline-level_content).

| `display` | Placering | Bredd och höjd | Marginaler som påverkar placeringen |
| --- | --- | --- | --- |
| `block` | Börjar på en ny rad. | Kan anges. | Alla sidor. |
| `inline` | Följer textraden. | Påverkar inte vanliga inlineelement. Bilder är ett undantag. | Vänster och höger i horisontell text. |
| `inline-block` | Följer textraden. | Kan anges. | Alla sidor. |

📖 [MDN om display](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/display) och 📖 [marginaler](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/margin).

### Blockelement

Ett blockelement börjar på en ny rad och följs av en ny rad. Flera blockelement efter varandra staplas alltså lodrätt. Om inget annat anges tar elementet upp hela den tillgängliga bredden. Du kan ange bredd och höjd.

Exempel på element som normalt visas som block är `h1`–`h6`, `p`, `header`, `main`, `footer`, `section`, `article`, `aside`, `nav`, `ol`, `ul`, `address` och `div`.[^display]

### Inlineelement

Ett inlineelement tar bara upp den plats som innehållet behöver och följer textraden utan egna radbrytningar. `width` och `height` påverkar inte vanliga inlineelement. Marginaler över och under påverkar inte heller radens placering.

Exempel på inlineelement är `a`, `strong`, `em`, `sub`, `sup`, `code`, `label` och `span`. `img` följer också textraden, men en bild är ett ersatt element (*replaced element*) och kan därför ges bredd och höjd.

Sidan nedan visar blockelement med blå kantlinjer och inlineelement med röda kantlinjer.

![Rubriken, stycket och tre färgade lådor har blå kantlinjer och tar upp hela raden. Bilderna, den feta texten och länken har röda kantlinjer och ligger i textraden.](../.img/03-css-grunder/css-grunder-block-och-inline.png)

### inline-block

De tre färgade lådorna är blockelement och hamnar därför under varandra. Om de i stället ska ligga bredvid varandra kan du ge dem `display: inline-block`. Ett inline-block-element följer textraden som ett inlineelement men kan ges bredd, höjd och marginaler som ett blockelement.

```css
* {
  box-sizing: border-box;
}

section.box {
  display: inline-block;
  vertical-align: top;
  width: 32.5%;
  height: 10rem;
  margin-left: 1.25%;
  color: black;
  background-color: red;
}

section.box:first-child {
  margin-left: 0;
  background-color: deepskyblue;
}

section.box:last-child {
  background-color: yellow;
}
```

`vertical-align: top` gör att lådorna linjeras i överkant även när innehållet är olika högt.

![De tre färgade lådorna ligger bredvid varandra på samma rad.](../.img/03-css-grunder/css-grunder-inline-block.png)

Mellanslag och radbrytningar mellan inline-block-elementen i HTML-koden visas som ett mellanrum, ungefär lika brett som ett mellanslag. Lådorna i exemplet är tillsammans exakt 100 % breda, så mellanrummen kan göra att den sista lådan hamnar på nästa rad. Flexbox, som används i [det praktiska exemplet](#praktiskt-exempel), saknar det problemet.[^inline-block]

## Färger

En färg kan anges med ett färgnamn, ett hexadecimalt värde eller en färgfunktion som `rgb()`. CSS har 16 grundfärger som kommer från VGA-paletten: `aqua`, `black`, `blue`, `fuchsia`, `gray`, `green`, `lime`, `maroon`, `navy`, `olive`, `purple`, `red`, `silver`, `teal`, `white` och `yellow`. Totalt finns 148 färgnamn. 📖 [CSS Color om färgnamn](https://drafts.csswg.org/css-color-4/#named-colors).

```css
tr {
  background-color: yellow;
}
```

### RGB och hexadecimala värden

En färg på skärmen blandas av rött (R), grönt (G) och blått (B). Varje grundfärg anges med ett tal mellan 0 och 255. Talen skrivs ofta i det hexadecimala talsystemet, som har 16 siffror: 0–9 och a–f, där a motsvarar 10 och f motsvarar 15. Varje grundfärg behöver två hexadecimala siffror, så en färg skrivs med `#` följt av sex siffror.

| `#` | `ff` | `1a` | `b2` |
| --- | --- | --- | --- |
|  | rött | grönt | blått |

Samma färg kan skrivas `rgb(255 26 178)`; se 📖 [MDN om rgb()](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value/rgb).

| Färgnamn | Hexadecimalt värde |
| --- | --- |
| `black` | `#000000` |
| `silver` | `#c0c0c0` |
| `gray` | `#808080` |
| `white` | `#ffffff` |
| `maroon` | `#800000` |
| `red` | `#ff0000` |
| `purple` | `#800080` |
| `fuchsia` | `#ff00ff` |
| `green` | `#008000` |
| `lime` | `#00ff00` |
| `olive` | `#808000` |
| `yellow` | `#ffff00` |
| `navy` | `#000080` |
| `blue` | `#0000ff` |
| `teal` | `#008080` |
| `aqua` | `#00ffff` |

## CSS-variabler 🛠️

I större projekt används samma värden, ofta färger och typsnitt, för många olika element. Om ett värde ska ändras måste du då ändra på många ställen. Med **CSS-variabler**, som formellt heter anpassade egenskaper (*custom properties*), anger du värdet på ett ställe. 📖 [MDN om anpassade egenskaper](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Cascading_variables/Using_custom_properties).

Deklarera variabler som ska gälla hela sidan i `:root`, gärna först i stilmallen. Variabelns namn inleds med två bindestreck.

```css
:root {
  --main-font: Roboto, "Open Sans", Arial, Helvetica, sans-serif;
  --first-color: white;
  --second-color: #3a3a3a;
  --third-color: #d81e18;
  --font-color: black;
  --light-font-color: #cecece;
}
```

Använd variabeln med `var()`.

```css
body {
  font-size: 1.4rem;
  font-family: var(--main-font);
  color: var(--font-color);
  background-color: var(--first-color);
}
```

Prova ett 💻 [färdigt exempel med CSS-variabler på CodeSandbox](https://codesandbox.io/p/sandbox/reverent-moon-7dv5rr).

## Välj typsnitt, färger och layout

Nu kan du tekniken för att ändra text, färg och placering. Här får du enkla principer för att välja. Utgå från vem som ska använda sidan och vad besökaren ska göra där.

### Typsnitt som går att läsa

- Använd ett eller två typsnitt, till exempel ett för rubriker och ett för brödtext.
- Låt storleken visa vad som är viktigast. Huvudrubriken är störst, underrubriker är mindre och brödtexten minst.
- Ge brödtexten ett radavstånd på minst 1,5. Skriv värdet utan enhet, så följer avståndet med när texten blir större. 📖 [MDN om line-height](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/line-height).
- Håll raderna korta, gärna högst 80 tecken. Långa rader är svåra att följa, särskilt för den som har svårt att läsa. 📖 [W3C om hur text visas](https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html).

```css
body {
  font-family: Verdana, Arial, sans-serif;
  line-height: 1.5;
}

main {
  max-width: 65ch; /* ch är bredden på siffran 0 i typsnittet */
}
```

### Ett enkelt färgschema

Ett **färgschema** är de färger som webbplatsen använder och vad de används till. Börja med tre: en bakgrundsfärg, en textfärg och en **accentfärg** som framhäver det besökaren kan göra, till exempel länkar och knappar. Använder du accentfärgen överallt framhäver den ingenting. Spara färgerna i CSS-variabler.

```css
:root {
  --bakgrund: #f5f7fa;
  --text: #1f2933;
  --accent: #0b5c8a;
}
```

### Kontrast

**Kontrast** är skillnaden i ljushet mellan till exempel text och bakgrund. Den anges som ett förhållande från 1:1, ingen skillnad, till 21:1, svart mot vitt. Riktlinjerna i WCAG kräver på nivå AA minst

- 4,5:1 för vanlig text
- 3:1 för stor text, det vill säga minst 18 punkter (24 pixlar) eller minst 14 punkter (ungefär 18,7 pixlar) i fetstil.

| Text på vit bakgrund | Kontrast | Räcker för vanlig text? |
| --- | --- | --- |
| `#999999` | 2,85:1 | Nej |
| `#808080` | 3,95:1 | Nej |
| `#595959` | 7,0:1 | Ja |

Mät dina färger med 🌐 [WebAIM:s kontrastverktyg](https://webaim.org/resources/contrastchecker/) eller med färgväljaren i webbläsarens utvecklarverktyg. Låt inte heller färgen vara det enda som bär information. Skriv till exempel ”Fel: fyll i din e-postadress” i stället för att bara göra fältet rött, och låt länkar i löptext vara understrukna. 📖 [WCAG 2.2, kriterierna 1.4.1 och 1.4.3](https://www.w3.org/TR/WCAG22/).

### Principer för layout

| Princip | Innebär | Exempel i CSS |
| --- | --- | --- |
| **Hierarki** | Det viktigaste syns först. | Större `font-size` på huvudrubriken och accentfärg på den viktigaste knappen |
| **Närhet** | Det som hör ihop står nära varandra, med luft till resten. | Liten `margin` mellan rubrik och text, stor `margin` mellan grupperna |
| **Linjering** | Delarna ligger längs gemensamma linjer. | Samma vänsterkant för rubriker, text och bilder |
| **Upprepning** | Samma slags innehåll ser likadant ut på alla sidor. | En klass för alla knappar och en gemensam stilmall |
| **Balans** | Delarnas storlek och placering väger upp varandra, så att ingen del av sidan känns överlastad. | Lika breda kolumner eller bilder i samma storlek |

Symmetri är ett enkelt sätt att skapa balans: samma storlekar och avstånd till vänster och höger. Det sättet använder du i [miniprojekt 2](../04-responsiv-webbdesign/miniprojekt-2.md). Balans går också att skapa på andra sätt, till exempel när en stor bild vägs upp av en rubrik och ett textstycke.

### Före och efter 🛠️

De två sidorna nedan har samma innehåll men olika stilmallar. Öppna 💻 [sidan före](kod/formgivning/fore.html) och 💻 [sidan efter](kod/formgivning/efter.html) i webbläsaren och jämför.

![Sidan före. Texten är ljusgrå och centrerad, rubrikerna är röda och gröna och tiderna står i orange till höger. Länkarna går inte att skilja från texten.](../.img/03-css-grunder/css-grunder-formgivning-fore.png)

![Sidan efter. Texten är mörk och vänsterställd. Varje aktivitet har en egen vit ruta med rubrik, beskrivning, tid i fetstil och en blå knapp.](../.img/03-css-grunder/css-grunder-formgivning-efter.png)

Den andra stilmallen har ett typsnitt, få färger med god kontrast och ett gemensamt avstånd, `--luft`. Närheten visar vilken tid och vilken knapp som hör till vilken aktivitet. Prova att byta `--accent` i 💻 [stilmallen](kod/formgivning/css/efter.css) och mät kontrasten mot den vita texten på knappen.

## Praktiskt exempel

Exemplet kopplar ihop HTML och CSS på en hel sida. Öppna 💻 [exempelsidan](kod/css-exempel/index.html) i webbläsaren. Den färdiga sidan ser ut så här.

![Exempelsidan har ett svart sidhuvud med rubrik och meny, en grön låda med en logotyp till höger och tre färgade lådor bredvid varandra: blå, röd och gul.](../.img/03-css-grunder/css-grunder-praktiskt-exempel.png)

### Grundstommen

HTML-koden utan textinnehåll ser ut så här.

```html
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>Praktisk tillämpning med CSS</title>
    <link rel="stylesheet" href="css/style.css" />
  </head>
  <body>
    <header></header>
    <nav aria-label="Huvudmeny">
      <!-- Menyn -->
    </nav>
    <main>
      <section class="main-box"></section>
      <section class="box"></section>
      <section class="box"></section>
      <section class="box"></section>
    </main>
    <footer></footer>
  </body>
</html>
```

Stilmallen börjar med att ge alla element `border-box` och nollställa marginaler och utfyllnad. Teckenstorleken 62,5 % på `html` gör att 1rem motsvarar 10 px.

`body` får typsnitt och standardstorlek. `margin: auto` centrerar sidan. Sidan blir högst 100rem bred och minst 50rem. Om webbläsarfönstret är smalare än 50rem får besökaren rulla i sidled. I nästa moment anpassar du layouten till smala skärmar.

```css
* {
  box-sizing: border-box;
  margin: 0;
  padding: 0;
}

html {
  font-size: 62.5%;
}

body {
  font-size: 1.4rem;
  font-family: Arial, Verdana, sans-serif;
  margin: auto;
  min-width: 50rem;
  max-width: 100rem;
}
```

### Sidhuvudet

Sidhuvudet har en huvudrubrik och en underrubrik. Underrubriken skrivs som ett stycke, och `hgroup` grupperar den med rubriken; se 📖 [MDN om hgroup](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/hgroup).

```html
<header>
  <hgroup>
    <h1>Webbutveckling 1, CSS</h1>
    <p>Praktiskt exempel med CSS</p>
  </hgroup>
</header>
```

Sidhuvudet får svart bakgrund samt lite utfyllnad. Rubriken blir vit och underrubriken grå. Övriga värden är framprovade.

```css
header {
  background-color: black;
  padding: 1rem;
}

header h1 {
  font-size: 3rem;
  font-weight: normal;
  margin-bottom: 0.3rem;
  color: white;
}

header p {
  font-size: 1.4rem;
  font-weight: bold;
  color: gray;
  margin-left: 1.4rem;
}
```

### Menyn

En meny byggs vanligen som en onumrerad lista (`ul`) i ett `nav`-element. Varje listpunkt innehåller en länk till en undersida. Exemplet har inga undersidor, så länkarna leder till `#`. `aria-current="page"` markerar sidan som besökaren är på.

```html
<nav aria-label="Huvudmeny">
  <ul>
    <li><a href="#" aria-current="page">Hem</a></li>
    <li><a href="#">HTML</a></li>
    <li><a href="#">CSS</a></li>
    <li><a href="#">Mobile First</a></li>
    <li><a href="#">Kontakt</a></li>
  </ul>
</nav>
```

Menyn får svart bakgrund. Listpunkterna blir `inline-block`, så att menyn blir vågrät, och listtecknen tas bort. Länkarna blir block utan understrykning, så att hela ytan går att klicka på. När muspekaren ligger över en länk eller länken har fokus blir bakgrunden grå.

```css
nav {
  background-color: black;
}

nav ul li {
  display: inline-block;
  list-style-type: none;
  border: 0.1rem solid gray;
  margin-left: 1rem;
  margin-bottom: 0.5rem;
}

nav ul li a {
  display: block;
  color: white;
  padding: 0.5rem;
  text-decoration: none;
}

nav ul li a:hover,
nav ul li a:focus-visible {
  background-color: gray;
}
```

### Huvudinnehållet

`main` markerar sidans huvudinnehåll. Med `display: flex` blir `main` en flexbehållare, och sektionerna i den läggs på rad. `flex-wrap: wrap` låter dem fortsätta på nästa rad och `gap` ger mellanrum mellan dem. 📖 [MDN om flexbox](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Flexible_box_layout/Basic_concepts).

```css
main {
  display: flex;
  flex-wrap: wrap;
  gap: 1.4rem;
  margin-top: 1.4rem;
}
```

### Den första sektionen

Den första sektionen har en rubrik, en förklarande text och en bild som flyter till höger. Rubriken är en `h2`, eftersom sidans huvudrubrik redan är en `h1`. Bilden står före rubriken så att även rubriken flyter runt bilden.

```html
<section class="main-box">
  <img
    src="img/html-css.svg"
    alt="HTML och CSS"
    width="327"
    height="90"
    class="right"
  />
  <h2>Lär dig webbutveckling på ett enkelt sätt</h2>
  <p>Denna webbplats är tänkt som en resurs till kursen Webbutveckling 1.</p>
  <p>Tanken är att alla bidrar med sina kunskaper och erfarenheter.</p>
</section>
```

Först får alla sektioner gemensamma egenskaper. Därefter får rubriker och stycken i sektionerna egna regler. Klassen `right` får bilden att flyta till höger. Klassen `main-box` ger den första sektionen grön bakgrund. `flex-basis: 100%` gör att den tar upp en hel rad och `display: flow-root` gör att den omsluter den flytande bilden.

```css
section {
  padding: 0.5rem;
}

section h2 {
  font-size: 2rem;
  font-weight: normal;
  margin-bottom: 0.5rem;
}

section p {
  margin-bottom: 0.5rem;
}

img.right {
  float: right;
  margin-right: 2rem;
}

section.main-box {
  display: flow-root;
  flex-basis: 100%;
  background-color: green;
  min-height: 10rem;
}
```

### De tre lådorna

De tre övriga sektionerna har också en rubrik och en text.

```html
<section class="box">
  <h2>HTML</h2>
  <p>Lär dig grunderna i HTML på 55 minuter!</p>
</section>
<section class="box">
  <h2>CSS</h2>
  <p>CSS på 2 × 60 minuter!</p>
  <p>
    Vi går igenom de vanligaste CSS-reglerna och fördjupar oss sedan i
    animationer med CSS.
  </p>
</section>
<section class="box">
  <h2>Mobile First</h2>
  <p>Gör din webbplats tillgänglig för alla med fokus på mobila enheter.</p>
</section>
```

`flex: 1` gör att lådorna delar den återstående bredden lika. Pseudoklassen `:nth-child()` väljer ett element efter dess plats bland syskonen. Lådorna är `main`-elementets andra, tredje och fjärde barn. 📖 [MDN om :nth-child](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:nth-child).

```css
section.box {
  flex: 1;
  background-color: red;
  min-height: 10rem;
}

section.box:nth-child(2) {
  background-color: deepskyblue;
}

section.box:nth-child(4) {
  background-color: yellow;
}
```

### Sidfoten

Sidfoten innehåller bara ett kort stycke.

```html
<footer>
  <p>Webbutveckling 1, CSS</p>
</footer>
```

Skriv själv CSS-regler för sidfoten.

## Positionering

Egenskapen `position` anger hur ett element placeras på sidan. Standardvärdet är `static`, och då följer elementet det vanliga flödet. 📖 [MDN om position](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/position).

| Värde | Beskrivning |
| --- | --- |
| `static` | Elementet placeras i det vanliga flödet. `top`, `right`, `bottom`, `left` och `z-index` har ingen effekt. |
| `relative` | Elementet placeras i flödet och flyttas sedan med `top`, `right`, `bottom` och `left`. Platsen det hade upptagit lämnas tom. |
| `absolute` | Elementet tas ur flödet. I vanliga fall placeras det i förhållande till närmaste förfader med ett annat `position`-värde än `static`. |
| `fixed` | Elementet tas ur flödet och placeras normalt i förhållande till webbläsarfönstret. Det står då kvar när besökaren rullar sidan. |
| `sticky` | Elementet följer flödet tills det når en angiven gräns i rullningsområdet, till exempel `top: 0`. Det stannar där så länge det ryms i sitt innehållande block. |

`absolute` och `fixed` utgår från ett **innehållande block** (*containing block*). Även en egenskap som `transform` kan göra en förfader till innehållande block. Om ingen förfader skapar ett sådant block använder `absolute` dokumentets ursprungliga innehållande block. 📖 [MDN om innehållande block](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Display/Containing_block).

Ett vanligt mönster är att ge en behållare `position: relative` och använda `position: absolute` för ett barn. Då placeras barnet inom behållaren. Lägg till följande regler för att sätta en etikett i kortets övre högra hörn.

```css
.kort {
  position: relative;
}

.kort .etikett {
  position: absolute;
  top: 0;
  right: 0;
}
```

```html
<article class="kort">
  <h2>Kommande träff</h2>
  <p>Vi går igenom grunderna i CSS.</p>
  <span class="etikett">Ny</span>
</article>
```

Filmen 🎞️ [CSS position](https://youtu.be/kIDIATE3--w) visar hur värdena påverkar elementens placering.

Bearbetningen av originalet delas under 🌐 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Externa resurser

- 📖 [W3C om enheter i CSS](https://www.w3.org/Style/Examples/007/units.en.html) jämför när olika längdenheter passar på skärm och vid utskrift.
- 📖 [MDN om CSS-selektorer](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Selectors) beskriver alla typer av selektorer, kombinatorer och pseudoklasser.
- 🌐 [W3Schools om block- och inlineelement](https://www.w3schools.com/html/html_blocks.asp) visar exempel på elementens standardvisning.

[^css3]: Materialet kallades tidigare CSS 3. CSS har inte längre numrerade versioner som HTML. Efter CSS 2.1 delades språket upp i moduler som utvecklas var för sig och har egna nivåer (*levels*), till exempel Selectors Level 4. W3C sammanfattar vilka moduler som ingår i 📖 [CSS Snapshot](https://www.w3.org/TR/css/#css-levels).
[^favicon]: Tidigare var favicon en ICO-fil på 16 × 16 pixlar som skulle ligga i webbplatsens rot, i samma mapp som `index.html`. Det fungerar fortfarande, men i dag används ofta även större PNG- eller SVG-ikoner som anges med `link`.
[^kolon]: CSS 2 skrev pseudoelement med ett kolon, till exempel `p:first-line`. Webbläsare godtar fortfarande ett kolon för `::before`, `::after`, `::first-letter` och `::first-line`, men nyare pseudoelement fungerar bara med två kolon. Skriv därför alltid två kolon; se 📖 [CSS Pseudo-Elements om kompatibel syntax](https://drafts.csswg.org/css-pseudo-4/#compat).
[^float]: Tidigare byggdes hela sidlayouter med `float`, till exempel spalter som flöt bredvid varandra. I dag används flexbox och grid för layout och `float` främst för att låta text flyta runt bilder.
[^display]: Strängt taget har HTML-element ingen visningstyp i sig. Det är webbläsarens standardstilmall som ger dem ett `display`-värde, och du kan ändra det med CSS. Vissa element har andra standardvärden, till exempel `li` (`list-item`) och `table` (`table`).
[^inline-block]: Tidigare byggdes sådana lådrader ofta med `inline-block` eller `float`. För att undvika mellanrummen skrevs sluttaggen och nästa starttagg direkt efter varandra, som i `</section><section class="box">`. Ett formateringsverktyg som Prettier kan bryta upp sådana rader och skapa mellanrummen igen.
