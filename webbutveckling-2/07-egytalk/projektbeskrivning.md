---
titel: Projektbeskrivning för SvelteKit och EGY Talk
kurs: webbutveckling-2
moment: 07-egytalk
typ: uppgift
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [sveltekit, egytalk, api, projekt, scss]
---

# Projektbeskrivning för SvelteKit och EGY Talk

_Webbutveckling 2 · Moment 7 · SvelteKit och EGY Talk · Uppgift · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Stäm av din idé och projektets omfattning med läraren innan du börjar. Om du väljer ett externt API, anmäl vilket. Ett API tilldelas den elev som anmäler det först. Du kan också uppge vilket betygsintervall du siktar på (E–D, D–C eller C–A) om du redan har bestämt dig.

## Välj projekt

### EGY Talk eller egen motsvarande lösning (C–A)

Bygg vidare på [EGY Talk-mallen](https://github.com/ByHe/egytalk-sveltekit-v5-mall) eller genomför ett motsvarande eget projekt, exempelvis ett relevant gymnasiearbete. Lösningen ska hantera användare, låta dem påverka innehållet och ta hänsyn till säkerhet, särskilt i serverkoden. Håll gränssnitt, serverlogik och databasåtkomst åtskilda. I mallen hanterar `www/model/DbEgyTalk.php` databasåtkomsten.

Följ mallens README för att starta utvecklingsmiljön och importera databasen `egytalk`. Läs [kapitel 3.5 i SvelteKit och API](../05-sveltekit-api/sveltekit-api.md#35-egna-apier-med-php-och-docker) för att se hur SvelteKit och PHP kommunicerar i kursens Docker-miljö. Lösningen ligger till grund för bedömningen av projektets praktiska delar i Webbutveckling och, där det är aktuellt, Webbserverprogrammering.

### Webbplats med externa API:er (E–C)

Bygg en webbplats med en eller flera sidor som hämtar och visar data från ett eller flera externa API:er. Prova ditt API innan du väljer det. Kontrollera vilken data du får och om du behöver registrera en nyckel. Under Läs mer finns exempel på var du kan hitta API:er.

## Genomförande

Använd asynkrona anrop för att hämta eller skicka data utan att ladda om hela sidan. Skriv stilmallarna i SCSS. Namnge filer och kataloger konsekvent och använd en struktur som gör koden lätt att hitta. Indentera koden konsekvent och kommentera sådant som behöver förklaras. Anpassa bildfiler och annan media till den storlek och kvalitet webbplatsen behöver.

## Bedömning vid muntlig redovisning

Visa hur lösningen fungerar, förklara dina teknikval och resonera om kodens styrkor, svagheter och möjliga förbättringar. Beskriv hur du planerade arbetet och vilka tester du gjorde. Tabellen sammanfattar originalets bedömningsstöd för kursplanen i Gy11. Den fullständiga ämnesplanen finns hos Skolverket.[^kursplan]

| Förmåga                   | E                                                                                                                                                  | C                                                                                                                                                                                                        | A                                                                                                                                                                                                                             |
| ------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Begrepp                   | Använder områdets terminologi med viss säkerhet. Beskriver webben som plattform översiktligt och gör en enkel jämförelse med ett annat alternativ. | Använder terminologin med viss säkerhet. Beskriver webben som plattform utförligt och jämför välgrundat med några alternativ.                                                                            | Använder terminologin med säkerhet. Beskriver webben utförligt och nyanserat och jämför välgrundat och nyanserat med flera alternativ.                                                                                        |
| Planering och utvärdering | Gör en enkel projektplan, utvecklar i samråd med handledaren och ger enkla omdömen om arbetet och resultatet.                                      | Gör en genomarbetad plan, utvecklar efter samråd och utvärderar nyanserat. Resonerar om avvikelser och motiverar övergripande sina val.                                                                  | Gör en genomarbetad plan, reviderar den vid behov och utvecklar efter samråd. Utvärderar utförligt och nyanserat, motiverar val och föreslår förbättringar.                                                                   |
| Webbteknik                | Följer relevanta standarder med tillfredsställande resultat, bearbetar media och använder en enkel funktion från ett bibliotek eller ramverk.      | Följer standarder med tillfredsställande resultat och använder flera tekniker för märkspråk och stilmallar. Bearbetar media i flera steg och använder några funktioner från ett bibliotek eller ramverk. | Följer standarder med gott resultat, använder flera tekniker och genererar stilmallskod i omfattande utsträckning. Bearbetar media med gott resultat och använder flera komplexa funktioner från ett bibliotek eller ramverk. |
| Optimering och test       | Gör något funktionstest, använder automatiserad tillgänglighetskontroll med viss säkerhet och vidtar någon åtgärd för snabbare medieöverföring.    | Gör några funktionstester, kombinerar automatiserade tillgänglighetstester med viss manuell testning och vidtar några åtgärder för snabbare medieöverföring.                                             | Gör flera funktionstester, även manuella. Testar tillgänglighet med automatiserade verktyg, simuleringar och manuella kontroller. Optimerar medier och begränsar antalet överföringar per sida.                               |
| Applikationsarkitektur    | Skiljer i begränsad utsträckning på innehåll, design och beteende.                                                                                 | Skiljer på innehåll, design och beteende.                                                                                                                                                                | Skiljer i omfattande utsträckning på innehåll, design och beteende.                                                                                                                                                           |
| Lagar och etik            | Redogör översiktligt för webbpubliceringens regler, följer dem och resonerar enkelt om etik och integritet.                                        | Redogör utförligt för reglerna, följer dem och resonerar välgrundat om etik och integritet.                                                                                                              | Redogör utförligt och nyanserat för reglerna, följer dem och resonerar välgrundat och nyanserat om etik och integritet.                                                                                                       |
| Säkerhet                  | Beaktar säkerhet i arbetet och produkten och gör något säkerhetstest.                                                                              | Beaktar säkerhet i arbetet och produkten och gör några säkerhetstester.                                                                                                                                  | Beaktar säkerhet i arbetet och produkten och gör flera säkerhetstester.                                                                                                                                                       |

I originalets bedömningsstöd är kraven på dokumentation efter genomfört arbete och den särskilda delen om DOM-skript, interaktiv grafik och animation överstrukna för det här projektet.

## Läs mer

### Filmer

- [1. Genomgång av funktionaliteten](https://youtu.be/8PC4DSDRENg). Filmen visar vad användarna kan göra i EGY Talk.
- [2. Backend](https://youtu.be/CzCmH6P_W3c). Filmen handlar om serverkoden och databasåtkomsten.
- [3. Frontend](https://youtu.be/UeGCkI-OxB0). Filmen handlar om SvelteKit-klienten och hur den använder API:et.

### Presentationer

- [Backend i EGY Talk](https://docs.google.com/presentation/d/1eSkDBJTXR9gyi38_elIs1lio3SNimCKK19kGAajas3E/edit?usp=sharing). Presentationen kompletterar filmen om serverdelen.
- [Frontend i EGY Talk](https://docs.google.com/presentation/d/1ptYAf7EtC9_JTIWIcGTjqThzDpis2uIH5dXpWZeXRXo/edit?usp=sharing). Presentationen kompletterar filmen om klientdelen.

### Dokument

- [SvelteKit och API](../05-sveltekit-api/sveltekit-api.md). Teorin visar hur SvelteKit hämtar data och tar emot formulär.

### Kod och filer

- [EGY Talk-mallen](https://github.com/ByHe/egytalk-sveltekit-v5-mall). Kursens startkod innehåller SvelteKit, PHP och Docker Compose.

### Externa resurser

- [Sveriges dataportal](https://www.dataportal.se/sv/). Sök efter data från svenska myndigheter och andra organisationer.
- [OMDb API](https://www.omdbapi.com/). API:et ger åtkomst till filmdata och kräver en nyckel.
- [NASA Open APIs](https://api.nasa.gov/). NASA samlar flera API:er och beskriver hur du hämtar en nyckel.
- [RapidAPI](https://rapidapi.com/). Katalogen samlar API:er från olika leverantörer med egna villkor.

[^kursplan]: Originalets bedömningsstöd bygger på kursen Webbutveckling 2 i [SKOLFS 2017:51](https://skolfs.skolverket.se/api/document/GRUNDFORFATTNING/2017:51/pdf). För Gy25 har [Skolverkets ämnesplan för Webbutveckling](https://syllabuswebb.skolverket.se/subject/WEBB/1/pdf) en annan struktur.
