---
titel: Förmågor och innehåll i formulär och Express
kurs: webbserverprogrammering-1
moment: 01-formular-och-express
typ: bedömningsstöd
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [nodejs, express, ejs, formulär, bedömning]
---

# Förmågor och innehåll i formulär och Express

_Webbserverprogrammering 1 · Moment 1 · Formulär och Express · Bedömningsstöd · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Bedömningsstödet kopplar [genomgången](formular-och-express.md) och [uppgifterna](uppgifter.md) till Webbserverprogrammering nivå 1 (WEBS1000X) i Gy25.[^gy11] 🌐 [Skolverkets ämnesplan](https://syllabuswebb.skolverket.se/subject/WEBS/1/pdf) innehåller hela nivåns centrala innehåll och betygskriterier.

## Centralt innehåll i momentet

| Område | Så arbetar du med det |
| --- | --- |
| Lösningar och språk för dynamiska webbplatser | Beskriv hur Express tar emot ett anrop, hur EJS skapar HTML och vad webbläsaren till slut får. |
| Utvecklingsprocess och kvalitetssäkring | Bygg ett formulär med ett tydligt syfte. Prova vad som händer med giltiga värden och med utelämnade fält. |
| Programmering på serversidan | Använd `const`, `let`, beräkningar och villkor när du behandlar inskickade värden. |
| Webbserverns och webbplatsens funktionalitet: HTTP | Jämför hur en länk och ett formulär skickar värden med `GET` respektive `POST`, och hur Express läser dem med `req.query` och `req.body`. |
| God praxis: teckenkodning | Ange UTF-8 i HTML och kontrollera att svenska tecken visas korrekt. |
| Applikationsarkitektur och separation av logik | Ge formulärfält tydliga namn. Lägg mottagningen i routen i `server.js` och presentationen i EJS-vyn. |

## Förmågor som du tränar

| Förmåga | Delmoment | Exempel från momentet |
| --- | --- | --- |
| Kunskaper om tekniker | Förklara tekniken | Följ ett formulärvärde från HTML-fältet via routen i Express till EJS-vyn och tillbaka till webbläsaren. |
| Kunskaper om tekniker | Använda fackspråk | Förklara skillnaden mellan klient, server, route, anrop och svar när du redovisar. |
| Skapa dynamiska webbplatser | Strukturera och skriva kod | Håll frågorna i formuläret och rättningen på servern. Ge fält och variabler namn som visar vad de innehåller. |
| Skapa dynamiska webbplatser | Hantera indata | Omvandla tal med `Number()` före en beräkning och skriv ut användarens text med `<%= %>`, så att den visas som text i HTML. |
| Planera, genomföra och utvärdera projekt | Planera och utvärdera | Bestäm vilka uppgifter quizet ska samla in. Prova olika svar och jämför poängen med det förväntade resultatet. |

Betygskriterierna gäller ämnet webbserverprogrammering som helhet. De beskriver hur utförligt du förklarar teknikerna, hur komplexa webbplatser du skapar enligt god praxis, hur säkert du planerar, genomför och utvärderar projekt och hur väl du identifierar och förebygger säkerhetsbrister.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

[^gy11]: Började du gymnasiet före den 1 juli 2025 läser du kursen Webbserverprogrammering 1 (WESWEB01) enligt Gy11. Då gäller det centrala innehållet och betygskriterierna i 🌐 [den äldre ämnesplanen](https://syllabuswebb.skolverket.se/subject/WES/2/pdf).
