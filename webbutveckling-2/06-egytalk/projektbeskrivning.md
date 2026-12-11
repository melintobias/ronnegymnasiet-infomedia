---
titel: Projektbeskrivning för SvelteKit och EGY Talk
kurs: webbutveckling-2
moment: 06-egytalk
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

_Webbutveckling 2 · Moment 6 · Slutprojekt (SvelteKit och EGY Talk) · Uppgift · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Stäm av din idé och projektets omfattning med läraren innan du börjar. Om du väljer ett externt API, anmäl vilket. Ett API tilldelas den elev som anmäler det först. Du kan också uppge vilket betygsintervall du siktar på (E–D, D–C eller C–A) om du redan har bestämt dig.

## Välj projekt

### EGY Talk eller egen motsvarande lösning (C–A)

Bygg vidare på 💻 [EGY Talk-mallen](kod/egytalk-mall/README.md) eller genomför ett motsvarande eget projekt, exempelvis ett relevant gymnasiearbete. Lösningen ska hantera användare, låta dem påverka innehållet och ta hänsyn till säkerhet, särskilt i serverkoden. Håll gränssnitt, serverlogik och databasåtkomst åtskilda. I mallen hanterar `www/model/DbEgyTalk.php` databasåtkomsten.

Följ mallens README för att starta utvecklingsmiljön och importera databasen `egytalk`. Läs [kapitel 3.5 i SvelteKit och API](../05-sveltekit-api/sveltekit-api.md#35-egna-apier-med-php-och-docker) för att se hur SvelteKit och PHP kommunicerar i kursens Docker-miljö. Lösningen ligger till grund för bedömningen av projektets praktiska delar i Webbutveckling och, där det är aktuellt, Webbserverprogrammering.

### Webbplats med externa API:er (E–C)

Bygg en webbplats med en eller flera sidor som hämtar och visar data från ett eller flera externa API:er. Prova ditt API innan du väljer det. Kontrollera vilken data du får och om du behöver registrera en nyckel. Under Läs mer finns exempel på var du kan hitta API:er.

## Genomförande

Använd asynkrona anrop för att hämta eller skicka data utan att ladda om hela sidan. Skriv stilmallarna i SCSS. Namnge filer och kataloger konsekvent och använd en struktur som gör koden lätt att hitta. Indentera koden konsekvent och kommentera sådant som behöver förklaras. Anpassa bildfiler och annan media till den storlek och kvalitet webbplatsen behöver.

## Bedömning vid muntlig redovisning

Visa hur lösningen fungerar, förklara dina teknikval och resonera om kodens styrkor, svagheter och möjliga förbättringar. Beskriv hur du planerade arbetet och vilka tester du gjorde. Projektet bedöms mot betygskriterierna för Webbutveckling nivå 2 (WEBB2000X).[^kursplan] Kriterierna finns under rubriken Betygskriterier i 🌐 [Skolverkets ämnesplan för webbutveckling](https://syllabuswebb.skolverket.se/subject/WEBB/1/pdf#page=4).

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Dokument

- [SvelteKit och API](../05-sveltekit-api/sveltekit-api.md). Teorin visar hur SvelteKit hämtar data och tar emot formulär.

### Externa resurser

- 🌐 [Sveriges dataportal](https://www.dataportal.se/). Sök efter data från svenska myndigheter och andra organisationer.
- 🌐 [OMDb API](https://www.omdbapi.com/). API:et ger åtkomst till filmdata och kräver en nyckel.
- 🌐 [NASA Open APIs](https://api.nasa.gov/). NASA samlar flera API:er och beskriver hur du hämtar en nyckel.
- 🌐 [RapidAPI](https://rapidapi.com/). Katalogen samlar API:er från olika leverantörer med egna villkor.

[^kursplan]: Tidigare sammanfattade en tabell originalets bedömningsstöd, som byggde på kursen Webbutveckling 2 i Gy11, Skolverket, 🌐 [SKOLFS 2017:51](https://skolfs.skolverket.se/api/document/GRUNDFORFATTNING/2017:51/pdf). I bedömningsstödet var kraven på dokumentation efter genomfört arbete och delen om DOM-skript, interaktiv grafik och animation överstrukna för projektet.
