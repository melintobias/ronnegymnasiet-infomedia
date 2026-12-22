---
titel: Slutprojekt med Node.js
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
taggar: [nodejs, express, ejs, mariadb, sessioner, säkerhet, mvc, projekt, redovisning]
licens: CC-BY-NC-SA-4.0
---

# Slutprojekt med Node.js

## Betyg E–D

**Krävs för betygen E och D.** Redovisa uppgifterna i [moment 3](../03-mallar-och-sessioner/README.md), [5](../05-databashantering/README.md) och [6](../06-nodejs-och-mariadb/README.md) muntligt:

- [Moment 3: Mallar, sessioner och filhantering](../03-mallar-och-sessioner/README.md)
- [Moment 5: Databashantering](../05-databashantering/README.md)
- [Moment 6: Node.js, Express och MariaDB](../06-nodejs-och-mariadb/README.md)

Berätta vid redovisningen också hur du har arbetat med uppgifterna:

- hur du planerade arbetet och vad du ändrade på vägen
- hur du testade att lösningarna fungerar och är säkra
- vad du är nöjd med och vad du skulle förbättra.

[Projektarbete](projektarbete.md) hjälper dig att förbereda dig. Du behöver inte lämna in något extra. Redovisningen görs innan slutprojektet börjar.

För betygen E och D ska även uppgifterna i [moment 2](../02-mer-om-nodejs/README.md) och [4](../04-sakerhet/README.md) vara klara och redovisade. Lämna in teorisvaren och redovisa de praktiska uppgifterna enligt lärarens instruktioner. De övriga momenten ska också vara klara, och du ska ha godkänt på provet i SQL.

**Krävs för betygen C, B och A.** Gör slutprojektet nedan. Du kan också göra det för att visa dina kunskaper i ett sammanhållet projekt. Uppgifter märkta **C-nivå** eller **A-nivå** ger möjlighet att visa kunnande på motsvarande betygsnivå. Uppgifter märkta ⭐ **Fördjupning** är frivilliga.

## Projektet

Gör klart EGY Talk med projektmallen 💻 [egytalk-templet-nodejs](https://github.com/ByHe/egytalk-templet-nodejs). Du kan också göra en helt egen webblösning, till exempel ditt gymnasiearbete om det är en dynamisk webbapplikation. Stäm alltid av en egen projektidé med din lärare innan du börjar. Webblösningen ligger till grund för ditt betyg på kursens praktiska delar.

Om du bygger vidare på EGY Talk använder du databasen `egytalk` från [moment 5](../05-databashantering/databashantering.md#skapa-en-egen-databas-med-tabeller-egytalk). Exportera den som en `.sql`-fil och importera den i projektmallen med phpMyAdmin. Mallens README beskriver hur.

Exportera databasen medan det gamla projektet är igång. Stoppa sedan projektet med `docker compose down` i dess mapp innan du startar mallen. Kursens mallar ger containrarna samma namn, så bara ett projekt kan köras åt gången.

Ändra portarna i mallens `.env` innan du startar miljön första gången. Mallen har enkla standardlösenord, och med `127.0.0.1` når bara din egen dator webbplatsen och phpMyAdmin:

```dotenv
PORT=127.0.0.1:80
PMA_PORT=127.0.0.1:8080
```

Mallen har redan en `egytalkModel.js`, och filen med databasanslutningen heter `db.js`. Ersätt inte mallens modell med din från [moment 6](../06-nodejs-och-mariadb/README.md). Ersätt mallens motsvarande funktioner med dina egna, en i taget. Lägg bara till en funktion om den saknas, till exempel `deletePost`. Behåll mallens `import`-rader.

### Det här ska ingå

- **Kodkvalitet och struktur:** Koden ska vara välskriven, väldokumenterad och följa en konsekvent kodstandard. Skriv hellre lite välskriven kod än mycket rörig kod.
- **Webbsidor och mallar:** Flera enkla, välskrivna webbsidor med HTML, CSS, Node.js, Express och EJS. Använd gärna återanvändbara delmallar som `header.ejs`, `nav.ejs` och `footer.ejs`.
- **Relationsdatabas:** En databas i MariaDB med minst två tabeller som hör ihop, men helst inte för många. EGY Talk har till exempel `user`, `post` och `comment` med referensintegritet.
- **Sessioner:** Använd express-session för något meningsfullt, till exempel inloggning och behörighetskontroll.
- **Teckenkodning:** Å, ä och ö ska fungera genom hela kedjan. Se till att `<meta charset="UTF-8">` finns en gång i `<head>` på varje färdig HTML-sida. Spara filerna i UTF-8 och använd `utf8mb4` med kollationeringen `utf8mb4_swedish_ci` i MariaDB och `charset: 'utf8mb4'` i mysql2.
- **Skydd mot SQL-injektioner och XSS:** Använd alltid förberedda frågor (`pool.execute()` med `?`). Skriv alltid ut användardata med `<%= ... %>` i EJS, aldrig med `<%- ... %>`.

### Det här bör också ingå

Punkterna är viktiga för betygen C–A.

- **Separation av logik (MVC):** Presentationslogiken är tydligt skild från övrig logik och från databaskoden. Modellen är `www/models/db.js` och `www/models/egytalkModel.js`, kontrollerna och routes finns i `www/controllers/` och `www/routes/`, och vyerna är EJS-mallarna i `www/views/`.
- **Användarhantering:** Användare kan till exempel skapa konto, logga in och logga ut.
- **Dynamiskt innehåll:** Användare kan påverka innehållet i databasen, till exempel skriva inlägg, kommentera, söka efter användare eller ändra och ta bort sitt eget innehåll.
- **Lösenord, sessioner och behörighet:** Hasha lösenord med `bcrypt.hash()` och kontrollera dem med `bcrypt.compare()`. Skicka aldrig lösenordshashen till klienten. Skapa ett nytt sessions-id vid inloggning med `req.session.regenerate()` och skydda sessionscookien med `httpOnly` och `sameSite`. Anslut med en egen databasanvändare, inte `root`. Validera indata. Om du använder EGY Talk-mallen behöver du komplettera `loginUser()`, `registerUser()` och `POST /api/auth`. Kontrollera att textfälten innehåller strängar innan du anropar `trim()` och avvisa lösenord som är längre än 72 byte med hjälp av `Buffer.byteLength()`, som i [moment 6](../06-nodejs-och-mariadb/nodejs-och-mariadb.md). Lägg serverkod och vyer utanför `www/public/`.
- **A-nivå.** ⭐ **Fördjupning.** Lägg till skyddade REST API:er i `www/routes/apiRoutes.js` som svarar med JSON, CSRF-skydd i formulären eller mer avancerad databaslogik.

Genomgångarna i [moment 4](../04-sakerhet/sakerhet.md) och [moment 6](../06-nodejs-och-mariadb/nodejs-och-mariadb.md) visar hur du gör.

### Kodstandard, planering och testning

Följ [Projektarbete med Node.js](projektarbete.md). Där finns mallar och exempel.

- **Kodstandard och läsbarhet:** Ge variabler, funktioner och routes tydliga namn. Använd konsekventa indrag och lagom med tomrum. Kommentera koden, gärna med JSDoc, och dela upp större kodavsnitt i mindre moduler med `import` och `export`.
- **Projektplan:** Skriv planen innan du börjar koda och stäm av den med din lärare. Den ska innehålla mål, krav, begränsningar, struktur och design samt en tidsplan. Beskriv syftet, funktionerna, routes, vyer och databasens struktur. Följ upp planen varje vecka.
- **Dokumentation:** Beskriv i `README.md` vad webbplatsen gör, hur den startas och hur den är uppbyggd.
- **Testprotokoll:** Gör minst fem funktionstester och tre säkerhetstester. Testa till exempel tomma eller felaktiga formulär, felaktiga inloggningar, skyddade sidor när du är utloggad, HTML-kodning vid utskrift och Å, Ä och Ö. Visa minst ett fel eller en förbättring som testerna ledde till.
- **Utvärdering:** Jämför resultatet med målet, kraven och tidsplanen, och motivera vad du skulle förbättra.

### Driftsättning

Driftsätt webbplatsen på en egen server eller i en produktionslik miljö på datorn. Läser du TE3INF väljer du i första hand din egen server. Följ [Driftsätt webbplatsen](projektarbete.md#driftsätt-webbplatsen) och fyll i checklistan. Förklara vid redovisningen hur utvecklings- och produktionsmiljön skiljer sig åt och varför.

[Förmågor och innehåll i Slutprojekt med Node.js](formagor-och-innehall.md) visar vad som bedöms.

## Inlämning och redovisning

Lämna in projektet enligt lärarens instruktioner. Inlämningen ska innehålla:

- koden och `README.md`
- projektplanen med uppföljning, testprotokollet, driftsättningens checklista och utvärderingen i mappen `docs`
- databasen som en `.sql`-fil med påhittade användare.

Stoppa Docker-miljön med `docker compose down` innan du packar eller lämnar in projektet, så att inga databasfiler är låsta. Lämnar du in projektet som en zip-fil tar du först bort mappen `www/node_modules`, mappen `db/` och filen `.env` ur kopian som du packar. Databasen följer i stället med som `.sql`-filen som du har exporterat från phpMyAdmin.

Du redovisar projektet muntligt. Visa webbplatsen och förklara hur koden, MVC-strukturen, databasen, sessionerna och säkerhetsåtgärderna fungerar. Berätta också hur du planerade, testade och utvärderade arbetet.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.
