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
taggar: [nodejs, express, ejs, partials, sessioner, filhantering, bedömning, gy11]
---

# Förmågor och innehåll i mallar, sessioner och filhantering

_Webbserverprogrammering 1 · Moment 3 · Mallar, sessioner och filhantering · Bedömningsstöd · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Bedömningsstödet kopplar [genomgången](mallar-och-sessioner.md) och [uppgifterna](uppgifter.md) till Webbserverprogrammering 1 (WESWEB01) för elever som läser enligt Gy11. 🌐 [Skolverkets ämnesplan](https://syllabuswebb.skolverket.se/subject/WES/2/pdf) innehåller hela kursens centrala innehåll och betygskriterier.

## Centralt innehåll i momentet

| Område | Så arbetar du med det |
| --- | --- |
| Dynamiska webbplatser och val av teknik | Beskriv hur en route i Express väljer vilken EJS-vy som renderas utifrån adressen. |
| Utvecklingsprocess | Gör om projektmallen steg för steg och prova varje sida innan du går vidare. |
| Dokumentation | Kommentera mallens delar och beskriv hur partials och routes hänger ihop. |
| Grundläggande JavaScript på servern | Använd `include`, routes, middleware, sessioner och `fs/promises`. |
| HTTP och samspel mellan klient och server | Förklara hur sessions-id:t i cookien `connect.sid` gör att servern känner igen besökaren mellan sidorna. |
| Datalagring | Spara besöksräknaren och klotterplankets inlägg i filer på servern. |
| Kodpraxis och separation av logik | Dela upp sidan i sidhuvud, meny, sidopanel, innehåll och sidfot i egna partials. |
| Kvalitetssäkring | Prova inloggningen med rätt och fel uppgifter och kontrollera att utloggningen tar bort sessionen. |
| Grundläggande säkerhet | Skydda sidor för inloggade, håll `SESSION_SECRET` utanför koden och skriv ut text från besökare med `<%= %>`. |

## Förmågor som du tränar

| Förmåga | Exempel från momentet |
| --- | --- |
| Förklara tekniken | Förklara skillnaden mellan sessioner och cookies och var datan sparas. |
| Planera och utvärdera | Planera vilka sidor och menyval webbplatsen ska ha och vad inloggade besökare ska se. |
| Separera logik | Håll layouten i partials, routerna i `server.js` och innehållet i varje vy. |
| Strukturera och skriva kod | Ge filer, variabler och sessionsnycklar namn som visar vad de innehåller. |
| Lagra data mellan sidvisningar | Använd sessioner för inloggningen och filer för besöksräknaren och klotterplanket. |
| Identifiera hot | Beskriv risker som en hemlig nyckel i koden, lösenord i klartext och XSS i klotterplanket. |
| Använda fackspråk | Använd begrepp som route, partial, middleware, session och cookie när du redovisar. |

Kursens betygskriterier gäller hela kursen. Skolverkets kriterier beskriver bland annat hur utförligt du förklarar tekniken, hur väl du separerar logiken, hur du lagrar data mellan sidvisningar och vilka sårbarheter du identifierar.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.
