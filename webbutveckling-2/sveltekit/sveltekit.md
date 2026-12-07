![](../img/sveltekit/sveltekit-1.png)

***Detta dokument bygger på Svelte 5 och SvelteKit 2.***

***Nyligen uppdaterade SveltKit till version 3. För oss små skillnader. \$lib har bytt till \#lib i version 3.***

*Allt material i dokumentet får fritt spridas och ändras. Dock ej för kommersiellt bruk. Vinstdrivande skolor och företag tillåts inte använda detta material. Undantag gäller vissa bilder som följer annan licensiering.**\***

1 Om SvelteKit

SvelteKit är ett så kallat front-end-ramverk och är en påbyggnad av Svelte. En skillnad mellan Svelte och SvelteKit är att man även kan rendera sidinnehåll på servernivå. Detta innebär ett mindre beroende av renodlad backend för att skapa dynamiskt innehål

SvelteKit är utvecklat av ***Rich Harris*** som ett opensource-projekt. Han är numera anställd på heltid av företaget Vercel med att utveckla Svelte och SvelteKit.

Nedan några filmer med Rich Harris där han förklarar sina tankar med Svelte och frontend-utveckling:

- [<u>The Future of Svelte (Interview with Rich Harris)</u>](https://youtu.be/uQntFkK8Z54)

- [<u>Rich Harris - Rethinking reactivity</u>](https://www.youtube.com/watch?v=AdNJ3fydeao)

- [<u>Have Single-Page Apps Ruined the Web?</u>](https://www.youtube.com/watch?v=860d8usGC0o)

## Resurser

Det resurser jag mest använt mig av och rekommenderar är

- [<u>https://learn.svelte.dev/tutorial/welcome-to-svelte</u>](https://learn.svelte.dev/tutorial/welcome-to-svelte) ⭐

- [<u>https://svelte.dev/docs/kit/introduction</u>](https://svelte.dev/docs/kit/introduction)

Framförallt är dessa bra när man ska gå vidare och lära sig mer om Svelte och SvelteKit.

## Vad är ett front-end-ramverk

Ett front-end-ramverk är, i vårt fall, en miljö som förenklar utveckling av dynamiska webbsidor där behovet av JavaScript är stort. Självklart kan man göra samma sak i "ren" html, css och JavaScript som med ett ramverk. Problemet är att när sidornas komplexitet ökar blir det svårt att strukturera koden. Ramverken gör det enklare och snabbare att utveckla mer strukturerat. I början upplevs det dock som tvärtom. Så är det med allt som är nytt.

Det bör tilläggas att Rich Harris inte vill kalla Svelte för ett ramverk utan hellre använder ordet bibliotek eller kompilator.

### Olika front-end-ramverk

Det finns en rad olika front-end-ramverk. Exempel på dessa är

- React

- Vue

- Angular

- Svelte

Det idag mest kända är ReactJS följt av Vue och Angular. Svelte är i skrivande stund ett nytt ramverk. Svelte har fått stor uppmärksamhet och anses som en stark framtida kandidat inom front-end-utveckling.

### Metaramverk

Ett metaramverk är ett ramverk som byggs "över" ett annat ramverk. I vårt fall handlar det om att SveltKit bygger på Svelte. Skillnaden är att SveltKit är en miljö för att skapa projekt med sidor, routing, komponenter och möjlighet rendera på servernivå. Svelte är ett ramverk för att skapa komponenter. Andra frontendramverken har också metaramverk

- React NextJS

- Vue NuxtJS

- Svelte SvelteKit

### Varför SvelteKit

Anledningen till att jag tar upp just SvelteKit beror på att det är enkelt att snabbt komma igång med jämfört med de andra ramverken. Detta kan man naturligtvis ha olika åsikter om.

Om man i dagsläget satsar på att lära sig ett front-end-ramverk för att bli attraktiv på arbetsmarknaden så gäller främst ReactJS i Sverige men även Vue och Angular i USA och andra europeiska länder. Dock är det stora likheter mellan ramverken. Det som skiljer är främst syntaxen och den bakomliggande teknik ramverken använder. Hur man logiskt strukturerar koden är likt mellan ramverken.

### Vilka förkunskaper krävs

Eftersom webbläsare endast förstår "ren"

- html

- css

- JavaScript

är kunskaper i detta en förutsättning för att kunna lära sig och förstå olika front-end-ramverk. I slutänden är det "ren" html, css och JavaScript som ramverken på olika sätt "spottar" ut.

## Single Page Application (SPA)

Många av de ramverk vi ser i dag skapar s.k. single page applications, SPA. Tekniken bygger på att hela webbplatsen/appen består av endast en sida som laddar in olika innehåll beroende på hur besökaren navigerar.

## Bra att veta om kursen

Du kan utan problem följa denna kurs på Windows och Mac även om den utgår från ***Linux*** och distributionen ***Manjaro***. Om du använder någon annan distribution behöver du oftast bara anpassa installationen till den aktuella distributionen. Om du använder Mac eller Windows finns mycket hjälp att hitta på nätet. Det som skiljer är framförallt i början av kursen när programvaran installeras.

Förutsätter även att ***VS Code***, ***Code OSS** eller **VSCodium*** är installerade. Fungerar naturligtvis bra med andra IDE:er.

### Webbplats

Webbplatsen är till för att se hur projektet i kursen kommer se ut. Målsättningen är att senare omvandla den till en kurssida för SvelteKit.

Webbplats: [<u>https://sveltekit.egyweb.se/</u>](https://sveltekit.egyweb.se/)

### Filmer![](../img/sveltekit/sveltekit-2.png)

SvelteKit, liksom andra ramverk, skapar en mängd olika filer och kataloger. Att förstå ramverkets struktur beskriven i ren text är svårt. Därför kopplas mycket av innehållet till filmer.

### Extramaterial

När man lär sig ett nytt ramverk är det viktigt att "filtrera" och fokusera på grunderna. Därför har jag skapat ett separat [<u>dokument</u>](https://docs.google.com/document/d/1U1xORugQRr1ejqKDSx23pkHaxqot8gn3m7jpKPNZ6O0/edit?usp=sharing) med "tips och trix".

2 Frontend med SvelteKit

# 2.1 Skapa en utvecklingsmiljö för SvelteKit 

## Installera NodeJS och NPM

|  |  |
|----|----|
| ![](../img/sveltekit/sveltekit-2.png) | [<u>Installation av node och npm</u>](https://youtu.be/LQHJAWjGMZg) |

### Vad är och varför behöver vi Node

Node gör det möjligt att köra JavaScript på datorer som ett "vanligt" programmeringsspråk. Populariteten beror på att detta gör det möjligt att även använda JavaScript i backend, serverskript, när man utvecklar webbapplikationer. SvelteKit är skrivet i JavaScript m.h.a Node.

### Vad är npm

Npm står för **n**ode **p**ackage **m**anager och hanterar olika node.js paket och behövs för att installera och köra SvelteKit projekt. Npm används även för att kompilera svelte-koden till en webbapplikation. Numera följer npm med då man installerar Node.

### Installera node och npm i Manjaro

#### Installation via d**esktop**

- Öppna "Lägg till/Ta bort program" och sök efter ***nodejs-lts***.

- Välj den senaste versionen och installera. I mitt fall (bilden) *version: 22.18.0-1*. ![](../img/sveltekit/sveltekit-3.png)

#### Installation via terminalen

- Uppdatera paket-databasen innan du söker.

|                         |
|-------------------------|
| **\$** sudo pacman -Syy |

- Sök efter ***node-lts*** för att hitta den senaste versionen

|                              |
|:-----------------------------|
| **\$** pacman -Ss nodejs-lts |

- Resultatet av sökningen i skrivande stund.

<table style="width:88%;">
<colgroup>
<col style="width: 88%" />
</colgroup>
<tbody>
<tr>
<td><p>extra/nodejs-lts-iron 20.20.2-1</p>
<p>Evented I/O for V8 javascript (LTS release: Iron)</p>
<p>extra/nodejs-lts-jod 22.23.2-1</p>
<p>Evented I/O for V8 javascript (LTS release: Jod)</p>
<p>extra/nodejs-lts-krypton 24.20.0-2</p>
<p>Evented I/O for V8 javascript ("Active LTS" release: Krypton)</p></td>
</tr>
</tbody>
</table>

- Den grönmarkerade versionen (24.20.0-2) är, i skrivande stund, den senaste lts-versionen. För att installer, skriv

|                                            |
|--------------------------------------------|
| **\$** sudo pacman -Syu nodejs-lts-krypton |

### Installera node och npm på Windows eller Mac

Ladda ner och installera från: [<u>https://nodejs.org/en/download/</u>](https://nodejs.org/en/download/)

### Förbered VS Code för Svelte

Det paket som måste installeras i VS Code är "Svelte for VS Code"

![](../img/sveltekit/sveltekit-4.png)

# 2.2 Skapa och kör ett SvelteKit-projekt

|  |  |
|----|----|
| ![](../img/sveltekit/sveltekit-2.png) | [<u>Skapa och distribuera projekt</u>](https://youtu.be/0-b58iWLPZQ) |

## Skapa ett nytt projekt

Skapa en katalog (app-1) där projektet skall ligga och öppna katalogen i VS Code. Starta en ny terminal i VS Code och kör kommandot nedan för att initiera SvelteKit- projektet..

|                      |
|----------------------|
| **\$** npx sv create |

Svara på frågorna enligt nedan

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>◇ Where would you like your project to be created?</p>
<p>│ ./</p>
<p>│</p>
<p>◇ Which template would you like?</p>
<p>│ SvelteKit minimal</p>
<p>│</p>
<p>◇ Add type checking with Typescript?</p>
<p>│ No</p>
<p>│</p>
<p>◆ Project created</p>
<p>│</p>
<p>◇ What would you like to add to your project? (use arrow keys / space bar)</p>
<p>│ none</p>
<p>│</p>
<p>◇ Which package manager do you want to install dependencies with?</p>
<p>│ npm</p>
<p>│</p>
<p>◆ Successfully installed dependencies</p></td>
</tr>
</tbody>
</table>

*På frågan om **TypeScript** (TS) svarade jag nej på eftersom jag i nuläget inte kommer använda det, men det är inte svårt och något man bör lära sig. TypeScript är JavaScript med datatyper. När man deklarerar en variabel anger man även datatypen på liknande sätt som i Java.*

Nu bör katalogstrukturen se ut som på bilden till höger.\
De olika katalogerna och filerna går vi igenom senare.![](../img/sveltekit/sveltekit-5.png)

## Testkör projektet under utveckling

Det nya projektet innehåller en index.svelte-fil med innehåll så vi kan testa att starta projektet och visa det i webbläsaren.

Öppna en terminal i VS Code och skriv

|                    |
|--------------------|
| **\$** npm run dev |

Nu startar appen på port 5137.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&gt; app-1@0.0.1 dev</p>
<p>&gt; vite dev</p>
<p>Forced re-optimization of dependencies</p>
<p>VITE v5.4.11 ready in 326 ms</p>
<p>➜ Local: http://localhost:5173/</p>
<p>➜ Network: use --host to expose</p>
<p>➜ press h + enter to show help</p></td>
</tr>
</tbody>
</table>

Öppna webbläsaren och skriv in ***localhost:5173*** i adressfältet. När du nu spara en ändring laddas appen om i webbläsaren.

För att stänga appen, tryck **Ctrl + C** i terminalen.

## Bygg applikationen för att publicera på webben

När man vill publicera sin app kan man göra detta i SvelteKit på flera olika sätt. Jag visar 2 varianter.

För att bygga appen för publicering använder sig SvelteKit av adaptrar. Olika adaptrar bygger för olika miljöer.

### Fristående applikation som körs av node

Denna metod är den jag personligen föredrar, men allt beror på vilken miljö man tänkt arbeta i.

Börja med att installera node-adaptern med

|                                                     |
|-----------------------------------------------------|
| **\$** npm install -D @sveltejs/adapter-node@latest |

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>added 1 package, and audited 323 packages in 3s</p>
<p>34 packages are looking for funding</p>
<p>run `npm fund` for details</p>
<p>found 0 vulnerabilities</p>
<p><strong>$</strong></p></td>
</tr>
</tbody>
</table>

Nästa steg blir att tala om att den installerade node-adaptern skall användas när koden kompileras. Öppna filen ***vite.config.js*** och ändra **auto** till **<span class="mark">node</span>**.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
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

Kör i terminalen

|                      |
|----------------------|
| **\$** npm run build |

Det skapats nu en katalog med namnet **build**. Här finns själva appen som kan köras fristående utan någon webbserver. Skall du placera appen på en extern server är det innehållet i katalogen build som skall överföras.

För att starta appen kör man filen ***index.js*** i katalogen ***build***. Appen startas med

|                            |
|----------------------------|
| **\$** node build/index.js |

Nu startar appen och kan granskas i webbläsaren på adressen localhost:5137.

För att köra appen på en annan port, låt säga 5000, skriver man

|                                      |
|--------------------------------------|
| **\$** PORT=5000 node build/index.js |

Den kompilerade appen påverkas inte av att man skriver in ny kod och testkör med ***npm run dev***. För detta krävs en ny kompilering med **npm run build**.

#### Distribuera node-appen![](../img/sveltekit/sveltekit-6.png)

För att distribuera appen till en server eller annan dator skall hela ***build***-katalogen samt package.json filen flyttas.

Innan appen kan köras måste man installera nödvändiga moduler. Dessa beskrivs i filen package.json. Därför skall man köra

|              |
|--------------|
| **\$** npm i |

i samma katalog som package.json ligger. Därefter startar man appen, som nämnts tidigare, med

|                            |
|----------------------------|
| **\$** node build/index.js |

\
=

# 2.3 Projektets kataloger och filer

Här går jag igenom de viktigaste katalogerna och filerna. Självklart är alla på sitt sätt viktiga, men här är fokus på att relativt snabbt komma igång med att utveckla. I slutet lägger vi till ett par kataloger och filer till mallen samt stöd för scss.

|  |  |
|----|----|
| ![](../img/sveltekit/sveltekit-2.png) | [<u>Projektmallens filer och kataloger + scss</u>](https://youtu.be/VrNsiurWDRY) |

## Filstrukturen

![](../img/sveltekit/sveltekit-7.png)

## Kataloger i rangordning efter användning

### src

I src-katalog placeras filer som vi aktivt kodar i. I underkataloger ***routes*** ligger våra olika sidor (+page.svelte) som vår webbapp består av.

Det bör nämnas att när den stabila versionen av SvelteKit släpps kommer namnet på katalogen ***routes*** ev. ändras till ***app***.

### static

Här kan statiska filer som bilder placeras. Även om bilder placeras i static-katalogen så blir sökvägen som om de ligger direkt i webb-roten.

### node_modules

Här ligger ett antal moduler, oftast skrivna i JavaScript, som projektet kräver. Det kan vara moduler installerade under pågående utveckling eller förinstallerade vid installationen av SvelteKit-projektet. Denna katalog skall vi aldrig röra.

## Filer och deras funktioner

### app.html

Detta är själva SPA-behållaren i vilken alla sidor renderas. Vi kommer därför inte behöva ändra något i filen. Möjligtvis kan vissa mindre ändringar behövas ibland.

### Filerna i src/routes

I nuläget finns endast ***+page.svelte*** i katalogen När man skapar nya sidor skall även dessa placeras i src/routes-katalog i nya underkataloger. En katalog per sida. Ange lämpliga namn på katalogerna då dessa ange sökvägen till respektive sida.

Om du skapar en sida med namnet ***+page.svelte*** i katalogen **om** (/src/routes/om) kan den visas i webbläsaren genom att i adressfältet skriva

|                              |
|:-----------------------------|
| http://localhost:5173/**om** |

Detta kallas att sidorna "routas" efter katalognamnet. Katalogen ***routes*** kommer ev. byta namn till ***app*** vid 1.0 releasen av SvelteKit.

### package-lock.json

Här är en lista med samtliga moduler med versioner som projektet använder. Filen skapas och uppdateras per automatik och vi skall inte ändra något i den.

### package.json

Här är en lista med de viktigaste moduler och script som projektet behöver. Denna fil är ett minimum för att kunna köra ditt projekt. Filen skapas och uppdateras per automatik och vi skall inte ändra något i den.

Titta gärna i den för att förstå vad som händer när man kör kommandon som ***npm run dev***.

### vite.config.js

Har vi redan använt för att ange vilken adapter som skall användas vid kompilering av projektet. Vi kommer hantera denna fil när det finns ett naturligt behov.

### .gitignore

De filer i projektet som skall ignoreras då man använder git. Bl.a. skall man aldrig ha med innehållet i node_modules-katalogen. Filerna i ***node_modules*** återskapas med kommandot ***npm install*** och använder information från ***package-lock.json*** och ***package.json***.

### README.md

Underskatta inte denna fil. Här hittar man mycket hjälp.

## Utvidgning av projektmallen

I detta avsnitt skapar vi filer och kataloger som vi kommer ha användning av i de flesta SvelteKit-projekt vi gör. Detta bör göras för varje nytt ***större*** projekt som vi arbetar med.

### Katalogen **components** (src/lib/components)

Skapa i katalogen ***src/lib*** en underkatalog med namnet ***components***. I denna katalog kommer vi senare att skapa SvelteKit-komponenter.

### Filen **+layout.svelte** (src/routes/+layoute.svelte)

Denna fil används till att lägga in komponenter som är gemensamma för alla sidor. Det kan vara Header, Nav och Footer. **+layout.svelte** måste ligga i katalogen ***src/routes***.

Lägg in taggen koden nedan och inget annat i nuläget.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;script&gt;</p>
<p>let { children } = $props()</p>
<p>&lt;/script&gt;</p>
<p>{@render children()}</p></td>
</tr>
</tbody>
</table>

### Filen **global.scss** (src/lib/global.scss)

Skapa filen i direkt under lib-katalogen. Ibland används namnet app.scss istället för global.scss, vilket naturligtvis inte har någon betydelse.

### Installera stöd för **scss**

Skriv följande kommando i terminalen

|                                     |
|-------------------------------------|
| **\$** npm install -D sass-embedded |

För att se att allt fungerar gör vi ett test.

Skriv in följande i ***global.scss***

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>section {</p>
<p>p {</p>
<p>color: green;</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

och lägg till i ***+layout.svelte*** enligt nedan

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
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

Sidan bör nu se ut som nedan när den körs i webbläsaren.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><h1 id="welcome-to-sveltekit"><strong>Welcome to SvelteKit</strong></h1>
<p>Visit <a href="https://kit.svelte.dev/"><u>kit.svelte.dev</u></a> to read the documentation</p>
<p>Hej</p>
<p>På Dig</p></td>
</tr>
</tbody>
</table>

# 2.4 Sidor och Komponenter

|  |  |
|----|----|
| ![](../img/sveltekit/sveltekit-2.png) | [<u>Sidor och Komponenter</u>](https://youtu.be/VAZvWe9LhUw?si=ZSfPmG-dSGYdPQ1W) |

## Sidor och Komponenter

I SvelteKit, liksom React, arbetar man med s.k. komponenter. I SvelteKit kan man betrakta en komponent som en logisk avgränsad del av en webbsida. Det kan vara en meny, lista, sidfot med mera. Sidor byggs upp av olika komponenter. Det är inte ovanligt att större komponenter byggs upp av mindre komponenter.

Det är vanligt att separera kod så att html, css och JavaScript placeras i olika filer och att index-filen länkar in dessa. Se bilden.

![](../img/sveltekit/sveltekit-8.png)￼

När man arbetar med komponenter bryter man istället ner sidan i mindre logiska delar. Varje komponent lever sitt eget liv, där dess html, css och JavaScript ligger i en och samma fil.

![](../img/sveltekit/sveltekit-9.png)

Komponenter har filändelsen ***.svelte***. Nedan en avskalad bild av hur komponenten ***Header.svelte*** länkar in komponenten ***Nav.svelte*** i Header.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><mark>&lt;script&gt;</mark></p>
<p><mark>import Nav from '$lib/components/Nav.svelte';</mark></p>
<p><mark>&lt;/script&gt;</mark></p>
<p><mark>&lt;header&gt;</mark></p>
<p><mark>&lt;h1&gt;Välkommen&lt;/h1&gt;</mark></p>
<p><mark>&lt;Nav /&gt;</mark></p>
<p><mark>&lt;/header&gt;</mark></p>
<p><mark>&lt;style&gt;</mark>/** css-regler för komponenten */<mark>&lt;/style&gt;</mark></p></td>
</tr>
</tbody>
</table>

Komponenternas namn börjar med en versal för att skilja på komponenter och html-taggar.

## Sidor

I SvelteKit är sidor och komponenter samma sak. Skillnaden är att sidor placeras i katalogen ***src/routes*** med namnet +page.svelte och kan därmed renderas genom att ange sökvägen i webbläsaren. Varje unik sida skall placeras i en unik katalog med lämpligt namn.

### Sidor renderas i app.html

Sidor placeras som i en underkatalog inuti ***src/routes*** med namnet +page**.svelte**. Sidor renderas sedan inuti ***app.html*** som bilden nedan visar.

![](../img/sveltekit/sveltekit-10.png)

Man kan tänka sig att koden från sidorna injiceras i ***app.html***. Anledningen till att vi använder

<span class="mark">\<svelte:head\></span>

<span class="mark">\<title\>Sida\</title\></span>

<span class="mark">\</svelte:head\></span>

<span class="mark">\
</span>beror på att SvelteKit-sidor inte kan använda sig av head-taggen. Faller även på ren logik då det skulle skapas dubbletter av head-taggen.

### Rendering av sidor med +layout.svelte

En sida innehåller ofta komponenter som är gemensamma för flera andra sidor i webbappen. För att slippa lägga in samma komponenter på de olika sidorna kan man i SvelteKit använda en mall, ***+layout.svelte***, som hanterar detta.

Filen ***+layoute.svelte***, som måste ligga i katalogen ***src/routes***, renderar de gemensamma komponenterna för sidor.Sidorna länkas in i "mallen" med **let { children } = \$props()** och **{@render children()}**. Resultatet renderas sedan i ***app.html***.

Bilden visar hur komponenterna ***Header.svelte***, ***Footer.svelte*** och sidan ***+page.svelte*** länkas till ***+layout.svelte***. Även ***global.scss*** länkas in.

![](../img/sveltekit/sveltekit-11.png)

# 2.5 Första webbapplikationen![](../img/sveltekit/sveltekit-12.png)

Bilder till projektet finns på [<u>https://sveltekit.egyweb.se/images</u>](https://sveltekit.egyweb.se/images). Hämta bilderna och spara i katalogen ***static***. Bilderna får endast användas för icke-kommersiellt personligt bruk.

|  |  |
|----|----|
| ![](../img/sveltekit/sveltekit-2.png) | [<u>Första webbapplikationen</u>](https://youtu.be/ovea2Lhcbds) |

|  |
|:--:|
| [**Länkar till \[Fullständig kod\]**](https://docs.google.com/document/d/1sgDXUIJ3_rT2KORr0VpYPHB9re25xuwRWi2g467AaOI/edit?usp=sharing) |

Länkar som ovan kommer användas för att länka till kod som är alltför skrymmande.

Fokus ligger i första hand på att lära sig arbetet i och med SvelteKit. Därför kommer inte förklaringar av ren html- och css/scss-kod prioriteras. Det kan vi redan. Förklaringar kommer när koden blir mer SvelteKit-specifik. Framförallt rekommenderas att titta på filmen.

På sidan [<u>sveltekit.egyweb.se</u>](https://sveltekit.egyweb.se) kan du se hur webbapplikationens design är tänkt. Innehåll med mera kan du själv naturligtvis styra över.

## Stilmallen global.scss

Börja med att öppna filen ***src/lib/global.scss*** som skapades i föregående avsnitt. Om detta inte är gjort så skapa filen och lägg till scss-koden från länken nedan.

|  |
|:--:|
| [**global.scss v-1 \[Fullständig kod\]**](https://docs.google.com/document/d/1sgDXUIJ3_rT2KORr0VpYPHB9re25xuwRWi2g467AaOI/edit?tab=t.0#bookmark=id.qj6698e5jr5a) |

## Skapa sidor i SvelteKit

I katalogen ***src/routes*** skall vi skapa ytterligare två sidor i katalogerna ***course*** och **about**, utöver utöver sidan som redan ligger direkt under katalogen **routes**.

Sökvägarna till de nya sidorna blir ***localhost:5137/course*** och ***localhost:5137/about***. Då sidor i SvelteKIt "routas" och får en sökväg (url) blir det enklare när man skall länka till sidorna. Detta kan annars vara ett problem när webbappen endast bygger på en enda sida (SPA).

src/routes/**+page.svelte** (byt ut innehållet i den befintliga sidan)

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;svelte:head&gt;</p>
<p>&lt;title&gt;SvelteKit Tutorial&lt;/title&gt;</p>
<p>&lt;/svelte:head&gt;</p>
<p>&lt;main&gt;</p>
<p>&lt;h1&gt;SvelteKit Tutorial&lt;/h1&gt;</p>
<p>&lt;picture&gt;</p>
<p>&lt;source type="/image/webp" srcset="evolution-js.webp" /&gt;</p>
<p>&lt;img src="/evolution-js.png" alt="Evolution of frontend" /&gt;</p>
<p>&lt;/picture&gt;</p>
<p>&lt;article&gt;</p>
<p>&lt;h2&gt;Om denna sida&lt;/h2&gt;</p>
<p>&lt;p&gt;Sidan används och utvecklas i samband med en utbildning i</p>
<p>SvelteKit&lt;/p&gt;</p>
<p>&lt;p&gt;Förhoppningsvis blir sidan så småningom en permanent</p>
<p>utbildningssida.&lt;/p&gt;</p>
<p>&lt;/article&gt;</p>
<p>&lt;/main&gt;</p>
<p>&lt;style&gt;</p>
<p>picture {</p>
<p>display: inline-block;</p>
<p>background-color: aliceblue;</p>
<p>padding: 2rem;</p>
<p>}</p>
<p>img {</p>
<p>width: 100%;</p>
<p>max-width: 800px;</p>
<p>}</p>
<p>&lt;/style&gt;</p></td>
</tr>
</tbody>
</table>

src/routes/**course/+page.svelte**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;svelte:head&gt;</p>
<p>&lt;title&gt;Lär dig SvelteKit&lt;/title&gt;</p>
<p>&lt;/svelte:head&gt;</p>
<p>&lt;main&gt;</p>
<p>&lt;h1&gt;Lär dig SvelteKit&lt;/h1&gt;</p>
<p>&lt;article&gt;</p>
<p>&lt;h2&gt;Vad är SvelteKit&lt;/h2&gt;</p>
<p>&lt;p&gt;</p>
<p>Visit &lt;a href="https://kit.svelte.dev"&gt;kit.svelte.dev&lt;/a&gt;</p>
<p>to read the documentation</p>
<p>&lt;/p&gt;</p>
<p>&lt;/article&gt;</p>
<p>&lt;/main&gt;</p></td>
</tr>
</tbody>
</table>

src/routes/**about/+page.svelte**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;svelte:head&gt;</p>
<p>&lt;title&gt;Om Sveltekit Tutorial&lt;/title&gt;</p>
<p>&lt;/svelte:head&gt;</p>
<p>&lt;main&gt;</p>
<p>&lt;h1&gt;Om&lt;/h1&gt;</p>
<p>&lt;article&gt;</p>
<p>&lt;h2&gt;Licenser&lt;/h2&gt;</p>
<p>&lt;p&gt;</p>
<p>Allt material till kursen och på webbplatsen får fritt spridas och ändras. Dock ej för</p>
<p>kommersiellt bruk. Vinstdrivande skolor och företag tillåts m.a.o inte använda detta material.</p>
<p>&lt;/p&gt;</p>
<p>&lt;p&gt;Undantag gäller vissa bilder som följer annan licensiering.&lt;/p&gt;</p>
<p>&lt;a rel="license"</p>
<p>href="http://creativecommons.org/licenses/by-nc/4.0/"&gt;</p>
<p>&lt;img alt="Creative Commons-licens"</p>
<p>src="<a href="https://i.creativecommons.org/l/by-nc/4.0/88x31.png%22/"><u>https://i.creativecommons.org/l/by-nc/4.0/88x31.png"/</u></a>&gt;</p>
<p>&lt;/a&gt;</p>
<p>&lt;/article&gt;</p>
<p>&lt;/main&gt;</p></td>
</tr>
</tbody>
</table>

Starta med ***npm run dev*** i terminalen. Testa att sidorna fungerar genom att i webbläsarens adressfält skriva in sökvägarna till sidorna, ***localhost:5137***, ***localhost:5137/course*** och ***localhost:5137/about***.

Den globala scss-filen är ännu inte kopplad till sidorna.

## Komponenter

Sidorna behöver förutom global.scss en ***nav***, ***header*** och ***footer*** som är gemensamma för alla sidor. Dessa skapar vi som komponenter.

En komponent skrivs i html, css och javascript på samma sätt som en sida i SvelteKit. Skillnaden är att en komponent inte sparas i katalogen ***src/routes*** och namnet börjar med en versal.

Vi kommer skapa följande komponenter

- **Header**

  - **Nav** (Länkas in i Header)

- **Footer**

### Nav - komponenten

|  |
|:--:|
| [**Nav.svelte v-1 \[Fullständig kod\]**](https://docs.google.com/document/d/1sgDXUIJ3_rT2KORr0VpYPHB9re25xuwRWi2g467AaOI/edit?tab=t.0#bookmark=id.hkdj9sum7314) |

Skapa filen ***Nav.svelte*** i katalogen ***src/lib/components***. Om katalogerna ***lib*** och/eller ***components*** inte finns så skapa dessa i kataloger ***src***.

I ***Nav.svelte*** kodas det som behövs till en meny. Helt enkelt html-objekten nav, u, li och a samt tillhörande stilmall.

**Nav.svelte (del av koden)**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;nav&gt;</p>
<p>&lt;button&gt;</p>
<p>&lt;img src="/btn-menu.svg" alt="menu btn" height="25" /&gt;</p>
<p>&lt;/button&gt;</p>
<p>&lt;ul&gt;</p>
<p>&lt;li&gt;&lt;a href="/"&gt;Hem&lt;/a&gt;&lt;/li&gt;</p>
<p>&lt;li&gt;&lt;a href="/course"&gt;Kurs&lt;/a&gt;&lt;/li&gt;</p>
<p>&lt;li&gt;&lt;a href="/about"&gt;Om&lt;/a&gt;&lt;/li&gt;</p>
<p>&lt;/ul&gt;</p>
<p>&lt;/nav&gt;</p>
<p>&lt;style lang="scss"&gt;</p>
<p>/** Kod hämtas via länk */</p>
<p>&lt;/style&gt;</p></td>
</tr>
</tbody>
</table>

### Header - komponenten

|  |
|:--:|
| [**Header.svelte v-1 \[Fullständig kod\]**](https://docs.google.com/document/d/1sgDXUIJ3_rT2KORr0VpYPHB9re25xuwRWi2g467AaOI/edit?tab=t.0#bookmark=id.4vzplvmg7m7k) |

Skapa filen **Header.svelte** i katalogen ***src/lib/components***. I ***Header.svelte*** kommer vi även länka in menyn, ***Nav.svelte***.

Först importeras Nav.svelte-filen in med aliaset **Nav**. Koden från Nav.svelte placeras på önskat ställe med taggen **\<Nav /\>**.

**Header.svelte (del av koden)**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;script&gt;</p>
<p>import Nav from './Nav.svelte';</p>
<p>&lt;/script&gt;</p>
<p>&lt;header&gt;</p>
<p>&lt;img src="/svelteEGY.svg" alt="loggo" height="50" /&gt;</p>
<p>&lt;h1&gt;</p>
<p>&lt;span class="spacing"&gt;</p>
<p>&lt;span class="dark"&gt;SVELTE&lt;/span&gt;KIT</p>
<p>&lt;/span&gt;.egyweb.se</p>
<p>&lt;/h1&gt;</p>
<p>&lt;Nav /&gt;</p>
<p>&lt;/header&gt;</p>
<p>&lt;style lang="scss"&gt;</p>
<p>/** Kod hämtas via länk */</p>
<p>&lt;/style&gt;</p></td>
</tr>
</tbody>
</table>

### Footer - komponenten

|  |
|:--:|
| [**<u>Footer.svelte v-1 \[Fullständig kod\]</u>**](https://docs.google.com/document/d/1sgDXUIJ3_rT2KORr0VpYPHB9re25xuwRWi2g467AaOI/edit?tab=t.0#bookmark=id.u6esvr4vel1e) |

Skapa filen **Footer.svelte** i katalogen ***src/lib/components***.

**Footer.svelte (del av koden)**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;footer&gt;</p>
<p>&lt;div&gt;</p>
<p>&lt;a rel="license"</p>
<p>href="http://creativecommons.org/licenses/by-nc/4.0/"&gt;</p>
<p>&lt;img</p>
<p>alt="Creative Commons-licens"</p>
<p>src="https://i.creativecommons.org/l/by-nc/4.0/88x31.png"</p>
<p>/&gt;&lt;/a&gt;</p>
<p>&lt;p&gt;</p>
<p>Detta verk är licensierat under en &lt;br /&gt;&lt;a rel="license"</p>
<p>href="http://creativecommons.org/licenses/by-nc/4.0/"&gt;</p>
<p>Creative Commons Erkännande-IckeKommersiell 4.0</p>
<p>Internationell Licens&lt;/a&gt;.</p>
<p>&lt;/p&gt;</p>
<p>&lt;/div&gt;</p>
<p>&lt;p&gt;</p>
<p>Kontakt: Mitt Namn&lt;br /&gt;&amp;lt;mitt.namn@engelholm.se&amp;gt;</p>
<p>&lt;/p&gt;</p>
<p>&lt;/footer&gt;</p>
<p>&lt;style lang="scss"&gt;</p>
<p>/** Kod hämtas via länk */</p>
<p>&lt;/style&gt;</p></td>
</tr>
</tbody>
</table>

### +layout.svelte 

Öppna eller skapa filen ***+layout.svelte*** i ***src/routes*** med innehållet

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;script&gt;</p>
<p>import Header from '$lib/components/Header.svelte';</p>
<p>import Footer from '$lib/components/Footer.svelte';</p>
<p>import '$lib/global.scss';</p>
<p>let { children } = $props();</p>
<p>&lt;/script&gt;</p>
<p>&lt;Header /&gt;</p>
<p>{@render children()}</p>
<p>&lt;Footer /&gt;</p></td>
</tr>
</tbody>
</table>

Överst i JavaScripten importers Header (med Nav), Footer och global.scss.

Därefter placeras Header och Footer ut i html-koden. **{@render children()}** används för att länka in själva sidan på rätt plats tillsammans med **let { children } = \$props()**.

Nu bör sidorna fungera. Dock med en dålig meny och rendering för mobiler. För detta krävs mer SvelteKit-specifik JavaScript.

## Menyn i Nav\*![](../img/sveltekit/sveltekit-1.png)

**Det går bra att gå direkt till nästa avsnitt. Detta avsnitt innehåller en del SvelteKit-specifik JavaScript som kommer behandlas senare i kursen som då återkopplas till detta avsnitt.**

|  |  |
|----|----|
| ![](../img/sveltekit/sveltekit-2.png) | [<u>Menyn i Nav</u>](https://youtu.be/Jm100ml3q_8) |

Tanken är att i början av kursen minimera användandet av JavaScript, för att i nästa avsnitt komma i gång och utnyttja SvelteKits fulla potential med JavaScript.

Här i sista delen av projektet kommer det dock krävas en del SvelteKit-specifik JavaScript. **Se därför avsnittet som en inblick i hur man kan jobba med JavaScript i SvelteKit**. Senare behandlas de olika teknikerna som används här mer ingående.

Det sista, för att få allt på plats, är att få menyn att fungera. Följande skall göras

1.  När skärmen understiger 768px skall

    1.  ☰ knappen visas och menyn vara dold.

    2.  Menyn skall vid klick på ☰ knappen visas med menyalternativen i vertikal riktning.\
        ![](../img/sveltekit/sveltekit-13.png)

    3.  När man åter klickar på ☰ knappen (eller i menyn) skall menyn döljas.

2.  Den aktiva sidans menyalternativ skall ha röd bakgrund (#ff3e00).

### Visa/dölja menyn

#### JavaScript

Lägg till följande JavaScript överst i Nav.svelte.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;script&gt;</p>
<p>let show = $state(false);</p>
<p>&lt;/script&gt;</p></td>
</tr>
</tbody>
</table>

Den reaktiva variabeln ***show*** som är *true* eller *false* kommer styra om menyn (ul) ska visas eller ej.

#### scss

Skapa klassen ***show*** för små skärmstorlekar enligt nedan.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>@media only screen and (max-width: 768px) {</p>
<p><mark>.show {</mark></p>
<p><mark>display: block !important;<br />
}</mark></p>
<p>. . .</p></td>
</tr>
</tbody>
</table>

#### html

Här kommer vi utnyttja SvelteKits css-direktiv. Detta genom att tilldela menyn, ul i Nav-componenten, klassen ***show*** när ett uttryck är "true".

|  |
|----|
| \<ul <span class="mark">onclick={() =\> show = false}</span> <span class="mark">class:show = {show}</span> role="none"\> |

I detta fall används en variabel med samma namn som klassen, ***show***. Varpå uttrycket ovan kan förkortas till

|  |
|----|
| \<ul onclick={() =\> show = false} <span class="mark">class:show</span> role="none"\> |

***onclick*** används för att ändra värdet på **variabeln** ***show*** till false. I och med detta tas **klassen** ***show*** bort och menyn döljs. Detta beror på att ***ul*** har ***display*** = **none** för skärmar mindre än 768px. Se i scss-delen.

I knappen <span class="mark">☰</span> lägger vi till ***onclick*** så att menyn kan visas och döljas genom att vid "klick" ändra värdet (true/false) på variabeln ***show***..

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;nav&gt;</p>
<p>&lt;button type="button" <mark>onclick={() =&gt; show = !show}</mark>&gt;</p>
<p>&lt;img src="/btn-menu.svg" alt="menu btn" height="25" /&gt;</p>
<p>&lt;/button&gt;</p>
<p>&lt;ul onclick={() =&gt; show = false} class:show role="none"&gt;</p></td>
</tr>
</tbody>
</table>

### Markera aktiv sida i menyn

Menyalternativet för den sida som webbläsaren visar skall markeras med en röd bakgrundsfärg (#ff3e00).

![](../img/sveltekit/sveltekit-14.png)

Lösning bygger på css-direktiv och en SvelteKit-modul:

- **\$app/state**, har en reaktiv variabel, **page**, som bl.a. lagrar den aktiva sidans url.

Importera modulen till Nav.svelte i script-taggen. Placeras överst.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;script&gt;</p>
<p><mark>import { page } from '$app/state';</mark></p>
<p>&lt;/script&gt;</p></td>
</tr>
</tbody>
</table>

Efter det att en ny sida laddats in så undersöker man vilken av menyns länk-url som överensstämmer med sidans url, **page.url.pathname**. Den länken tilldelas klassen **.active** som har egenskapen **"background: \#ff3e00"**.

Klasserna

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>a {</p>
<p>&amp;.active {</p>
<p>background-color: #ff3e00;</p>
<p>}</p>
<p>&amp;:hover:not(.active) {</p>
<p>background-color: #111;</p>
<p>color: #fff;</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

***finns redan*** om du kopierat in stilmallen från den länkade koden.

Nu skall klassen ***.active*** tilldelas den länk som pekar på den sida som man befinner sig på.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;li&gt;</p>
<p>&lt;a href="/" <mark>class:active={page.url.pathname === "/"}</mark>&gt;Hem&lt;/a&gt;</p>
<p>&lt;/li&gt;</p>
<p>&lt;li&gt;</p>
<p>&lt;a href="/course" <mark>class:active={page.url.pathname === "/course"}</mark>&gt;Kurs&lt;/a&gt;</p>
<p>&lt;/li&gt;</p>
<p>&lt;li&gt;</p>
<p>&lt;a href="/about" <mark>class:active={page.url.pathname === "/about"}</mark>&gt;Om&lt;/a&gt;</p>
<p>&lt;/li&gt;</p></td>
</tr>
</tbody>
</table>

## Mer om css-direktiv

Läs mer här: [<u>https://svelte.dev/tutorial/classes</u>](https://svelte.dev/docs/svelte/class)

# 2.6 Reaktivitet och Stores med SvelteKit

|  |  |
|----|----|
| ![](../img/sveltekit/sveltekit-2.png) | [<u>Reaktivitet med</u> <u>SvelteKit</u>](https://youtu.be/xn6q-vy5gyY) (Teori) + [<u>Reaktivitet med Sveltekit</u>](https://youtu.be/OUKfIn0D9TM) (Praktiskt) |

Innan vi börjar tittar vi på hur man med SvelteKit "injicerar" JavaScript i html och hur enkla händelselyssnare kopplas till html-element.

## Injicera JavaScript i html

För att injicera ett variabel-värde in i html-koden görs detta mellan **{** och **}**. Även funktioner som returnerar kan användas. Se exemplet nedan.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;script&gt;</p>
<p>let name = 'Henrik Bygren';</p>
<p>let age = 99;</p>
<p>function getPhone(){</p>
<p>return '076 256 95 16';</p>
<p>}</p>
<p>&lt;/script&gt;</p>
<p>&lt;article&gt;</p>
<p>&lt;h2&gt;Exempel på JavaScript i html&lt;/h2&gt;</p>
<p>&lt;p&gt;Namn: <mark>{name}</mark>&lt;/p&gt;</p>
<p>&lt;p&gt;Ålder: <mark>{age}</mark>&lt;/p&gt;</p>
<p>&lt;p&gt;Tele: <mark>{getPhone()}</mark>&lt;/p&gt;</p>
<p>&lt;/article&gt;</p></td>
</tr>
</tbody>
</table>

## Händelselyssnare

I SvelteKit kopplas oftast händelselyssnare direkt i html-koden till det element det gäller. Exempel på två olika händelselyssnare i SvelteKit respektive JavaScript.

|                                 |
|:--------------------------------|
| **Exempel på händelselyssnare** |
| onclick                         |
| onmouseenter                    |
| onmouseleave                    |

Händelselyssnare refererar till en funktion, alternativt skapar man en arrow-funktion direkt i koden.

Exempel på en händelselyssnare som kopplas till funktionen ***changeName()*** och en annan där en arrow-funktion används. Bägger metoderna har samma funktionalitet.

OBS! Koden nedan fungerar inte ännu fullt ut, men kommer att kompletteras i nästa avsnitt, **Reaktivitet med \$state**.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;script&gt;</p>
<p>let name = 'Henrik Bygren';</p>
<p>function changeName(){</p>
<p>name = 'Jan Johansson';</p>
<p>}</p>
<p>&lt;/script&gt;</p>
<p>&lt;button type="button" <mark>onclick={changeName}</mark>&gt;Byt Namn&lt;/button&gt;</p>
<p>&lt;!-- Med arrow-funktion --&gt;</p>
<p>&lt;button type="button" <mark>onclick={() =&gt; name = 'Eva Larsson'}</mark>&gt;Byt Namn&lt;/button&gt;</p>
<p>&lt;p&gt;Namn: {name}&lt;/p&gt;</p></td>
</tr>
</tbody>
</table>

Om händelselyssnare läggs till ett element som inte normalt används för exempelvis onclick, alstrar SvelteKit en varning. För att slippa varningen kan man lägga till attributet **role** med värdet **none**.

Exempel

|  |
|----|
| \<ul onclick={() =\> show = false} class:show <span class="mark">role="none"</span>\> |

## Runor (Runes)

I Svelte används sedan version 5 något som kallas för runor eller runes på engelska. Det är en uppsättning svelte-specifika funktioner som skapar reaktivitet. Funktionerna har gemensamt att namnen börjar med ett dollartecken (\$).

Några av de vanligaste runorna

|  |  |
|:---|:---|
| **Runa** | **Effekt** |
| \$state | Gör en variabel reaktiv. |
| \$derived | Gör att en variabels värde uppdateras då en reaktiv variabel förändras och blir också reaktiv. |
| \$effect | Kör en funktion då värdet på en reaktiv variabel ändras. |
| \$props | Gör så att variabeln kan nås utanför komponenten/sidan. Blir då även reaktiv. |

Viktigt att notera är att runor inte tillhör språket JavaScript. När Svelte kompileras så omvandlas runorna till JavaScript-kod.

## Reaktivitet med \$state()

### Vad är reaktivitet

Reaktivitet innebär när något i en komponent eller på en sida förändras så uppdateras även DOM. Konkret innebär det att när en variabel i JavaScript förändras så uppdateras sidan där variabeln görs synlig i html-koden. Det vill säga DOM uppdateras.

Exemplet i avsnittet ovan med händelselyssnare skall vi nu komplettera för att visa på reaktivitet. När man klickar på knappen "Byt Namn" så ändrar variabeln **name** sitt värde. Men den uppdaterar inte DOM med det nya värdet. Först måste variabeln **name** göras reaktiv. Det görs i Svelte med **\$state()** vid deklaration av variabler.

|                                                                |
|----------------------------------------------------------------|
| let name = <span class="mark">\$state</span>('Henrik Bygren'); |

### Vad triggar en uppdatering av DOM

När en reaktiv variabels värde ändras triggas DOM att uppdatera där variabeln används i html-koden (DOM-trädet). Detta förutsätter att variabeln deklarerats med \$state().

## Exempel med reaktiva variabler 

Ett effektivt sätt att lära sig är att testa och modifiera exempel. Följ upp med att titta på filmen för att få exemplen bättre förklarade.

### Reactive.svelte

Börja med att skapa en ny komponent med namnet **Reactive.svelte**. Importera in den till sidan i **course** och placera den på lämplig plats på sidan. Se även hur komponenten Header.svelte importerar Nav.svelte.

Det är i **Reactive** som kod till exemplen ska kodas. Malen med första exemplet ovan kan hämtas via länken nedan.

|  |
|:--:|
| [**Reactive.svelte v-1**](https://docs.google.com/document/d/1sgDXUIJ3_rT2KORr0VpYPHB9re25xuwRWi2g467AaOI/edit?tab=t.0#bookmark=id.kqvd6frayphd) |

I exemplen visas endast den kod som tillhör det aktuella exemplet. Det är meningen att ni bygger vidare med JavaScript och html. Exemplen är utformade så att det inte kommer bli några krockar med namngivningen av variabler och funktioner. Självklart är det lämpligare att skapa en komponent per exempel, men nu testar vi enbart olika tekniker.

### Klassisk räknare

Kanske det vanligaste exemplet. Visas bl.a. i SvelteKits egna demo. Exemplet består av två knappar som ökar respektive variabel **num** med ±1. Siffran i **num** visas mellan knapparna,

![](../img/sveltekit/sveltekit-15.png)

**Reactive.svelte**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;script&gt;</p>
<p><mark>let num = $state(0);</mark></p>
<p>function decrease(){</p>
<p><mark>num--;</mark></p>
<p>}</p>
<p>function increase(){</p>
<p><mark>num++;</mark></p>
<p>}</p>
<p>&lt;/script&gt;</p>
<p>&lt;article&gt;</p>
<p>&lt;h2&gt;Exempel på reaktivitet i SvelteKit&lt;/h2&gt;</p>
<p>&lt;fieldset&gt;</p>
<p>&lt;legend&gt;Klassisk räknare&lt;/legend&gt;</p>
<p>&lt;button type="button" onclick={decrease}&gt;-&lt;/button&gt;</p>
<p>&lt;output&gt;<mark>{num}</mark>&lt;/output&gt;</p>
<p>&lt;button type="button" onclick={increase}&gt;+&lt;/button&gt;</p>
<p>&lt;/fieldset&gt;</p>
<p>&lt;/article&gt;</p>
<p>&lt;style lang="scss"&gt;</p>
<p>// Bör redan finnas från förra exemplet</p>
<p>&lt;/style&gt;</p></td>
</tr>
</tbody>
</table>

### Byt namn

Variabeln **name** tilldelas värdet "**Henrik**". Ena knappen anropar en funktion som tilldelar name "**Jan**". Den andra knappen använder en arrow-funktion som tilldelar name "**Eva**". Nederst i **\<p\>** "injiceras" **name.**

![](../img/sveltekit/sveltekit-16.png)

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;script&gt;</p>
<p>let <mark>name = $state("Henrik")</mark>;</p>
<p>function changeName() {</p>
<p><mark>name = "Jan"</mark>;</p>
<p>}</p>
<p>&lt;/script&gt;</p>
<p>&lt;fieldset&gt;</p>
<p>&lt;legend&gt;Byt namn&lt;/legend&gt;</p>
<p>&lt;button type="button"onclick={changeName}&gt;Byt Namn [Jan]&lt;/button&gt;</p>
<p>&lt;!-- Med arrow-funktion --&gt;</p>
<p>&lt;button type="button" onclick={() =&gt; <mark>name = "Eva"</mark>}&gt;Byt Namn [Eva]&lt;/button&gt;</p>
<p>&lt;p&gt;Namn: {name}&lt;/p&gt;</p>
<p>&lt;/fieldset&gt;</p>
<p>&lt;style lang="scss"&gt;</p>
<p>// Hämtas från länken till scss-filen</p>
<p>&lt;/style&gt;</p></td>
</tr>
</tbody>
</table>

## Reaktiva uttryck med \$derived() och \$derived.by()

Ibland uppdateras inte variabler direkt, utan indirekt. När variabeln **num** i exemplet ovan tilldelas nya värden kommer **num** att reaktivt förändras. Men om en variabeln **square** tilldelas **num \* num** i koden kommer den **inte** uppdatera sitt värde och blir därmed **inte** reaktiv. För att göra uttrycket **square = num \* num** reaktivt skapar man en bevakning av uttrycket med

|                           |
|:--------------------------|
| **\$derived(num \* num)** |

Så fort variabeln **num** ändras så kommer även variabeln **square** att uppdateras reaktivt.

### Kvadrerare

Bygger på exemplet med den "klassiska räknaren" ovan.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;script&gt;</p>
<p>let num = $state(0);</p>
<p><mark>let square = $derived(num * num);</mark></p>
<p>&lt;/script&gt;</p>
<p>&lt;article&gt;</p>
<p>&lt;h2&gt;Exempel på reaktivitet i SvelteKit&lt;/h2&gt;</p>
<p>// Koden för räknaren i förra exemplet måste vara med</p>
<p>&lt;fieldset&gt;</p>
<p>&lt;legend&gt;Kvadrering av räknaren ovan&lt;/legend&gt;</p>
<p>&lt;p class="react"&gt;Kvadraten av {num} = {square}&lt;/p&gt;</p>
<p>&lt;/fieldset&gt;</p>
<p>&lt;/article&gt;</p>
<p>&lt;style lang="scss"&gt;</p>
<p>// Hämtas från länken till scss-filen</p>
<p>&lt;/style&gt;</p></td>
</tr>
</tbody>
</table>

Det går även att låta värdet på en variabel uppdateras med **\$derived.by()** som tar en funktion som parameter. Variabeln uppdateras med vad funktionen returnerar. Vi kan ersätta raden **let square = \$derived(num \* num)** med

|                                               |
|-----------------------------------------------|
| let square = \$derived.by(() =\> num \* num); |

## Reaktiva uttryck med \$effect() och \$effect.pre()

Denna funktion bör endast användas om inget av de tidigare nämnda \$derived-funktionerna fungerar. \$effekt tar en funktion som parameter. Funktionen körs om någon reaktiv variabel i funktionen ändras. Skulle kunna ersätta koden för **square** i föregående exempel med

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>let square = 0</p>
<p>$effect(()=&gt;{</p>
<p>square = num*num;</p>
<p>})</p></td>
</tr>
</tbody>
</table>

Tyvärr ser man att uppdateringen av **square** inte ligger i fas med **num**. När num är 4 blir square 9 (3x3 och inte 4x4). Detta beror på att \$effekt körs efter DOM uppdaterats. Därmed blir renderingen av squares värde försjuten till nästa uppdatering. Detta kan åtgärdas med att använda **\$effect.pre()** som körs innan DOM uppdateras.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>let square = 0</p>
<p>$effect.<mark>pre</mark>(()=&gt;{</p>
<p>square = num*num;</p>
<p>})</p></td>
</tr>
</tbody>
</table>

## Tvåvägskoppling med bind

I nuläget uppdateras DOM efter det att en variabel ändrat sitt värde. Men man kan även göra så att variabelns värde uppdateras från DOM. Vi får då en tvåvägskoppling. I SvelteKit kan man göra detta med **bind:**.

|                                           |
|:------------------------------------------|
| \<input type="text" bind:value={name} /\> |

Här binder man inputs egenskap **value** till variabeln **name**. I **value** lagras det som skrivs in i textrutan. När något skrivs in i så uppdateras variabeln **name**. På samma sätt uppdateras textrutans innehåll om variabeln **name** ändras någon annanstans i komponenten.

### Ändra texten

I detta exempel kommer vi skapa en ny komponent med namnet ***Name.svelte***. Eftersom

Börja med att skapa ***Name.svelte*** i katalogen ***components*** och kopiera sedan in nedanstående kod.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;script&gt;</p>
<p>let name = $state('Namn');</p>
<p>&lt;/script&gt;</p>
<p>&lt;input type="text" bind:value={name} /&gt;</p>
<p>&lt;button type="button" onclick={() =&gt; name = 'Henrik'}&gt;Mitt namn&lt;/button&gt;</p>
<p>&lt;p&gt;Inskriven text: &lt;strong&gt;{name}&lt;/strong&gt;&lt;/p&gt;</p>
<p>&lt;style lang="scss"&gt;</p>
<p>input {</p>
<p>margin-bottom: 1rem;</p>
<p>}</p>
<p>&lt;/style&gt;</p></td>
</tr>
</tbody>
</table>

För att lägga in **Name.svelte** i Reactive.svelte så importera direkt under script-taggen

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;script&gt;</p>
<p>import Name from '$lib/components/Name.svelte';</p>
<p>. . .</p>
<p>&lt;/script&gt;</p></td>
</tr>
</tbody>
</table>

därefter länkar man in Name på valfritt ställe i Reactive:s html-kod.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;fieldset&gt;</p>
<p>&lt;legend&gt;Namn med input&lt;/legend&gt;</p>
<p><mark>&lt;Name /&gt;</mark></p>
<p>&lt;/fieldset&gt;</p></td>
</tr>
</tbody>
</table>

## Globala reaktiva variabler

I tidigare versioner av Svelte (version \< 5) löstes detta med s.k. stores. Ett objekts värde i en "store" var tillgängligt och reaktivt i hela applikationen. Numera skapas globala reaktiva variabler i en **svelte.js** fil. Den reaktiva globala variabeln måste referera till ett objekt.

Globala variabler skall användas med viss försiktighet. Onödiga globala objekt kan göra applikationen ostrukturerad. Det skall vara data som behöver vara tillgänglig på många ställen i applikationen, som t.ex. en varukorg i en webbshop.

### Räknare som bygger på en global reaktiv variabel

![](../img/sveltekit/sveltekit-17.png)

Det vi behöver är

- En global reaktiv variabel som lagra räknarens värde (*src/lib/stores/**counter.svelte***)

- En komponent som ökar räknarens värde (*src/lib/components/**IncBtn.svelte***)

- En komponent minskar räknarens värde (*src/lib/components/**DecBtn.svelte***)

- I ***Reactive.svelte*** importera *counter.svelte* och komponenterna ovanför för att kunna skapa koden enligt bilden nedan.\
  ![](../img/sveltekit/sveltekit-17.png)

Skapa katalogen ***stores*** i katalogen lib (*src/lib*). I den skapar du ***counter,js*** (*src/lib/stores*). Det är detta som blir vår store.

#### src/lib/stores/counter.<span class="mark">svelte.js</span>

|                                           |
|-------------------------------------------|
| export let counter = \$state({value: 0}); |

Värdet på ***counter.value*** blir nu tillgängligt och reaktiv i hela applikationen.

#### src/lib/components/IncBtn.svelte

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;script&gt;</p>
<p><mark>import {counter} from '$lib/stores/counter.svelte.js'</mark>;</p>
<p>&lt;/script&gt;</p>
<p>&lt;button type="button" onclick=<mark>{() =&gt; counter.value++}</mark>&gt;+&lt;/button&gt;</p>
<p>&lt;style&gt;</p>
<p>button{</p>
<p>height: 30px;</p>
<p>width: 30px;</p>
<p>}</p>
<p>&lt;/style&gt;</p></td>
</tr>
</tbody>
</table>

**src/lib/components/DecBtn.svelte**

Denna komponent, ***IncBtn.svelte***, bör du kunna skapa med hjälp av ***IncBtn.svelte***.

I Reactive.svelte, eller där du väljer att skapa räknaren

**src/lib/components/Reactive.svelte** (Endast nödvändig kod)

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;script&gt;</p>
<p><mark>import {counter} from '$lib/stores/counter.svelte.js';</mark></p>
<p>import IncBtn from '<mark>$lib</mark>/components/IncBtn.svelte';</p>
<p>import DecBtn from '<mark>$lib</mark>/components/DecBtn.svelte';</p>
<p>&lt;/script&gt;</p>
<p>&lt;fieldset&gt;</p>
<p>&lt;legend&gt;Counter Store&lt;/legend&gt;</p>
<p>&lt;IncBtn /&gt;&lt;output&gt;{<mark>counter.value</mark>}&lt;/output&gt;&lt;DecBtn /&gt;</p>
<p>&lt;/fieldset&gt;</p></td>
</tr>
</tbody>
</table>

## Koppla html-element med Svelte och bind:this

I JavaScript används **document.getElement…** i olika varianter för att referera till ett html-element.

I Svelte är det brukligt att "binda" en reaktiv variabel till html-elementet. Se exemplet nedan.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;script&gt;</p>
<p><mark>let section = $state(); // Räcker med let section (utan = $state())</mark></p>
<p>function changeBgColor(){</p>
<p><mark>section.style.backgroundColor = "green";</mark></p>
<p>}</p>
<p>&lt;/script&gt;</p>
<p>&lt;section <mark>bind:this={section}</mark>&gt;</p>
<p>&lt;h2&gt;Section&lt;/h2&gt;</p>
<p>&lt;p&gt;Denna section kopplas till variabeln "section" med &lt;b&gt;bind:this&lt;/b&gt;&lt;/p&gt;</p>
<p>&lt;/section&gt;</p>
<p>&lt;button type="button" onclick={changeBgColor}&gt;Byt bakgrundsfärg&lt;/button&gt;</p></td>
</tr>
</tbody>
</table>

## Reaktiv CSS

Beskrevs, som överkurs, när vi gjorde den första applikationens meny. Nu är det lämpligt att sätta sig in i den tekniken. [<u>Länk till avsnittet</u>](#w1dj5tc9m922).

Det går att tilldela ett element en css-klass om ett villkor är **true**. Om **false** så tilldelas elementet inte klassen.

Exemplet nedan visar hur en "section" kan visas eller döljas genom att knappen ändrar värdet på variabeln **hide** (true/false). CSS-klassen **.hide** tilldelas vår "section" om den ska vara dold.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><mark>&lt;script&gt;</mark></p>
<p><mark>let</mark> hide <mark>= $state(false);</mark></p>
<p><mark>&lt;/script&gt;</mark></p>
<p><mark>&lt;button type="button" onclick={() =&gt;</mark> hide = !hide<mark>}&gt;Visa/Dölj&lt;/button&gt;</mark></p>
<p><mark>&lt;section class:</mark>hide <mark>= {</mark>hide<mark>}&gt;</mark></p>
<p><mark>&lt;h2&gt;Synlig&lt;/h2&gt;</mark></p>
<p><mark>&lt;p&gt;Lorem ipsum dolor sit amet consectetur adipisicing elit.</mark></p>
<p><mark>Provident voluptatum rem quasi maxime nam odio natus</mark></p>
<p><mark>distinctio.</mark></p>
<p><mark>&lt;/p&gt;</mark></p>
<p><mark>&lt;/section&gt;</mark></p>
<p><mark>&lt;style&gt;</mark></p>
<p><mark>.</mark>hide <mark>{</mark></p>
<p><mark>display: none;</mark></p>
<p><mark>}</mark></p>
<p><mark>&lt;/style&gt;</mark></p></td>
</tr>
</tbody>
</table>

Det bör tilläggas att det finns bättre sätt att visa/dölja ett element med Svelte. Den tekniken kommer vi att titta på i kapitel 3 under avsnittet Logikblock.

# 2.7 Komponenter, props och events

|  |  |
|----|----|
| ![](../img/sveltekit/sveltekit-2.png) | [<u>Komponenter, props och events</u>](https://youtu.be/7xEVErzTUC8) |

I avsnittet kommer vi titta på hur man kan kommunicera mellan komponenter/sidor. Ofta ligger en komponent inuti en sida eller i en annan komponent. Ibland är det nödvändigt att från sidan, där komponenten ligger, att skicka data in till komponenten. Händelser, events, som triggas inuti en komponent behöver ibland skickas vidare till sidan den ligger i (eller förälder-komponenten).

## Props

En komponent kan ta emot värden från den sida/komponent där den placeras.

Skapa komponenten ***Name.svelte***. För att tala om att en komponent tar emot data utifrån används funktionen **\$props()**.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;script&gt;</p>
<p>let { name = "Kalle" } = $props(); // 'Kalle' = defaultvärde.</p>
<p>&lt;/script&gt;</p>
<p>&lt;input type="text" bind:value={name} /&gt;</p>
<p>&lt;button type="button" onclick={() =&gt; (name = "Henrik")}&gt;Mitt namn&lt;/button&gt;</p>
<p>&lt;p&gt;Inskriven text: &lt;strong&gt;{name}&lt;/strong&gt;&lt;/p&gt;</p>
<p>&lt;style lang="scss"&gt;</p>
<p>input {</p>
<p>margin-bottom: 1rem;</p>
<p>}</p>
<p>&lt;/style&gt;</p></td>
</tr>
</tbody>
</table>

I komponenten ***Reactive.svelte*** kan man nu skicka in ett värde till ***Name.svelte***. Antingen genom att tilldela variabeln ***name*** en sträng eller ett värde från en variabel. För att visa detta skapar jag tre varianter. Den sista utan att ange något värde.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;script&gt;</p>
<p>import Name from "$lib/components/Name.svelte";</p>
<p>let firstName = 'Lisa';</p>
<p>&lt;/script&gt;</p>
<p>&lt;fieldset&gt;</p>
<p>&lt;legend&gt;Namn med input&lt;/legend&gt;</p>
<p>&lt;Name <mark>name</mark> = "Jan" /&gt;</p>
<p>&lt;Name <mark>name</mark> = {firstName} /&gt;</p>
<p>&lt;Name /&gt;</p>
<p>&lt;p&gt;namn: {firstName}&lt;/p&gt;</p>
<p>&lt;/fieldset&gt;</p></td>
</tr>
</tbody>
</table>

Där variabeln mellan "måsvingarna", {firstName}, är deklarerad i Reactive.svelte.

Självklart kan man ha flera props.

|                                                       |
|-------------------------------------------------------|
| let { name = "Kalle", age, phoneNumber } = \$props(); |

### Bind, två-vägs-koppling**firstName**

Det går även att med ***bind*** låta variabeln i Reactive.svelte kopplas mot props-variabeln i Name.svelte. På så sätt speglas en förändring av variabeln name i komponenten Name.svelte ut till variabeln **firstName**, i Reactive.svelte. Först måste variabeln **firstName** göras reaktiv

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;script&gt;</p>
<p>import Name from "$lib/components/Name.svelte";</p>
<p>let firstName = <mark>$state('Lisa')</mark>;</p>
<p>&lt;/script&gt;</p>
<p>fieldset&gt;</p>
<p>&lt;legend&gt;Namn med input&lt;/legend&gt;</p>
<p>&lt;Name name = "Jan" /&gt;</p>
<p>&lt;Name <mark>bind:</mark>name = {firstName} /&gt;</p>
<p>&lt;p&gt;namn: {firstName}&lt;/p&gt;</p>
<p>&lt;/fieldset&gt;</p></td>
</tr>
</tbody>
</table>

Därefter måste variablen (props) **name** i komponenten **Name.svelte** deklareras som **\$bindable**.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;script&gt;</p>
<p>let { name = <mark>$bindable("Kalle")</mark> } = $props(); // En s.k. prop. 'Kalle' = defaultvärde.</p>
<p>&lt;/script&gt;</p>
<p>&lt;input type="text" bind:value={name} /&gt;</p>
<p>&lt;button type="button" onclick={() =&gt; (name = "Henrik")}&gt;Mitt namn&lt;/button&gt;</p>
<p>&lt;p&gt;Inskriven text: &lt;strong&gt;{name}&lt;/strong&gt;&lt;/p&gt;</p>
<p>&lt;style lang="scss"&gt;</p>
<p>input {</p>
<p>margin-bottom: 1rem;</p>
<p>}</p>
<p>&lt;/style&gt;t</p></td>
</tr>
</tbody>
</table>

## Events, händelser

En händelse som triggas av exempelvis ett klick inuti en komponent behöver ibland skickas vidare till den förälder-komponenten eller sidan den befinner sig i.

För att visa detta skapar vi ett siffertangentbord i form av en komponent. När man klickar på en knapp på tangentbordet skall händelsen skickas vidare till Reactive.svelte som tar hand om händelsen och skriver ut vilken siffra som tryckts ner.

### KeyBoard.svelte

|  |
|:--:|
| [**KeyBoard.svelte v-1**](https://docs.google.com/document/d/1sgDXUIJ3_rT2KORr0VpYPHB9re25xuwRWi2g467AaOI/edit?tab=t.0#bookmark=id.xc0p68ichza6) |

För att vidarebefordra en händelse till sidan den är placerad i eller till förälder-komponenten skapar man en props med funktionens namn, **keyDown**. Vid **onclick** så refererar man till **keyDown.**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;script&gt;</p>
<p><mark>let { keyDown } = $props();</mark></p>
<p>&lt;/script&gt;</p>
<p>&lt;section&gt;</p>
<p>&lt;button type="button" value="7" <mark>onclick={keyDown}</mark>&gt;7&lt;/button&gt;</p>
<p>&lt;button type="button" value="8" onclick={keyDown}&gt;8&lt;/button&gt;</p>
<p>&lt;button type="button" value="9" onclick={keyDown}&gt;9&lt;/button&gt;</p>
<p>&lt;button type="button" value="4" onclick={keyDown}&gt;4&lt;/button&gt;</p>
<p>&lt;button type="button" value="5" onclick={keyDown}&gt;5&lt;/button&gt;</p>
<p>&lt;button type="button" value="6" onclick={keyDown}&gt;6&lt;/button&gt;</p>
<p>&lt;button type="button" value="1" onclick={keyDown}&gt;1&lt;/button&gt;</p>
<p>&lt;button type="button" value="2" onclick={keyDown}&gt;2&lt;/button&gt;</p>
<p>&lt;button type="button" value="3" onclick={keyDown}&gt;3&lt;/button&gt;</p>
<p>&lt;button type="button" value="ac" onclick={keyDown}&gt;AC&lt;/button&gt;</p>
<p>&lt;button type="button"value="0" onclick={keyDown}&gt;0&lt;/button&gt;</p>
<p>&lt;button type="button"value="c" onclick={keyDown}&gt;⇦&lt;/button&gt;</p>
<p>&lt;/section&gt;</p></td>
</tr>
</tbody>
</table>

För att lägga in ***KeyBoard.svelte*** i ***Reactive.svelte*** behöver följande göras

- Importera KeyBoard.svelte in i Reactive.svelte.

- Skapa en funktion i Reactive.svelte som skall kopplas till händelsen.

<table style="width:88%;">
<colgroup>
<col style="width: 88%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;script&gt;</p>
<p>import KeyBoard from '$lib/components/KeyBoard.svelte';</p>
<p>. . .</p>
<p>let display = $state("");</p>
<p>function keyDown(e){</p>
<p>let val = e.target.value; // Knappens value-värde</p>
<p>if(val === "ac"){</p>
<p>display = "";</p>
<p>}else if(val === "c"){</p>
<p>display = display.slice(0, -1);</p>
<p>}else if(Number(val) &gt;= 0 &amp;&amp; Number(val) &lt;10 ){</p>
<p>display += val;</p>
<p>}</p>
<p>}</p>
<p>&lt;/script&gt;</p></td>
</tr>
</tbody>
</table>

- Skapa en inmatningsruta där den nedtryckta siffra visas och

- placera ut komponenten \<KeyBoard /\> i Reactive.svelte.

<table style="width:88%;">
<colgroup>
<col style="width: 88%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;fieldset&gt;</p>
<p>&lt;legend&gt;KeyBoard&lt;/legend&gt;</p>
<p>&lt;input type="text" value={display} disabled /&gt;</p>
<p>&lt;KeyBoard {keyDown}/&gt;</p>
<p>&lt;/fieldset&gt;</p></td>
</tr>
</tbody>
</table>

3 Back-End/API med SvelteKit

Innan du fortsätter bör du påbörjat [<u>Moment 3</u>](https://docs.google.com/document/d/1pOoAiX4ILZ6Sa1gQjaO6maeEBeCVVExCXv2FhwMYKmc/edit?usp=sharing) i Webbutveckling 2 och vara klar med större delen av Webbserverprogrammeringskursen.

## Innan du börjar med denna del

Gå igenom [<u>moment 3</u>](https://docs.google.com/document/d/1FUs6-Hs8lweHVFuIe0EV8_HBCQtxDc9PhQ4BJzQO-2c/edit?usp=sharing) Webbutveckling 2 kursen.

Dettat bör du behärska

- Anonyma funktioner och arrow-funktioner

- JSON

- Rest(ful) API

- await och async

- fetch

# 3.1 Logikblock i html

|  |  |
|----|----|
| ![](../img/sveltekit/sveltekit-2.png) | [<u>SvelteKits logiska kodblock i html</u>](https://youtu.be/e4v14s8loEs) |

I SvelteKit kan man skriva kod-block direkt i html-koden för att dynamiskt rendera html-element. I SvelteKit finns följande kod-block

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>{#if … } … {:else} … {/if}</p>
<p>{#each … as … } … {/each}</p>
<p>{#await … then … } … {/await} eller {#await …} … {:then … } … {/await}</p>
<p>{#key … } … {/key}</p></td>
</tr>
</tbody>
</table>

**Exempel**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;script&gt;</p>
<p>const students = ['Henrik', 'Jennifer', 'Elisabeth', 'Karl'];</p>
<p>let isClicked = $state(false);</p>
<p>let count = $state(0);</p>
<p>&lt;/script&gt;</p>
<p>&lt;ul&gt;</p>
<p>{#each students as student}</p>
<p>&lt;li&gt;{student}&lt;/li&gt;</p>
<p>{/each}</p>
<p>&lt;/ul&gt;</p>
<p>{#if isClicked}</p>
<p>&lt;p&gt;KNAPPEN ÄR KLICKAD, värde = {isClicked}&lt;/p&gt;</p>
<p>{:else}</p>
<p>&lt;p&gt;Knappen ej klickad&lt;/p&gt;</p>
<p>{/if}</p>
<p>{#key count} // Körs när variabeln, count, ändras</p>
<p>&lt;p&gt;KNAPPEN ÄR KLICKAD, Antal ggr = {count}&lt;/p&gt;</p>
<p>{/key}</p>
<p>&lt;button type="button" onclick={()=&gt;{</p>
<p>isClicked = true;</p>
<p>count++;</p>
<p>}}&gt;Knapp&lt;/button&gt;</p></td>
</tr>
</tbody>
</table>

**Testa koden i sveltekit på en testsida!**

# 3.2 SvelteKit-projekt med data från externa API:n 

|  |  |
|----|----|
| ![](../img/sveltekit/sveltekit-2.png) | [<u>Introduktion till projektet med strukturen i SvelteKit och API:et</u>](https://youtu.be/f7RV8nBOGi0) |

Vi utgår från 2 API:er som bygger på exempeldatabasen world som vi arbetat med i Webbserverprogrammeringskursen och ett API för att hämta flaggorna. Tänk på att datan från API:na inte är aktuell. Vissa länder i world-database existerar inte ens längre.

Webbplatsen skall visa upp data om olika länder. I första hand länder i Europa. Ni kan själva utvidga med mer data och flera sidor för olika kontinenter.

![](../img/sveltekit/sveltekit-18.png)

## Projektstruktur

<table style="width:96%;">
<colgroup>
<col style="width: 48%" />
<col style="width: 47%" />
</colgroup>
<tbody>
<tr>
<td><p>Skapa ett nytt projekt med samma struktur så blir det enklare att följa utvecklingen av projektet. Länkarna nedan går till delar av koden eller i vissa fall fullständig kod.</p>
<table style="width:46%;">
<colgroup>
<col style="width: 46%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: center;"><a href="https://docs.google.com/document/d/1YLDmLfbW8HZDulj5o8unlDOidjpVpBXg2j_VTfBuyx0/edit#bookmark=id.dgjxc2qbxv2t"><strong>Header.svelte</strong></a></td>
</tr>
</tbody>
</table>
<table style="width:46%;">
<colgroup>
<col style="width: 46%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: center;"><a href="https://docs.google.com/document/d/1sgDXUIJ3_rT2KORr0VpYPHB9re25xuwRWi2g467AaOI/edit?tab=t.0#bookmark=id.jvkjonamlfer"><strong>Country.svelte</strong></a></td>
</tr>
</tbody>
</table>
<table style="width:46%;">
<colgroup>
<col style="width: 46%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: center;"><a href="https://docs.google.com/document/d/1YLDmLfbW8HZDulj5o8unlDOidjpVpBXg2j_VTfBuyx0/edit#bookmark=id.ywii8m1u5pqs"><strong>global.scss</strong></a></td>
</tr>
</tbody>
</table>
<table style="width:46%;">
<colgroup>
<col style="width: 46%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: center;"><a href="https://docs.google.com/document/d/1sgDXUIJ3_rT2KORr0VpYPHB9re25xuwRWi2g467AaOI/edit?tab=t.0#bookmark=id.upx3o6mqzj"><strong>+layout.svelte</strong></a></td>
</tr>
</tbody>
</table>
<table style="width:46%;">
<colgroup>
<col style="width: 46%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: center;"><a href="https://docs.google.com/document/d/1sgDXUIJ3_rT2KORr0VpYPHB9re25xuwRWi2g467AaOI/edit?tab=t.0#bookmark=id.g5g4zmlm17rs"><strong>+page.svelte (i root)</strong></a></td>
</tr>
</tbody>
</table>
<table style="width:46%;">
<colgroup>
<col style="width: 46%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: center;"><a href="https://docs.google.com/document/d/1sgDXUIJ3_rT2KORr0VpYPHB9re25xuwRWi2g467AaOI/edit?tab=t.0#bookmark=id.er4a30ro7ii5"><strong>+page.svelte (i africa)</strong></a></td>
</tr>
</tbody>
</table>
<table style="width:46%;">
<colgroup>
<col style="width: 46%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: center;"><a href="https://docs.google.com/document/d/1sgDXUIJ3_rT2KORr0VpYPHB9re25xuwRWi2g467AaOI/edit?tab=t.0#bookmark=id.eltpr3wopg9q"><strong>+page.server.js (i africa)</strong></a></td>
</tr>
</tbody>
</table></td>
<td><p><img src="../img/sveltekit/sveltekit-19.png" /></p></td>
</tr>
</tbody>
</table>

## API:et world

### Endpoint - Länder

Returnerar alla länder i en specifik kontinent. Nycklarna är identiska med fältnamnen i tabellen country. Default är Europe.

|  |
|:---|
| [<u>https://data.egyweb.se/api/world/getcountries.php</u>](https://data.egyweb.se/api/world/getcountries.php) |

Returnerar alla länder i Europa (default).

**Exempel på API-anrop**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><a href="https://data.egyweb.se/api/world/getcountries.php?continent=asia"><u>https://data.egyweb.se/api/world/getcountries.php?continent=asia</u></a></p>
<p><a href="https://data.egyweb.se/api/world/getcountries.php?continent=africa"><u>https://data.egyweb.se/api/world/getcountries.php?continent=africa</u></a></p>
<p><a href="https://data.egyweb.se/api/world/getcountries.php?continent=North%20america"><u>https://data.egyweb.se/api/world/getcountries.php?continent=north america</u></a></p>
<p>...</p></td>
</tr>
</tbody>
</table>

Returnerar alla länder från en specifik kontinent.

### Endpoint - Städer

Returnerar alla städer i ett specifikt land som ett json-objekt. Använd nyckeln ***code*** med landskoden enligt nedan när API:et anropas.

**Exempel på API-anrop**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><a href="https://data.egyweb.se/api/world/getcities.php?code=swe"><u>https://data.egyweb.se/api/world/getcities.php?code=SWE</u></a></p>
<p><a href="https://data.egyweb.se/api/world/getcities.php?code=FIN"><u>https://data.egyweb.se/api/world/getcities.php?code=FIN</u></a></p>
<p><a href="https://data.egyweb.se/api/world/getcities.php?code=USA"><u>https://data.egyweb.se/api/world/getcities.php?code=USA</u></a></p>
<p>...</p></td>
</tr>
</tbody>
</table>

**JSON-formatet på resultatet med code=swe**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>{</p>
<p>"country": "Sweden",</p>
<p>"list": [</p>
<p>{</p>
<p>"ID": "3048",</p>
<p>"Name": "Stockholm",</p>
<p>"CountryCode": "SWE",</p>
<p>"District": "Lisboa",</p>
<p>"Population": "750348"</p>
<p>},</p>
<p>{</p>
<p>"ID": "3049",</p>
<p>"Name": "Gothenburg [Göteborg]",</p>
<p>"CountryCode": "SWE",</p>
<p>"District": "West Götanmaan län",</p>
<p>"Population": "466990"</p>
<p>},</p>
<p>. . .</p>
<p>]</p>
<p>}</p></td>
</tr>
</tbody>
</table>

### Flaggor

Bilderna med flaggor hämtas från [<u>https://data.egyweb.se/graphics/flaggor/.</u>](https://data.egyweb.se/graphics/flaggor/)

Packa upp och kopiera/flytta katalogen **flags** till i katalogen **static** i SvelteKit-projektet.

## Film som beskriver hela projektet

|  |  |
|----|----|
| ![](../img/sveltekit/sveltekit-2.png) | [<u>Genomgång av projektet</u>](https://youtu.be/75tENV0764I) |

## Komponent för ett enskilt land, Country.svelte

Country.svelte skall rendera data för ett specifikt land. Komponenten är tänkt att se ut som nedan. [<u>Fullständig kod till Country.svelte</u>](https://docs.google.com/document/d/1YLDmLfbW8HZDulj5o8unlDOidjpVpBXg2j_VTfBuyx0/edit#bookmark=id.jvkjonamlfer).

![](../img/sveltekit/sveltekit-20.png)

### Komponentens JavaScript

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;script&gt;</p>
<p>let { countryData } = $props();</p>
<p>const flagURL = "/flags/" + countryData.Code2.toLowerCase() +".webp";</p>
<p>&lt;/script&gt;</p></td>
</tr>
</tbody>
</table>

#### Variabeln ***flagURL***

URL:n till flaggan tilldelas img-elementets attribut ***src***.

|                                                  |
|--------------------------------------------------|
| \<img src={flagURL} alt="flagga" height="70" /\> |

#### Variabeln ***countryData***

Tar emot data "utifrån". När komponenten implementeras på en sida skickas datan till komponenten enligt nedan

|                                     |
|-------------------------------------|
| \<Country countryData={country} /\> |

där {***country}*** skall innehåller data i formatet (för sverige)

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>{</p>
<p>"Code": "SWE",</p>
<p>"Name": "Sweden",</p>
<p>"Continent": "Europe",</p>
<p>"Region": "Nordic Countries",</p>
<p>"SurfaceArea": "449964.00",</p>
<p>"IndepYear": "836",</p>
<p>"Population": "8861400",</p>
<p>"LifeExpectancy": "79.6",</p>
<p>"GNP": "226492.00",</p>
<p>"GNPOld": "227757.00",</p>
<p>"LocalName": "Sverige",</p>
<p>"GovernmentForm": "Constitutional Monarchy",</p>
<p>"HeadOfState": "Carl XVI Gustaf",</p>
<p>"Capital": "Stockholm",</p>
<p>"Code2": "SE"</p>
<p>}</p></td>
</tr>
</tbody>
</table>

### Komponentens html

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;section&gt;</p>
<p>&lt;h1&gt;{countryData.Name}&lt;/h1&gt;</p>
<p>&lt;figure&gt;</p>
<p>&lt;img src={flagURL} alt="flagga" height="70" /&gt;</p>
<p>&lt;figcaption&gt;Flagga {countryData.Name}&lt;/figcaption&gt;</p>
<p>&lt;/figure&gt;</p>
<p>&lt;table&gt;</p>
<p>&lt;tbody&gt;</p>
<p>&lt;tr&gt;</p>
<p>&lt;th&gt;Namn (lokalt)&lt;/th&gt;</p>
<p>&lt;td&gt;{countryData.LocalName}&lt;/td&gt;</p>
<p>&lt;/tr&gt;</p>
<p>&lt;tr&gt;</p>
<p>&lt;th&gt;Landskod&lt;/th&gt;</p>
<p>&lt;td&gt;{countryData.Code}&lt;/td&gt;</p>
<p>&lt;/tr&gt;</p>
<p>&lt;tr&gt;</p>
<p>&lt;th&gt;Folkmängd&lt;/th&gt;</p>
<p>&lt;td&gt;{countryData.Population}&lt;/td&gt;</p>
<p>&lt;/tr&gt;</p>
<p>&lt;tr&gt;</p>
<p>&lt;th&gt;Yta&lt;/th&gt;</p>
<p>&lt;td&gt;{countryData.SurfaceArea}&lt;/td&gt;</p>
<p>&lt;/tr&gt;</p>
<p>&lt;/tbody&gt;</p>
<p>&lt;/table&gt;</p>
<p>&lt;/section&gt;</p></td>
</tr>
</tbody>
</table>

Här "injiceras" datan med variabeln ***countryData***.

## Sidan +page.svelte version 1 (#await)

Jag kommer visa tre olika varianter av hur man kan skapa sidan. Skillnaden ligger i hur man hämtar datan och hur det asynkrona funktionsanropet hanteras.

### Sidans JavaScript 

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;script&gt;</p>
<p>import Country from "$lib/components/Country.svelte";</p>
<p>async function getCountries() {</p>
<p>const url = "https://data.egyweb.se/api/world/getcountries.php";</p>
<p>const response = await fetch(url);</p>
<p>return response.json();</p>
<p>}</p>
<p>&lt;/script&gt;</p></td>
</tr>
</tbody>
</table>

### Sidans html med logikblock

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;svelte:head&gt;</p>
<p>&lt;title&gt;Länder i Europa&lt;/title&gt;</p>
<p>&lt;/svelte:head&gt;</p>
<p>&lt;h1&gt;Länder i Europa&lt;/h1&gt;</p>
<p>&lt;section&gt;</p>
<p>{#await getCountries() then countryList}</p>
<p>{#each countryList as country}</p>
<p>&lt;Country countryData={country} /&gt;</p>
<p>{/each}</p>
<p>{:catch error}</p>
<p>&lt;p class="error"&gt;Fel: {error.message}&lt;/p&gt;</p>
<p>{/await}</p>
<p>&lt;/section&gt;</p></td>
</tr>
</tbody>
</table>

#### Blocket {#await getCountries() then countryList}

Väntar på funktionens returvärde och lagrar det i **countryList**

#### Blocket {#each countryList as data}

SvelteKits egna foreach-block. Variabeln ***countryList*** refererar till API-datan i form av en array med json-objekt.

Under iterationerna hamnar varje enskilt objekt, land, från countryList-arrayen i variabeln ***country***.

Inuti blocket skapas en Country-komponent som får landspecifik data via variabeln ***data*** vid varje enskild iteration.

## Sidan +page.svelte version 2 

### Sidans JavaScript 

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;script&gt;</p>
<p>import Country from "$lib/components/Country.svelte";</p>
<p>async function getCountries() {</p>
<p>const url = "https://data.egyweb.se/api/world/getcountries.php";</p>
<p>const response = await fetch(url);</p>
<p>return response.json();</p>
<p>}</p>
<p>let countries = $state(getCountries());</p>
<p>&lt;/script&gt;</p></td>
</tr>
</tbody>
</table>

### Sidans html med await-block

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;svelte:head&gt;</p>
<p>&lt;title&gt;Länder i Europa&lt;/title&gt;</p>
<p>&lt;/svelte:head&gt;</p>
<p>&lt;h1&gt;Länder i Europa&lt;/h1&gt;</p>
<p>&lt;section&gt;</p>
<p>{#await countries then countryList}</p>
<p>{#each countryList as country}</p>
<p>&lt;Country countryData={country} /&gt;</p>
<p>{/each}</p>
<p>{:catch error}</p>
<p>&lt;p class="error"&gt;Fel: {error.message}&lt;/p&gt;</p>
<p>{/await}</p>
<p>&lt;/section&gt;</p>
<p>&lt;button type="button" onclick={() =&gt; countries = getCountries()}&gt;Reload&lt;/button&gt;</p></td>
</tr>
</tbody>
</table>

Blocket använder variabeln **countries** som refererar till funktionen ***getCountries()*** i script-delen. Kodblocket-await inväntar resultatet som lagras i ***countryList***. Därefter körs koden inuti kodblocket ***each***.

Knappen "Reload" gör att variabeln **countries** uppdaterar sitt innehåll var på kodblocket renderar om innehållet.

Det går även att i await-blocket lägga till element som laddas in under tiden som datan hämtas. Detta kan då se ut som nedan.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>{#await countries}</p>
<p>&lt;p&gt;Laddar från server...&lt;/p&gt;</p>
<p>{:then countryList}</p>
<p>{#each countryList as country}</p>
<p>&lt;Country countryData={country} /&gt;</p>
<p>{/each}</p>
<p>{:catch error}</p>
<p>&lt;p class="error"&gt;Fel: {error.message}&lt;/p&gt;</p>
<p>{/await}</p></td>
</tr>
</tbody>
</table>

### Med onMount()

Tyvärr så dyker nu en varning upp i terminalen, "*Avoid calling \`fetch\` eagerly during server side rendering — put your \`fetch\` calls inside \`onMount\` or a \`load\` function instead*".

Detta beror på att sidan anropar API:et två gånger. Först på servern som renderar sidan innan den levereras till klienten. Därefter när klienten läst in sidan. Onödigt.

För att lösa detta kan man importera funktionen **onMount** som tar emot (som parameter) en funktion som körs när sidan laddats in av kllienten/webbläsaren. Här kan man se till att anropa api:et så sker det enbart från klienten.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;script&gt;</p>
<p>import Country from "$lib/components/Country.svelte";</p>
<p>async function getCountries() {</p>
<p>const url = "https://data.egyweb.se/api/world/getcountries.php";</p>
<p>const response = await fetch(url);</p>
<p>return response.json();</p>
<p>}</p>
<p>let countries = $state([]);</p>
<p>onMount(() =&gt; countries = getCountries())</p>
<p>&lt;/script&gt;</p></td>
</tr>
</tbody>
</table>

Nästa avsnitt visar hur man laddar in enbart från servern.

## Sidan +page.svelte version 3 (load-funktionen)

Detta är troligen den mest lämpade tekniken i vårt fall. Till sidor i SvelteKit kan man skapa en separat JavaScript-fil som kopplas till sidan. Namnet på sidorna skall vara ***+page.js*** eller ***+page.server.js***. Fördelen med ***+page.server.js*** är att koden körs på servern, vilket är bra om man t.ex. använder API-nycklar som man vill hålla hemliga. Sidan skall placeras i samma katalog/route som den sida den tillhör.

Se till att katalogen ***africa*** med filerna ***+page.svelte*** och ***+page.server.js*** har skapats.

### JavaScript-filen +page.server.js

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>export async function load() {</p>
<p>const url = "https://data.egyweb.se/api/world/getcountries.php?continent=africa";</p>
<p>const response = await fetch(url);</p>
<p>const list = await response.json();</p>
<p>return { list };</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Funktionen ***load()*** är fördefinierad i SvelteKit och används för att hämta och returnera data till sidan, +page.svelte. Funktionen måste returnera ett json-objekt. Koden är i load() fungerar som i tidigare exempel, hämtar data från ett API med fetch och returnerar datan. Viktigt att tänka på att denna kod körs på servern. När sidan anropas(/africa) körs denna kod och levererar resultatet till en variabel i +page.svelte, se nedan.

### Sidan +page.svelte 

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;script&gt;</p>
<p>import Country from "$lib/components/Country.svelte";</p>
<p>let { data } = $props();</p>
<p>&lt;/script&gt;</p>
<p>&lt;svelte:head&gt;</p>
<p>&lt;title&gt;Länder i Afrika&lt;/title&gt;</p>
<p>&lt;/svelte:head&gt;</p>
<p>&lt;h1&gt;Länder i Afrika&lt;/h1&gt;</p>
<p>&lt;section&gt;</p>
<p>{#each data.list as country}</p>
<p>&lt;Country countryData={country} /&gt;</p>
<p>{/each}</p>
<p>&lt;/section&gt;</p></td>
</tr>
</tbody>
</table>

Deklarationen **let { data } = \$props()** är viktig då det är hit resultatet från load-funktionen levererar sitt resultat. Variabeln ***måste*** heta ***data***.

I kod-blocket ***each*** måste vi skriva ***data.list*** då load-funktionen levererar ett json-objekt med nyckeln ***list***. Vi behöver inget await-block då datan redan är laddad.

Först körs ***+page.server.js*** på servern. Resultatet, ***list,*** laddas till variabeln ***data*** i ***+page.svelte***. Därefter skickas koden till klienten och sidan byggs upp.

![](../img/sveltekit/sveltekit-21.png)

# 3.3 Route-parametrar

|  |  |
|----|----|
| ![](../img/sveltekit/sveltekit-2.png) | [<u>Route-parametrar</u>](https://youtu.be/8og3HZtC768) |

I detta avsnitt fortsätter vi med world-projektet. Vi ska skapa en sida som kan rendera ett specifikt lands städer. För att klara detta behöver sidan ta emot en parameter med landskoden, exempelvis SWE.

### Parametrar i sökvägen

Tidigare har vi skickat parameter-data vi url:n enligt nedan.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>http://127.0.0.1:5173/cities<strong>?code=swe</strong></p>
<p>http://127.0.0.1/movies<strong>?year=2017&amp;genre=action</strong></p></td>
</tr>
</tbody>
</table>

Allt vanligare är det att skicka datan som en sökväg, s.k. route-parametrar, vilket vi kommer göra i fortsättningen.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>http://127.0.0.1:5173/cities<strong>/swe</strong></p>
<p>http://127.0.0.1/movies<strong>/2017/action</strong></p></td>
</tr>
</tbody>
</table>

### Sida som tar emot route-parametrar![](../img/sveltekit/sveltekit-22.png)

Skapa en katalog som heter ***cities*** och i till den underkatalogen ***\[code\]*** som bilden visar.

I katalogen ***\[code\]*** skapar du ***+page.svelte*** och ***+page.server.js.***

Det som sker är att vi nu kan ta emot en parameter via sökvägen. Parameterns index/nyckel/namn blir i detta fall ***code***. Detta då vi sidorna ligger i katalogen ***\[code\]***.

Självklart kan man ta emot fler parametrar genom att skapa fler underkataloger. Exempelvis kan man med två parametrar, year och genre, skapa sökvägen ***/movies/\[year\]/\[genre\]***.

Om vi vill läsa in parametervärdet i ***+page.svelte*** skriver man

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;script&gt;</p>
<p>import { page } from '$app/state;</p>
<p>let { data } = $props();</p>
<p>&lt;/script&gt;</p>
<p>&lt;h1&gt;{page.params.code}&lt;/h1&gt;</p></td>
</tr>
</tbody>
</table>

där parametervärdet lagras i ***page.params.code***. Här måste man importera ***page*** från ***\$app/state***. Parametervärdet kan nu användas för att skickas till vårt [<u>API för städer</u>](#endpoint---städer) som tidigare beskrivits (följ länken).

Om du istället vill läsa in parametervärdet i **+page.server.js** använder man den fördefinierade funktionen ***load***.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>export async function load({params}) {</p>
<p>let code = params.code;</p>
<p>...</p>
<p>return {...};</p>
<p>}</p></td>
</tr>
</tbody>
</table>

där parameter värdet lagras i ***params.code***, Här måste man i load-funktionen ta emot **{params}** som parameter till funktionen, export async function load({**<u>params</u>**}).

Koden är ofullständig och kan i nuläget inte köras. Ni kommer få i **uppgift** att skriva klart sidan så att den kan rendera städer för ett specifikt land. Detta med eller utan ***+page.svelte.js***. I uppgiften ingår att skapa länkar från sidan som renderar länder så att ett specifikt lands alla städer kan visas.

\
3.4 Formulär med fetch
======================

|  |  |
|----|----|
| ![](../img/sveltekit/sveltekit-2.png) | [<u>Formulär med fetch</u>](https://youtu.be/i8UChL5A-u0) |

För att skicka data med metoden post till ett API, så skall metoden och formulär-datan anges i en parameter i form av ett objekt, till fetch().

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>const response = await fetch(url, {</p>
<p>method: "post",<br />
body: data <em>//</em> formulär-datan</p>
<p>});</p></td>
</tr>
</tbody>
</table>

Datan från formuläret lagras i en instans av JavaScripts FormData-klass.

|                              |
|------------------------------|
| const data = new FormData(); |

Exemplet nedan visar hur det fungerar. Sidan (eller komponenten) anropar ett api som endast returnerar ***{"success": false}*** eller ***{"success": true}***. Nycklarna som API:et tar emot och bearbetar är ***user*** och ***pwd***. Om user = admin och pwd = 12345 så blir resultatet true.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;script&gt;</p>
<p>let check = $state();</p>
<p>async function auth(e){</p>
<p>e.preventDefault();</p>
<p>const data = new FormData(e.target);</p>
<p>const url = "https://data.egyweb.se/api/auth.php";</p>
<p>const response = await fetch(url, {</p>
<p>method: "post",</p>
<p>body: data</p>
<p>});</p>
<p>check = await response.json();</p>
<p>}</p>
<p>&lt;/script&gt;</p>
<p>&lt;form method="post" onsubmit = {auth}&gt;</p>
<p>&lt;label for="user"&gt;Användarnamn&lt;/label&gt;</p>
<p>&lt;input type="text" name="user"&gt;&lt;br&gt;</p>
<p>&lt;label for="pwd"&gt;Lösenord&lt;/label&gt;</p>
<p>&lt;input type="password" name="pwd"&gt;&lt;br&gt;</p>
<p>&lt;input type="submit" value="Check"&gt;</p>
<p>&lt;/form&gt;</p>
<p>&lt;p&gt;Du är {check?.success ? "" : "inte"} inloggad&lt;/p&gt;</p></td>
</tr>
</tbody>
</table>

# 3.5 SvelteKit med egna/interna API:er

|  |  |
|----|----|
| ![](../img/sveltekit/sveltekit-2.png) | [<u>Dockermiljö för SvelteKit och PHP</u>](https://youtu.be/5LxAILvKqpw) |

Nu kopplar vi ihop kursen med Webbserverprogrammering 1 där vi i momentet 6 skapade egna REST API:er som returnerade våra resultat i json-formatet. För att klara detta behöver vi använda en docker-miljö som har stöd för PHP och Node. Node behövs för att driva SvelteKit.

Hämta docker-miljön från [<u>https://github.com/ByHe/docker-lemp-sveltekit</u>](https://github.com/ByHe/docker-lemp-sveltekit) för senaste versionen. Alternativt, ***docker-lemp-sveltekit.tar.gz***, från [<u>https://data.egyweb.se/docker/</u>](https://data.egyweb.se/docker/) och packa upp för att skapa ett nytt projekt. Läs noga ***readme.md***!![](../img/sveltekit/sveltekit-23.png)

Det som skiljer sig från vår tidigare docker-miljö är att det nu även finns en katalog med namnet ***sveltekit***.

Det kan vara bra att öppna två terminaler, i den ena terminalen går du in i katalogen ***sveltekit*** och skapar ditt SvelteKit-projekt. I den andra terminalen, som befinner sig i rotkatalogen, startar och stoppar du docker-containrarna.

För att logga felmeddelanden från sveltekit-containern skriver du i dess terminal

|                                                |
|------------------------------------------------|
| **\$** docker logs -f \<NAMNET PÅ CONTAINERN\> |

Namnet på containern hittar du i terminalen som startade docker-miljön.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>⠿ Network sveltekit-php_default Created 0.1s</p>
<p>⠿ Container mariadb Started 1.3s</p>
<p>⠿ Container <mark><u>node</u></mark> Started 1.6s</p>
<p>⠿ Container php Started 1.5s</p>
<p>⠿ Container pma Started 2.1s</p>
<p>⠿ Container nginx Started 2.2s</p></td>
</tr>
</tbody>
</table>

I mitt fall blir det

|                            |
|----------------------------|
| **\$** docker logs -f node |

I katalogen /www/public/api placerar du lämpligen dina egna api:n skrivna i php.

### Hämta data med fetch i +page.svelte

För att anropa ett api med fetch räcker det att ange den lokala sökvägen. Nedan exempel på ett api med namnet ***getdata.php***.

|                                                   |
|---------------------------------------------------|
| const response = await fetch('/api/getdata.php'); |

***I övrigt fungerar arbetet med API:er på samma sätt som tidigare.***

Hämta de API:er ni gjorde i Webbserverprogrammeringskursen, moment 6. Glöm inte att exportera/importera de databaser ni behöver.

### Hämta data med fetch i +page.server.js

Detta blir lite knepigare, SvelteKit körs nämligen i en egen "container" (node) inuti docker-miljön. Anropet av API:et sker inuti denna container medan api:et ligger i en annan container (nginx). Därav måste anropet av det egna interna API:er ske enligt nedan.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>export async function load({ fetch }){</p>
<p>const response = await fetch('http://nginx/api/getdata.php');</p>
<p>const list = await response.json();</p>
<p>return { list }; // {list} om en array annars utan klamrar</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Detta beror på att alla våra API:er ligger i "containern" med det interna DNS-namnet "nginx".

### Cookies och sessioner

I vår PHP back-end kommer i slutprojektet använda sessionsvariabler för att autentisera användare. Dessa utnyttjar cookies för att skicka sessionsid:et till klienten.

Om man utnyttjar SvelteKits server-sidor, som +page.server.js, kan det bli problem med cookies. Problemet uppstår då cookien ska skickas mellan SvelteKits back-end och vår andra backend, vårt php-api. En cookie som skapas i vårt PHP back-end vidareförmedlas inte av SvelteKit:s server-funktioner, som load(), till vår front-end. Detta går att åtgärda med en rad olika metoder, men vi väljer att istället **inte** använda SvelteKits server-sidor och funktioner. Vi använder i detta fall enbart SvelteKit som ett frontend-verktyg.

SvelteKit är ett s.k. "fullstack-ramverk"; både front-end och back-end kodas i SvelteKit. För den som vill fördjupa sig i detta kan fortsätta läsa nästa avsnitt som ligger utanför det tänkta kursinnehållet. Det går även bra att fördjupa sig i fullstackutveckling med SveltKit och koppla det till Webbserverkursen

![](../img/sveltekit/sveltekit-21.png)

4 Fullstack med SvelteKit
