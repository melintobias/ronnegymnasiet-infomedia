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
    roll: revision
taggar: [nodejs, express, ejs, mariadb, sessioner, säkerhet, mvc, projekt, redovisning]
licens: CC-BY-NC-SA-4.0
---

# Slutprojekt med Node.js

_Webbserverprogrammering 1 · Moment 7 · Slutprojekt · Uppgift · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

## Betyg E–D

**Krävs för betygen E och D.** Redovisa uppgifterna i moment 3, 5 och 6 muntligt:

- [Moment 3: Mallar, sessioner och filhantering](../03-mallar-och-sessioner/README.md)
- [Moment 5: Databashantering](../05-databashantering/README.md)
- [Moment 6: Node.js, Express och MariaDB](../06-nodejs-och-mariadb/README.md)

För betygen E och D ska även uppgifterna i moment 2 och 4 vara klara och redovisade. Lämna in teorisvaren och redovisa de praktiska uppgifterna enligt lärarens instruktioner. De övriga momenten ska också vara klara, och du ska ha godkänt på provet i SQL.

**Krävs för betygen C och A.** Gör slutprojektet nedan. Du kan också göra det för att visa dina kunskaper i ett sammanhållet projekt.

## Projektet

Gör klart EGY Talk med projektmallen 💻 [egytalk-templet-nodejs](https://github.com/ByHe/egytalk-templet-nodejs). Du kan också göra en helt egen webblösning, till exempel ditt gymnasiearbete om det är en dynamisk webbapplikation. Stäm alltid av en egen projektidé med din lärare innan du börjar. Webblösningen ligger till grund för ditt betyg på kursens praktiska delar.

Om du bygger vidare på EGY Talk använder du databasen `egytalk` från [moment 5](../05-databashantering/databashantering.md#skapa-en-egen-databas-med-tabeller-egytalk). Exportera den som en `.sql`-fil och importera den i projektmallen med phpMyAdmin. Mallens README beskriver hur.

### Det här ska ingå

- **Kodkvalitet och struktur:** Koden ska vara välskriven, väldokumenterad och följa en konsekvent kodstandard. Skriv hellre lite välskriven kod än mycket rörig kod.
- **Webbsidor och mallar:** Flera enkla, välskrivna webbsidor med HTML, CSS, Node.js, Express och EJS. Använd gärna återanvändbara delmallar som `header.ejs`, `nav.ejs` och `footer.ejs`.
- **Relationsdatabas:** En databas i MariaDB med minst två tabeller som hör ihop, men helst inte för många. EGY Talk har till exempel `user`, `post` och `comment` med referensintegritet.
- **Sessioner:** Använd express-session för något meningsfullt, till exempel inloggning och behörighetskontroll.
- **Teckenkodning:** Å, ä och ö ska fungera genom hela kedjan. Ha `<meta charset="UTF-8">` i alla EJS-mallar, spara filerna i UTF-8 och använd `utf8mb4` med kollationeringen `utf8mb4_swedish_ci` i MariaDB och `charset: 'utf8mb4'` i mysql2.

### Det här bör också ingå

Punkterna är viktiga för betygen C–A.

- **Separation av logik (MVC):** Presentationslogiken är tydligt skild från övrig logik och från databaskoden. Modellen är `www/models/db.js` och `www/models/egytalkModel.js`, kontrollerna och routes finns i `www/controllers/` och `www/routes/`, och vyerna är EJS-mallarna i `www/views/`.
- **Användarhantering:** Användare kan till exempel skapa konto, logga in och logga ut.
- **Dynamiskt innehåll:** Användare kan påverka innehållet i databasen, till exempel skriva inlägg, kommentera, söka efter användare eller ändra och ta bort sitt eget innehåll.
- **Skydd mot SQL-injektioner och XSS:** Använd alltid förberedda frågor (`pool.execute()` med `?`). Skriv alltid ut användardata med `<%= ... %>` i EJS, aldrig med `<%- ... %>`.
- **Lösenord, sessioner och behörighet:** Hasha lösenord med `bcrypt.hash()` och kontrollera dem med `bcrypt.compare()`. Skicka aldrig lösenordshashen till klienten. Skapa ett nytt sessions-id vid inloggning med `req.session.regenerate()` och skydda sessionscookien med `httpOnly` och `sameSite`. Anslut med en egen databasanvändare, inte `root`. Validera indata, och lägg serverkod och vyer utanför `www/public/`.
- **Frivillig fördjupning (A):** Lägg gärna till skyddade REST API:er i `www/routes/apiRoutes.js` som svarar med JSON, CSRF-skydd i formulären eller mer avancerad databaslogik.

Genomgångarna i [moment 4](../04-sakerhet/sakerhet.md) och [moment 6](../06-nodejs-och-mariadb/nodejs-och-mariadb.md) visar hur du gör.

### Kodstandard, planering och testning

- **Kodstandard och läsbarhet:** Ge variabler, funktioner och routes tydliga namn. Använd konsekventa indrag och lagom med tomrum. Kommentera koden, gärna med JSDoc, och dela upp större kodavsnitt i mindre moduler med `import` och `export`.
- **Planering och dokumentation:** Skriv en kort projektplan innan du börjar koda. Beskriv syftet, funktionerna, routes och vyer samt databasens struktur. Skriv en kort dokumentation och utvärdering när projektet är klart.
- **Testning:** Testa applikationen noga, till exempel med tomma eller felaktiga formulär, felaktiga inloggningar, skyddade sidor när du är utloggad, XSS-försök och å, ä och ö.

[Förmågor och innehåll i Slutprojekt med Node.js](formagor-och-innehall.md) visar vad som bedöms.

## Inlämning och redovisning

Stoppa Docker-miljön med `docker compose down` innan du packar eller lämnar in projektet, så att inga databasfiler är låsta. Ta bort mappen `www/node_modules` om du lämnar in projektet som en zip-fil. Se till att databasen följer med, antingen i mappen `db/` eller som en `.sql`-fil som du har exporterat från phpMyAdmin.

Du redovisar projektet muntligt. Visa webbplatsen och förklara hur koden, MVC-strukturen, databasen, sessionerna och säkerhetsåtgärderna fungerar.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.
