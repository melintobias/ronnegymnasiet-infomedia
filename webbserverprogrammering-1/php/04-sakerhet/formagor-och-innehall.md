---
titel: Förmågor och innehåll i Mer säkerhet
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
taggar: [php, säkerhet, xss, csrf, lfi, bedömning]
---

# Förmågor och innehåll i Mer säkerhet

_Webbserverprogrammering 1 · Moment 4 · Mer säkerhet · Bedömningsstöd · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Bedömningsstödet kopplar [genomgången](sakerhet.md) och [uppgifterna](uppgifter.md) till Webbserverprogrammering nivå 1 (WEBS1000X) i Gy25.[^gy11] 🌐 [Skolverkets ämnesplan](https://syllabuswebb.skolverket.se/subject/WEBS/1/pdf) innehåller hela nivåns centrala innehåll och betygskriterier.

Momentet behövs för att nå betyget C eller A på förmågan att identifiera och förebygga säkerhetsbrister.

## Centralt innehåll i momentet

| Område | Så arbetar du med det |
| --- | --- |
| Lösningar och språk för dynamiska webbplatser | Beskriv vilka delar av en PHP-webbplats som körs på servern och vilka som körs i webbläsaren, och var attackerna sker. |
| Utvecklingsprocess | Planera vilka skydd webbplatsen behöver och prova dem innan du går vidare. |
| Dokumentation | Beskriv vilka hot du har skyddat webbplatsen mot och hur skydden fungerar. |
| Programmering på serversidan | Använd `password_hash()`, `password_verify()`, `filter_input()`, `htmlspecialchars()` och sessionsfunktioner. |
| Webbserverns och webbplatsens funktionalitet: HTTP | Förklara hur TLS skyddar trafiken och hur sessions-id:t i en cookie kan kapas. |
| God praxis: teckenkodning | Förklara hur `htmlspecialchars()` kodar tecken som `<`, `>` och `"` så att webbläsaren visar dem som text. |
| Applikationsarkitektur och separation av logik | Lägg lösenordshashar och andra känsliga filer utanför webbroten och läs in dem med `require`. |
| Kvalitetssäkring | Prova att skicka skadlig indata, till exempel ett `<script>`-element eller ett formulär utan token, och kontrollera att skydden fungerar. |
| Säkerhet, hot och sårbarheter | Identifiera XSS, CSRF, LFI och sessionskapning, och motverka dem med kodning av utdata, token, tillåtna värden och säkra sessionsinställningar. |

## Förmågor som du tränar

| Förmåga | Delmoment | Exempel från momentet |
| --- | --- | --- |
| Kunskaper om tekniker | Förklara tekniken | Förklara skillnaden mellan en hash och kryptering och hur TLS hänger ihop med HTTPS. |
| Kunskaper om tekniker | Använda fackspråk | Använd begrepp som hash, salt, token, sessionskapning, XSS, CSRF och LFI när du redovisar. |
| Skapa dynamiska webbplatser | Separera logik | Håll användaruppgifter och lösenordshashar i en egen fil utanför webbroten. |
| Skapa dynamiska webbplatser | Strukturera och skriva kod | Samla kontrollen av indata och token på ett ställe i stället för att upprepa den på varje sida. |
| Skapa dynamiska webbplatser | Lagra data mellan sidvisningar | Spara inloggningen och CSRF-token i sessionen och byt sessions-id när besökaren loggar in. |
| Planera, genomföra och utvärdera projekt | Planera och utvärdera | Gå igenom en tidigare uppgift och lista dess sårbarheter. Utvärdera vilka skydd som fungerade. |
| Identifiera och förebygga säkerhetsbrister | Identifiera hot | Beskriv hur XSS, CSRF, LFI och sessionskapning går till och vilka åtgärder som motverkar dem. |

Betygskriterierna gäller ämnet webbserverprogrammering som helhet. De beskriver hur utförligt du förklarar teknikerna, hur komplexa webbplatser du skapar enligt god praxis, hur säkert du planerar, genomför och utvärderar projekt och hur väl du identifierar och förebygger säkerhetsbrister.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

[^gy11]: Började du gymnasiet före den 1 juli 2025 läser du kursen Webbserverprogrammering 1 (WESWEB01) enligt Gy11. Då gäller det centrala innehållet och betygskriterierna i 🌐 [den äldre ämnesplanen](https://syllabuswebb.skolverket.se/subject/WES/2/pdf).
