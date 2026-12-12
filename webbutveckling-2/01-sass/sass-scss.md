---
titel: Sass och SCSS
kurs: webbutveckling-2
moment: 01-sass
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [sass, scss, css]
---

# Sass och SCSS

_Webbutveckling 2 · Moment 1 · Sass · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

## Varför Sass

Kursens centrala innehåll omfattar ”användning av verktyg och metoder för att effektivisera kodskapande, till exempel variabler för att förenkla CSS-kod”.[^kursplan] Sass är ett sådant verktyg. Med Sass blir stilmallarna dessutom mer strukturerade och lättare att underhålla.

## Sass, SCSS och Less

Sass är språket, och det har två syntaxer:[^syntax]

- **SCSS** (filändelsen `.scss`) bygger på CSS. Nästan all giltig CSS är också giltig SCSS. Den här genomgången använder SCSS. 📖 [Sass dokumentation om syntax](https://sass-lang.com/documentation/syntax/).
- **Den indragna syntaxen** (filändelsen `.sass`) är den ursprungliga. Den använder indrag i stället för klammerparenteser och semikolon.

Eftersom SCSS är den vanligaste syntaxen kallas den ofta för Sass. Less är ett annat språk med samma syfte.

## Så fungerar Sass

En CSS-fil styr designen på webbsidor. I Sass kan du dessutom använda variabler, nästlade regler och mixins för att skapa CSS-reglerna.

Webbläsare kan inte läsa Sass. Sass är en **preprocessor**: en kompilator översätter först scss-filen till en vanlig css-fil, som du sedan länkar in i HTML-sidan.

## Installera en Sass-kompilator i VS Code

1. Installera tillägget 🌐 [Live Sass Compiler](https://marketplace.visualstudio.com/items?itemName=glenn2223.live-sass) av Glenn Marks.[^tillagg]
2. Starta kompileringen genom att klicka på **Watch Sass** i statusfältet längst ner i VS Code.

## Arbeta med SCSS

1. Skapa filen `style.scss` med följande kod:

   ```scss
   $bgcolor: lightgray;
   $textcolor: darkblue;
   $fontsize: 1.2rem;

   body {
     background-color: $bgcolor;
     color: $textcolor;
     font-size: $fontsize;
   }
   ```

2. Spara och kontrollera att filen `style.css` har skapats i samma mapp. Det är den filen du länkar in i HTML. Varje gång du sparar scss-filen uppdateras css-filen.
3. Skapa en HTML-fil i samma mapp och länka in `style.css` i elementet `head`:[^type]

   ```html
   <link rel="stylesheet" href="style.css" />
   ```

## Grunderna i SCSS

I en scss-fil kan du blanda vanliga CSS-regler och SCSS. Avsnitten nedan går igenom grunderna med enkla kodexempel. Du kan också 💻 [testa ett färdigt exempel i CodeSandbox](https://codesandbox.io/p/sandbox/frosty-currying-ng4t43).

### Variabler

Variabelnamn börjar med `$`. En variabel som deklareras utanför alla regler är global och kan användas i hela filen. En variabel som deklareras inuti en regel gäller bara i den regeln.[^variabler]

```scss
$bgcolor: lightgray;
$textcolor: darkblue;
$fontsize: 1.2rem;

body {
  background-color: $bgcolor;
  color: $textcolor;
  font-size: $fontsize;
}
```

Om samma värde används på flera ställen räcker det att ändra variabeln för att byta värdet överallt.

CSS har också egna variabler, så kallade anpassade egenskaper (custom properties):

```css
:root {
  --bgcolor: lightgray;
  --textcolor: darkblue;
  --fontsize: 1.2rem;
}

body {
  background-color: var(--bgcolor);
  color: var(--textcolor);
  font-size: var(--fontsize);
}
```

Skillnaden är att Sass ersätter sina variabler med värdena när filen kompileras. CSS-variabler finns kvar i webbläsaren och kan ändras medan sidan visas, till exempel i en mediefråga eller med JavaScript.[^variabler]

### Nästlade regler

Nästlade regler håller ihop det som hör till samma del av sidan, så att det blir lättare att se vilka regler som hör till vad. Det är framför allt nästlingen som ger SCSS bättre struktur.[^nastling]

SCSS:

```scss
header {
  img {
    border: 1px solid red;
  }

  nav {
    ul {
      li {
        display: inline-block;
        list-style-type: none;

        a {
          text-decoration: none;
          color: #0b770e;

          &:hover {
            color: red;
          }
        }
      }
    }
  }
}
```

Resultat (CSS):

```css
header img {
  border: 1px solid red;
}
header nav ul li {
  display: inline-block;
  list-style-type: none;
}
header nav ul li a {
  text-decoration: none;
  color: #0b770e;
}
header nav ul li a:hover {
  color: red;
}
```

Allt som hör till `header` är nu samlat på ett ställe. Tecknet `&` står för den överordnade selektorn, så `&:hover` inuti `a` blir `a:hover`. Så skriver du pseudoklasser i nästlade regler.

### Arv med @extend

Om vissa regler återkommer kan du samla dem i en klass och låta andra selektorer ärva dem med `@extend`.

SCSS:

```scss
.basic-font {
  color: green;
  font-family: Arial, Helvetica, sans-serif;
}

p {
  @extend .basic-font;
  font-size: 1.2rem;
  margin: 0.2rem;
}

h1 {
  @extend .basic-font;
  font-size: 2.2rem;
  margin: 0.5rem 0.4rem 0.8rem 0.4rem;
}
```

Resultat (CSS):

```css
.basic-font,
h1,
p {
  color: green;
  font-family: Arial, Helvetica, sans-serif;
}

p {
  font-size: 1.2rem;
  margin: 0.2rem;
}

h1 {
  font-size: 2.2rem;
  margin: 0.5rem 0.4rem 0.8rem 0.4rem;
}
```

### Återanvänd regler med @mixin

En mixin är ett namngivet block med regler som du infogar med `@include`. I det enklaste fallet liknar det arv, men reglerna kopieras in i varje selektor i stället för att selektorerna grupperas. Den stora skillnaden är att en mixin kan ta parametrar, precis som en funktion i programmering.

**Utan parameter**

SCSS:

```scss
@mixin basic-font {
  color: green;
  font-family: Arial, Helvetica, sans-serif;
}

p {
  @include basic-font;
  font-size: 1.2rem;
  margin: 0.2rem;
}

h1 {
  @include basic-font;
  font-size: 2.2rem;
  margin: 0.5rem 0.4rem 0.8rem 0.4rem;
}
```

Resultat (CSS):

```css
p {
  color: green;
  font-family: Arial, Helvetica, sans-serif;
  font-size: 1.2rem;
  margin: 0.2rem;
}

h1 {
  color: green;
  font-family: Arial, Helvetica, sans-serif;
  font-size: 2.2rem;
  margin: 0.5rem 0.4rem 0.8rem 0.4rem;
}
```

**Med parameter**

SCSS:

```scss
@mixin basic-font($color) {
  color: $color;
  font-family: Arial, Helvetica, sans-serif;
}

p {
  @include basic-font(green);
  font-size: 1.2rem;
  margin: 0.2rem;
}

h1 {
  @include basic-font(#aeaeae);
  font-size: 2.2rem;
  margin: 0.5rem 0.4rem 0.8rem 0.4rem;
}
```

Resultat (CSS):

```css
p {
  color: green;
  font-family: Arial, Helvetica, sans-serif;
  font-size: 1.2rem;
  margin: 0.2rem;
}

h1 {
  color: #aeaeae;
  font-family: Arial, Helvetica, sans-serif;
  font-size: 2.2rem;
  margin: 0.5rem 0.4rem 0.8rem 0.4rem;
}
```

### Dela upp koden i flera filer med @use

Koden blir lättare att överblicka om du delar upp den i flera filer och läser in dem i en huvudfil med `@use`.[^import] En fil som bara ska läsas in av andra scss-filer kallas en _partial_. Dess namn börjar med understreck, till exempel `_header.scss`, och Sass skapar då ingen egen css-fil av den.[^partial]

`_header.scss`:

```scss
header {
  img {
    border: 1px solid red;
  }

  nav {
    ul {
      li {
        display: inline-block;
        list-style-type: none;

        a {
          text-decoration: none;
          color: #0b770e;

          &:hover {
            color: red;
          }
        }
      }
    }
  }
}
```

`style.scss` läser in `_header.scss`. Understrecket och filändelsen utelämnas. Placera `@use` före stilreglerna. `@forward` och variabler som används för konfiguration får stå före `@use`. 📖 [Sass dokumentation om `@use`](https://sass-lang.com/documentation/at-rules/use/).

```scss
@use "header";

$bgcolor: lightgray;
$textcolor: darkblue;
$fontsize: 1.2rem;

@mixin basic-font($color) {
  color: $color;
  font-family: Arial, Helvetica, sans-serif;
}

body {
  background-color: $bgcolor;
  color: $textcolor;
  font-size: $fontsize;
}

p {
  @include basic-font(green);
  font-size: 1.2rem;
  margin: 0.2rem;
}

h1 {
  @include basic-font(#aeaeae);
  font-size: 2.2rem;
  margin: 0.5rem 0.4rem 0.8rem 0.4rem;
}
```

Resultat (`style.css`):

```css
header img {
  border: 1px solid red;
}
header nav ul li {
  display: inline-block;
  list-style-type: none;
}
header nav ul li a {
  text-decoration: none;
  color: #0b770e;
}
header nav ul li a:hover {
  color: red;
}

body {
  background-color: lightgray;
  color: darkblue;
  font-size: 1.2rem;
}

p {
  color: green;
  font-family: Arial, Helvetica, sans-serif;
  font-size: 1.2rem;
  margin: 0.2rem;
}

h1 {
  color: #aeaeae;
  font-family: Arial, Helvetica, sans-serif;
  font-size: 2.2rem;
  margin: 0.5rem 0.4rem 0.8rem 0.4rem;
}
```

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

[^kursplan]: Skolverket, 🌐 [ämnesplan för webbutveckling](https://syllabuswebb.skolverket.se/subject/WEBB/1/pdf#page=3), nivå 2 (WEBB2000X). I Gy11 heter kursen Webbutveckling 2 (WEUWEB02) och motsvarande innehåll är ”språk med stöd för variabler för att förenkla CSS-generering”, enligt 🌐 [SKOLFS 2017:51](https://skolfs.skolverket.se/api/document/GRUNDFORFATTNING/2017:51/pdf). Gy11 gäller elever som började gymnasiet före den 1 juli 2025.

[^syntax]: Sass, 📖 [Syntax](https://sass-lang.com/documentation/syntax/).

[^tillagg]: Det ursprungliga tillägget med samma namn, av Ritwick Dey, underhålls inte längre och har ersatts av Glenn Marks version (💻 [vscode-live-sass-compiler](https://github.com/glenn2223/vscode-live-sass-compiler)). Du kan också köra den officiella kompilatorn i terminalen med `npx sass --watch style.scss style.css`, vilket kräver Node.js. Se 📖 [Install Sass](https://sass-lang.com/install/). Frivillig fördjupning: npm är inte den enda pakethanteraren för JavaScript. 🌐⭐ [pnpm](https://pnpm.io/motivation) sparar varje paketversion en gång på datorn och delar den mellan projekten, vilket sparar tid och diskutrymme. 🌐⭐ [Yarn](https://yarnpkg.com/) är ett äldre alternativ som många befintliga projekt använder. 🌐⭐ [Bun](https://bun.sh/) och 🌐⭐ [Deno](https://deno.com/) är egna JavaScript-körmiljöer med inbyggd pakethanterare. Alla läser `package.json` men har egna kommandon och låsfiler, till exempel `pnpm-lock.yaml` i stället för `package-lock.json`. Motsvarigheten till `npx` heter `pnpm dlx` i pnpm och `bunx` i Bun. Kursen använder npm eftersom det följer med Node.js.

[^type]: Tidigare skrevs ofta `type="text/css"` i `link`. Attributet behövs inte, eftersom CSS är standard för stilmallar. Se MDN, 📖 [`<link>`: The External Resource Link element](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/link).

[^variabler]: Sass, 📖 [Variables](https://sass-lang.com/documentation/variables/).

[^nastling]: CSS har numera också inbyggd nästling, som alla stora webbläsare stöder sedan 2023. Se MDN, 📖 [CSS nesting](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Nesting).

[^import]: Tidigare användes `@import "header";`. Regeln `@import` är föråldrad sedan Dart Sass 1.80.0 (oktober 2024) och kommer att tas bort i Dart Sass 3.0.0. Till skillnad från `@import` läser `@use` in varje fil bara en gång, och variabler och mixins från filen hamnar i en egen namnrymd, till exempel `header.$farg`. Se Sass, 📖 [Breaking Change: `@import` and global built-in functions](https://sass-lang.com/d/import) och 📖 [`@use`](https://sass-lang.com/documentation/at-rules/use/).

[^partial]: Sass, 📖 [`@use`: Partials](https://sass-lang.com/documentation/at-rules/use/#partials).
