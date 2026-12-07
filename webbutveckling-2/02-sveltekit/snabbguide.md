---
titel: Snabbguide till SvelteKit
kurs: webbutveckling-2
moment: 02-sveltekit
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [sveltekit, npm, scss, alias, snabbguide]
---

# Snabbguide till SvelteKit

_Webbutveckling 2 · Moment 2 · SvelteKit · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Film: [Snabbguide](https://youtu.be/6uW4EicvPnA)

En kort sammanfattning av hur du startar ett nytt SvelteKit-projekt. Stegen förklaras utförligare i [teorin om SvelteKit](sveltekit.md), avsnitt 2.1–2.3. Guiden utgår från SvelteKit 3.[^versioner]

## Installera första gången

- [Node.js](https://nodejs.org/en/download/) (LTS-versionen, minst 22.17) och npm
- VS Code, Code - OSS eller VSCodium
- Tillägget [Svelte for VS Code](https://marketplace.visualstudio.com/items?itemName=svelte.svelte-vscode)

## Starta ett nytt projekt

1. Skapa ett SvelteKit-projekt. Välj mallen **SvelteKit minimal**, ingen TypeScript och npm som pakethanterare:

   ```sh
   npx sv create
   ```

2. Installera stöd för SCSS:

   ```sh
   npm install -D sass-embedded
   ```

3. Skapa filen `global.scss` i katalogen `src/lib` och lägg till en regel, till exempel för `h1`.

4. Importera `global.scss` i `src/routes/+layout.svelte`. Den nya raden är markerad med en kommentar:

   ```svelte
   <script>
     import favicon from "#lib/assets/favicon.svg";
     import "#lib/global.scss"; // Ny rad

     let { children } = $props();
   </script>

   <svelte:head>
     <link rel="icon" href={favicon} />
   </svelte:head>

   {@render children()}
   ```

5. Installera Node-adaptern om applikationen ska kunna köras fristående, till exempel på en server. Det kan du lika gärna göra senare.

   ```sh
   npm install -D @sveltejs/adapter-node
   ```

6. Öppna `vite.config.js` och byt `adapter-auto` mot `adapter-node` på första raden. Gör det bara om du har installerat Node-adaptern.

   ```js
   import adapter from "@sveltejs/adapter-node"; // Var adapter-auto
   import { sveltekit } from "@sveltejs/kit/vite";
   import { defineConfig } from "vite";

   export default defineConfig({
     plugins: [
       sveltekit({
         compilerOptions: {
           // Force runes mode for the project, except for libraries. Can be removed in svelte 6.
           runes: ({ filename }) =>
             filename.split(/[/\\]/).includes("node_modules")
               ? undefined
               : true,
         },
         adapter: adapter(),
       }),
     ],
   });
   ```

## Kör, bygg och distribuera

Kör i utvecklingsläge på <http://localhost:5173>:

```sh
npm run dev
```

Bygg för distribution:

```sh
npm run build
```

Kör den byggda applikationen på <http://localhost:3000>:

```sh
node build/index.js
```

Distribuera den byggda applikationen genom att flytta katalogen `build` och filerna `package.json` och `package-lock.json` dit där den ska köras. Installera sedan paketen i samma katalog som `package.json`:[^distribuera]

```sh
npm ci --omit dev
```

Därefter startar du appen med `node build/index.js` som ovan.

## Alias till kataloger

### Aliaset #lib

SvelteKit-mallen har aliaset `#lib`, som pekar på katalogen `src/lib`. Det underlättar arbetet. I stället för en relativ sökväg som

```js
import "../../lib/scss/global.scss";
```

kan du skriva

```js
import "#lib/scss/global.scss";
```

Sökvägen blir densamma var filen som importerar den ligger. Det gör det också enklare att flytta filer.

### Skapa ett eget alias

Ibland är det smidigt med egna alias i ett projekt. Aliaset `#lib` är definierat i fältet `imports` i `package.json`, och där lägger du till egna alias på samma sätt.[^subpath] Namnet måste börja med `#`.

Så här skapar du aliaset `#components` för katalogen `src/components`. Den nya raden är markerad med en kommentar:

```jsonc
{
  "imports": {
    "#lib": "./src/lib/index.js",
    "#lib/*": "./src/lib/*",
    "#components/*": "./src/components/*", // Ny rad
  },
}
```

JSON tillåter inte kommentarer, så skriv bara in raden utan kommentaren i `package.json`. Nu kan du importera komponenter med aliaset, till exempel:

```js
import Nav from "#components/Nav.svelte";
```

## Läs mer

### Filmer

- [Snabbguide](https://youtu.be/6uW4EicvPnA): Genomgång av stegen i den här guiden.
- [1 Installera NodeJS och NPM](https://youtu.be/LQHJAWjGMZg): Installation av Node.js och npm, som behövs för att skapa och köra SvelteKit-projekt.
- [2 Skapa och distribuera SvelteKit-projekt](https://youtu.be/0-b58iWLPZQ): Hur du skapar ett projekt, testkör det och bygger det med Node-adaptern.
- [3 SvelteKit-mallen, filer och kataloger](https://youtu.be/VrNsiurWDRY): Genomgång av projektmallens filer och kataloger och hur du lägger till stöd för SCSS.
- [4 Sidor, komponenter och layout](https://youtu.be/VAZvWe9LhUw): Hur sidor, komponenter och `+layout.svelte` hänger ihop.
- [5.1 Första applikationen](https://youtu.be/ovea2Lhcbds): Bygget av den första webbapplikationen med sidor, sidhuvud och sidfot.
- [5.2 SvelteKit-projekt, del 2 (menyn)](https://youtu.be/Jm100ml3q_8): Menyn som fälls ut på små skärmar och markerar den aktiva sidan.
- [6.1 Reaktivitet, del 1 (teori)](https://youtu.be/xn6q-vy5gyY): Teorin bakom reaktivitet och runor i Svelte.
- [6.2 Reaktivitet, del 2 (praktiskt i VS Code)](https://youtu.be/OUKfIn0D9TM): Exemplen om reaktivitet genomgångna i VS Code.
- [7 Komponenter, props och events](https://youtu.be/7xEVErzTUC8): Hur komponenter tar emot props och skickar händelser vidare.

### Presentationer

- [Komponenter och navigering](https://docs.google.com/presentation/d/1lc7cDZlgXRNj20g9SrcLkGhCa2muxSm8K70YnAQcVvo/edit?usp=sharing): Hur en sida delas upp i komponenter och hur sidor routas i SvelteKit.
- [Reaktivitet med SvelteKit](https://docs.google.com/presentation/d/1roZWLtloZJ3o3wpc2ZI4f0avLMp7ooQxEfAAggzw8og/edit?usp=sharing): JavaScript i HTML, runor och reaktiva variabler.

### Dokument

- [Teorin om SvelteKit](sveltekit.md): Den utförliga genomgången av SvelteKit, från installation till komponenter, reaktivitet och props.
- [Miniprojekt 1: Front-end-ramverk och SCSS](miniprojekt-1.md): Uppgiften att göra om slutprojektet från Webbutveckling 1 till ett SvelteKit-projekt med komponenter och SCSS.

### Kod och filer

- [app-1](kod/app-1/): Den färdiga webbapplikationen med alla exempel från kapitel 2 i teorin.

### Externa resurser

- [Svelte-handledningen](https://svelte.dev/tutorial/svelte/welcome-to-svelte): Officiell interaktiv handledning i Svelte och SvelteKit.
- [SvelteKits dokumentation](https://svelte.dev/docs/kit/introduction): Officiell dokumentation för SvelteKit.

[^versioner]: Filmen visar SvelteKit 2, där aliaset hette `$lib` och konfigurationen låg i `svelte.config.js`. Se [Migrating to SvelteKit v3](https://svelte.dev/docs/kit/migrating-to-sveltekit-3).

[^distribuera]: SvelteKit, [Node servers: Deploying](https://svelte.dev/docs/kit/adapter-node#Deploying). Tidigare användes `npm i`, som även installerar utvecklingspaket.

[^subpath]: SvelteKit, [$lib](https://svelte.dev/docs/kit/$lib), och Node.js, [Subpath imports](https://nodejs.org/api/packages.html#subpath-imports). Tidigare skapades egna alias med `resolve.alias` i `vite.config.js` eller med SvelteKits inställning `alias`. Inställningen `alias` är föråldrad sedan SvelteKit 3.
