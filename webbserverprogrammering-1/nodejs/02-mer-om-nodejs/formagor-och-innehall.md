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
taggar: [nodejs, express, ejs, teckenkodning, moduler, säkerhet, bedömning, gy11]
---

# Förmågor och innehåll i Mer om Node.js

_Webbserverprogrammering 1 · Moment 2 · Mer om Node.js · Bedömningsstöd · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Bedömningsstödet kopplar [genomgången](mer-om-nodejs.md) och [uppgifterna](uppgifter.md) till Webbserverprogrammering 1 (WESWEB01) för elever som läser enligt Gy11. Momentet handlar om JavaScript, Express och EJS med teckenkodning, moduler och säkerhet. 🌐 [Skolverkets ämnesplan](https://syllabuswebb.skolverket.se/subject/WES/2/pdf) innehåller hela kursens centrala innehåll och betygskriterier.

## Centralt innehåll i momentet

| Område | Så arbetar du med det |
| --- | --- |
| Dynamiska webbplatser och val av teknik | Beskriv hur JavaScript-koden i routen och i EJS-mallen körs på servern och vad som skickas till webbläsaren. |
| Dokumentation | Kommentera dina funktioner och beskriv vad modulen med funktioner innehåller. |
| Grundläggande JavaScript på servern | Använd loopar, villkor, arrayer, objekt och funktioner i routes och EJS-vyer. |
| HTTP och samspel mellan klient och server | Kontrollera inskickade fält i en `POST`-route och skicka användaren vidare med `res.redirect()`. |
| Teckenkodning | Förklara skillnaden mellan ASCII och UTF-8 och ange UTF-8 i mallar och när du läser och skriver filer. |
| Kodpraxis och separation av logik | Lägg funktioner i en egen modul och hämta dem med `import`. |
| Kvalitetssäkring | Prova formulären med tomma fält, blanksteg och specialtecken. |
| Grundläggande säkerhet | Kontrollera indata på servern och skriv ut text med `<%= %>`. Förklara varför lösenord inte ska sparas i klartext. |

## Förmågor som du tränar

| Förmåga | Exempel från momentet |
| --- | --- |
| Förklara tekniken | Förklara hur teckenkodning påverkar text som skickas mellan webbläsare och server. |
| Planera och utvärdera | Bestäm vilka uppgifter registreringsformuläret behöver och prova vad som händer när något saknas. |
| Strukturera och skriva kod | Dela upp koden i funktioner och moduler med namn som visar vad de gör. |
| Hantera indata och säkerhet | Kontrollera formulärdata och identifiera risker som XSS och lösenord i klartext. |
| Använda fackspråk | Använd begrepp som teckenkodning, objekt, JSON, funktion, modul och route när du redovisar. |

Kursens betygskriterier gäller hela kursen. Skolverkets kriterier beskriver bland annat hur utförligt du förklarar tekniken, hur du strukturerar och testar koden, vilka sårbarheter du identifierar och hur säkert du använder fackspråk.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.
