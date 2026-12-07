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
    roll: revision
taggar: [sveltekit, svelte, api, fetch, php]
---

# Praktiska uppgifter i SvelteKit och API

_Webbutveckling 2 · Moment 5 · SvelteKit och API · Uppgift · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

## Uppgift 1 – Länder i Asien

1. Kör [API World](kod/api-world/README.md) och följ [kapitel 3.2](sveltekit-api.md#32-api-world). Kontrollera att sidorna för Europa och Afrika visar länder.
2. Lägg till sidan `/asia`. Hämta länder med parametern `continent=asia` och använd ett `await`-block för att visa vänteläge, resultat och fel. Återanvänd komponenten som visar länderna och länka till sidan från menyn.

## Uppgift 2 – Städer i ett land

Läs [kapitel 3.3](sveltekit-api.md#33-parametrar-i-sökvägen) och se filmen om ruttparametrar. Lägg till en länk på varje landkort som går till `/cities/[code]`. Använd landets trebokstavskod för att hämta städer från World-API:et. Skapa komponenten `City.svelte` och använd den för varje stad i svaret. Testa länkar till två olika länder.

## Uppgift 3 – Eget World-API

Fördjupningsuppgiften bygger vidare på uppgift 1 eller 2. Följ [kapitel 3.5](sveltekit-api.md#35-egna-apier-med-php-och-docker) och se filmen om Docker. Importera databasen World till MariaDB. Återanvänd API-koden från Webbserverprogrammering 1 eller skriv egna PHP-endpoints som returnerar motsvarande JSON. Koppla om SvelteKit till ditt API och kontrollera att de färdiga sidorna visar data från din databas.

## Uppgift 4 – Två API-anrop till EGY Talk

Skapa ett nytt projekt och importera databasen `egytalk`. Bygg en endpoint som lägger till en användare med `POST` och en endpoint som returnerar publicerade inlägg med `GET`. I SvelteKit eller ett annat ramverk skapar du en sida med ett formulär för nya användare och en sida som listar inläggen. Kontrollera båda flödena med testdata.

## Läs mer

### Filmer

- [8. Logikblock i Svelte](https://youtu.be/e4v14s8loEs). Filmen går igenom villkor, listor och asynkrona block.
- [9. Projekt API World](https://youtu.be/f7RV8nBOGi0). Filmen introducerar projektstrukturen och World-API:et.
- [Genomgång av API World](https://youtu.be/75tENV0764I). Filmen visar hur projektets komponenter och sidor hänger ihop.
- [10. Route-parametrar i SvelteKit](https://youtu.be/8og3HZtC768). Filmen visar hur en landskod i sökvägen når nästa sida.
- [11. Formulär och fetch med POST](https://youtu.be/i8UChL5A-u0). Filmen visar hur formulärdata skickas till ett API.
- [12. Docker med SvelteKit och PHP](https://youtu.be/5LxAILvKqpw). Filmen visar kursens Docker-miljö för SvelteKit och en PHP-backend.

### Presentationer

- [Logikblock i Svelte](https://docs.google.com/presentation/d/13zIxYF9UFAzq3sPQwA3Y3jnBqKa_OWgldPpqgKbGeU0/edit?usp=sharing). Presentationen sammanfattar Sveltes logikblock med exempel.

### Dokument

- [SvelteKit och EGY Talk](../07-egytalk/projektbeskrivning.md). Moment 7 beskriver det större projektet med EGY Talk.

- [SvelteKit och API](sveltekit-api.md). Kapitel 3 går igenom logikblock, API World, ruttparametrar, formulär och Docker.
- [Snabbguide](../02-sveltekit/snabbguide.md). Snabbguiden visar återkommande SvelteKit-mönster.

### Kod och filer

- [API World](kod/api-world/README.md). Projektet är startpunkt för uppgifterna om länder och städer.
- [Docker-mall för SvelteKit och PHP](https://github.com/ByHe/docker-lemp-sveltekit). Mallen kopplar samman SvelteKit, PHP och MariaDB.
