---
titel: SvelteKit
kurs: webbutveckling-2
moment: 02-sveltekit
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: original
taggar: [sveltekit, svelte, javascript, komponenter, reaktivitet]
licens: CC-BY-NC-4.0
---

# SvelteKit

_Webbutveckling 2 · Moment 2 · SvelteKit · Genomgång · [Henrik Bygren](https://github.com/ByHe) och [Tobias Melin](https://github.com/melintobias)_

Genomgången bygger på Svelte 5 och SvelteKit 3.[^versioner] Kapitel 3, om API:er och backend med SvelteKit, finns i [momentet SvelteKit och API](../05-sveltekit-api/sveltekit-api.md).

## 1 Om SvelteKit

SvelteKit är ett front-end-ramverk som bygger på Svelte. Till skillnad från Svelte kan SvelteKit även rendera sidinnehåll på servern. Det minskar behovet av en separat backend för att skapa dynamiskt innehåll.

Svelte och SvelteKit är öppen källkod och skapades av **Rich Harris**. Sedan 2021 är han anställd på heltid av företaget Vercel för att utveckla Svelte.[^vercel] I de här filmerna förklarar han sina tankar om Svelte och frontendutveckling:

- 🎞️ [The Future of Svelte (Interview with Rich Harris)](https://youtu.be/uQntFkK8Z54)
- 🎞️ [Rich Harris – Rethinking reactivity](https://www.youtube.com/watch?v=AdNJ3fydeao)
- 🌐 [Have Single-Page Apps Ruined the Web?](https://css-tricks.com/have-single-page-apps-ruined-the-web-transitional-apps/)[^spa-film]

### Resurser

Det här är de resurser jag själv använder mest och rekommenderar, framför allt när du vill gå vidare och lära dig mer:

- 📖⭐ [Svelte-handledningen](https://svelte.dev/tutorial/svelte/welcome-to-svelte)
- 📖⭐ [SvelteKits dokumentation](https://svelte.dev/docs/kit/introduction)

### Vad är ett front-end-ramverk

Ett front-end-ramverk förenklar utvecklingen av dynamiska webbsidor där det behövs mycket JavaScript. Allt som går att göra med ett ramverk går också att göra med ”ren” HTML, CSS och JavaScript. Problemet är att koden blir svår att strukturera när sidorna blir mer komplexa. Ramverken gör det enklare och snabbare att utveckla strukturerat, även om det i början kan kännas tvärtom. Så är det med allt nytt.

Rich Harris kallar hellre Svelte för ett bibliotek eller en kompilator än för ett ramverk.

### Olika front-end-ramverk

Några kända front-end-ramverk är:

- React
- Vue
- Angular
- Svelte

React är det mest använda, före bland andra Angular och Vue.[^undersokning] Svelte släpptes 2016 och är mindre spritt men har ett gott rykte bland utvecklare.

### Metaramverk

Ett metaramverk bygger ”ovanpå” ett annat ramverk. SvelteKit bygger på Svelte. Svelte används för att skapa komponenter, medan SvelteKit är en miljö för hela projekt med sidor, routning, komponenter och rendering på servern. Även andra front-end-ramverk har metaramverk:

| Ramverk | Metaramverk |
| ------- | ----------- |
| React   | Next.js     |
| Vue     | Nuxt        |
| Svelte  | SvelteKit   |

### Varför SvelteKit

Jag har valt SvelteKit eftersom det är lättare att komma igång med än de andra ramverken. Det kan man förstås ha olika åsikter om.

Vill du lära dig ett ramverk för att bli attraktiv på arbetsmarknaden är React det vanligaste valet. Ramverken liknar dock varandra. Det som skiljer är främst syntaxen och tekniken bakom, medan sättet att strukturera koden är likartat.

### Vilka förkunskaper krävs

Webbläsare förstår bara ”ren” HTML, CSS och JavaScript. Det är dessa som ramverken till slut genererar, så du behöver kunna dem för att lära dig och förstå ett front-end-ramverk.

### Single Page Application (SPA)

Många ramverk skapar så kallade _single page applications_ (SPA). Hela webbplatsen består då av en enda sida som laddar in olika innehåll beroende på hur besökaren navigerar. SvelteKit renderar som standard först sidan på servern och fungerar sedan som en SPA i webbläsaren. Det ger snabb första laddning och snabb navigering.[^rendering]

### Webben som plattform

Webben uppfanns 1989 som ett system för dokument med länkar.[^historia] I dag är den en _plattform_ för applikationer av många slag: samma webbläsare kan öppna en tidning, ett ordbehandlingsprogram, ett spel och en bank. Det som skiljer är var innehållet skapas och vad lösningen behöver kunna.

| Typ | Så fungerar den | Passar till |
| --- | --- | --- |
| Statisk webbplats | Sidorna är färdiga filer som är lika för alla. | Portfolio, dokumentation, föreningssida |
| Serverrenderad webbapplikation | Servern skapar sidan vid varje anrop. | Nyhetssajt, webbutik |
| SPA | Webbläsaren skapar sidorna med JavaScript och hämtar data från ett API. | Verktyg där användaren arbetar länge på samma sida, till exempel en karta |
| Progressiv webbapp (PWA) | En webbapplikation som går att installera och kan fungera utan nätverk.[^pwa] | Miniräknare, anteckningar, biljetter |
| Hybridapp | Webbteknik som paketeras som ett vanligt program. | Samma program för flera operativsystem |

Gränserna är inte skarpa. SvelteKit kan rendera en sida på servern, göra nästa sida statisk och fungera som en SPA mellan dem.

Jämfört med ett vanligt program, en _native app_, har webben flera fördelar. Användaren behöver bara en adress, uppdateringar kan normalt distribueras utan manuell installation och samma kod fungerar på olika enheter. I gengäld får en webbapplikation inte använda allt i datorn eller mobilen, och många funktioner kräver nätverk. Ställ fyra frågor när du väljer typ:

1. Ändras innehållet ofta, eller är det olika för olika användare?
2. Behöver sidan hittas av sökmotorer och visas snabbt första gången?
3. Ska lösningen fungera utan nätverk?
4. Vilka enheter har målgruppen, och vad på enheten behöver lösningen använda?

#### Begrepp

| Begrepp | Betydelse |
| --- | --- |
| Rendering | Att skapa HTML av komponenter och data. Det kan ske på servern (SSR), i webbläsaren (CSR) eller när projektet byggs (förrendering). |
| Hydrering | När JavaScript i webbläsaren tar över en sida som servern har renderat och kopplar händelser till den. |
| Routning | Att koppla en adress till en sida. I SvelteKit styrs det av katalogerna i `src/routes`. |
| Endpoint | En adress som ett program anropar för att hämta eller skicka data. |
| Adapter | Det som anpassar ett byggt SvelteKit-projekt till platsen där det ska köras, till exempel Node.js. |
| Service worker | Ett skript som ligger mellan webbapplikationen och nätverket och till exempel kan spara filer för användning utan nätverk.[^sw] |

Rendering, hydrering och routning förklaras även i 📖 [SvelteKits ordlista](https://svelte.dev/docs/kit/glossary).

### Bra att veta om kursen

Kursen utgår från Linux-distributionen **Manjaro**, men du kan lika gärna använda Windows, macOS eller en annan distribution. Det som skiljer är främst installationen av programvara i början av kursen.

Kursen förutsätter att **VS Code**, **”Code – OSS”** eller **VSCodium** är installerat, men andra utvecklingsmiljöer fungerar också.

**Webbplats:** 🌐 [sveltekit.egyweb.se](https://sveltekit.egyweb.se/) visar hur projektet i kursen kommer att se ut.

**Filmer:** SvelteKit skapar många filer och kataloger, och ramverkets struktur är svår att förstå enbart från text. Därför hör de flesta avsnitten ihop med en film.

**Extramaterial:** När du lär dig ett nytt ramverk är det viktigt att fokusera på grunderna. Därför finns ett separat dokument med [tips och trix](snabbguide.md).

## 2.1 Skapa en utvecklingsmiljö för SvelteKit

Film: 🎞️ [1 Installera NodeJS och NPM](https://youtu.be/LQHJAWjGMZg)

### Vad är Node.js och varför behövs det

Node.js gör det möjligt att köra JavaScript på datorn som ett ”vanligt” programmeringsspråk, utanför webbläsaren. Det har gjort JavaScript populärt även i backend, alltså i serverskript för webbapplikationer. SvelteKit körs med hjälp av Node.js.

### Vad är npm

npm (_Node Package Manager_) hanterar Node.js-paket. Du behöver npm för att skapa, installera och köra SvelteKit-projekt och för att bygga Svelte-koden till en webbapplikation.[^pakethanterare]

### Installera Node.js och npm i Manjaro

SvelteKit 3 kräver Node.js 22.17 eller senare.[^node-version] Installera helst den senaste LTS-versionen (_long-term support_).

**Via skrivbordet**

1. Öppna **Lägg till/ta bort program** och sök efter `nodejs-lts`.
2. Välj den senaste versionen och installera den.
3. Sök efter `npm` och installera det också.

**Via terminalen**

1. Sök efter de LTS-versioner som finns:[^systempaket]

   ```sh
   pacman -Ss nodejs-lts
   ```

2. Installera den senaste, till exempel `nodejs-lts-krypton` (Node.js 24), tillsammans med npm:[^npm-arch]

   ```sh
   sudo pacman -Syu nodejs-lts-krypton npm
   ```

### Installera Node.js och npm på Windows eller macOS

Ladda ner och installera LTS-versionen från 📖 [nodejs.org](https://nodejs.org/en/download/). Där följer npm med.

### Förbered VS Code för Svelte

Installera tillägget 🌐 [Svelte for VS Code](https://marketplace.visualstudio.com/items?itemName=svelte.svelte-vscode).

![Tillägget Svelte for VS Code i VS Code](../.img/02-sveltekit/sveltekit-vscode-svelte.png)

_Bild: Henrik Bygren. Källa: kursmaterialet 🌐 [SvelteKit Tutorial](https://sveltekit.egyweb.se/). Licens: 🌐 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)._

## 2.2 Skapa och kör ett SvelteKit-projekt

Film: 🎞️ [2 Skapa och distribuera SvelteKit-projekt](https://youtu.be/0-b58iWLPZQ)

### Skapa ett nytt projekt

Skapa en katalog för projektet, till exempel `app-1`, och öppna den i VS Code. Öppna en terminal i VS Code och skapa projektet:

```sh
npx sv create
```

Besvara frågorna så här:

| Fråga                                                           | Svar                  |
| --------------------------------------------------------------- | --------------------- |
| Where would you like your project to be created?                | `./`                  |
| Which template would you like?                                  | **SvelteKit minimal** |
| Add type checking with TypeScript?                              | **No**                |
| What would you like to add to your project?                     | Inget                 |
| Which package manager do you want to install dependencies with? | **npm**               |

Jag svarar nej på TypeScript eftersom vi inte använder det i kursen. TypeScript är JavaScript med datatyper: när du deklarerar en variabel anger du även datatypen, ungefär som i Java. Det är inte svårt och något du bör lära dig senare.

Nu bör projektkatalogen se ut så här. Katalogerna och filerna går vi igenom i avsnitt 2.3.

![Projektkatalogen i VS Code efter npx sv create](../.img/02-sveltekit/sveltekit-projektmapp.png)

_Bild: Henrik Bygren. Källa: kursmaterialet 🌐 [SvelteKit Tutorial](https://sveltekit.egyweb.se/). Licens: 🌐 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)._

### Testkör projektet under utveckling

Det nya projektet har redan en startsida, `src/routes/+page.svelte`, så du kan testa det direkt. Skriv i terminalen:

```sh
npm run dev
```

Utvecklingsservern använder normalt port 5173. Öppna <http://localhost:5173> i webbläsaren. När du sparar uppdaterar Vite berörda moduler eller laddar om sidan om ändringen kräver det. 📖 [Vites dokumentation om HMR](https://vite.dev/guide/features.html#hot-module-replacement).

Stäng servern med **Ctrl + C** i terminalen.

### Bygg applikationen för publicering

SvelteKit kan publicera en applikation på flera sätt. Den byggs med en _adapter_, och olika adaptrar bygger för olika miljöer.[^adaptrar]

#### Fristående applikation som körs av Node.js

Det här är det sätt jag själv föredrar, men vilket som passar bäst beror på miljön. Installera först Node-adaptern:

```sh
npm install -D @sveltejs/adapter-node
```

Ange sedan att Node-adaptern ska användas när projektet byggs. Öppna `vite.config.js` och ändra `adapter-auto` till `adapter-node` på första raden:[^vite-config]

```js
import adapter from "@sveltejs/adapter-node";
import { sveltekit } from "@sveltejs/kit/vite";
import { defineConfig } from "vite";

export default defineConfig({
  plugins: [
    sveltekit({
      compilerOptions: {
        // Force runes mode for the project, except for libraries. Can be removed in svelte 6.
        runes: ({ filename }) =>
          filename.split(/[/\\]/).includes("node_modules") ? undefined : true,
      },
      adapter: adapter(),
    }),
  ],
});
```

Bygg applikationen:

```sh
npm run build
```

Nu skapas katalogen `build` med själva appen, som kan köras fristående utan någon annan webbserver. Starta den med:

```sh
node build/index.js
```

Appen körs nu på <http://localhost:3000>.[^port] Vill du använda en annan port, till exempel 5000, skriver du:[^windows-port]

```sh
PORT=5000 node build/index.js
```

Den byggda appen påverkas inte när du ändrar koden och testkör med `npm run dev`. För att få med ändringarna måste du bygga om med `npm run build`.

#### Distribuera Node-appen

För att köra appen på en server eller en annan dator flyttar du katalogen `build` och filerna `package.json` och `package-lock.json`.

![Katalogen build och filen package.json som ska flyttas](../.img/02-sveltekit/sveltekit-distribuera-build.png)

_Bild: Henrik Bygren. Källa: kursmaterialet 🌐 [SvelteKit Tutorial](https://sveltekit.egyweb.se/). Licens: 🌐 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)._

Installera sedan de paket som appen behöver i drift. Kör kommandot i samma katalog som `package.json`:[^distribuera]

```sh
npm ci --omit dev
```

Starta därefter appen som tidigare:

```sh
node build/index.js
```

## 2.3 Projektets kataloger och filer

Film: 🎞️ [3 SvelteKit-mallen, filer och kataloger](https://youtu.be/VrNsiurWDRY)

Här går vi igenom de viktigaste katalogerna och filerna, med fokus på att snabbt komma igång. I slutet lägger vi till några kataloger och filer i mallen, bland annat en global stilmall.[^film-scss]

### Filstrukturen

```mermaid
flowchart LR
    n0["app-1/"]
    n0 --- n1["node_modules/"]
    n0 --- n2["src/"]
    n2 --- n3["lib/"]
    n3 --- n4["assets/"]
    n4 --- n5["favicon.svg"]
    n3 --- n6["index.js"]
    n2 --- n7["routes/"]
    n7 --- n8["+layout.svelte"]
    n7 --- n9["+page.svelte"]
    n2 --- n10["app.html"]
    n0 --- n11["static/"]
    n11 --- n12["robots.txt"]
    n0 --- n13[".gitignore"]
    n0 --- n14[".npmrc"]
    n0 --- n15["jsconfig.json"]
    n0 --- n16["package-lock.json"]
    n0 --- n17["package.json"]
    n0 --- n18["README.md"]
    n0 --- n19["vite.config.js"]
```

### Kataloger i ordning efter hur mycket vi använder dem

#### src

Här ligger filerna som vi kodar i. I underkatalogen `routes` ligger sidorna (`+page.svelte`) som webbappen består av. I `lib` lägger vi komponenter och annan kod som delas mellan sidorna. Filer i `lib` importeras med aliaset `#lib`, till exempel `#lib/components/Nav.svelte`.[^lib]

#### static

Här lägger du statiska filer som bilder. Sökvägen till filerna blir som om de låg direkt i webbroten: `static/bild.png` nås som `/bild.png`.

#### node_modules

Här ligger de paket som projektet kräver, både de som installerades med projektet och de du installerar under utvecklingen. Katalogen ska du aldrig ändra i.

### Filer och deras funktioner

#### app.html

Sidmallen som alla sidor renderas i. Den behöver du sällan ändra.

#### Filerna i src/routes

`+page.svelte` direkt i `routes` är startsidan. Varje ny sida får en egen underkatalog i `routes`, och katalogens namn blir sidans sökväg. Ge därför katalogerna lämpliga namn.

En sida i `src/routes/om/+page.svelte` visas alltså på <http://localhost:5173/om>. Det kallas att sidorna _routas_ efter katalognamnet.

`+layout.svelte` är en gemensam mall för sidorna. Den går vi igenom i avsnitt 2.4.

#### package.json

Projektets namn, de viktigaste paketen och skript som `dev` och `build`. Titta gärna i filen för att förstå vad som händer när du kör `npm run dev`. npm uppdaterar filen när du installerar paket.

#### package-lock.json

En lista med exakta versioner av alla paket som projektet använder. npm skapar och uppdaterar filen, och du ska inte ändra i den.

#### vite.config.js

Här konfigureras Vite och SvelteKit, till exempel vilken adapter som används när projektet byggs. Vi ändrar i filen när det behövs.

#### jsconfig.json

Inställningar som gör att VS Code förstår projektets JavaScript, till exempel aliaset `#lib`.

#### .gitignore

De filer och kataloger som Git ska ignorera. Bland annat ska `node_modules` aldrig vara med. Innehållet återskapas med `npm install` utifrån `package.json` och `package-lock.json`.

#### README.md

Underskatta inte den här filen. Här finns mycket hjälp.

### Utvidga projektmallen

Det här avsnittet skapar kataloger och filer som vi behöver i de flesta SvelteKit-projekt. Gör det i varje nytt större projekt.

#### Katalogen components (src/lib/components)

Skapa katalogen `components` i `src/lib`. Där lägger vi senare våra komponenter.

#### Filen global.css (src/lib/global.css)

Skapa filen `global.css` direkt i `src/lib`. Ibland används namnet `app.css` i stället, vilket inte spelar någon roll.

Gör ett test för att se att allt fungerar. Skriv in följande i `global.css`:

```css
section {
  p {
    color: green;
  }
}
```

Importera `global.css` i `src/routes/+layout.svelte`, som redan finns i mallen:

```svelte
<script>
  import favicon from "#lib/assets/favicon.svg";
  import "#lib/global.css";

  let { children } = $props();
</script>

<svelte:head>
  <link rel="icon" href={favicon} />
</svelte:head>

{@render children()}
```

Lägg till en `section` sist i `src/routes/+page.svelte`:

```svelte
<section>
  <p>Hej på dig!</p>
</section>
```

Starta `npm run dev`. Texten ”Hej på dig!” ska nu vara grön.

## 2.4 Sidor och komponenter

Film: 🎞️ [4 Sidor, komponenter och layout](https://youtu.be/VAZvWe9LhUw)

### Komponenter

I SvelteKit, liksom i React, arbetar man med komponenter. En komponent är en avgränsad del av en webbsida, till exempel en meny, en lista eller en sidfot. Sidor byggs upp av komponenter, och större komponenter byggs ofta av mindre.

Utan ramverk är det vanligt att dela upp koden så att HTML, CSS och JavaScript ligger i olika filer som länkas in i `index.html`.

```mermaid
flowchart RL
    css[style.css] --> html[index.html]
    js[script.js] --> html
```

Med komponenter bryter du i stället ner sidan i mindre, logiska delar. Varje komponent är fristående, och dess HTML, CSS och JavaScript ligger i samma fil.

```mermaid
flowchart RL
    nav[Nav] --> header[Header] --> html[index.html]
    footer[Footer] --> html
```

Komponenter har filändelsen `.svelte` och namn som börjar med versal, så att de skiljer sig från HTML-taggar. Så här länkar komponenten `Header.svelte` in komponenten `Nav.svelte`:

```svelte
<script>
  import Nav from "#lib/components/Nav.svelte";
</script>

<header>
  <h1>Välkommen</h1>
  <Nav />
</header>

<style>
  /* CSS-regler för komponenten */
</style>
```

### Sidor

I SvelteKit är sidor och komponenter samma sak. Skillnaden är att en sida heter `+page.svelte` och ligger i `src/routes`, så att den kan visas genom att du anger sökvägen i webbläsaren. Varje sida ligger i en egen katalog med ett lämpligt namn.

#### Sidor renderas i app.html

Sidorna renderas i `app.html`. Du kan tänka dig att sidans kod klistras in där `%sveltekit.body%` står.

![En sida i +page.svelte renderas i app.html: svelte:head hamnar i head och resten i body](../.img/02-sveltekit/sveltekit-app-html.png)

_Bild: Henrik Bygren, bearbetad av Tobias Melin. Källa: kursmaterialet 🌐 [SvelteKit Tutorial](https://sveltekit.egyweb.se/). Licens: 🌐 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)._

En sida är bara en del av dokumentet och har ingen egen `head`. Med `<svelte:head>` lägger du till element i dokumentets `head`, till exempel sidans titel:[^svelte-head]

```svelte
<svelte:head>
  <title>Sida</title>
</svelte:head>
```

#### Gemensam layout med +layout.svelte

Ofta har flera sidor samma komponenter, till exempel sidhuvud och sidfot. I stället för att lägga in dem på varje sida använder du mallen `+layout.svelte`, som ligger i `src/routes`.

`+layout.svelte` renderar de gemensamma komponenterna. Sidan länkas in i mallen med `let { children } = $props()` och `{@render children()}`, och resultatet renderas i `app.html`.

Bilden visar hur komponenterna `Header.svelte` och `Footer.svelte`, sidan `+page.svelte` och stilmallen `global.css` länkas in i `+layout.svelte`.[^bild-lib]

![Header, Footer, sidan och global.css länkas in i +layout.svelte, som renderas i app.html](../.img/02-sveltekit/sveltekit-layout.png)

_Bild: Henrik Bygren, bearbetad av Tobias Melin. Källa: kursmaterialet 🌐 [SvelteKit Tutorial](https://sveltekit.egyweb.se/). Licens: 🌐 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)._

## 2.5 Första webbapplikationen

Film: 🎞️ [5.1 Första applikationen](https://youtu.be/ovea2Lhcbds)

Hämta bilderna till projektet från 🌐 [sveltekit.egyweb.se/images](https://sveltekit.egyweb.se/images) och spara dem i katalogen `static`. Bilderna har licensen 🌐 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Upphovspersonen anges inte på webbplatsen.

Hela koden finns i exempelprojektet 💻 [app-1](kod/app-1/). Där det blir för mycket kod att visa här länkar jag till filerna i projektet.

Fokus ligger på att lära sig arbeta med SvelteKit. Därför förklarar jag inte ren HTML och CSS, som du redan kan, utan bara kod som är specifik för SvelteKit. Titta framför allt på filmen.

På 🌐 [sveltekit.egyweb.se](https://sveltekit.egyweb.se) ser du hur webbapplikationen är tänkt att se ut. Innehållet bestämmer du själv.

### Stilmallen global.css

Öppna `src/lib/global.css` från avsnitt 2.3 (skapa den om den saknas) och ersätt innehållet med koden i 💻 [global.css](kod/app-1/src/lib/global.css).

### Skapa sidor

Utöver startsidan direkt i `src/routes` skapar vi två sidor i katalogerna `course` och `about`. Deras sökvägar blir <http://localhost:5173/course> och <http://localhost:5173/about>. Eftersom sidorna i SvelteKit routas och får egna sökvägar är det lätt att länka till dem, vilket annars kan vara ett problem i en SPA.

**src/routes/+page.svelte** (ersätt innehållet i den befintliga sidan)

```svelte
<svelte:head>
  <title>SvelteKit Tutorial</title>
</svelte:head>

<main>
  <h1>SvelteKit Tutorial</h1>
  <picture>
    <source type="image/webp" srcset="/evolution-js.webp" />
    <img src="/evolution-js.png" alt="Frontendutvecklingens historia" />
  </picture>
  <article>
    <h2>Om denna sida</h2>
    <p>Sidan används och utvecklas i samband med en utbildning i SvelteKit.</p>
    <p>
      Förhoppningsvis blir sidan så småningom en permanent utbildningssida.
    </p>
  </article>
</main>

<style>
  picture {
    display: inline-block;
    background-color: aliceblue;
    padding: 2rem;
  }

  img {
    width: 100%;
    max-width: 800px;
  }
</style>
```

**src/routes/course/+page.svelte**

```svelte
<svelte:head>
  <title>Lär dig SvelteKit</title>
</svelte:head>

<main>
  <h1>Lär dig SvelteKit</h1>
  <article>
    <h2>Vad är SvelteKit</h2>
    <p>
      Läs dokumentationen på <a href="https://svelte.dev/docs/kit">
        svelte.dev/docs/kit
      </a>.
    </p>
  </article>
</main>
```

**src/routes/about/+page.svelte**

```svelte
<svelte:head>
  <title>Om SvelteKit Tutorial</title>
</svelte:head>

<main>
  <h1>Om</h1>
  <article>
    <h2>Licenser</h2>
    <p>
      Allt material till kursen och på webbplatsen får fritt spridas och ändras,
      dock inte för kommersiellt bruk. Vinstdrivande skolor och företag får
      alltså inte använda materialet.
    </p>
    <p>Undantag gäller vissa bilder som har en annan licens.</p>
    <a rel="license" href="https://creativecommons.org/licenses/by-nc/4.0/">
      <img
        alt="Creative Commons-licens"
        src="https://i.creativecommons.org/l/by-nc/4.0/88x31.png"
      />
    </a>
  </article>
</main>
```

Starta `npm run dev` och testa sidorna genom att skriva in sökvägarna i webbläsarens adressfält: <http://localhost:5173>, <http://localhost:5173/course> och <http://localhost:5173/about>.

### Komponenter

Alla sidor behöver en meny, ett sidhuvud och en sidfot. Dem skapar vi som komponenter i `src/lib/components`:

- **Header**
  - **Nav** (länkas in i Header)
- **Footer**

En komponent skrivs i HTML, CSS och JavaScript på samma sätt som en sida. Skillnaden är att den inte ligger i `src/routes` och att namnet börjar med versal.

#### Komponenten Nav

Skapa filen `Nav.svelte` i `src/lib/components`. Skapa katalogerna `lib` och `components` om de saknas. Menyn består av elementen `nav`, `ul`, `li` och `a` och en stilmall. Så här ser HTML-koden ut till att börja med:

```svelte
<nav>
  <button type="button">
    <img src="/btn-menu.svg" alt="Meny" height="25" />
  </button>
  <ul>
    <li><a href="/">Hem</a></li>
    <li><a href="/course">Kurs</a></li>
    <li><a href="/about">Om</a></li>
  </ul>
</nav>
```

Stilmallen finns i 💻 [Nav.svelte](kod/app-1/src/lib/components/Nav.svelte). Där finns också JavaScript-koden från avsnittet [Menyn i Nav](#menyn-i-nav) nedan.

#### Komponenten Header

Skapa filen `Header.svelte` i `src/lib/components`. Header importerar komponenten `Nav.svelte` och placerar den med taggen `<Nav />`:

```svelte
<script>
  import Nav from "./Nav.svelte";
</script>

<header>
  <img src="/svelteEGY.svg" alt="" height="50" />
  <h1>
    <span class="spacing"><span class="dark">SVELTE</span>KIT</span>.egyweb.se
  </h1>
  <Nav />
</header>
```

Stilmallen finns i 💻 [Header.svelte](kod/app-1/src/lib/components/Header.svelte).

#### Komponenten Footer

Skapa filen `Footer.svelte` i `src/lib/components`:

```svelte
<footer>
  <div>
    <a rel="license" href="https://creativecommons.org/licenses/by-nc/4.0/">
      <img
        alt="Creative Commons-licens"
        src="https://i.creativecommons.org/l/by-nc/4.0/88x31.png"
      />
    </a>
    <p>
      Detta verk är licensierat under en <br /><a
        rel="license"
        href="https://creativecommons.org/licenses/by-nc/4.0/"
      >
        Creative Commons Erkännande-IckeKommersiell 4.0 Internationell Licens
      </a>.
    </p>
  </div>
  <p>Kontakt: Mitt Namn<br />&lt;mitt.namn@engelholm.se&gt;</p>
</footer>
```

Stilmallen finns i 💻 [Footer.svelte](kod/app-1/src/lib/components/Footer.svelte).

#### +layout.svelte

Öppna `src/routes/+layout.svelte` och ändra innehållet till:

```svelte
<script>
  import favicon from "#lib/assets/favicon.svg";
  import Footer from "#lib/components/Footer.svelte";
  import Header from "#lib/components/Header.svelte";
  import "#lib/global.css";

  let { children } = $props();
</script>

<svelte:head>
  <link rel="icon" href={favicon} />
</svelte:head>

<Header />
{@render children()}
<Footer />
```

Överst importeras Header (med Nav), Footer och `global.css`. Header och Footer placeras sedan ut i HTML-koden. `{@render children()}` placerar själva sidan på rätt plats tillsammans med `let { children } = $props()`.

Nu bör sidorna fungera, men menyn fungerar ännu inte på mobiler. Det kräver lite mer JavaScript.

### Menyn i Nav

Film: 🎞️ [5.2 SvelteKit-projekt, del 2 (menyn)](https://youtu.be/Jm100ml3q_8)

> [!NOTE]
> Du kan gå direkt till nästa avsnitt. Här används JavaScript som är specifik för SvelteKit och som vi går igenom senare i kursen. Se avsnittet som en inblick i hur man arbetar med JavaScript i SvelteKit.

Till sist ska menyn fungera så här:

1. När skärmen är smalare än 768 pixlar:
   1. Knappen ☰ visas och menyn är dold.
   2. När man klickar på ☰ visas menyn med menyalternativen under varandra.
   3. När man klickar på ☰ igen eller väljer ett menyalternativ döljs menyn.
2. Menyalternativet för den aktiva sidan har röd bakgrund (`#ff3e00`).

![Den utfällda menyn på en smal skärm](../.img/02-sveltekit/sveltekit-meny-mobil.png)

_Bild: Henrik Bygren. Källa: kursmaterialet 🌐 [SvelteKit Tutorial](https://sveltekit.egyweb.se/). Licens: 🌐 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)._

#### Visa och dölj menyn

**JavaScript.** Lägg till följande överst i `Nav.svelte`:

```svelte
<script>
  let show = $state(false);
</script>
```

Den reaktiva variabeln `show` är `true` eller `false` och styr om menyn (`ul`) visas.

**CSS.** Skapa klassen `show` för små skärmar. Den visar menyn, som annars är dold:

```css
@media only screen and (max-width: 768px) {
  nav {
    ul {
      display: none;

      &.show {
        display: block;
      }
    }
  }
}
```

**HTML.** Här använder vi Sveltes `class:`-direktiv. Menyn (`ul`) får klassen `show` när uttrycket inom klammerparenteserna är sant:

```svelte
<ul class:show={show}>
```

När variabeln har samma namn som klassen kan uttrycket förkortas till:

```svelte
<ul class:show>
```

Knappen ☰ får en `onclick` som växlar värdet på `show` mellan `true` och `false`, så att menyn visas och döljs. Varje länk får en `onclick` som sätter `show` till `false`. Då tas klassen `show` bort och menyn döljs igen när man har valt en sida.[^meny-ul]

```svelte
<nav>
  <button type="button" aria-expanded={show} onclick={() => (show = !show)}>
    <img src="/btn-menu.svg" alt="Meny" height="25" />
  </button>
  <ul class:show>
    <li><a href="/" onclick={() => (show = false)}>Hem</a></li>
    <li><a href="/course" onclick={() => (show = false)}>Kurs</a></li>
    <li><a href="/about" onclick={() => (show = false)}>Om</a></li>
  </ul>
</nav>
```

Attributet `aria-expanded` talar om för skärmläsare om menyn är utfälld.

#### Markera den aktiva sidan i menyn

Menyalternativet för sidan som visas ska ha röd bakgrund (`#ff3e00`).

![Menyalternativet Kurs är markerat med röd bakgrund](../.img/02-sveltekit/sveltekit-meny-aktiv.png)

_Bild: Henrik Bygren. Källa: kursmaterialet 🌐 [SvelteKit Tutorial](https://sveltekit.egyweb.se/). Licens: 🌐 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)._

Lösningen bygger på `class:`-direktivet och modulen `$app/state`. Modulen har det reaktiva objektet `page`, som bland annat innehåller adressen till den aktuella sidan.[^app-state] Importera den överst i `script`-taggen i `Nav.svelte`:

```svelte
<script>
  import { page } from "$app/state";

  let show = $state(false);
</script>
```

När en ny sida har laddats jämför vi varje länks adress med sidans sökväg, `page.url.pathname`. Länken som stämmer får klassen `active`. Klassen finns redan om du har kopierat stilmallen i 💻 [Nav.svelte](kod/app-1/src/lib/components/Nav.svelte):

```css
a {
  &.active {
    background-color: #ff3e00;
  }

  &:hover:not(.active) {
    background-color: #111;
    color: #fff;
  }
}
```

Tilldela klassen `active` till länken som pekar på den aktuella sidan:

```svelte
<li>
  <a
    href="/"
    class:active={page.url.pathname === "/"}
    onclick={() => (show = false)}
  >
    Hem
  </a>
</li>
<li>
  <a
    href="/course"
    class:active={page.url.pathname === "/course"}
    onclick={() => (show = false)}
  >
    Kurs
  </a>
</li>
<li>
  <a
    href="/about"
    class:active={page.url.pathname === "/about"}
    onclick={() => (show = false)}
  >
    Om
  </a>
</li>
```

Läs mer om att styra klasser i Svelte-dokumentationen, 📖 [class](https://svelte.dev/docs/svelte/class).

## 2.6 Reaktivitet med SvelteKit

Filmer: 🎞️ [6.1 Reaktivitet, del 1 (teori)](https://youtu.be/xn6q-vy5gyY) och 🎞️ [6.2 Reaktivitet, del 2 (praktiskt i VS Code)](https://youtu.be/OUKfIn0D9TM)

Först tittar vi på hur du lägger in JavaScript i HTML-koden och kopplar enkla händelselyssnare till HTML-element.

### JavaScript i HTML

Ett värde från JavaScript skrivs in i HTML-koden mellan `{` och `}`. Det fungerar även med funktioner som returnerar ett värde:

```svelte
<script>
  let name = "Henrik Bygren";
  let age = 99;

  function getPhone() {
    return "076 256 95 16";
  }
</script>

<article>
  <h2>Exempel på JavaScript i HTML</h2>
  <p>Namn: {name}</p>
  <p>Ålder: {age}</p>
  <p>Telefon: {getPhone()}</p>
</article>
```

### Händelselyssnare

I Svelte kopplas händelselyssnare oftast direkt i HTML-koden till elementet det gäller, med attribut som `onclick`, `onmouseenter` och `onmouseleave`. En händelselyssnare refererar till en funktion, eller så skriver du en pilfunktion direkt i koden.

Här kopplas den ena knappen till funktionen `changeName()` och den andra till en pilfunktion. Båda gör samma sak.

> [!NOTE]
> Koden fungerar inte fullt ut ännu. Vi kompletterar den i avsnittet [Reaktivitet med $state](#reaktivitet-med-state).

```svelte
<script>
  let name = "Henrik Bygren";

  function changeName() {
    name = "Jan Johansson";
  }
</script>

<button type="button" onclick={changeName}>Byt namn</button>
<!-- Med pilfunktion -->
<button type="button" onclick={() => (name = "Eva Larsson")}>Byt namn</button>
<p>Namn: {name}</p>
```

Lägg helst händelselyssnare för klick på element som går att klicka på, som `button` och `a`. Om du lägger dem på andra element, till exempel `ul` eller `div`, varnar Svelte för att elementet inte går att använda med tangentbord eller skärmläsare.[^a11y]

### Runor

Sedan version 5 använder Svelte så kallade _runor_ (_runes_). Runorna är syntax som Sveltes kompilator använder för att styra reaktiviteten. Deras namn börjar med dollartecken (`$`). 📖 [Sveltes dokumentation om runor](https://svelte.dev/docs/svelte/what-are-runes).

| Runa       | Effekt                                                                               |
| ---------- | ------------------------------------------------------------------------------------ |
| `$state`   | Gör en variabel reaktiv.                                                             |
| `$derived` | Skapar en variabel vars värde räknas om när de reaktiva värden den bygger på ändras. |
| `$effect`  | Kör en funktion när ett reaktivt värde som funktionen använder ändras.               |
| `$props`   | Tar emot värden (props) som skickas in till komponenten utifrån.                     |

Runor är inte en del av JavaScript. När Svelte kompilerar koden omvandlas de till vanlig JavaScript.

### Reaktivitet med $state

#### Vad är reaktivitet

Reaktivitet innebär att DOM uppdateras när något i en komponent eller på en sida förändras. När en variabel i JavaScript ändras uppdateras alltså sidan där variabeln visas i HTML-koden.

I exemplet med händelselyssnare ovan ändrar variabeln `name` värde när man klickar på ”Byt namn”, men DOM uppdateras inte. Först måste `name` göras reaktiv. Det gör du med `$state()` när variabeln deklareras:[^state]

```js
let name = $state("Henrik Bygren");
```

#### Vad som utlöser en uppdatering av DOM

När värdet på en reaktiv variabel ändras uppdateras DOM överallt där variabeln används i HTML-koden. Det förutsätter att variabeln är deklarerad med `$state()`.

### Exempel med reaktiva variabler

Ett effektivt sätt att lära sig är att testa och ändra exempel. Titta sedan på filmen, där exemplen förklaras närmare.

#### Komponenten Reactive.svelte

Skapa komponenten `Reactive.svelte` i `src/lib/components`. Importera den på sidan i `course` och placera den på lämpligt ställe, på samma sätt som `Header.svelte` importerar `Nav.svelte`. Exemplen nedan kodar du i `Reactive`.

Exemplen visar bara koden som hör till det aktuella exemplet, och du bygger själv vidare med JavaScript och HTML. Variabler och funktioner har olika namn i exemplen, så att de inte krockar. Egentligen är det lämpligare med en komponent per exempel, men här testar vi bara olika tekniker. Den färdiga komponenten med alla exempel och stilmallen finns i 💻 [Reactive.svelte](kod/app-1/src/lib/components/Reactive.svelte).

#### Klassisk räknare

Kanske det vanligaste exemplet, som bland annat finns i SvelteKits egen demo. Två knappar minskar respektive ökar variabeln `num` med 1, och värdet visas mellan knapparna.

![Räknare med knapparna minus och plus och värdet 5 emellan](../.img/02-sveltekit/sveltekit-raknare.png)

_Bild: Henrik Bygren. Källa: kursmaterialet 🌐 [SvelteKit Tutorial](https://sveltekit.egyweb.se/). Licens: 🌐 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)._

```svelte
<script>
  let num = $state(0);

  function decrease() {
    num--;
  }

  function increase() {
    num++;
  }
</script>

<article>
  <h2>Exempel på reaktivitet i SvelteKit</h2>
  <fieldset>
    <legend>Klassisk räknare</legend>
    <button type="button" onclick={decrease}>-</button>
    <output>{num}</output>
    <button type="button" onclick={increase}>+</button>
  </fieldset>
</article>
```

#### Byt namn

Variabeln `name` får värdet ”Henrik”. Den ena knappen anropar en funktion som ger `name` värdet ”Jan”. Den andra knappen använder en pilfunktion som ger `name` värdet ”Eva”. Längst ner visas `name` i ett `p`-element.

![Knapparna Byt namn [Jan] och Byt namn [Eva] och texten Namn: Henrik](../.img/02-sveltekit/sveltekit-byt-namn.png)

_Bild: Henrik Bygren. Källa: kursmaterialet 🌐 [SvelteKit Tutorial](https://sveltekit.egyweb.se/). Licens: 🌐 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)._

```svelte
<script>
  let name = $state("Henrik");

  function changeName() {
    name = "Jan";
  }
</script>

<fieldset>
  <legend>Byt namn</legend>
  <button type="button" onclick={changeName}>Byt namn [Jan]</button>
  <!-- Med pilfunktion -->
  <button type="button" onclick={() => (name = "Eva")}>Byt namn [Eva]</button>
  <p>Namn: {name}</p>
</fieldset>
```

### Härledda värden med $derived och $derived.by

Ibland beror ett värde på ett annat. Om variabeln `square` får värdet `num * num` när den deklareras uppdateras den inte när `num` ändras. För att `square` alltid ska vara kvadraten av `num` deklarerar du den med `$derived`:

```js
let square = $derived(num * num);
```

Så fort `num` ändras räknas `square` om.

#### Kvadrerare

Exemplet bygger på den klassiska räknaren ovan, vars kod också måste finnas med:

```svelte
<script>
  let num = $state(0);
  let square = $derived(num * num);
</script>

<fieldset>
  <legend>Kvadrering av räknaren ovan</legend>
  <p class="react">Kvadraten av {num} = {square}</p>
</fieldset>
```

Med `$derived.by()` räknas värdet i stället ut av en funktion, och variabeln får det värde som funktionen returnerar. Det är användbart när uträkningen inte ryms i ett enkelt uttryck. Raden `let square = $derived(num * num);` kan ersättas med:

```js
let square = $derived.by(() => num * num);
```

### Sidoeffekter med $effect och $effect.pre

`$effect` tar en funktion som parameter. Funktionen körs när komponenten har visats och sedan varje gång ett reaktivt värde som den använder ändras. `$effect` körs efter att DOM har uppdaterats och `$effect.pre` före.

Använd `$effect` till sådant som inte går att lösa på annat sätt, till exempel att ändra DOM direkt eller anropa andra bibliotek. Använd det inte för att räkna ut ett värde från ett annat. Det här fungerar, men `$derived` är både enklare och effektivare:[^effect]

```js
// Gör inte så här – använd $derived i stället
let square = $state(0);

$effect(() => {
  square = num * num;
});
```

### Tvåvägsbindning med bind

Hittills har DOM uppdaterats när en variabel ändras. Det går också att låta variabeln uppdateras från DOM. Det kallas tvåvägsbindning och görs i Svelte med `bind:`:[^bind]

```svelte
<input type="text" bind:value={name} />
```

Här binds egenskapen `value` i textrutan till variabeln `name`. När du skriver i textrutan uppdateras `name`, och om `name` ändras någon annanstans i komponenten uppdateras textrutan.

#### Ändra texten

Skapa komponenten `Name.svelte` i `src/lib/components` med följande kod:

```svelte
<script>
  let name = $state("Namn");
</script>

<input type="text" bind:value={name} />
<button type="button" onclick={() => (name = "Henrik")}>Mitt namn</button>
<p>Inskriven text: <strong>{name}</strong></p>

<style>
  input {
    margin-bottom: 1rem;
  }
</style>
```

Importera `Name.svelte` i `Reactive.svelte`:

```svelte
<script>
  import Name from "#lib/components/Name.svelte";
  // ...
</script>
```

Placera sedan komponenten var du vill i HTML-koden i `Reactive.svelte`:

```svelte
<fieldset>
  <legend>Namn med input</legend>
  <Name />
</fieldset>
```

### Delade reaktiva variabler

Ibland behöver flera komponenter samma reaktiva värde. Då skapar du det i en fil som slutar på `.svelte.js`, där runor fungerar även utanför komponenter.[^stores] Ett reaktivt värde som exporteras från en sådan fil kan inte tilldelas ett nytt värde. Exportera därför ett objekt och ändra dess egenskaper.[^delat-state]

I webbläsaren kan flera komponenter dela tillstånd för till exempel en varukorg. På servern kan samma modul användas för flera besökare. Förvara användarspecifika värden i en session eller i data som hör till den enskilda begäran. 📖 [SvelteKit om delat tillstånd på servern](https://svelte.dev/docs/kit/state-management#Avoid-shared-state-on-the-server).

#### Räknare med ett delat reaktivt värde

![Den globala räknaren med knapparna plus och minus och värdet 0](../.img/02-sveltekit/sveltekit-global-raknare.png)

_Bild: Henrik Bygren. Källa: kursmaterialet 🌐 [SvelteKit Tutorial](https://sveltekit.egyweb.se/). Licens: 🌐 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)._

Vi behöver:

- ett delat reaktivt värde som lagrar räknarens värde (`src/lib/stores/counter.svelte.js`)
- en komponent som ökar värdet (`src/lib/components/IncBtn.svelte`)
- en komponent som minskar värdet (`src/lib/components/DecBtn.svelte`)
- koden i `Reactive.svelte` som importerar värdet och komponenterna.

Skapa katalogen `stores` i `src/lib` och filen `counter.svelte.js` i den.

**src/lib/stores/counter.svelte.js**

```js
export const counter = $state({ value: 0 });
```

Nu är `counter.value` tillgängligt och reaktivt i hela applikationen.

**src/lib/components/IncBtn.svelte**

```svelte
<script>
  import { counter } from "#lib/stores/counter.svelte.js";
</script>

<button type="button" onclick={() => counter.value++}>+</button>

<style>
  button {
    height: 30px;
    width: 30px;
  }
</style>
```

**src/lib/components/DecBtn.svelte**

Skapa den här komponenten själv med hjälp av `IncBtn.svelte`. Den ska minska värdet.

**src/lib/components/Reactive.svelte** (bara den kod som behövs)

```svelte
<script>
  import { counter } from "#lib/stores/counter.svelte.js";
  import DecBtn from "#lib/components/DecBtn.svelte";
  import IncBtn from "#lib/components/IncBtn.svelte";
</script>

<fieldset>
  <legend>Global räknare</legend>
  <IncBtn /><output>{counter.value}</output><DecBtn />
</fieldset>
```

### Koppla HTML-element med bind:this

I vanlig JavaScript används `document.getElementById()` och liknande metoder för att hämta ett HTML-element. I Svelte binder du i stället en variabel till elementet med `bind:this`:

```svelte
<script>
  let section;

  function changeBgColor() {
    section.style.backgroundColor = "green";
  }
</script>

<section bind:this={section}>
  <h2>Section</h2>
  <p>
    Denna section kopplas till variabeln <code>section</code> med
    <b>bind:this</b>.
  </p>
</section>
<button type="button" onclick={changeBgColor}>Byt bakgrundsfärg</button>
```

### Reaktiv CSS

Tekniken användes redan i [menyn i Nav](#menyn-i-nav). Nu är det dags att sätta sig in i den.

Ett element kan få en CSS-klass när ett villkor är sant och förlora den när villkoret är falskt. I exemplet visar och döljer knappen en `section` genom att växla värdet på variabeln `hide` mellan `true` och `false`. Sektionen får klassen `hide` när den ska vara dold:[^class-objekt]

```svelte
<script>
  let hide = $state(false);
</script>

<button type="button" onclick={() => (hide = !hide)}>Visa/dölj</button>
<section class:hide>
  <h2>Synlig</h2>
  <p>
    Den här sektionen döljs när variabeln <code>hide</code> är <code>true</code>.
  </p>
</section>

<style>
  .hide {
    display: none;
  }
</style>
```

Det finns bättre sätt att visa och dölja element i Svelte. Dem går vi igenom i avsnittet om logikblock i [momentet SvelteKit och API](../05-sveltekit-api/sveltekit-api.md).

## 2.7 Komponenter, props och händelser

Film: 🎞️ [7 Komponenter, props och events](https://youtu.be/7xEVErzTUC8)

Här tittar vi på hur komponenter och sidor kommunicerar. En komponent ligger ofta i en sida eller i en annan komponent. Ibland behöver sidan skicka data till komponenten, och ibland behöver en händelse i komponenten skickas vidare till sidan eller föräldrakomponenten.

### Props

En komponent kan ta emot värden från sidan eller komponenten där den placeras. Värdena kallas _props_ och tas emot med `$props()`.[^props] Ändra `Name.svelte` så här:

```svelte
<script>
  let { name = "Kalle" } = $props(); // 'Kalle' är standardvärdet.
</script>

<input type="text" bind:value={name} />
<button type="button" onclick={() => (name = "Henrik")}>Mitt namn</button>
<p>Inskriven text: <strong>{name}</strong></p>

<style>
  input {
    margin-bottom: 1rem;
  }
</style>
```

Nu kan `Reactive.svelte` skicka in ett värde till `Name.svelte`, antingen som en sträng eller från en variabel. Exemplet visar tre varianter, där den sista inte skickar in något värde:

```svelte
<script>
  import Name from "#lib/components/Name.svelte";

  let firstName = "Lisa";
</script>

<fieldset>
  <legend>Namn med input</legend>
  <Name name="Jan" />
  <Name name={firstName} />
  <Name />
  <p>Namn: {firstName}</p>
</fieldset>
```

Variabeln mellan klammerparenteserna, `{firstName}`, är deklarerad i `Reactive.svelte`.

En komponent kan förstås ha flera props:

```js
let { name = "Kalle", age, phoneNumber } = $props();
```

#### Tvåvägsbindning av props

Med `bind:` kan variabeln `firstName` i `Reactive.svelte` kopplas till propen `name` i `Name.svelte`. En ändring av `name` i `Name.svelte` speglas då i `firstName` i `Reactive.svelte`. Först måste `firstName` göras reaktiv:

```svelte
<script>
  import Name from "#lib/components/Name.svelte";

  let firstName = $state("Lisa");
</script>

<fieldset>
  <legend>Namn med input</legend>
  <Name name="Jan" />
  <Name bind:name={firstName} />
  <p>Namn: {firstName}</p>
</fieldset>
```

Därefter måste propen `name` i `Name.svelte` deklareras som bindbar med `$bindable`:[^bindable]

```svelte
<script>
  let { name = $bindable("Kalle") } = $props(); // 'Kalle' är standardvärdet.
</script>
```

### Händelser

Ibland behöver en händelse i en komponent, till exempel ett klick, skickas vidare till föräldrakomponenten eller sidan.

Som exempel skapar vi ett siffertangentbord som en komponent. När man klickar på en knapp skickas händelsen vidare till `Reactive.svelte`, som tar hand om den och skriver ut siffran.

#### KeyBoard.svelte

En händelse skickas vidare genom att komponenten tar emot en funktion som prop, här `keyDown`, och anropar den vid `onclick`:[^callback]

```svelte
<script>
  let { keyDown } = $props();
</script>

<section>
  <button type="button" value="7" onclick={keyDown}>7</button>
  <button type="button" value="8" onclick={keyDown}>8</button>
  <button type="button" value="9" onclick={keyDown}>9</button>
  <button type="button" value="4" onclick={keyDown}>4</button>
  <button type="button" value="5" onclick={keyDown}>5</button>
  <button type="button" value="6" onclick={keyDown}>6</button>
  <button type="button" value="1" onclick={keyDown}>1</button>
  <button type="button" value="2" onclick={keyDown}>2</button>
  <button type="button" value="3" onclick={keyDown}>3</button>
  <button type="button" value="ac" onclick={keyDown}>AC</button>
  <button type="button" value="0" onclick={keyDown}>0</button>
  <button type="button" value="c" onclick={keyDown} aria-label="Radera">
    ⇦
  </button>
</section>
```

Stilmallen finns i 💻 [KeyBoard.svelte](kod/app-1/src/lib/components/KeyBoard.svelte).

För att använda `KeyBoard.svelte` i `Reactive.svelte` behöver du:

1. importera `KeyBoard.svelte` i `Reactive.svelte`
2. skapa en funktion i `Reactive.svelte` som tar hand om händelsen:

   ```svelte
   <script>
     import KeyBoard from "#lib/components/KeyBoard.svelte";
     // ...
     let display = $state("");

     function keyDown(e) {
       const val = e.currentTarget.value; // Knappens value-attribut
       if (val === "ac") {
         display = "";
       } else if (val === "c") {
         display = display.slice(0, -1);
       } else if (Number(val) >= 0 && Number(val) < 10) {
         display += val;
       }
     }
   </script>
   ```

3. skapa en textruta som visar de nedtryckta siffrorna och placera komponenten `<KeyBoard />`:

   ```svelte
   <fieldset>
     <legend>Tangentbord</legend>
     <input type="text" value={display} disabled />
     <KeyBoard {keyDown} />
   </fieldset>
   ```

`{keyDown}` är en förkortning av `keyDown={keyDown}`. `e.currentTarget` är knappen som händelselyssnaren sitter på.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

[^versioner]: Filmerna spelades in med SvelteKit 2. I SvelteKit 3 importeras filer i `src/lib` med `#lib` i stället för `$lib`, och konfigurationen ligger i `vite.config.js` i stället för i `svelte.config.js`. Se 📖 [Migrating to SvelteKit v3](https://svelte.dev/docs/kit/migrating-to-sveltekit-3).

[^vercel]: Vercel, 🌐 [Vercel welcomes Rich Harris, creator of Svelte](https://vercel.com/blog/vercel-welcomes-rich-harris-creator-of-svelte).

[^spa-film]: Föredraget hölls på Jamstack Conf 2021. Filmen som tidigare länkades finns inte längre på YouTube, så länken går till en sammanfattning på CSS-Tricks.

[^undersokning]: Stack Overflow, 🌐 [Developer Survey 2025: Technology](https://survey.stackoverflow.co/2025/technology).

[^rendering]: SvelteKit, 📖 [Glossary](https://svelte.dev/docs/kit/glossary). Rich Harris kallar detta för _transitional apps_ i föredraget ovan.

[^historia]: W3C, 🌐 [History](https://www.w3.org/about/history/).

[^pwa]: MDN, 📖 [What is a progressive web app?](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Guides/What_is_a_progressive_web_app)

[^sw]: MDN, 📖 [Service Worker API](https://developer.mozilla.org/en-US/docs/Web/API/Service_Worker_API).

[^pakethanterare]: Frivillig fördjupning: npm är inte den enda pakethanteraren. 🌐⭐ [pnpm](https://pnpm.io/motivation) sparar varje paketversion en gång på datorn och delar den mellan projekten, vilket sparar tid och diskutrymme. 🌐⭐ [Yarn](https://yarnpkg.com/) är ett äldre alternativ som många befintliga projekt använder. 🌐⭐ [Bun](https://bun.sh/) och 🌐⭐ [Deno](https://deno.com/) är egna JavaScript-körmiljöer med inbyggd pakethanterare. Alla läser `package.json` men har egna kommandon och låsfiler, till exempel `pnpm-lock.yaml` i stället för `package-lock.json`. `sv create` frågar vilken pakethanterare du vill använda. Se 📖⭐ [Svelte CLI: sv create](https://svelte.dev/docs/cli/sv-create). Kursen använder npm eftersom det följer med Node.js.

[^node-version]: SvelteKit, 📖 [Migrating to SvelteKit v3](https://svelte.dev/docs/kit/migrating-to-sveltekit-3).

[^systempaket]: Frivillig fördjupning: pacman är pakethanteraren i Manjaro och Arch Linux och installerar program för hela systemet. Manjaros grafiska programhanterare Pamac använder samma paketkällor och kan även hämta program från 📖⭐ [AUR](https://wiki.archlinux.org/title/Arch_User_Repository), där användare delar byggskript. Andra system har egna pakethanterare, till exempel apt i Debian och Ubuntu, dnf i Fedora, 🌐⭐ [Homebrew](https://brew.sh/) i macOS och 📖⭐ [WinGet](https://learn.microsoft.com/windows/package-manager/winget/) i Windows. 🌐⭐ [Flatpak](https://flatpak.org/) installerar program som fungerar i de flesta Linuxdistributioner. Se 📖⭐ [pacman i Arch-wikin](https://wiki.archlinux.org/title/Pacman).

[^npm-arch]: Arch Linux, som Manjaro bygger på, har npm som ett separat paket. Se 🌐 [Arch Linux-paketen](https://archlinux.org/packages/?q=nodejs-lts). Med installationsprogrammet från nodejs.org följer npm med.

[^adaptrar]: SvelteKit, 📖 [Adapters](https://svelte.dev/docs/kit/adapters).

[^vite-config]: I SvelteKit 2 låg adaptern i `svelte.config.js`, vilket filmerna visar. I SvelteKit 3 finns inte längre den filen.

[^port]: SvelteKit, 📖 [Node servers](https://svelte.dev/docs/kit/adapter-node). Port 3000 är standard för Node-adaptern, medan utvecklingsservern använder port 5173.

[^windows-port]: Så skriver du i Bash, till exempel i Manjaro eller macOS. I PowerShell på Windows skriver du `$env:PORT=5000; node build/index.js`.

[^distribuera]: SvelteKit, 📖 [Node servers: Deploying](https://svelte.dev/docs/kit/adapter-node#Deploying). Tidigare användes `npm i`, som även installerar utvecklingspaket. Paket som bara behövs under utvecklingen är redan inbyggda i `build`.

[^lib]: I SvelteKit 2 hette aliaset `$lib`. Se fotnoten om versioner i början av dokumentet. `#lib` bygger på fältet `imports` i `package.json`.

[^film-scss]: Filmerna använder SCSS och installerar stöd för det. Det behövs inte, eftersom kursen använder vanlig CSS med [nästlade regler](../01-modern-css/modern-css.md#nästlade-regler).

[^svelte-head]: Svelte, 📖 [`<svelte:head>`](https://svelte.dev/docs/svelte/svelte-head).

[^bild-lib]: Den tidigare bilden visade importer med `$lib`. Exemplet använder `#lib`.

[^meny-ul]: Tidigare låg `onclick` på `ul` tillsammans med `role="none"` för att slippa Sveltes varning. `role="none"` tar dock bort listans betydelse för skärmläsare, och en `ul` går inte att använda med tangentbordet. Därför ligger `onclick` nu på länkarna.

[^app-state]: SvelteKit, 📖 [$app/state](https://svelte.dev/docs/kit/$app-state). Tidigare användes `$page` från `$app/stores`, som har tagits bort i SvelteKit 3.

[^a11y]: Svelte, 📖 [Compiler warnings](https://svelte.dev/docs/svelte/compiler-warnings). Tidigare rekommenderade materialet att lägga till `role="none"` för att slippa varningen. Det döljer bara problemet och tar bort elementets betydelse för skärmläsare.

[^state]: Svelte, 📖 [$state](https://svelte.dev/docs/svelte/$state).

[^effect]: Svelte, 📖 [$effect: When not to use $effect](https://svelte.dev/docs/svelte/$effect#When-not-to-use-$effect). Tidigare visade exemplet en vanlig variabel, `let square = 0`, som uppdaterades i `$effect`. Eftersom variabeln inte var reaktiv visades värdet ett steg för sent, och `$effect.pre` användes för att komma runt det.

[^bind]: Svelte, 📖 [bind:](https://svelte.dev/docs/svelte/bind).

[^stores]: Före Svelte 5 användes så kallade _stores_ för delade reaktiva värden, därav katalognamnet `stores`. Se Svelte, 📖 [Stores](https://svelte.dev/docs/svelte/stores).

[^delat-state]: Svelte, 📖 [$state: Passing state across modules](https://svelte.dev/docs/svelte/$state#Passing-state-across-modules).

[^class-objekt]: Sedan Svelte 5.16 kan attributet `class` också ta ett objekt, till exempel `class={{ hide }}`. Svelte rekommenderar numera det framför `class:`-direktivet. Se Svelte, 📖 [class](https://svelte.dev/docs/svelte/class).

[^props]: Svelte, 📖 [$props](https://svelte.dev/docs/svelte/$props).

[^bindable]: Svelte, 📖 [$bindable](https://svelte.dev/docs/svelte/$bindable).

[^callback]: I Svelte 4 skrevs händelsehanterare med direktivet `on:click`. Ett `on:click` utan värde, till exempel `<button value="7" on:click>`, skickade klicket vidare till föräldern. Egna händelser skickades med `createEventDispatcher`. I Svelte 5 skickar föräldern i stället in en funktion som prop. Se Svelte, 📖 [Svelte 5 migration guide: Event changes](https://svelte.dev/docs/svelte/v5-migration-guide#Event-changes).
