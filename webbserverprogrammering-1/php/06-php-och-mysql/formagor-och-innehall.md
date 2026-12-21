---
titel: Förmågor och innehåll i PHP och MySQL
kurs: webbserverprogrammering-1
moment: 06-php-och-mysql
typ: bedömningsstöd
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: original
taggar: [php, pdo, mariadb, api, mvc, bedömning]
licens: CC-BY-NC-SA-4.0
---

# Förmågor och innehåll i PHP och MySQL

_Webbserverprogrammering 1 · Moment 6 · PHP och MySQL · Bedömningsstöd · [Henrik Bygren](https://github.com/ByHe) och [Tobias Melin](https://github.com/melintobias)_

Bedömningsstödet kopplar [genomgången](php-och-mysql.md) och [uppgifterna](uppgifter.md) till Webbserverprogrammering nivå 1 (WEBS1000X) i Gy25. 🌐 [Skolverkets ämnesplan](https://syllabuswebb.skolverket.se/subject/WEBS/1/pdf) innehåller hela nivåns centrala innehåll och betygskriterier.

## Centralt innehåll i momentet

| Område | Så arbetar du med det |
| --- | --- |
| Lösningar och språk för dynamiska webbplatser | Beskriv skillnaden mellan en sida som PHP bygger på servern och ett API som skickar JSON till en front-end. |
| Programmering på serversidan | Anslut till databasen med PDO och använd förberedda frågor, loopar, sessioner och funktioner eller klasser. |
| Webbserverns och webbplatsens funktionalitet: HTTP | Skicka parametrar till API:er med GET och POST och förklara hur svaret når klienten som JSON. |
| Permanent datalagring i relationsdatabas | Hämta, sök efter och lägg till poster i `world` och `egytalk` från PHP. |
| Applikationsarkitektur och separation av logik | Lägg databaskoden i en egen fil, som i uppgift 2. På högre nivåer delar du upp koden i modell, vy och kontroller enligt MVC. Kommentera funktionerna. |
| Utvecklingsprocess och dokumentation | Planera och testa lösningarna. Dokumentera funktionerna och metoderna med kommentarer inför redovisningen. |
| God praxis: teckenkodning | Ange `charset=utf8mb4` i anslutningen med PDO så att även emojier kan överföras mellan PHP och MariaDB. |
| Säkerhet, hot och sårbarheter | Använd förberedda frågor med platshållare för att förebygga SQL-injektioner. Hasha lösenord med `password_hash()` och skydda API:er med sessioner. |
| Kvalitetssäkring | Testa API:erna i webbläsaren eller med `curl`, och prova inloggningen med rätt och fel uppgifter. |

## Förmågor som du tränar

| Förmåga | Delmoment | Exempel från momentet |
| --- | --- | --- |
| Kunskaper om tekniker | Förklara tekniken | Förklara hur PDO, förberedda frågor och JSON fungerar och hur de hänger ihop med front-end. |
| Kunskaper om tekniker | Använda fackspråk | Använd begrepp som PDO, förberedd fråga, SQL-injektion, API, JSON och MVC när du redovisar. |
| Skapa dynamiska webbplatser | Separera logik | Lägg SQL-frågorna i funktioner i `www/model`, så att sidan bara anropar dem och visar resultatet. |
| Skapa dynamiska webbplatser | Strukturera och skriva kod | Skriv funktioner eller metoder med tydliga namn och dokumentationskommentarer. |
| Skapa dynamiska webbplatser | Lagra data mellan sidvisningar | Spara användare, inlägg och kommentarer permanent i databasen och inloggningen i sessionen. |
| Planera, genomföra och utvärdera projekt | Planera och utvärdera | Planera vilka API:er och modellmetoder EGY Talk behöver och utvärdera hur väl de fungerar. |
| Identifiera och förebygga säkerhetsbrister | Identifiera hot | Förklara hur en SQL-injektion går till och hur platshållare förhindrar den. |

Betygskriterierna gäller ämnet webbserverprogrammering som helhet. De beskriver hur utförligt du förklarar teknikerna, hur komplexa webbplatser du skapar enligt god praxis, hur säkert du planerar, genomför och utvärderar projekt och hur väl du identifierar och förebygger säkerhetsbrister.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.
