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
taggar: [nodejs, express, ejs, säkerhet, bedömning, gy11]
---

# Förmågor och innehåll i Mer säkerhet med Node.js

_Webbserverprogrammering 1 · Moment 4 · Mer säkerhet · Bedömningsstöd · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Bedömningsstödet kopplar [genomgången](sakerhet.md) och [uppgifterna](uppgifter.md) till Webbserverprogrammering 1 (WESWEB01) för elever som läser enligt Gy11. 🌐 [Skolverkets ämnesplan](https://syllabuswebb.skolverket.se/subject/WES/2/pdf) innehåller hela kursens centrala innehåll och betygskriterier.

Momentet behövs för att nå betyget C eller A på förmågan att identifiera hot och motverka attacker.

## Centralt innehåll i momentet

| Område | Så arbetar du med det |
| --- | --- |
| Dynamiska webbplatser och val av teknik | Beskriv vilka delar av en webbplats med Express och EJS som körs på servern och vilka som körs i webbläsaren, och var attackerna sker. |
| Utvecklingsprocess | Planera vilka skydd webbplatsen behöver och prova dem innan du går vidare. |
| Dokumentation | Beskriv vilka hot du har skyddat webbplatsen mot och hur skydden fungerar. |
| Grundläggande JavaScript på servern | Använd `bcrypt.hash()`, `bcrypt.compare()`, validering av `req.body`, `<%= %>` och inställningar i express-session. |
| HTTP och samspel mellan klient och server | Förklara hur TLS och HTTPS skyddar trafiken och hur sessions-id:t i cookien `connect.sid` kan kapas. |
| Kodpraxis och separation av logik | Lägg lösenordshashar och andra känsliga filer i ES-moduler utanför `www/public/` och håll routes i Express och vyer i EJS isär. |
| Kvalitetssäkring | Prova att skicka skadlig indata, till exempel ett `<script>`-element eller ett formulär med fel token, och kontrollera att skydden fungerar. |
| Grundläggande säkerhet | Identifiera XSS, CSRF, path traversal och sessionskapning, och motverka dem med kodning av utdata, token, vitlistor och säkra sessionsinställningar. |

## Förmågor som du tränar

| Förmåga | Exempel från momentet |
| --- | --- |
| Förklara tekniken | Förklara skillnaden mellan en hash och kryptering och hur TLS hänger ihop med HTTPS. |
| Planera och utvärdera | Gå igenom en tidigare uppgift och lista dess sårbarheter. Utvärdera vilka skydd som fungerade. |
| Separera logik | Håll användaruppgifter och lösenordshashar i en egen modul utanför webbroten. |
| Strukturera och skriva kod | Samla kontrollen av indata och token på ett ställe i stället för att upprepa den i varje route. |
| Lagra data mellan sidvisningar | Spara inloggningen och CSRF-token i sessionen och byt sessions-id när besökaren loggar in. |
| Identifiera hot | Beskriv hur XSS, CSRF, path traversal och sessionskapning går till och vilka åtgärder som motverkar dem. |
| Använda fackspråk | Använd begrepp som hash, salt, token, sessionskapning, XSS, CSRF och path traversal när du redovisar. |

Kursens betygskriterier gäller hela kursen. Skolverkets kriterier beskriver bland annat hur många sårbarheter du identifierar och hur avancerade åtgärder du vidtar för att förhindra att produkten utnyttjas.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.
