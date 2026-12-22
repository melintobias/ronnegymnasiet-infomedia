---
titel: Slutprojekt
kurs: webbserverprogrammering-1
moment: 07-slutprojekt
typ: uppgift
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: original
taggar: [php, mariadb, sessioner, säkerhet, projekt, redovisning]
licens: CC-BY-NC-SA-4.0
---

# Slutprojekt

## Betyg E–D

**Krävs för betygen E och D.** Redovisa uppgifterna i [moment 3](../03-mallar-och-sessioner/README.md), [5](../05-databashantering/README.md) och [6](../06-php-och-mysql/README.md) muntligt:

- [Moment 3: Mallar, sessioner och filhantering](../03-mallar-och-sessioner/README.md)
- [Moment 5: Databashantering](../05-databashantering/README.md)
- [Moment 6: PHP och MySQL](../06-php-och-mysql/README.md)

Berätta vid redovisningen också hur du har arbetat med uppgifterna:

- hur du planerade arbetet och vad du ändrade på vägen
- hur du testade att lösningarna fungerar och är säkra
- vad du är nöjd med och vad du skulle förbättra.

[Projektarbete](projektarbete.md) hjälper dig att förbereda dig. Du behöver inte lämna in något extra. Redovisningen görs innan slutprojektet börjar.

För betygen E och D ska även uppgifterna i [moment 2](../02-mer-om-php/README.md) och [4](../04-sakerhet/README.md) vara klara och redovisade. Lämna in teorisvaren och redovisa de praktiska uppgifterna enligt lärarens instruktioner. De övriga momenten ska också vara klara, och du ska ha godkänt på provet i SQL.

**Krävs för betygen C, B och A.** Gör slutprojektet nedan. Du kan också göra det för att visa dina kunskaper i ett sammanhållet projekt.

## Projektet

Gör klart EGY Talk med 💻 [startmallen egytalk-template](kod/egytalk-template/README.md). Du kan också göra en helt egen webblösning, till exempel ditt gymnasiearbete om det handlar om en webbplats. Webblösningen ligger till grund för ditt betyg på kursens praktiska delar.

Webbplatsen ska ha:

- några enkla, välskrivna webbsidor med HTML, CSS och PHP
- en databas med minst två tabeller, men helst inte för många
- sessioner för något ändamål
- rätt hantering av teckenkodning
- väldokumenterad kod som följer en kodstandard[^kodstandard]
- skydd mot SQL-injektioner: förberedda frågor med platshållare för alla värden som kommer från användaren
- skydd mot XSS: text från användare skrivs ut med `htmlspecialchars()`

Skriv hellre lite välskriven kod än mycket kod. Ge variabler tydliga namn och använd konsekventa indrag och lagom med tomrum. Kommentera koden och dela upp långa kodavsnitt i mindre, logiska delar.

Webbplatsen bör även:

- ta hänsyn till säkerheten även i övrigt, till exempel skydda mot CSRF och sessionskapning
- hantera användare
- låta användarna påverka innehållet
- separera logiken från användargränssnittet, som `dbFunctions.php` och `DbEgyTalk.php` i mallen

### Planering, dokumentation och testning

Följ [Projektarbete](projektarbete.md). Där finns mallar och exempel.

- **Projektplan:** Skriv planen innan du börjar koda och stäm av den med din lärare. Den ska innehålla mål, krav, begränsningar, struktur och design samt en tidsplan. Beskriv syftet, funktionerna, sidorna och databasens struktur. Följ upp planen varje vecka.
- **Dokumentation:** Beskriv i `README.md` vad webbplatsen gör, hur den startas och hur den är uppbyggd.
- **Testprotokoll:** Gör minst fem funktionstester och tre säkerhetstester. Testa till exempel tomma eller felaktiga formulär, felaktiga inloggningar, skyddade sidor när du är utloggad, HTML-kodning vid utskrift och Å, Ä och Ö. Visa minst ett fel eller en förbättring som testerna ledde till.
- **Utvärdering:** Jämför resultatet med målet, kraven och tidsplanen, och motivera vad du skulle förbättra.

### Driftsättning

Driftsätt webbplatsen på en egen server eller i en produktionslik miljö på datorn. Läser du TE3INF väljer du i första hand din egen server. Följ [Driftsätt webbplatsen](projektarbete.md#driftsätt-webbplatsen) och fyll i checklistan. Förklara vid redovisningen hur utvecklings- och produktionsmiljön skiljer sig åt och varför.

[Förmågor och innehåll i Slutprojekt](formagor-och-innehall.md) visar vad som bedöms.

## Inlämning och redovisning

Lämna in projektet enligt lärarens instruktioner. Inlämningen ska innehålla:

- koden och `README.md`
- projektplanen med uppföljning, testprotokollet, driftsättningens checklista och utvärderingen i mappen `docs`
- databasen som en `.sql`-fil med påhittade användare.

Lämnar du in projektet som en zip-fil utelämnar du mappen `db/` och filen `.env`.

Du redovisar projektet muntligt. Visa webbplatsen och förklara hur koden, databasen, sessionerna och säkerhetsåtgärderna fungerar. Berätta också hur du planerade, testade och utvärderade arbetet.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

[^kodstandard]: PHP-FIG:s 📖 [PER Coding Style](https://www.php-fig.org/per/coding-style/) är en vanlig kodstandard för PHP. Den ersätter PSR-12.
