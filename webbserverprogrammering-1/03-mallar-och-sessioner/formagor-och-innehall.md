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
taggar: [php, sessioner, page-controller, bedömning, gy11]
---

# Förmågor och innehåll i mallar, sessioner och filhantering

_Webbserverprogrammering 1 · Moment 3 · Mallar, sessioner och filhantering · Bedömningsstöd · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Bedömningsstödet kopplar [genomgången](mallar-och-sessioner.md) och [uppgifterna](uppgifter.md) till Webbserverprogrammering 1 (WESWEB01) för elever som läser enligt Gy11. [Skolverkets ämnesplan](https://syllabuswebb.skolverket.se/subject/WES/2/pdf) innehåller hela kursens centrala innehåll och betygskriterier.

## Centralt innehåll i momentet

| Område | Så arbetar du med det |
| --- | --- |
| Dynamiska webbplatser och val av teknik | Beskriv hur en page controller bygger sidan på servern utifrån värdet i adressen. |
| Utvecklingsprocess | Gör om startmallen steg för steg och prova varje sida innan du går vidare. |
| Dokumentation | Kommentera mallens delar och beskriv hur sidorna länkas in. |
| Grundläggande PHP | Använd `include`, `switch`, sessioner och funktioner för filhantering. |
| HTTP och samspel mellan klient och server | Förklara hur sessions-id:t i en cookie gör att servern känner igen besökaren mellan sidorna. |
| Kodpraxis och separation av logik | Dela upp sidan i sidhuvud, meny, innehåll och sidfot i egna filer. |
| Kvalitetssäkring | Prova inloggningen med rätt och fel uppgifter och kontrollera att utloggningen tömmer sessionen. |
| Grundläggande säkerhet | Tillåt bara kända sidor i page controllern, hasha lösenord och koda text från besökare vid utskrift. |

## Förmågor som du tränar

| Förmåga | Exempel från momentet |
| --- | --- |
| Förklara tekniken | Förklara skillnaden mellan sessioner och cookies och var data sparas. |
| Planera och utvärdera | Planera vilka sidor och menyval webbplatsen ska ha och vad inloggade besökare ska se. |
| Separera logik | Håll layouten i mallen och innehållet i separata filer. |
| Strukturera och skriva kod | Ge filer, variabler och sessionsnycklar namn som visar vad de innehåller. |
| Lagra data mellan sidvisningar | Använd sessioner för inloggningen och filer för besöksräknaren och klotterplanket. |
| Identifiera hot | Beskriv risker som otillåtna sidor i `include`, lösenord i klartext och XSS i klotterplanket. |
| Använda fackspråk | Använd begrepp som page controller, session, cookie och hash när du redovisar. |

Kursens betygskriterier gäller hela kursen. Skolverkets kriterier beskriver bland annat hur utförligt du förklarar tekniken, hur väl du separerar logiken, hur du lagrar data mellan sidvisningar och vilka sårbarheter du identifierar.

## Läs mer

### Filmer

- [Länka in i mall med PHP (Page Controller)](https://youtu.be/mVemrJfW8-4) visar hur du gör om en webbplats till en mall.
- [Sessioner och inloggning](https://youtu.be/5mtn6e3dNPs) visar hur sessioner fungerar.
- [Inloggning till vår PHP-mall](https://youtu.be/gg9n_I4GrFg) visar hur du lägger till inloggning i mallen.
- [Filhantering](https://youtu.be/uqRAFbYKpHU) visar hur du läser och skriver filer med PHP.

### Presentationer

- [Mallar och PageController](https://docs.google.com/presentation/d/1SGRiKESwdkWx8q5UX6tj-pxmtMeRnDuOCGTT5u3OyFY/edit?usp=sharing) visar hur en page controller länkar in sidor i en mall.
- [Sessioner med PHP](https://docs.google.com/presentation/d/119Ejw3WRkT-WEk3_R8tSv12Xm3T3ZcqpprTkXdUgE-4/edit?usp=sharing) visar hur sessioner håller reda på besökaren.

### Kod och filer

- [pagecontroller](kod/pagecontroller/README.md) är startmallen som momentet bygger på.
