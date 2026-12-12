---
titel: Förmågor och innehåll i Mer om Node.js
kurs: webbserverprogrammering-1
moment: 02-mer-om-nodejs
typ: bedömningsstöd
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [nodejs, express, ejs, teckenkodning, moduler, säkerhet, bedömning]
---

# Förmågor och innehåll i Mer om Node.js

_Webbserverprogrammering 1 · Moment 2 · Mer om Node.js · Bedömningsstöd · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Bedömningsstödet kopplar [genomgången](mer-om-nodejs.md) och [uppgifterna](uppgifter.md) till Webbserverprogrammering nivå 1 (WEBS1000X) i Gy25.[^gy11] Momentet handlar om JavaScript, Express och EJS med teckenkodning, moduler och säkerhet. 🌐 [Skolverkets ämnesplan](https://syllabuswebb.skolverket.se/subject/WEBS/1/pdf) innehåller hela nivåns centrala innehåll och betygskriterier.

## Centralt innehåll i momentet

| Område | Så arbetar du med det |
| --- | --- |
| Lösningar och språk för dynamiska webbplatser | Beskriv hur JavaScript-koden i routen och i EJS-mallen körs på servern och vad som skickas till webbläsaren. |
| Dokumentation | Kommentera dina funktioner och beskriv vad modulen med funktioner innehåller. |
| Programmering på serversidan | Använd loopar, villkor, arrayer, objekt och funktioner i routes och EJS-vyer. |
| Webbserverns och webbplatsens funktionalitet: HTTP | Kontrollera inskickade fält i en `POST`-route och skicka användaren vidare med `res.redirect()`. |
| God praxis: teckenkodning | Förklara skillnaden mellan ASCII och UTF-8 och ange UTF-8 i mallar och när du läser och skriver filer. |
| Applikationsarkitektur och separation av logik | Lägg funktioner i en egen modul och hämta dem med `import`. |
| Kvalitetssäkring | Prova formulären med tomma fält, blanksteg och specialtecken. |
| Säkerhet, hot och sårbarheter | Kontrollera indata på servern och skriv ut text med `<%= %>`. Förklara varför lösenord inte ska sparas i klartext. |

## Förmågor som du tränar

| Förmåga | Delmoment | Exempel från momentet |
| --- | --- | --- |
| Kunskaper om tekniker | Förklara tekniken | Förklara hur teckenkodning påverkar text som skickas mellan webbläsare och server. |
| Kunskaper om tekniker | Använda fackspråk | Använd begrepp som teckenkodning, objekt, JSON, funktion, modul och route när du redovisar. |
| Skapa dynamiska webbplatser | Strukturera och skriva kod | Dela upp koden i funktioner och moduler med namn som visar vad de gör. |
| Planera, genomföra och utvärdera projekt | Planera och utvärdera | Bestäm vilka uppgifter registreringsformuläret behöver och prova vad som händer när något saknas. |
| Identifiera och förebygga säkerhetsbrister | Hantera indata och säkerhet | Kontrollera formulärdata och identifiera risker som XSS och lösenord i klartext. |

Betygskriterierna gäller ämnet webbserverprogrammering som helhet. De beskriver hur utförligt du förklarar teknikerna, hur komplexa webbplatser du skapar enligt god praxis, hur säkert du planerar, genomför och utvärderar projekt och hur väl du identifierar och förebygger säkerhetsbrister.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

[^gy11]: Började du gymnasiet före den 1 juli 2025 läser du kursen Webbserverprogrammering 1 (WESWEB01) enligt Gy11. Då gäller det centrala innehållet och betygskriterierna i 🌐 [den äldre ämnesplanen](https://syllabuswebb.skolverket.se/subject/WES/2/pdf).
