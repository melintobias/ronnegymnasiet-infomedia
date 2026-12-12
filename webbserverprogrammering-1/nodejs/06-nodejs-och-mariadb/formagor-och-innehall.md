---
titel: Förmågor och innehåll i Node.js, Express och MariaDB
kurs: webbserverprogrammering-1
moment: 06-nodejs-och-mariadb
typ: bedömningsstöd
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [nodejs, express, mysql2, mariadb, api, mvc, bedömning]
---

# Förmågor och innehåll i Node.js, Express och MariaDB

_Webbserverprogrammering 1 · Moment 6 · Node.js, Express och MariaDB · Bedömningsstöd · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Bedömningsstödet kopplar [genomgången](nodejs-och-mariadb.md) och [uppgifterna](uppgifter.md) till Webbserverprogrammering nivå 1 (WEBS1000X) i Gy25.[^gy11] 🌐 [Skolverkets ämnesplan](https://syllabuswebb.skolverket.se/subject/WEBS/1/pdf) innehåller hela nivåns centrala innehåll och betygskriterier.

## Centralt innehåll i momentet

| Område | Så arbetar du med det |
| --- | --- |
| Lösningar och språk för dynamiska webbplatser | Beskriv skillnaden mellan en sida som Express bygger med EJS på servern och ett API som skickar JSON till en front-end. |
| Utvecklingsprocess och dokumentation | Planera, koda och testa API:erna och modellfunktionerna, och dokumentera dem med kommentarer. |
| Programmering på serversidan | Anslut till databasen med `mysql2/promise` och använd `async` och `await`, förberedda frågor, loopar, sessioner och funktioner. |
| Webbserverns och webbplatsens funktionalitet: HTTP | Skicka data till API:er med frågeparametrar, routeparametrar och JSON i `GET`, `POST`, `PUT` och `DELETE`, och förklara hur svaret når klienten som JSON. |
| Permanent datalagring i relationsdatabas | Hämta, sök efter, lägg till, ändra och ta bort poster i `world` och `egytalk` från Node.js. |
| God praxis: teckenkodning | Anslut med `charset: 'utf8mb4'` så att å, ä och ö skickas rätt mellan Node.js och MariaDB. |
| Applikationsarkitektur och separation av logik | Använd ES-moduler med `import` och `export` och läs hemliga uppgifter från miljövariabler (`process.env`). Lägg databaskoden i en modell och skilj den från vyerna och routes enligt MVC. |
| Kvalitetssäkring | Testa API:erna i webbläsaren, med `curl` eller testsidan, och prova inloggningen med rätt och fel uppgifter. |
| Säkerhet, hot och sårbarheter | Skydda mot SQL-injektioner med platshållare, hasha lösenord med bcrypt och skydda API:er med sessioner. |

## Förmågor som du tränar

| Förmåga | Delmoment | Exempel från momentet |
| --- | --- | --- |
| Kunskaper om tekniker | Förklara tekniken | Förklara hur anslutningspoolen, förberedda frågor och JSON fungerar och hur de hänger ihop med front-end. |
| Kunskaper om tekniker | Använda fackspråk | Använd begrepp som anslutningspool, förberedd fråga, SQL-injektion, REST API, CRUD, JSON och MVC när du redovisar. |
| Skapa dynamiska webbplatser | Separera logik | Dela upp koden i modell, vy och kontroller, så att databaskoden bara finns i modellen. |
| Skapa dynamiska webbplatser | Strukturera och skriva kod | Skriv funktioner med tydliga namn och dokumentationskommentarer (JSDoc). |
| Skapa dynamiska webbplatser | Lagra data mellan sidvisningar | Spara användare, inlägg och kommentarer permanent i databasen och inloggningen i sessionen. |
| Planera, genomföra och utvärdera projekt | Planera och utvärdera | Planera vilka API:er och modellfunktioner EGY Talk behöver och utvärdera hur väl de fungerar. |
| Identifiera och förebygga säkerhetsbrister | Identifiera hot | Förklara hur en SQL-injektion går till och hur platshållare förhindrar den. |

Betygskriterierna gäller ämnet webbserverprogrammering som helhet. De beskriver hur utförligt du förklarar teknikerna, hur komplexa webbplatser du skapar enligt god praxis, hur säkert du planerar, genomför och utvärderar projekt och hur väl du identifierar och förebygger säkerhetsbrister.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

[^gy11]: Började du gymnasiet före den 1 juli 2025 läser du kursen Webbserverprogrammering 1 (WESWEB01) enligt Gy11. Då gäller det centrala innehållet och betygskriterierna i 🌐 [den äldre ämnesplanen](https://syllabuswebb.skolverket.se/subject/WES/2/pdf). För A krävs där en helt databaserad webbplats eller en jämförbart avancerad produkt.
