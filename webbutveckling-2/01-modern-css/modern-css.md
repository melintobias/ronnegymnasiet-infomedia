---
titel: Modern CSS
kurs: webbutveckling-2
moment: 01-modern-css
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [css, css-variabler, nästling]
---

# Modern CSS

_Webbutveckling 2 · Moment 1 · Modern CSS · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

## Varför variabler och nästling

Kursens centrala innehåll omfattar ”användning av verktyg och metoder för att effektivisera kodskapande, till exempel variabler för att förenkla CSS-kod”.[^kursplan] I den här genomgången lär du dig tre sätt att göra stilmallar mer strukturerade och lättare att underhålla:

- **CSS-variabler** samlar värden som används på flera ställen.
- **Nästlade regler** håller ihop det som hör till samma del av sidan.
- **Flera filer** delar upp en stor stilmall i mindre delar.

Allt är vanlig CSS i vanliga `.css`-filer. Webbläsaren läser koden direkt, så du behöver inte installera något.[^preprocessor]

## Kom igång

1. Skapa filen `style.css` med följande kod:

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

2. Skapa en HTML-fil i samma mapp och länka in `style.css` i elementet `head`:[^type]

   ```html
   <link rel="stylesheet" href="style.css" />
   ```

3. Öppna HTML-filen i webbläsaren. Ändra värdet på `--bgcolor`, spara och ladda om sidan.

## Variabler

CSS-variabler heter egentligen _anpassade egenskaper_ (custom properties). Namnet börjar med två bindestreck, och du hämtar värdet med funktionen `var()`. Stora och små bokstäver räknas som olika, så `--bgcolor` och `--bgColor` är två variabler.[^variabler]

Variabler som ska gälla på hela sidan deklareras i `:root`, som är elementet `html`. Om samma värde används på flera ställen räcker det att ändra variabeln för att byta värdet överallt.

### Var en variabel gäller

En variabel gäller i elementet där den deklareras och ärvs av alla element inuti det. Du kan därför ge variabeln ett nytt värde i en del av sidan:

```css
:root {
  --textcolor: darkblue;
}

p {
  color: var(--textcolor);
}

footer {
  --textcolor: white;
  background-color: black;
}
```

Stycken i `footer` får vit text. Övriga stycken får mörkblå text.

### Reservvärde

Funktionen `var()` kan ta ett andra värde, som används om variabeln inte finns:

```css
h1 {
  color: var(--headingcolor, black);
}
```

### Ändra värden medan sidan visas

Variablerna finns kvar i webbläsaren och kan ändras medan sidan visas, till exempel i en mediefråga:

```css
:root {
  --margin: 4rem;
}

@media (max-width: 768px) {
  :root {
    --margin: 1rem;
  }
}

main {
  margin: 0 var(--margin);
}
```

Du kan också ändra dem med JavaScript:

```js
document.documentElement.style.setProperty("--margin", "2rem");
```

## Nästlade regler

Nästlade regler skrivs inuti varandra, så att det blir lättare att se vilka regler som hör till vad.[^nastling]

Utan nästling upprepar du `header` i varje selektor:

```css
header img {
  border: 1px solid red;
}

header nav li {
  display: inline-block;
  list-style-type: none;
}

header nav a {
  color: #0b770e;
  text-decoration: none;
}

header nav a:hover {
  color: red;
}
```

Med nästling samlas allt som hör till `header` på ett ställe:

```css
header {
  img {
    border: 1px solid red;
  }

  nav {
    li {
      display: inline-block;
      list-style-type: none;
    }

    a {
      color: #0b770e;
      text-decoration: none;

      &:hover {
        color: red;
      }
    }
  }
}
```

Båda exemplen ger samma resultat. Nästla inte djupare än du behöver. Många nivåer gör koden svårare att läsa, och reglerna blir svårare att ersätta på andra ställen i stilmallen.

### Tecknet &

Tecknet `&` står för den överordnade selektorn. Använd det när selektorn ska sitta ihop med den överordnade, till exempel vid pseudoklasser och klasser:

```css
a {
  &:hover {
    color: red;
  }

  &.active {
    font-weight: bold;
  }
}
```

Här betyder `&:hover` detsamma som `a:hover`, och `&.active` detsamma som `a.active`. Utan `&` gäller regeln i stället element inuti länken: `.active` inuti `a` betyder `a .active`.

### Nästlade mediefrågor

Även en mediefråga kan ligga inuti en regel. Då står stilen för små skärmar intill den vanliga stilen:

```css
nav {
  display: flex;

  @media (max-width: 768px) {
    display: block;
  }
}
```

## Återanvänd regler

Om flera element ska ha samma regler grupperar du selektorerna med kommatecken. Det som skiljer dem åt skriver du i egna regler:

```css
p,
h1 {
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

När bara enstaka värden skiljer sig åt kan du använda variabler. De fungerar då ungefär som parametrar till en funktion. Här har alla knappar samma regler, men klassen `danger` byter färg:

```css
.button {
  --button-color: green;

  padding: 0.5rem 1rem;
  border: 2px solid var(--button-color);
  color: var(--button-color);

  &.danger {
    --button-color: darkred;
  }
}
```

```html
<button type="button" class="button">Spara</button>
<button type="button" class="button danger">Ta bort</button>
```

## Dela upp koden i flera filer

Koden blir lättare att överblicka om du delar upp den i flera filer och läser in dem i en huvudfil med `@import`.[^import]

`variables.css`:

```css
:root {
  --bgcolor: lightgray;
  --textcolor: darkblue;
  --linkcolor: #0b770e;
}
```

`header.css`:

```css
header {
  img {
    border: 1px solid red;
  }

  nav a {
    color: var(--linkcolor);

    &:hover {
      color: red;
    }
  }
}
```

`style.css` är huvudfilen, som du länkar in i HTML-sidan:

```css
@import "variables.css";
@import "header.css";

body {
  background-color: var(--bgcolor);
  color: var(--textcolor);
}
```

Placera `@import` först i filen, före alla andra regler. Annars ignoreras raden. Variablerna i `variables.css` kan användas i alla filerna, eftersom de deklareras i `:root`.

Webbläsaren hämtar varje fil för sig och hittar de importerade filerna först när den har läst huvudfilen. Det gör ingen märkbar skillnad i små projekt. I nästa moment använder du SvelteKit, som slår ihop filerna när projektet byggs.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

[^kursplan]: Skolverket, 🌐 [ämnesplan för webbutveckling](https://syllabuswebb.skolverket.se/subject/WEBB/1/pdf#page=3), nivå 2 (WEBB2000X). I Gy11 heter kursen Webbutveckling 2 (WEUWEB02) och motsvarande innehåll är ”språk med stöd för variabler för att förenkla CSS-generering”, enligt 🌐 [SKOLFS 2017:51](https://skolfs.skolverket.se/api/document/GRUNDFORFATTNING/2017:51/pdf). Gy11 gäller elever som började gymnasiet före den 1 juli 2025.

[^preprocessor]: Tidigare krävdes en _preprocessor_, till exempel Sass, för variabler och nästling. En preprocessor är ett program som översätter ett eget språk till vanlig CSS. Du kan fortfarande stöta på sådana filer, ofta med filändelsen `.scss`, i äldre projekt.

[^type]: Tidigare skrevs ofta `type="text/css"` i `link`. Attributet behövs inte, eftersom CSS är standard för stilmallar. Se MDN, 📖 [`<link>`: The External Resource Link element](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/link).

[^variabler]: MDN, 📖 [Using CSS custom properties (variables)](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Cascading_variables/Using_custom_properties).

[^nastling]: Alla stora webbläsare stöder nästling sedan 2023. Se MDN, 📖 [Using CSS nesting](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Nesting/Using).

[^import]: MDN, 📖 [`@import`](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@import).
