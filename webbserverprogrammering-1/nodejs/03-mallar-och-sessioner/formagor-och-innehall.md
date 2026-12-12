---
titel: Förmågor och innehåll i mallar, sessioner och filhantering
kurs: webbserverprogrammering-1
moment: 03-mallar-och-sessioner
typ: bedömningsstöd
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [nodejs, express, ejs, partials, sessioner, filhantering, bedömning]
---

# Förmågor och innehåll i mallar, sessioner och filhantering

_Webbserverprogrammering 1 · Moment 3 · Mallar, sessioner och filhantering · Bedömningsstöd · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Bedömningsstödet kopplar [genomgången](mallar-och-sessioner.md) och [uppgifterna](uppgifter.md) till Webbserverprogrammering nivå 1 (WEBS1000X) i Gy25.[^gy11] 🌐 [Skolverkets ämnesplan](https://syllabuswebb.skolverket.se/subject/WEBS/1/pdf) innehåller hela nivåns centrala innehåll och betygskriterier.

## Centralt innehåll i momentet

| Område | Så arbetar du med det |
| --- | --- |
| Lösningar och språk för dynamiska webbplatser | Beskriv hur en route i Express väljer vilken EJS-vy som renderas utifrån adressen. |
| Utvecklingsprocess | Gör om projektmallen steg för steg och prova varje sida innan du går vidare. |
| Dokumentation | Kommentera mallens delar och beskriv hur partials och routes hänger ihop. |
| Programmering på serversidan | Använd `include`, routes, middleware, sessioner och `fs/promises`. |
| Webbserverns och webbplatsens funktionalitet: HTTP | Förklara hur sessions-id:t i cookien `connect.sid` gör att servern känner igen besökaren mellan sidorna. |
| Permanent datalagring i filer | Spara besöksräknaren och klotterplankets inlägg i filer på servern. |
| Applikationsarkitektur och separation av logik | Dela upp sidan i sidhuvud, meny, sidopanel, innehåll och sidfot i egna partials. |
| Kvalitetssäkring | Prova inloggningen med rätt och fel uppgifter och kontrollera att utloggningen tar bort sessionen. |
| Säkerhet, hot och sårbarheter | Skydda sidor för inloggade, håll `SESSION_SECRET` utanför koden och skriv ut text från besökare med `<%= %>`. |

## Förmågor som du tränar

| Förmåga | Delmoment | Exempel från momentet |
| --- | --- | --- |
| Kunskaper om tekniker | Förklara tekniken | Förklara skillnaden mellan sessioner och cookies och var datan sparas. |
| Kunskaper om tekniker | Använda fackspråk | Använd begrepp som route, partial, middleware, session och cookie när du redovisar. |
| Skapa dynamiska webbplatser | Separera logik | Håll layouten i partials, routerna i `server.js` och innehållet i varje vy. |
| Skapa dynamiska webbplatser | Strukturera och skriva kod | Ge filer, variabler och sessionsnycklar namn som visar vad de innehåller. |
| Skapa dynamiska webbplatser | Lagra data mellan sidvisningar | Använd sessioner för inloggningen och filer för besöksräknaren och klotterplanket. |
| Planera, genomföra och utvärdera projekt | Planera och utvärdera | Planera vilka sidor och menyval webbplatsen ska ha och vad inloggade besökare ska se. |
| Identifiera och förebygga säkerhetsbrister | Identifiera hot | Beskriv risker som en hemlig nyckel i koden, lösenord i klartext och XSS i klotterplanket. |

Betygskriterierna gäller ämnet webbserverprogrammering som helhet. De beskriver hur utförligt du förklarar teknikerna, hur komplexa webbplatser du skapar enligt god praxis, hur säkert du planerar, genomför och utvärderar projekt och hur väl du identifierar och förebygger säkerhetsbrister.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

[^gy11]: Började du gymnasiet före den 1 juli 2025 läser du kursen Webbserverprogrammering 1 (WESWEB01) enligt Gy11. Då gäller det centrala innehållet och betygskriterierna i 🌐 [den äldre ämnesplanen](https://syllabuswebb.skolverket.se/subject/WES/2/pdf).
