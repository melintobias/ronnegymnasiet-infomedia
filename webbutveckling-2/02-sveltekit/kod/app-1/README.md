# app-1

Fullständig kod till kapitel 2 i [teorin om SvelteKit](../../sveltekit.md): webbapplikationen från avsnitt 2.5 och exemplen från avsnitt 2.6 och 2.7 i komponenten 💻 [`Reactive.svelte`](src/lib/components/Reactive.svelte), som visas på sidan `/course`.

Projektet är skapat med `npx sv create` (mallen _SvelteKit minimal_, utan TypeScript) och använder SvelteKit 3, Svelte 5 och `@sveltejs/adapter-node`.

## Kör projektet

Kräver Node.js 22.17 eller senare.

```sh
npm install
npm run dev
```

Öppna <http://localhost:5173> i webbläsaren.

Bygg och starta den fristående Node-appen:

```sh
npm run build
node build/index.js
```

## Bilder

Bilderna ingår inte i projektet. Hämta dem från 🌐 [sveltekit.egyweb.se/images](https://sveltekit.egyweb.se/images) och spara dem i mappen `static`. De har licensen 🌐 [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). Upphovspersonen anges inte på webbplatsen. Sidorna använder `btn-menu.svg`, `svelteEGY.svg`, `evolution-js.webp` och `evolution-js.png`.

## Filer

| Fil                                  | Innehåll                                                 |
| ------------------------------------ | -------------------------------------------------------- |
| `src/lib/global.css`                 | Globala stilar                                           |
| `src/lib/components/Header.svelte`   | Sidhuvud med logotyp och meny                            |
| `src/lib/components/Nav.svelte`      | Meny som fälls ut på små skärmar och markerar aktiv sida |
| `src/lib/components/Footer.svelte`   | Sidfot med licens och kontaktuppgifter                   |
| `src/lib/components/Reactive.svelte` | Exemplen om reaktivitet, props och händelser             |
| `src/lib/components/Name.svelte`     | Textruta med en prop som kan bindas med `bind:`          |
| `src/lib/components/KeyBoard.svelte` | Sifferknappar som skickar klick vidare till föräldern    |
| `src/lib/components/IncBtn.svelte`   | Knapp som ökar den globala räknaren                      |
| `src/lib/components/DecBtn.svelte`   | Knapp som minskar den globala räknaren                   |
| `src/lib/stores/counter.svelte.js`   | Global reaktiv räknare                                   |
| `src/routes/+layout.svelte`          | Gemensam layout för alla sidor                           |
| `src/routes/+page.svelte`            | Startsidan                                               |
| `src/routes/course/+page.svelte`     | Kurssidan med exemplen                                   |
| `src/routes/about/+page.svelte`      | Om-sidan med licensinformation                           |

Originalet skrevs av [Henrik Bygren](https://github.com/ByHe) och reviderades av [Tobias Melin](https://github.com/melintobias).
