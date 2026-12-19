---
titel: Komponenter och navigering i SvelteKit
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
taggar: [sveltekit, komponenter, routing]
licens: CC-BY-NC-SA-4.0
---

# Komponenter och navigering i SvelteKit

_Webbutveckling 2 · Moment 2 · SvelteKit · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

## Dela upp en sida

På en enkel HTML-sida kan du placera innehåll, stilar och skript i `index.html`, `style.css` och `script.js`. I Svelte kan du dessutom dela upp gränssnittet efter ansvar. Komponenter som `Header.svelte`, `Nav.svelte` och `Footer.svelte` kan innehålla egen markup, kod och stil. Importerade komponentnamn skrivs med stor begynnelsebokstav, som `<Nav />`. HTML-element skrivs med gemener, som `<nav>`.

## Sidor och layout

| Fil                             | Uppgift                                                                                         |
| ------------------------------- | ----------------------------------------------------------------------------------------------- |
| `src/app.html`                  | HTML-mall med `%sveltekit.head%` för rubrikmetadata och `%sveltekit.body%` för appens innehåll. |
| `src/routes/+page.svelte`       | Startsidan `/`.                                                                                 |
| `src/routes/about/+page.svelte` | Sidan `/about`.                                                                                 |
| `src/routes/+layout.svelte`     | Delad layout runt sidorna, till exempel sidhuvud, meny och sidfot.                              |

I layouten skickar SvelteKit sidans innehåll som `children`. Layouten anropar `{@render children()}` där sidan ska visas. En sida kan ge dokumentet en egen titel med `<svelte:head>`. En vanlig länk som `<a href="/about">Om oss</a>` räcker för navigering från webbplatsens rot. Om appen körs under en undersökväg kan du skapa länken med `resolve()` från `$app/paths`.[^routing]

Följ flödet från 💻 [app.html](kod/app-1/src/app.html) via 💻 [layouten](kod/app-1/src/routes/+layout.svelte) till 💻 [Om-sidan](kod/app-1/src/routes/about/+page.svelte). 💻 [Sidhuvudet](kod/app-1/src/lib/components/Header.svelte) använder 💻 [menykomponenten](kod/app-1/src/lib/components/Nav.svelte).

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Kod och filer

- 💻 [App 1](kod/app-1/README.md). Exemplet innehåller en delad layout och navigering mellan sidorna.

[^routing]: Se 📖 [SvelteKits guide till routing](https://svelte.dev/docs/kit/routing), 📖 [projektstruktur](https://svelte.dev/docs/kit/project-structure) och 📖 [migrering till SvelteKit 3](https://svelte.dev/docs/kit/migrating-to-sveltekit-3). Äldre kod använder `$lib`, som byttes till `#lib` i SvelteKit 3.
