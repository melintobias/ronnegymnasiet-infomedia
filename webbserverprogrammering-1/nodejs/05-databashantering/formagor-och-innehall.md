---
titel: Förmågor och innehåll i Databashantering med Node.js
kurs: webbserverprogrammering-1
moment: 05-databashantering
typ: bedömningsstöd
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [nodejs, databaser, sql, mariadb, bedömning]
---

# Förmågor och innehåll i Databashantering med Node.js

_Webbserverprogrammering 1 · Moment 5 · Databashantering · Bedömningsstöd · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Bedömningsstödet kopplar [genomgången](databashantering.md) och [uppgifterna](uppgifter.md) till Webbserverprogrammering nivå 1 (WEBS1000X) i Gy25.[^gy11] 🌐 [Skolverkets ämnesplan](https://syllabuswebb.skolverket.se/subject/WEBS/1/pdf) innehåller hela nivåns centrala innehåll och betygskriterier.

## Centralt innehåll i momentet

| Område | Så arbetar du med det |
| --- | --- |
| Lösningar och språk för dynamiska webbplatser | Beskriv varför dynamiska webbplatser lagrar data i en databas och ge exempel på olika databashanterare. |
| Programmering på serversidan | Skriv SQL-frågor med `SELECT`, `INSERT`, `UPDATE` och `DELETE`, och skapa lösenordshashar med Node.js och bcrypt. |
| Webbserverns och webbplatsens funktionalitet: HTTP | Förklara hur Express, Node.js och databashanteraren samarbetar när en sida hämtar data. |
| Permanent datalagring i relationsdatabas | Skapa databaser och tabeller med primärnycklar, främmande nycklar och referensintegritet i phpMyAdmin i Docker. |
| God praxis: teckenkodning | Välj teckenkodningen `utf8mb4` och kollationeringen `utf8mb4_swedish_ci` så att å, ä och ö lagras och sorteras rätt. |
| God praxis: namn och datatyper | Ge databaser, tabeller och fält tydliga och konsekventa namn och välj lämpliga datatyper. |
| Säkerhet, hot och sårbarheter | Skapa en databasanvändare med bara de rättigheter som behövs och lagra lösenord som hashar. |

## Förmågor som du tränar

| Förmåga | Delmoment | Exempel från momentet |
| --- | --- | --- |
| Kunskaper om tekniker | Förklara tekniken | Förklara hur primärnycklar och främmande nycklar kopplar ihop tabeller. |
| Kunskaper om tekniker | Använda fackspråk | Använd begrepp som post, fält, primärnyckel, främmande nyckel, index och referensintegritet när du redovisar. |
| Skapa dynamiska webbplatser | Separera logik | Lagra innehållet i databasen i stället för direkt i koden eller i filer. |
| Skapa dynamiska webbplatser | Strukturera och skriva kod | Skriv läsbara SQL-frågor med en sats per rad och tabellnamn framför fältnamn vid `JOIN`. |
| Skapa dynamiska webbplatser | Lagra data mellan sidvisningar | Lagra användare, inlägg och kommentarer permanent i databasen `egytalk`. |
| Planera, genomföra och utvärdera projekt | Planera och utvärdera | Planera vilka tabeller och fält en webbapplikation behöver innan du skapar dem. |
| Identifiera och förebygga säkerhetsbrister | Identifiera hot | Beskriv vad som kan hända om en databasanvändare har för många rättigheter. |

Betygskriterierna gäller ämnet webbserverprogrammering som helhet. De beskriver hur utförligt du förklarar teknikerna, hur komplexa webbplatser du skapar enligt god praxis, hur säkert du planerar, genomför och utvärderar projekt och hur väl du identifierar och förebygger säkerhetsbrister.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

[^gy11]: Började du gymnasiet före den 1 juli 2025 läser du kursen Webbserverprogrammering 1 (WESWEB01) enligt Gy11. Då gäller det centrala innehållet och betygskriterierna i 🌐 [den äldre ämnesplanen](https://syllabuswebb.skolverket.se/subject/WES/2/pdf).
