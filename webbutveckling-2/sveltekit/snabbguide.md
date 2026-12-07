# Snabbstart

|  |  |
|----|----|
| ![](../img/sveltekit/snabbguide-1.png) | [<u>Snabbguide</u>](https://youtu.be/6uW4EicvPnA) |

## Installera, första gången

- ***NodeJS***

- ***VS Code*** eller Code OSS eller Codium

- ***Svelte for VS Code*** som är ett plugin till VS Code

## I VS Code inför ett nytt projekt

- Skapa ett SvelteKit projekt

|                      |
|----------------------|
| **\$** npx sv create |

- Installera stöd för scss.

|                                     |
|-------------------------------------|
| **\$** npm install -D sass-embedded |

- Skapa filen **global.scss** i katalogen **src/lib** och lägg till stilmall för exempelvis H1**.**

- Lägg till i filen **+layout.svelte. Ligger** i katalogen **routes**. Länka in global.scss som skapades ovan,

<table style="width:88%;">
<colgroup>
<col style="width: 88%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;script&gt;</p>
<p>import favicon from '$lib/assets/favicon.svg';</p>
<p><mark>import '$lib/global.scss';</mark></p>
<p>let { children } = $props();</p>
<p>&lt;/script&gt;</p>
<p>&lt;svelte:head&gt;</p>
<p>&lt;link rel="icon" href={favicon} /&gt;</p>
<p>&lt;/svelte:head&gt;</p>
<p>{@render children()}</p></td>
</tr>
</tbody>
</table>

***\***

- Installera eventuellt node adaptern. Behövs endast om applikationen skall kunna köras fristående på exempelvis en server. Kan med fördel göras senare.

|                                     |
|-------------------------------------|
| **\$** npm i @sveltejs/adapter-node |

- Öppna **vite.config.js** och ändra enligt det gulmarkerade. Ändra inte adapter-auto om adapter-node inte har installerats. Första raden nedan.

<table style="width:88%;">
<colgroup>
<col style="width: 88%" />
</colgroup>
<tbody>
<tr>
<td><p>import adapter from '@sveltejs/adapter-<mark>node</mark>';</p>
<p>import { sveltekit } from '@sveltejs/kit/vite';</p>
<p>import { defineConfig } from 'vite';</p>
<p>export default defineConfig({</p>
<p>plugins: [</p>
<p>sveltekit({</p>
<p>compilerOptions: {</p>
<p>runes: ({ filename }) =&gt;</p>
<p>filename.split(/[/\\]/).includes('node_modules') ? undefined : true</p>
<p>},</p>
<p>adapter: adapter()</p>
<p>})</p>
<p>]</p>
<p>});</p></td>
</tr>
</tbody>
</table>

- Kör i utvecklarläge

|                    |
|--------------------|
| **\$** npm run dev |

- Bygg för distribution

|                      |
|----------------------|
| **\$** npm run build |

- Kör den byggda applikationen

|                            |
|----------------------------|
| **\$** node build/index.js |

- Distribuera den byggda applikationen genom att flytta **build**-katalogen och **package.json** dit där den skall köras. Där filen package.json ligger skall applikationen installeras med

|              |
|--------------|
| **\$** npm i |

Därefter kan *appen* exekveras enligt punkten ovan.

# 

# 

\
=

# Skapa alias till kataloger

## Alias \$lib

Alias till sökvägar på det sätt SvelteKit har förkonfigurerat ***\$lib*** till ***/src/lib*** underlättar arbetet.

Istället för att exempelvis skriva

|                                |
|:-------------------------------|
| ../../src/lib/scss/global.scss |

Kan man skriva

|                        |
|:-----------------------|
| \$lib/scss/global.scss |

Sökvägen blir absolut och om man förflyttar filer blir det enklare att hantera sökvägar.

## \*Skapa ett eget alias

Det kan vara skönt att i ett projekt skapa egna alias. Om vi skall skapa ett alias till katalogen ***components*** i katalogen src (**/src/components**) behöver vi ändra i vite.config.js.

#### Uppdatera filen vite.config.js

Även filen vite.config.json måste ändras. Det nya är markerat med Gul text.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>import adapter from '@sveltejs/adapter-auto';</p>
<p>import { sveltekit } from '@sveltejs/kit/vite';</p>
<p>import { defineConfig } from 'vite';</p>
<p>export default defineConfig({</p>
<p>plugins: [</p>
<p>sveltekit({</p>
<p>compilerOptions: {</p>
<p>runes: ({ <em>filename</em> }) =&gt;</p>
<p><em>filename</em>.split(/[/\\]/).includes('node_modules') ? undefined : true</p>
<p>},</p>
<p>adapter: adapter()</p>
<p>})</p>
<p>],</p>
<p>resolve: {</p>
<p>alias: {</p>
<p>'$components': new URL('./src/components', import.meta.url).pathname</p>
<p>}</p>
<p>}</p>
<p>});</p></td>
</tr>
</tbody>
</table>
