---
titel: "Miniprojekt 1: Front-end-ramverk och modern CSS"
kurs: webbutveckling-2
moment: 02-sveltekit
typ: uppgift
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: original
taggar: [sveltekit, css, komponenter, git, miniprojekt]
licens: CC-BY-NC-SA-4.0
---

# Miniprojekt 1: Front-end-ramverk och modern CSS

_Webbutveckling 2 · Moment 2 · SvelteKit · Uppgift · [Henrik Bygren](https://github.com/ByHe) och [Tobias Melin](https://github.com/melintobias)_

Uppgifter märkta **C-nivå** eller **A-nivå** ger möjlighet att visa kunnande på motsvarande betygsnivå.

## Uppgift

Gör om ditt sista projekt från Webbutveckling 1 till ett SvelteKit-projekt, eller ett projekt i ett annat front-end-ramverk. De flesta valde miniräknaren som slutprojekt. Miniräknaren behöver **inte** göras om till en mobilapp.

- Dela upp koden i lämpliga **komponenter**, till exempel med tangentbordet separerat från displayen.
- Använd **SvelteKit-specifik JavaScript**, till exempel reaktiva variabler, props och händelser. Om du bara kopierar in den gamla JavaScript-koden blir lösningen mindre effektiv och utnyttjar inte det SvelteKit kan.
- Skriv stilmallarna med **CSS-variabler** och **nästlade regler**, som i [genomgången av modern CSS](../01-modern-css/modern-css.md).
- Använd **Git** med ett fjärr-repo på **Gitea** eller **GitHub**. Se till att läraren kan se koden.

Tangentbordet i [teorin om SvelteKit](sveltekit.md#händelser), avsnitt 2.7, visar hur en komponent skickar knapptryckningar vidare till föräldern.

Motivera två val kort i projektets `README.md`:

- **Plattform.** Vilken [typ av webbapplikation](sveltekit.md#webben-som-plattform) är din lösning, och varför passar den syftet bättre än ett vanligt program? Använd minst tre av begreppen i avsnittet.
- **Gestaltning.** Vilket färgschema, vilka typsnitt och vilken layout har du valt, och hur hjälper de användaren? Utgå från [genomgången av gestaltning](../01-modern-css/gestaltning.md).

## Planera och utvärdera

1. Skriv en projektplan före kodningen enligt [mallen](projektplan-och-utvardering.md#mall-för-projektplanen). Formulera minst sex krav, varav minst ett gäller tillgänglighet. Stäm av planen med läraren.
2. Följ upp tidsplanen efter varje delmål.
3. Skriv en utvärdering av resultatet och processen på ungefär en halv sida när projektet är klart.

**C-nivå.** Styrk omdömena i utvärderingen med testprotokollet och historiken i Git. Förklara varför något tog längre tid än du trodde.

**A-nivå.** Väg för- och nackdelar med dina viktigaste val mot varandra. Beskriv minst ett alternativ som du valde bort och vad det hade inneburit för användaren.

## Testa och granska

1. Skriv minst sex [testfall](kvalitetssakring.md#från-krav-till-testfall) med förväntat resultat: normalfall, gränsfall och felfall. Använd [testprotokollet](kvalitetssakring.md#testprotokoll), rätta felen och testa om.
2. [Validera](kvalitetssakring.md#validera-koden) den renderade HTML-koden och stilmallarna. Projektet ska inte ge några varningar i Svelte.
3. Testa i två webbläsare med [olika motorer](kvalitetssakring.md#webbläsarmotorer) och på en mobil.
4. Granska tillgängligheten i [fyra steg](tillganglighet.md#granska-i-fyra-steg). Lösningen ska gå att använda med enbart tangentbord.

**C-nivå.** Låt någon annan använda lösningen. Rätta minst en brist som personen hittar och visa skillnaden före och efter.

**A-nivå.** Mät prestanda och tillgänglighet med Lighthouse på den byggda versionen. Förbättra något, mät igen och förklara resultatet. Beskriv även en brist som det automatiska verktyget inte hittade.

## Lämna in

Lämna in följande enligt lärarens instruktioner:

- länken till repot med kod, projektplan och `README.md`,
- testprotokollet och granskningen av tillgängligheten,
- utvärderingen.

## Centralt innehåll

Uppgiften behandlar följande delar av det centrala innehållet i Webbutveckling nivå 2 (WEBB2000X):[^amnesplan]

- Användning av ramverk eller klassbibliotek inom design eller skriptspråk.
- Användning av verktyg och metoder för att effektivisera kodskapande, till exempel variabler för att förenkla CSS-kod.
- Skriptspråk för webbutveckling på klientsidan och dokumentobjektsmodellen.
- Utvecklingsprocessen för ett webbprojekt med målsättning, planering och specifikation av struktur och design. Kodning, optimering, testning, dokumentation och uppföljning.
- Riktlinjer för god praxis och tillgänglighet inom webbutveckling.
- Fördjupning i märkspråk där det huvudsakliga innehållet är standarderna för HTML (hypertext markup language) och CSS (cascading style sheets) med fokus på responsiv design.
- Hur interoperabilitet genom standarder och testning på olika plattformar kan uppnås.
- Hantering och anpassning av kod, bilder och media för att uppnå tillgänglighet.
- Kvalitetssäkring av webblösningars funktion och validering av koders kvalitet.
- Typsnitt, färgscheman och principer för layout av gränssnitt samt bakomliggande teorier.
- Webben som plattform för applikationer av olika slag.
- Terminologi inom området webbutveckling.

## Betygskriterier

Kriterierna finns under rubriken `Betygskriterier` i 🌐 [Skolverkets ämnesplan för webbutveckling](https://syllabuswebb.skolverket.se/subject/WEBB/1/pdf#page=4).

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

[^amnesplan]: Skolverket, 🌐 [ämnesplan för webbutveckling](https://syllabuswebb.skolverket.se/subject/WEBB/1/pdf#page=3).
