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
taggar: [nodejs, express, ejs, formulär, bedömning, gy11]
---

# Förmågor och innehåll i formulär och Express

_Webbserverprogrammering 1 · Moment 1 · Formulär och Express · Bedömningsstöd · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Bedömningsstödet kopplar [genomgången](formular-och-express.md) och [uppgifterna](uppgifter.md) till Webbserverprogrammering 1 (WESWEB01) för elever som läser enligt Gy11. 🌐 [Skolverkets ämnesplan](https://syllabuswebb.skolverket.se/subject/WES/2/pdf) innehåller hela kursens centrala innehåll och betygskriterier.

## Centralt innehåll i momentet

| Område | Så arbetar du med det |
| --- | --- |
| Dynamiska webbplatser och val av teknik | Beskriv hur Express tar emot ett anrop, hur EJS skapar HTML och vad webbläsaren till slut får. |
| Utvecklingsprocess och kvalitetssäkring | Bygg ett formulär med ett tydligt syfte. Prova vad som händer med giltiga värden och med utelämnade fält. |
| Grundläggande JavaScript på servern | Använd `const`, `let`, beräkningar och villkor när du behandlar inskickade värden. |
| HTTP och samspel mellan klient och server | Jämför hur en länk och ett formulär skickar värden med `GET` respektive `POST`, och hur Express läser dem med `req.query` och `req.body`. |
| Teckenkodning | Ange UTF-8 i HTML och kontrollera att svenska tecken visas korrekt. |
| Kodpraxis och separation av logik | Ge formulärfält tydliga namn. Lägg mottagningen i routen i `server.js` och presentationen i EJS-vyn. |

## Förmågor som du tränar

| Förmåga | Exempel från momentet |
| --- | --- |
| Förklara tekniken | Följ ett formulärvärde från HTML-fältet via routen i Express till EJS-vyn och tillbaka till webbläsaren. |
| Planera och utvärdera | Bestäm vilka uppgifter quizet ska samla in. Prova olika svar och jämför poängen med det förväntade resultatet. |
| Strukturera och skriva kod | Håll frågorna i formuläret och rättningen på servern. Ge fält och variabler namn som visar vad de innehåller. |
| Hantera indata | Omvandla tal med `Number()` före en beräkning och skriv ut användarens text med `<%= %>`, så att den visas som text i HTML. |
| Använda fackspråk | Förklara skillnaden mellan klient, server, route, anrop och svar när du redovisar. |

Kursens betygskriterier gäller hela kursen. Skolverkets kriterier beskriver bland annat hur utförligt du förklarar tekniken, hur du strukturerar och testar koden samt hur säkert du använder fackspråk.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.
