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
    roll: original
taggar: [nodejs, express, mariadb, projekt, bedömning]
licens: CC-BY-NC-SA-4.0
---

# Förmågor och innehåll i Slutprojekt med Node.js

Bedömningsstödet kopplar [slutprojektet](slutprojekt.md) till Webbserverprogrammering nivå 1 (WEBS1000X) i Gy25. Slutprojektet krävs för betygen C, B och A och täcker hela nivåns centrala innehåll. 🌐 [Skolverkets ämnesplan](https://syllabuswebb.skolverket.se/subject/WEBS/1/pdf) innehåller nivåns centrala innehåll och betygskriterier.

## Centralt innehåll i momentet

| Område | Så arbetar du med det |
| --- | --- |
| Lösningar och språk för dynamiska webbplatser | Förklara hur webbservern bygger sidorna dynamiskt och motivera ditt val av språk och databashanterare. |
| Utvecklingsprocess | Gör en projektplan med mål, krav och begränsningar, och följ upp den varje vecka medan du kodar, testar och driftsätter. Visa planen och driftsättningens checklista. |
| Dokumentation | Dokumentera arbetet i projektplanen och utvärderingen, och den färdiga webbplatsen i `README.md`. |
| Programmering på serversidan | Använd variabler, villkor, loopar, funktioner, formulär och sessioner i Node.js med Express och EJS. |
| Webbserverns och webbplatsens funktionalitet: HTTP | Förklara hur webbläsaren och servern utbyter data med GET, POST, cookies och sessioner. |
| Webbserverns installation, handhavande och administration | Installera och starta miljön med Docker Compose, anpassa inställningarna för produktion, läs loggarna och uppdatera webbplatsen. |
| Permanent datalagring i relationsdatabas | Lagra webbplatsens innehåll i en databas med minst två tabeller som hör ihop. |
| God praxis: teckenkodning | Använd UTF-8 i sidorna och `utf8mb4` i databasen och i mysql2, så att å, ä, ö och andra tecken visas rätt. |
| Applikationsarkitektur och separation av logik | Följ en kodstandard och kommentera koden. Lägg databaskoden i en modell skild från routes och EJS-vyer enligt MVC. |
| Kvalitetssäkring | Testa webbplatsens funktioner och säkerhet enligt ett testprotokoll och granska kodens kvalitet med en checklista. Automatiska tester är frivilliga. |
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

## Så bedöms projektarbetet

Ämnesplanen har ett kriterium om att planera, genomföra och utvärdera utvecklingsprojekt för betygen E, C och A. Underlaget beror på vilket betyg du siktar på:

| Betyg | Underlag | Det här visar du | Kriteriet |
| --- | --- | --- | --- |
| E och D | Den muntliga redovisningen av [moment 3](../03-mallar-och-sessioner/README.md), [5](../05-databashantering/README.md) och [6](../06-nodejs-och-mariadb/README.md) | Berätta hur du planerade uppgifterna, vad du ändrade på vägen, hur du testade lösningarna och vad du skulle förbättra. | E: ”med viss säkerhet” |
| C, B och A | Slutprojektet | Visa projektplanen med uppföljning, testprotokollet, driftsättningen och utvärderingen, och motivera dina val. | C: ”med säkerhet”, A: ”med god säkerhet” |

[Projektarbete med Node.js](projektarbete.md) beskriver arbetssättet för alla betyg.

## Betygskriterier

För betygen C, B och A bedöms projektarbetet genom slutprojektet. För E och D bedöms projektarbetet genom den muntliga redovisningen av [moment 3](../03-mallar-och-sessioner/README.md), [5](../05-databashantering/README.md) och [6](../06-nodejs-och-mariadb/README.md). För E och D ska du också redovisa [moment 2](../02-mer-om-nodejs/README.md) och [4](../04-sakerhet/README.md). [Moment 4](../04-sakerhet/README.md) krävs för alla godkända betyg. Se [slutprojektet](slutprojekt.md) för samtliga krav. Kriterierna finns under rubriken `Betygskriterier` i 🌐 [Skolverkets ämnesplan för webbserverprogrammering](https://syllabuswebb.skolverket.se/subject/WEBS/1/pdf#page=3). Betygskriterierna gäller ämnet webbserverprogrammering som helhet. De beskriver hur utförligt du förklarar teknikerna, hur komplexa webbplatser du skapar enligt god praxis, hur säkert du planerar, genomför och utvärderar projekt och hur väl du identifierar och förebygger säkerhetsbrister.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.
