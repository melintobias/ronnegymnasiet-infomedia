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
taggar: [php, sessioner, page-controller, bedömning]
---

# Förmågor och innehåll i mallar, sessioner och filhantering

_Webbserverprogrammering 1 · Moment 3 · Mallar, sessioner och filhantering · Bedömningsstöd · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Bedömningsstödet kopplar [genomgången](mallar-och-sessioner.md) och [uppgifterna](uppgifter.md) till Webbserverprogrammering nivå 1 (WEBS1000X) i Gy25.[^gy11] 🌐 [Skolverkets ämnesplan](https://syllabuswebb.skolverket.se/subject/WEBS/1/pdf) innehåller hela nivåns centrala innehåll och betygskriterier.

## Centralt innehåll i momentet

| Område | Så arbetar du med det |
| --- | --- |
| Lösningar och språk för dynamiska webbplatser | Beskriv hur en page controller bygger sidan på servern utifrån värdet i adressen. |
| Utvecklingsprocess | Gör om startmallen steg för steg och prova varje sida innan du går vidare. |
| Dokumentation | Kommentera mallens delar och beskriv hur sidorna länkas in. |
| Programmering på serversidan | Använd `include`, `switch`, sessioner och funktioner för filhantering. |
| Webbserverns och webbplatsens funktionalitet: HTTP | Förklara hur sessions-id:t i en cookie gör att servern känner igen besökaren mellan sidorna. |
| Applikationsarkitektur och separation av logik | Dela upp sidan i sidhuvud, meny, innehåll och sidfot i egna filer. |
| Kvalitetssäkring | Prova inloggningen med rätt och fel uppgifter och kontrollera att utloggningen tömmer sessionen. |
| Säkerhet, hot och sårbarheter | Tillåt bara kända sidor i page controllern. Hasha lösenord och koda text från besökare vid utskrift. |

## Förmågor som du tränar

| Förmåga | Delmoment | Exempel från momentet |
| --- | --- | --- |
| Kunskaper om tekniker | Förklara tekniken | Förklara skillnaden mellan sessioner och cookies och var data sparas. |
| Kunskaper om tekniker | Använda fackspråk | Använd begrepp som page controller, session, cookie och hash när du redovisar. |
| Skapa dynamiska webbplatser | Separera logik | Håll layouten i mallen och innehållet i separata filer. |
| Skapa dynamiska webbplatser | Strukturera och skriva kod | Ge filer, variabler och sessionsnycklar namn som visar vad de innehåller. |
| Skapa dynamiska webbplatser | Lagra data mellan sidvisningar | Använd sessioner för inloggningen och filer för besöksräknaren och klotterplanket. |
| Planera, genomföra och utvärdera projekt | Planera och utvärdera | Planera vilka sidor och menyval webbplatsen ska ha och vad inloggade besökare ska se. |
| Identifiera och förebygga säkerhetsbrister | Identifiera hot | Beskriv risker som otillåtna sidor i `include`, lösenord i klartext och XSS i klotterplanket. |

Betygskriterierna gäller ämnet webbserverprogrammering som helhet. De beskriver hur utförligt du förklarar teknikerna, hur komplexa webbplatser du skapar enligt god praxis, hur säkert du planerar, genomför och utvärderar projekt och hur väl du identifierar och förebygger säkerhetsbrister.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

[^gy11]: Började du gymnasiet före den 1 juli 2025 läser du kursen Webbserverprogrammering 1 (WESWEB01) enligt Gy11. Då gäller det centrala innehållet och betygskriterierna i 🌐 [den äldre ämnesplanen](https://syllabuswebb.skolverket.se/subject/WES/2/pdf).
