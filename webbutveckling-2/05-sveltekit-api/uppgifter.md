---
titel: Praktiska uppgifter i SvelteKit och API
kurs: webbutveckling-2
moment: 05-sveltekit-api
typ: uppgift
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: original
taggar: [sveltekit, svelte, api, fetch, php]
licens: CC-BY-NC-SA-4.0
---

# Praktiska uppgifter i SvelteKit och API

_Webbutveckling 2 · Moment 5 · SvelteKit och API · Uppgift · [Henrik Bygren](https://github.com/ByHe) och [Tobias Melin](https://github.com/melintobias)_

Uppgifter märkta **C-nivå** eller **A-nivå** ger möjlighet att visa kunnande på motsvarande betygsnivå.

## Uppgift 1 – Länder i Asien

1. Kör 💻 [API World](kod/api-world/README.md) och följ [kapitel 3.2](sveltekit-api.md#32-api-world). Kontrollera att sidorna för Europa och Afrika visar länder.
2. Lägg till sidan `/asia`. Hämta länder med parametern `continent=asia` och använd ett `await`-block för att visa vänteläge, resultat och fel. Återanvänd komponenten som visar länderna och länka till sidan från menyn.

## Uppgift 2 – Städer i ett land

Läs [kapitel 3.3](sveltekit-api.md#33-parametrar-i-sökvägen) och se filmen om ruttparametrar. Lägg till en länk på varje landkort som går till `/cities/[code]`. Använd landets trebokstavskod för att hämta städer från World-API:et. Skapa komponenten `City.svelte` och använd den för varje stad i svaret. Testa länkar till två olika länder.

## Uppgift 3 – Eget World-API

**C-nivå.** Uppgiften bygger vidare på uppgift 1 eller 2. Följ [kapitel 3.5](sveltekit-api.md#35-egna-apier-med-php-och-docker) och se filmen om Docker. Importera databasen World till MariaDB. Återanvänd API-koden från Webbserverprogrammering 1 eller skriv egna PHP-endpoints som returnerar motsvarande JSON. Koppla om SvelteKit till ditt API och kontrollera att de färdiga sidorna visar data från din databas.

## Uppgift 4 – Två API-anrop till EGY Talk

**A-nivå.** Skapa ett nytt projekt och importera databasen `egytalk`. Bygg en endpoint som lägger till en användare med `POST` och en endpoint som returnerar publicerade inlägg med `GET`. I SvelteKit eller ett annat ramverk skapar du en sida med ett formulär för nya användare och en sida som listar inläggen. Kontrollera båda flödena med testdata.

Du kan använda de här API-anropen som en första del av slutprojektet om de passar ditt projekt. Stäm av omfattningen med läraren.

## Uppgift 5 – Granska och skydda

Du provar inloggningen i EGY Talk-mallen och granskar koden som sparar inlägg. Du behöver bara köra inloggningsflödet. För inläggen räcker kodgranskning. Följ stegen i ordning, eftersom `auth.php` inte prövar lösenordet om sessionen redan är inloggad.

1. Läs [säkerhetsgenomgången](sakerhet.md). Starta 💻 [EGY Talk-mallen](../06-egytalk/kod/egytalk-mall/README.md) och använd ett eget testkonto i den importerade databasen.
2. Läs `www/public/api/auth.php` och följ hur servern knyter en lyckad inloggning till en session.
3. Använd en HTTP-klient som sparar sessionskakor i utvecklingsmiljön. Skicka ett POST-anrop med innehållstypen `application/x-www-form-urlencoded` till `/api/auth.php` med fälten `username` och `pwd`. Börja med fel lösenord i en ny session och kontrollera att `auth` är `false`.
4. Skicka rätt lösenord och kontrollera att `auth` är `true`.
5. Anropa mallens `GET /api/signout.php` med samma kaka för att avsluta testet. Beskriv utloggningen utifrån svaret och sessionskakan.
6. Läs `DbEgyTalk::addPost()` i `www/model/DbEgyTalk.php`. Förklara hur texten sparas och hur du skulle visa den som text i Svelte.

Lämna in en tabell med hot, konsekvens, skydd och testresultat enligt lärarens instruktioner. På en grundläggande nivå beskriver du riskerna och redovisar vad funktionstestet och kodgranskningen visar.

**C-nivå.** Förklara hur sessionskakans inställningar påverkar skyddet.

**A-nivå.** Prioritera ett ytterligare skydd för slutprojektet och motivera prioriteringen.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Dokument

- [SvelteKit och EGY Talk](../06-egytalk/projektbeskrivning.md). Moment 6, Slutprojekt (SvelteKit och EGY Talk), beskriver det större projektet med EGY Talk.
