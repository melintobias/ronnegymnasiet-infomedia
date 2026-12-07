---
titel: "Miniprojekt 1: Front-end-ramverk och SCSS"
kurs: webbutveckling-2
moment: 02-sveltekit
typ: uppgift
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [sveltekit, scss, komponenter, git, miniprojekt]
---

# Miniprojekt 1: Front-end-ramverk och SCSS

_Webbutveckling 2 · Moment 2 · SvelteKit · Uppgift · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

## Uppgift

Gör om ditt sista projekt från Webbutveckling 1 till ett SvelteKit-projekt, eller ett projekt i ett annat front-end-ramverk. De flesta valde miniräknaren som slutprojekt. Miniräknaren behöver **inte** göras om till en mobilapp.

- Dela upp koden i lämpliga **komponenter**, till exempel med tangentbordet separerat från displayen.
- Använd **SvelteKit-specifik JavaScript**, till exempel reaktiva variabler, props och händelser. Om du bara kopierar in den gamla JavaScript-koden blir lösningen mindre effektiv och utnyttjar inte det SvelteKit kan.
- Skriv CSS-koden som **SCSS**.
- Använd **Git** med ett fjärrepo på **Gitea** eller **GitHub**. Se till att läraren kan se koden.

Tangentbordet i [teorin om SvelteKit](sveltekit.md#händelser), avsnitt 2.7, visar hur en komponent skickar knapptryckningar vidare till föräldern.

## Centralt innehåll

Uppgiften behandlar följande delar av det centrala innehållet i Webbutveckling 2:[^kursplan]

- Ramverk eller klassbibliotek inom design eller skriptspråk.
- Språk med stöd för variabler för att förenkla CSS-generering.
- Skriptspråk för webbutveckling på klientsidan och dokumentobjektsmodell.
- Utvecklingsprocessen för ett webbtekniskt projekt med målsättningar, planering, specifikation av struktur och design, kodning, optimering, testning, dokumentation och uppföljning.
- Riktlinjer för god praxis inom webbutveckling.
- Fördjupning i märkspråk där det huvudsakliga innehållet är standarderna för HTML och CSS med särskilt fokus på responsiv design.
- Uppnående av interoperabilitet genom att följa standarder och testa på olika plattformar.
- Applikationer som fungerar oberoende av vald plattform och hur tillgänglighet uppnås även för användare med funktionsnedsättning.

## Kunskapskrav

Kunskapskraven för kursen finns i dokumentet [Kunskapskrav för kursen](https://docs.google.com/document/d/1FB0uuxoBtRWVdWQrlGW7H2Tkj6VDEsxjRQA_2dH_jbU/edit?usp=sharing).

## Läs mer

### Filmer

- [Snabbguide](https://youtu.be/6uW4EicvPnA): Genomgång av stegen för att starta ett nytt SvelteKit-projekt.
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
- [Snabbguide till SvelteKit](snabbguide.md): Kortfattad sammanfattning av hur du startar ett nytt SvelteKit-projekt.

### Kod och filer

- [app-1](kod/app-1/): Den färdiga webbapplikationen med alla exempel från kapitel 2 i teorin, bland annat tangentbordet.

### Externa resurser

- [Svelte-handledningen](https://svelte.dev/tutorial/svelte/welcome-to-svelte): Officiell interaktiv handledning i Svelte och SvelteKit.
- [SvelteKits dokumentation](https://svelte.dev/docs/kit/introduction): Officiell dokumentation för SvelteKit.

[^kursplan]: Skolverket, [SKOLFS 2017:51](https://skolfs.skolverket.se/api/document/GRUNDFORFATTNING/2017:51/pdf), ämnesplan för webbutveckling, kursen Webbutveckling 2 (WEUWEB02). Kursplanen gäller elever som började gymnasiet före den 1 juli 2025. Elever som började senare läser i stället ämnesnivåer och bedöms mot betygskriterier enligt [SKOLFS 2024:263](https://skolfs.skolverket.se/api/document/GRUNDFORFATTNING/2024:263/pdf).
