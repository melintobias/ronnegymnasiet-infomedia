---
titel: Förmågor och innehåll i Mer säkerhet med Node.js
kurs: webbserverprogrammering-1
moment: 04-sakerhet
typ: bedömningsstöd
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [nodejs, express, ejs, säkerhet, bedömning]
---

# Förmågor och innehåll i Mer säkerhet med Node.js

_Webbserverprogrammering 1 · Moment 4 · Mer säkerhet · Bedömningsstöd · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Bedömningsstödet kopplar [genomgången](sakerhet.md) och [uppgifterna](uppgifter.md) till Webbserverprogrammering nivå 1 (WEBS1000X) i Gy25.[^gy11] 🌐 [Skolverkets ämnesplan](https://syllabuswebb.skolverket.se/subject/WEBS/1/pdf) innehåller hela nivåns centrala innehåll och betygskriterier.

Momentet behövs för att nå betyget C eller A på förmågan att identifiera och förebygga säkerhetsbrister.

## Centralt innehåll i momentet

| Område | Så arbetar du med det |
| --- | --- |
| Lösningar och språk för dynamiska webbplatser | Beskriv vilka delar av en webbplats med Express och EJS som körs på servern och vilka som körs i webbläsaren, och var attackerna sker. |
| Utvecklingsprocess | Planera vilka skydd webbplatsen behöver och prova dem innan du går vidare. |
| Dokumentation | Beskriv vilka hot du har skyddat webbplatsen mot och hur skydden fungerar. |
| Programmering på serversidan | Använd `bcrypt.hash()`, `bcrypt.compare()`, validering av `req.body`, `<%= %>` och inställningar i express-session. |
| Webbserverns och webbplatsens funktionalitet: HTTP | Förklara hur TLS och HTTPS skyddar trafiken och hur sessions-id:t i cookien `connect.sid` kan kapas. |
| Applikationsarkitektur och separation av logik | Lägg lösenordshashar och andra känsliga filer i ES-moduler utanför `www/public/` och håll routes i Express och vyer i EJS isär. |
| Kvalitetssäkring | Prova att skicka skadlig indata, till exempel ett `<script>`-element eller ett formulär med fel token, och kontrollera att skydden fungerar. |
| Säkerhet, hot och sårbarheter | Identifiera XSS, CSRF, path traversal och sessionskapning, och motverka dem med kodning av utdata, token, vitlistor och säkra sessionsinställningar. |

## Förmågor som du tränar

| Förmåga | Delmoment | Exempel från momentet |
| --- | --- | --- |
| Kunskaper om tekniker | Förklara tekniken | Förklara skillnaden mellan en hash och kryptering och hur TLS hänger ihop med HTTPS. |
| Kunskaper om tekniker | Använda fackspråk | Använd begrepp som hash, salt, token, sessionskapning, XSS, CSRF och path traversal när du redovisar. |
| Skapa dynamiska webbplatser | Separera logik | Håll användaruppgifter och lösenordshashar i en egen modul utanför webbroten. |
| Skapa dynamiska webbplatser | Strukturera och skriva kod | Samla kontrollen av indata och token på ett ställe i stället för att upprepa den i varje route. |
| Skapa dynamiska webbplatser | Lagra data mellan sidvisningar | Spara inloggningen och CSRF-token i sessionen och byt sessions-id när besökaren loggar in. |
| Planera, genomföra och utvärdera projekt | Planera och utvärdera | Gå igenom en tidigare uppgift och lista dess sårbarheter. Utvärdera vilka skydd som fungerade. |
| Identifiera och förebygga säkerhetsbrister | Identifiera hot | Beskriv hur XSS, CSRF, path traversal och sessionskapning går till och vilka åtgärder som motverkar dem. |

Betygskriterierna gäller ämnet webbserverprogrammering som helhet. De beskriver hur utförligt du förklarar teknikerna, hur komplexa webbplatser du skapar enligt god praxis, hur säkert du planerar, genomför och utvärderar projekt och hur väl du identifierar och förebygger säkerhetsbrister.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

[^gy11]: Började du gymnasiet före den 1 juli 2025 läser du kursen Webbserverprogrammering 1 (WESWEB01) enligt Gy11. Då gäller det centrala innehållet och betygskriterierna i 🌐 [den äldre ämnesplanen](https://syllabuswebb.skolverket.se/subject/WES/2/pdf).
