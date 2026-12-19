---
titel: Förmågor och innehåll i Slutprojekt med Node.js
kurs: webbserverprogrammering-1
moment: 07-slutprojekt
typ: bedömningsstöd
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [nodejs, express, mariadb, projekt, bedömning]
licens: CC-BY-NC-SA-4.0
---

# Förmågor och innehåll i Slutprojekt med Node.js

_Webbserverprogrammering 1 · Moment 7 · Slutprojekt · Bedömningsstöd · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Bedömningsstödet kopplar [slutprojektet](slutprojekt.md) till Webbserverprogrammering nivå 1 (WEBS1000X) i Gy25. Slutprojektet täcker hela nivåns centrala innehåll. 🌐 [Skolverkets ämnesplan](https://syllabuswebb.skolverket.se/subject/WEBS/1/pdf) innehåller nivåns centrala innehåll och betygskriterier.

## Centralt innehåll i momentet

| Område | Så arbetar du med det |
| --- | --- |
| Lösningar och språk för dynamiska webbplatser | Förklara hur webbservern bygger sidorna dynamiskt och motivera ditt val av språk och databashanterare. |
| Utvecklingsprocess | Gör en projektplan med mål, krav och begränsningar, och följ upp den medan du kodar, testar och driftsätter. |
| Dokumentation | Dokumentera hur arbetet gick och hur den färdiga webbplatsen fungerar. |
| Programmering på serversidan | Använd variabler, villkor, loopar, funktioner, formulär och sessioner i Node.js med Express och EJS. |
| Webbserverns och webbplatsens funktionalitet: HTTP | Förklara hur webbläsaren och servern utbyter data med GET, POST, cookies och sessioner. |
| Permanent datalagring i relationsdatabas | Lagra webbplatsens innehåll i en databas med minst två tabeller som hör ihop. |
| God praxis: teckenkodning | Använd UTF-8 i sidorna och `utf8mb4` i databasen och i mysql2, så att å, ä, ö och andra tecken visas rätt. |
| Applikationsarkitektur och separation av logik | Följ en kodstandard och kommentera koden. Lägg databaskoden i en modell skild från routes och EJS-vyer enligt MVC. |
| Kvalitetssäkring | Testa webbplatsens funktioner, säkerhet och kodkvalitet, både med tester och för hand. |
| Säkerhet, hot och sårbarheter | Hitta hot som SQL-injektion, XSS och sessionskapning och skydda webbplatsen mot dem. |

## Förmågor som du tränar

| Förmåga | Delmoment | Exempel från momentet |
| --- | --- | --- |
| Kunskaper om tekniker | Förklara tekniken | Förklara vid redovisningen hur din webbplats fungerar och hur den samspelar med webbläsaren och databasen. |
| Kunskaper om tekniker | Använda fackspråk | Använd begrepp som session, förberedd fråga, hash, teckenkodning, REST API och MVC när du redovisar. |
| Skapa dynamiska webbplatser | Separera logik | Håll presentationen skild från övrig logik, som med `www/models/egytalkModel.js` och `www/routes/` i mallen. |
| Skapa dynamiska webbplatser | Strukturera och skriva kod | Skriv läsbar kod som följer en kodstandard och kommentera den utförligt. |
| Skapa dynamiska webbplatser | Lagra data mellan sidvisningar | Spara inloggningen i en session och användare, inlägg och kommentarer permanent i databasen. |
| Planera, genomföra och utvärdera projekt | Planera och utvärdera | Gör en projektplan och revidera den vid behov. Utvärdera arbetet och resultatet med förslag på förbättringar. |
| Identifiera och förebygga säkerhetsbrister | Identifiera hot | Beskriv sårbarheter i webbplatsen och vilka åtgärder du har vidtagit mot dem. |

## Betygskriterier

Betyget på kursens praktiska delar grundar sig på slutprojektet. Kriterierna finns under rubriken Betygskriterier i 🌐 [Skolverkets ämnesplan för webbserverprogrammering](https://syllabuswebb.skolverket.se/subject/WEBS/1/pdf#page=3). Betygskriterierna gäller ämnet webbserverprogrammering som helhet. De beskriver hur utförligt du förklarar teknikerna, hur komplexa webbplatser du skapar enligt god praxis, hur säkert du planerar, genomför och utvärderar projekt och hur väl du identifierar och förebygger säkerhetsbrister.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.
