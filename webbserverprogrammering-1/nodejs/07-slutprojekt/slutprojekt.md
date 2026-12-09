## **Betyg E – D**

För dig som har som mål att klara kursen på betygsnivå **E – D** räcker det att redovisa **Moment 3, 5 och 6** muntligt. Övriga moment i kursen ska också vara klara samt provet på SQL med godkänt resultat. För betygsnivå **C – A** (eller om du vill visa dina kunskaper i ett sammanhållet projekt) genomför du slutprojektet nedan.

## **Projektet**

Slutför projektet **EGY Talk** utifrån projektmallen [<u>egytalk-templet-nodejs</u>](https://github.com/ByHe/egytalk-templet-nodejs) som finns tillgänglig i planeringen, **eller** gör en enskild helt egen webblösning – exempelvis ditt gymnasiearbete om det omfattar en dynamisk webbapplikation (stäm alltid av egen projektidé med din lärare innan du börjar).

**Tips om databasen:** Om du bygger vidare på EGY Talk utgår du från databasen egytalk som skapades i **Moment 5** och importerar den via phpMyAdmin. Din webblösning ligger som grund för ditt slutbetyg på kursens praktiska delar.

### **Följande skall ingå i din webbplats**

- **Kodkvalitet och struktur:** Koden **SKALL** vara välskriven, väl dokumenterad och följa en konsekvent kodstandard. *Hellre mindre, ren och välskriven kod än mycket och rörig kod.*

- **Webbsidor och mallar:** Flera enkla och välskrivna webbsidor byggda med **HTML, CSS, Node.js, Express och EJS** (använd gärna återanvändbara partials som header.ejs, nav.ejs och footer.ejs).

- **Relationsdatabas:** Databas i **MariaDB** med **minst två relaterade tabeller**, helst inte för många (i EGY Talk används t.ex. user, post och comment med referensintegritet).

- **Sessioner:** express-session ska användas på ett meningsfullt sätt (t.ex. inloggning och behörighetskontroll).

- **Teckenkodning:** Hänsyn ska tas till problem med teckenkodning så att å, ä, ö fungerar genom hela kedjan (\<meta charset="UTF-8"\> i alla EJS-mallar, filer sparade i UTF-8 samt utf8mb4 / utf8mb4_swedish_ci i MariaDB och mysql2/promise).

### **Följande bör även ingå (viktigt för högre betyg C – A)**

- **Separation av logik (MVC):** Presentationslogiken är tydligt skild från applikationens övriga logik och databaskommunikation – **Model** (www/models/db.js och www/models/egytalkModel.js), **Controller / Routes** (www/routes/ och www/controllers/) samt **View** (EJS-mallar i www/views/).

- **Användarhantering:** Systemet kan hantera användare (t.ex. skapa konto, logga in och logga ut).

- **Dynamiskt innehåll:** Användare kan påverka innehållet i databasen (t.ex. skapa inlägg, kommentera, söka användare eller uppdatera/radera eget innehåll).

- **Säkerhet – SQL-injektioner och XSS:** Använd alltid prepared statements (pool.execute() med ?) i SQL och skriv alltid ut användardata med \<%= ... %\> i EJS (aldrig \<%- ... %\> på användardata).

- **Säkerhet – Lösenord, sessioner och behörighet:** Hasha lösenord med bcrypt.hash() och verifiera med bcrypt.compare() (returnera aldrig lösenordshashen). Förnya sessions-ID vid inloggning (req.session.regenerate()), skydda cookies (httpOnly, sameSite), anslut med egen databasanvändare (inte root), validera indata och håll serverkod/vyer utanför www/public/.

- **Frivillig fördjupning (A-nivå):** Komplettera gärna med skyddade REST API-endpoints i www/routes/apiRoutes.js som returnerar JSON, CSRF-skydd i formulär eller mer avancerad databaslogik.

## **Kodstandard, planering och testning**

- **Kodstandard och läsbarhet:** Tänk på tydlig namngivning av variabler, funktioner och routes, konsekventa indrag, lagom med luft, tydliga kommentarer (gärna JSDoc) samt att dela upp större kodblock i mindre logiska moduler med ES Modules (import/export).

- **Planering och dokumentation:** Gör en kort projektplan innan du kodar (applikationens syfte, funktioner, routes/vyer och databasstruktur) samt en kort dokumentation och utvärdering av ditt färdiga resultat.

- **Testning:** Testa applikationen noggrant – t.ex. tomma eller felaktiga formulär, ogiltiga inloggningar, åtkomst till skyddade sidor som utloggad, XSS-försök och svenska tecken (å, ä, ö).

## **Inlämning och redovisning**

Stoppa Docker-miljön med docker compose down innan du packar eller lämnar in projektet så att inga databasfiler är låsta. Ta bort mappen www/node_modules om du lämnar in som ZIP-fil, och se till att databasen följer med (via db/-mappen eller en exporterad .sql-fil från phpMyAdmin).

**Redovisning sker muntligt**, där du visar upp din webbplats och kan förklara hur kod, MVC-struktur, databas, sessioner och säkerhetsåtgärder fungerar.
