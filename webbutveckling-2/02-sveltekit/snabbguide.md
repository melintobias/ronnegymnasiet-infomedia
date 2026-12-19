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
taggar: [sveltekit, npm, css, alias, snabbguide]
licens: CC-BY-NC-SA-4.0
---

# Snabbguide till SvelteKit

_Webbutveckling 2 · Moment 2 · SvelteKit · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Film: 🎞️ [Snabbguide](https://youtu.be/6uW4EicvPnA)

En kort sammanfattning av hur du startar ett nytt SvelteKit-projekt. Stegen förklaras utförligare i [teorin om SvelteKit](sveltekit.md), avsnitt 2.1–2.3. Guiden utgår från SvelteKit 3.[^versioner]

## Installera första gången

- 📖 [Node.js](https://nodejs.org/en/download/) (LTS-versionen, minst 22.17) och npm[^pakethanterare]
- VS Code, ”Code – OSS” eller VSCodium
- Tillägget 🌐 [Svelte for VS Code](https://marketplace.visualstudio.com/items?itemName=svelte.svelte-vscode)

## Starta ett nytt projekt

1. Skapa ett SvelteKit-projekt. Välj mallen **SvelteKit minimal**, ingen TypeScript och npm som pakethanterare:

   ```sh
   npx sv create
   ```

2. Skapa filen `global.css` i katalogen `src/lib` och lägg till en regel, till exempel för `h1`.

3. Importera `global.css` i `src/routes/+layout.svelte`. Den nya raden är markerad med en kommentar:

   ```svelte
   <script>
     import favicon from "#lib/assets/favicon.svg";
     import "#lib/global.css"; // Ny rad

     let { children } = $props();
   </script>

   <svelte:head>
     <link rel="icon" href={favicon} />
   </svelte:head>

   {@render children()}
   ```

4. Installera Node-adaptern om applikationen ska kunna köras fristående, till exempel på en server. Det kan du lika gärna göra senare.

   ```sh
   npm install -D @sveltejs/adapter-node
   ```

5. Öppna `vite.config.js` och byt `adapter-auto` mot `adapter-node` på första raden. Gör det bara om du har installerat Node-adaptern.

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
import "../../lib/css/global.css";
```

kan du skriva

```js
import "#lib/css/global.css";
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

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

[^versioner]: Filmen visar SvelteKit 2, där aliaset hette `$lib` och konfigurationen låg i `svelte.config.js`. Filmen installerar också stöd för SCSS. Det behövs inte, eftersom kursen använder vanlig CSS. Se 📖 [Migrating to SvelteKit v3](https://svelte.dev/docs/kit/migrating-to-sveltekit-3).

[^pakethanterare]: Frivillig fördjupning: npm är inte den enda pakethanteraren för JavaScript. 🌐⭐ [pnpm](https://pnpm.io/motivation) sparar varje paketversion en gång på datorn och delar den mellan projekten, vilket sparar tid och diskutrymme. 🌐⭐ [Yarn](https://yarnpkg.com/) är ett äldre alternativ som många befintliga projekt använder. 🌐⭐ [Bun](https://bun.sh/) och 🌐⭐ [Deno](https://deno.com/) är egna JavaScript-körmiljöer med inbyggd pakethanterare. Alla läser `package.json` men har egna kommandon och låsfiler, till exempel `pnpm-lock.yaml` i stället för `package-lock.json`. `sv create` frågar vilken pakethanterare du vill använda. Se 📖⭐ [Svelte CLI: sv create](https://svelte.dev/docs/cli/sv-create). Kursen använder npm eftersom det följer med Node.js.

[^distribuera]: SvelteKit, 📖 [Node servers: Deploying](https://svelte.dev/docs/kit/adapter-node#Deploying). Tidigare användes `npm i`, som även installerar utvecklingspaket.

[^subpath]: SvelteKit, 📖 [$lib](https://svelte.dev/docs/kit/$lib), och Node.js, 📖 [Subpath imports](https://nodejs.org/api/packages.html#subpath-imports). Tidigare skapades egna alias med `resolve.alias` i `vite.config.js` eller med SvelteKits inställning `alias`. Inställningen `alias` är föråldrad sedan SvelteKit 3.
