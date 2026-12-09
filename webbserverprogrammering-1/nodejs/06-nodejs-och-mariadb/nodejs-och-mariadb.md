## 1. Introduktion till detta moment

I detta moment kopplar vi ihop vår webbserver i **Node.js** och **Express** med relationsdatabasen **MariaDB**. Exemplen i början är medvetet avskalade för att fokusera på det viktigaste i varje steg. När du sedan bygger en större webbplats – som slutprojektet EGY Talk – delar vi upp koden i tydliga moduler enligt **MVC-arkitekturen**.

För att kommunicera med MariaDB använder vi npm-paketet mysql2/promise. Fördelarna med mysql2/promise är att vi kan skriva modern, lättläst asynkron kod med async/await samt att vi får inbyggt stöd för **prepared statements** (parametriserade SQL-frågor med ?), vilket skyddar applikationen mot **SQL-injektioner**.

I det här momentet kommer vi att:

- skapa en återanvändbar databasanslutning (www/models/db.js) med anslutningspool,

- hämta och söka data i databasen world och presentera resultatet i EJS-vyer,

- registrera nya användare med hashade lösenord (bcrypt) i databasen egytalk,

- bygga inloggning med sessioner (express-session) samt visa och spara inlägg och kommentarer,

- skapa REST API:er som returnerar JSON-data och strukturera koden enligt MVC.

**Rekommenderad mappstruktur i projektet (docker-node-mysql-basic):**

| **Fil / Mapp** | **Ansvar** |
|----|----|
| www/server.js | Startar Express, konfigurerar middleware (express.urlencoded, express-session, EJS) och kopplar in routes. |
| www/models/db.js | Skapar och exporterar anslutningspoolen till MariaDB. |
| www/models/egytalkModel.js | Innehåller återanvändbara SQL-funktioner (Model i MVC). |
| www/routes/ | Hanterar HTTP-anrop och anropar modellen (Controller/API i MVC). |
| www/views/ | EJS-mallar och partials som genererar HTML till webbläsaren (View i MVC). |

Se till att "type": "module" finns i package.json så att vi kan använda import och export. Installera de paket som behövs i momentet med npm install mysql2 bcrypt express-session.

## 2. Kommunikation mellan Node.js och MariaDB

### 2.1 Kontakta databasen (www/models/db.js)

Först skapar vi en egen modul som sköter anslutningen till databasservern och databasen world. Denna fil importerar vi sedan i vår server och i våra modeller. I stället för en enstaka anslutning skapar vi en **anslutningspool** (createPool) som effektivt hanterar flera samtidiga besökare.

<table style="width:98%;">
<colgroup>
<col style="width: 98%" />
</colgroup>
<tbody>
<tr>
<td><p>// www/models/db.js</p>
<p>import mysql from 'mysql2/promise';</p>
<p>export const pool = mysql.createPool({</p>
<p>host: 'mariadb',</p>
<p>user: 'world',</p>
<p>password: '12345',</p>
<p>database: 'world',</p>
<p>charset: 'utf8mb4'</p>
<p>});</p></td>
</tr>
</tbody>
</table>

**Viktigt att tänka på:**

- Användarnamn och lösenord måste stämma överens med användaren du skapade för world i Moment 5.

- När du kör Node.js och MariaDB i Docker ska host vara 'mariadb' (tjänstens namn i docker-compose.yml). Kör du lokalt utan Docker används 'localhost'.

- **Använd aldrig root** vid anslutningar från din webbapplikation. Om någon skulle komma åt din källkod begränsas skadan när du använder en databasanvändare som endast har rättigheter till en specifik databas. I produktion bör uppgifterna dessutom hämtas via miljövariabler (process.env).

### 2.2 Hämta data från en databas

Exemplet nedan hämtar alla länder i Europa som börjar med bokstaven **S**, sorterade efter namn. Endast landets namn och antal invånare visas.

**Backend – www/server.js:**

<table style="width:98%;">
<colgroup>
<col style="width: 98%" />
</colgroup>
<tbody>
<tr>
<td><p>import express from 'express';</p>
<p>import path from 'node:path';</p>
<p>import { pool } from './models/db.js';</p>
<p>const app = express();</p>
<p>app.set('view engine', 'ejs');</p>
<p>app.set('views', path.join(import.meta.dirname, 'views'));</p>
<p>app.use(express.urlencoded({ extended: true }));</p>
<p>app.get('/countries', async (req, res) =&gt; {</p>
<p>// Bygger upp SQL-frågan</p>
<p>const sql = "SELECT Name, Population FROM country WHERE Name LIKE 'S%' AND Continent = 'Europe' ORDER BY Name";</p>
<p>// Kör frågan mot databasen world och tabellen country</p>
<p>const [rows] = await pool.execute(sql);</p>
<p>// Skickar resultatet till EJS-mallen views/countries.ejs</p>
<p>res.render('countries', { countries: rows });</p>
<p>});</p></td>
</tr>
</tbody>
</table>

**Så fungerar koden steg för steg:**

1.  import { pool } from './models/db.js'; hämtar vår databasanslutning.

2.  Route-funktionen markeras med async så att vi kan använda await när vi väntar på svar från databasen.

3.  const \[rows\] = await pool.execute(sql); kör SQL-frågan. Metoden returnerar en array med två element: \[rader, kolumnmetadata\]. Genom destrukturering (\[rows\]) plockar vi ut enbart arrayen med våra rader.

4.  Varje element i rows är ett JavaScript-objekt vars nycklar motsvarar kolumnnamnen i SQL-frågan, alltså row.Name och row.Population.

**Frontend – www/views/countries.ejs:**

<table style="width:98%;">
<colgroup>
<col style="width: 98%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;!DOCTYPE html&gt;</p>
<p>&lt;html lang="sv"&gt;</p>
<p>&lt;head&gt;</p>
<p>&lt;meta charset="UTF-8"&gt;</p>
<p>&lt;title&gt;Länder i Europa på S&lt;/title&gt;</p>
<p>&lt;/head&gt;</p>
<p>&lt;body&gt;</p>
<p>&lt;h1&gt;Länder i Europa som börjar på S&lt;/h1&gt;</p>
<p>&lt;% for (const row of countries) { %&gt;</p>
<p>&lt;p&gt;&lt;strong&gt;Land:&lt;/strong&gt; &lt;%= row.Name %&gt; – &lt;strong&gt;Antal invånare:&lt;/strong&gt; &lt;%= row.Population %&gt;&lt;/p&gt;</p>
<p>&lt;% } %&gt;</p>
<p>&lt;/body&gt;</p>
<p>&lt;/html&gt;</p></td>
</tr>
</tbody>
</table>

Lägg märke till att vi alltid använder \<%= ... %\> för att skriva ut data från databasen. Det omvandlar automatiskt specialtecken till HTML-entiteter och skyddar därmed mot **XSS (Cross-Site Scripting)**.

### 2.3 Söka i databasen med Prepared Statements

Nu skapar vi ett sökformulär där användaren själv får skriva in början på ett landsnamn. När användardata ska skickas in i en SQL-fråga får man **aldrig** klistra in variabeln direkt i SQL-strängen (t.ex. WHERE Name LIKE '\${country}%'), eftersom det öppnar för **SQL-injektion**.

I stället använder vi **prepared statements**: vi sätter ett frågetecken (?) som platshållare i SQL-frågan och skickar in värdet i en separat array som andra argument till pool.execute(). Databasmotorn behandlar då parametern enbart som ren data, aldrig som körbar SQL-kod.

**Frontend – www/views/search.ejs:**

<table style="width:98%;">
<colgroup>
<col style="width: 98%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;!DOCTYPE html&gt;</p>
<p>&lt;html lang="sv"&gt;</p>
<p>&lt;head&gt;</p>
<p>&lt;meta charset="UTF-8"&gt;</p>
<p>&lt;title&gt;Sök länder&lt;/title&gt;</p>
<p>&lt;/head&gt;</p>
<p>&lt;body&gt;</p>
<p>&lt;h1&gt;Sök länder&lt;/h1&gt;</p>
<p>&lt;form method="POST" action="/search"&gt;</p>
<p>&lt;label for="country"&gt;Land:&lt;/label&gt;</p>
<p>&lt;input type="text" id="country" name="country" value="&lt;%= searchWord %&gt;" size="20" required&gt;</p>
<p>&lt;button type="submit"&gt;Sök&lt;/button&gt;</p>
<p>&lt;/form&gt;</p>
<p>&lt;% if (countries.length &gt; 0) { %&gt;</p>
<p>&lt;h2&gt;Sökresultat&lt;/h2&gt;</p>
<p>&lt;% countries.forEach(row =&gt; { %&gt;</p>
<p>&lt;p&gt;</p>
<p>&lt;strong&gt;Land:&lt;/strong&gt; &lt;%= row.Name %&gt;</p>
<p>&lt;strong&gt;Antal invånare:&lt;/strong&gt; &lt;%= row.Population %&gt;</p>
<p>&lt;/p&gt;</p>
<p>&lt;% }) %&gt;</p>
<p>&lt;% } else if (searchWord) { %&gt;</p>
<p>&lt;p&gt;Inga länder matchade "&lt;%= searchWord %&gt;".&lt;/p&gt;</p>
<p>&lt;% } %&gt;</p>
<p>&lt;/body&gt;</p>
<p>&lt;/html&gt;</p></td>
</tr>
</tbody>
</table>

**Backend – www/server.js:**

<table style="width:98%;">
<colgroup>
<col style="width: 98%" />
</colgroup>
<tbody>
<tr>
<td><p>// Visar sökformuläret (GET)</p>
<p>app.get('/search', (req, res) =&gt; {</p>
<p>res.render('search', { countries: [], searchWord: '' });</p>
<p>});</p>
<p>// Tar emot sökningen och frågar databasen (POST)</p>
<p>app.post('/search', async (req, res) =&gt; {</p>
<p>const country = req.body.country?.trim() || '';</p>
<p>// ? är en platshållare som säkert ersätts med värdet i arrayen</p>
<p>const sql = 'SELECT Name, Population FROM country WHERE Name LIKE ? ORDER BY Name';</p>
<p>const [rows] = await pool.execute(sql, [`${country}%`]);</p>
<p>res.render('search', { countries: rows, searchWord: country });</p>
<p>});</p></td>
</tr>
</tbody>
</table>

**Hur fungerar platshållaren?** Om användaren skriver Sw i formuläret skickas strängen "Sw%" som parameter till det första ?-tecknet. Finns det flera ? i samma SQL-fråga ersätts de i exakt samma ordning som värdena ligger i arrayen.

## 3. Lägg till data i en tabell (egytalk)

Nu byter vi till databasen egytalk som vi skapade i Moment 5. Uppdatera databasuppgifterna i www/models/db.js (eller skapa en ny projektmapp för EGY Talk) så att du ansluter till database: 'egytalk' med en användare som har rättigheter till den databasen.

När en ny användare registreras i tabellen user gör vi två viktiga saker:

- Vi låter MariaDB generera ett unikt användar-ID med SQL-funktionen UUID().

- Vi hashar lösenordet med bcrypt.hash(pwd, 10) innan det sparas, så att lösenord aldrig lagras i klartext.

**Frontend – www/views/register.ejs:**

<table style="width:98%;">
<colgroup>
<col style="width: 98%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;!DOCTYPE html&gt;</p>
<p>&lt;html lang="sv"&gt;</p>
<p>&lt;head&gt;</p>
<p>&lt;meta charset="UTF-8"&gt;</p>
<p>&lt;title&gt;Lägg till användare&lt;/title&gt;</p>
<p>&lt;/head&gt;</p>
<p>&lt;body&gt;</p>
<p>&lt;h1&gt;Skapa nytt konto&lt;/h1&gt;</p>
<p>&lt;% if (error) { %&gt;</p>
<p>&lt;p style="color: red;"&gt;&lt;%= error %&gt;&lt;/p&gt;</p>
<p>&lt;% } %&gt;</p>
<p>&lt;form method="POST" action="/register"&gt;</p>
<p>&lt;label&gt;Förnamn: &lt;input type="text" name="firstName" required&gt;&lt;/label&gt;&lt;br&gt;</p>
<p>&lt;label&gt;Efternamn: &lt;input type="text" name="surName" required&gt;&lt;/label&gt;&lt;br&gt;</p>
<p>&lt;label&gt;Användarnamn: &lt;input type="text" name="userName" required&gt;&lt;/label&gt;&lt;br&gt;</p>
<p>&lt;label&gt;Lösenord: &lt;input type="password" name="pwd" required&gt;&lt;/label&gt;&lt;br&gt;</p>
<p>&lt;button type="submit"&gt;Skapa konto&lt;/button&gt;</p>
<p>&lt;/form&gt;</p>
<p>&lt;/body&gt;</p>
<p>&lt;/html&gt;</p></td>
</tr>
</tbody>
</table>

**Backend – www/server.js:**

<table style="width:98%;">
<colgroup>
<col style="width: 98%" />
</colgroup>
<tbody>
<tr>
<td><p>import bcrypt from 'bcrypt';</p>
<p>app.get('/register', (req, res) =&gt; {</p>
<p>res.render('register', { error: null });</p>
<p>});</p>
<p>app.post('/register', async (req, res) =&gt; {</p>
<p>const { firstName, surName, userName, pwd } = req.body;</p>
<p>// Enkel validering att alla fält är ifyllda</p>
<p>if (!firstName || !surName || !userName || !pwd) {</p>
<p>return res.status(400).render('register', { error: 'Alla fält måste fyllas i.' });</p>
<p>}</p>
<p>// Hasha lösenordet (kostnadsfaktor 10)</p>
<p>const hashedPassword = await bcrypt.hash(pwd, 10);</p>
<p>try {</p>
<p>const sql = 'INSERT INTO user (uid, firstname, surname, username, password) VALUES (UUID(), ?, ?, ?, ?)';</p>
<p>await pool.execute(sql, [</p>
<p>firstName.trim(),</p>
<p>surName.trim(),</p>
<p>userName.trim(),</p>
<p>hashedPassword</p>
<p>]);</p>
<p>// Lyckad registrering – skicka vidare till inloggningssidan</p>
<p>res.redirect('/login');</p>
<p>} catch (err) {</p>
<p>// Om användarnamnet redan finns (UNIQUE-begränsning) hamnar vi här</p>
<p>res.status(400).render('register', {</p>
<p>error: 'Kunde inte lägga till användaren. Kontrollera om användarnamnet redan är upptaget.'</p>
<p>});</p>
<p>}</p>
<p>});</p></td>
</tr>
</tbody>
</table>

## 4. Inloggning, inlägg och kommentarer i EGY Talk

Vi börjar med att aktivera sessionsstöd och skapa en startsida (/) som fungerar som en växel: den visar olika vyer beroende på om användaren är inloggad (req.session.uid finns) eller inte.

### 4.1 Konfigurera sessioner och publik/privat startsida

Vi börjar med en startsida (/) som visar två olika innehåll beroende på om användaren är inloggad (req.session.uid finns) eller inte.

**Backend** – lägg till sessionsstöd och startsida i www/server.js:

<table style="width:98%;">
<colgroup>
<col style="width: 98%" />
</colgroup>
<tbody>
<tr>
<td><p>import session from 'express-session';</p>
<p>app.use(session({</p>
<p>secret: 'byt-ut-mot-en-hemlig-nyckel',</p>
<p>resave: false,</p>
<p>saveUninitialized: false,</p>
<p>cookie: { httpOnly: true }</p>
<p>}));</p>
<p>// Startsida: visar privat vy om användaren är inloggad, annars publik vy</p>
<p>app.get('/', (req, res) =&gt; {</p>
<p>if (req.session.uid) {</p>
<p>// I avsnitt 4.3 bygger vi ut denna del så att den hämtar inlägg och kommentarer</p>
<p>res.render('private', {</p>
<p>user: {</p>
<p>uid: req.session.uid,</p>
<p>username: req.session.username,</p>
<p>name: req.session.name</p>
<p>},</p>
<p>posts: []</p>
<p>});</p>
<p>} else {</p>
<p>res.render('public');</p>
<p>}</p>
<p>});</p></td>
</tr>
</tbody>
</table>

**Frontend** – www/views/public.ejs (visas för utloggade):

<table style="width:98%;">
<colgroup>
<col style="width: 98%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;!DOCTYPE html&gt;</p>
<p>&lt;html lang="sv"&gt;</p>
<p>&lt;head&gt;</p>
<p>&lt;meta charset="UTF-8"&gt;</p>
<p>&lt;title&gt;EGY Talk&lt;/title&gt;</p>
<p>&lt;/head&gt;</p>
<p>&lt;body&gt;</p>
<p>&lt;h1&gt;Välkommen till EGY Talk&lt;/h1&gt;</p>
<p>&lt;p&gt;Detta innehåll är offentligt och kan ses av alla.&lt;/p&gt;</p>
<p>&lt;a href="/login"&gt;Logga in&lt;/a&gt; | &lt;a href="/register"&gt;Skapa konto&lt;/a&gt;</p>
<p>&lt;/body&gt;</p>
<p>&lt;/html&gt;</p></td>
</tr>
</tbody>
</table>

### 4.2 Inloggning och utloggning

Vid inloggning hämtar vi användaren ur tabellen user baserat på username och jämför det inmatade lösenordet mot lösenordshashen i databasen med bcrypt.compare(). Om allt stämmer anropar vi req.session.regenerate() för att skapa ett nytt sessions-ID (skydd mot Session Fixation) och sparar användarens uppgifter i sessionen.

**Frontend – www/views/login.ejs:**

<table style="width:98%;">
<colgroup>
<col style="width: 98%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;!DOCTYPE html&gt;</p>
<p>&lt;html lang="sv"&gt;</p>
<p>&lt;head&gt;</p>
<p>&lt;meta charset="UTF-8"&gt;</p>
<p>&lt;title&gt;Logga in – EGY Talk&lt;/title&gt;</p>
<p>&lt;/head&gt;</p>
<p>&lt;body&gt;</p>
<p>&lt;h1&gt;Logga in&lt;/h1&gt;</p>
<p>&lt;% if (error) { %&gt;</p>
<p>&lt;p style="color: red;"&gt;&lt;%= error %&gt;&lt;/p&gt;</p>
<p>&lt;% } %&gt;</p>
<p>&lt;form method="POST" action="/login"&gt;</p>
<p>&lt;label&gt;Användarnamn: &lt;input type="text" name="user" required&gt;&lt;/label&gt;&lt;br&gt;</p>
<p>&lt;label&gt;Lösenord: &lt;input type="password" name="password" required&gt;&lt;/label&gt;&lt;br&gt;</p>
<p>&lt;button type="submit"&gt;Logga in&lt;/button&gt;</p>
<p>&lt;/form&gt;</p>
<p>&lt;/body&gt;</p>
<p>&lt;/html&gt;</p></td>
</tr>
</tbody>
</table>

**Backend – www/server.js:**

<table style="width:98%;">
<colgroup>
<col style="width: 98%" />
</colgroup>
<tbody>
<tr>
<td><p>app.get('/login', (req, res) =&gt; {</p>
<p>res.render('login', { error: null });</p>
<p>});</p>
<p>app.post('/login', async (req, res) =&gt; {</p>
<p>const { user, password } = req.body;</p>
<p>const [rows] = await pool.execute('SELECT * FROM user WHERE username = ?', [user]);</p>
<p>if (rows.length === 1) {</p>
<p>const dbUser = rows[0];</p>
<p>const match = await bcrypt.compare(password, dbUser.password);</p>
<p>if (match) {</p>
<p>return req.session.regenerate((err) =&gt; {</p>
<p>if (err) return res.status(500).send('Sessionsfel');</p>
<p>req.session.uid = dbUser.uid;</p>
<p>req.session.username = dbUser.username;</p>
<p>req.session.name = `${dbUser.firstname} ${dbUser.surname}`;</p>
<p>res.redirect('/');</p>
<p>});</p>
<p>}</p>
<p>}</p>
<p>res.status(401).render('login', { error: 'Felaktigt användarnamn eller lösenord.' });</p>
<p>});</p>
<p>app.post('/logout', (req, res) =&gt; {</p>
<p>req.session.destroy(() =&gt; {</p>
<p>res.redirect('/');</p>
<p>});</p>
<p>});</p></td>
</tr>
</tbody>
</table>

### 4.3 Visa inlägg, kommentarer och spara nya kommentarer

Nu **bygger vi ut startsidans route (GET /) från avsnitt 4.1**. I stället för att skicka en tom posts-array hämtar vi nu den inloggade användarens inlägg med en JOIN mellan post och user. För varje inlägg hämtar vi sedan tillhörande kommentarer (kopplade via pid) och lägger till dem som en array post.comments på varje inläggsobjekt innan allt skickas till views/private.ejs.

**Backend** – www/server.js:

<table style="width:98%;">
<colgroup>
<col style="width: 98%" />
</colgroup>
<tbody>
<tr>
<td><p>// Startsida: visar privat flöde om inloggad, annars publik sida</p>
<p>app.get('/', async (req, res) =&gt; {</p>
<p>if (!req.session.uid) {</p>
<p>return res.render('public');</p>
<p>}</p>
<p>// 1. Hämta den inloggade användarens inlägg</p>
<p>const postSql = `</p>
<p>SELECT post.*, user.firstname, user.surname, user.username</p>
<p>FROM post</p>
<p>JOIN user ON post.uid = user.uid</p>
<p>WHERE post.uid = ?</p>
<p>ORDER BY post.date DESC</p>
<p>LIMIT 30</p>
<p>`;</p>
<p>const [posts] = await pool.execute(postSql, [req.session.uid]);</p>
<p>// 2. Hämta kommentarer för varje inlägg</p>
<p>const commentSql = `</p>
<p>SELECT comment.*, user.firstname, user.surname</p>
<p>FROM comment</p>
<p>JOIN user ON comment.uid = user.uid</p>
<p>WHERE comment.pid = ?</p>
<p>ORDER BY comment.date ASC</p>
<p>`;</p>
<p>for (const post of posts) {</p>
<p>const [comments] = await pool.execute(commentSql, [post.pid]);</p>
<p>post.comments = comments;</p>
<p>}</p>
<p>res.render('private', {</p>
<p>user: {</p>
<p>uid: req.session.uid,</p>
<p>username: req.session.username,</p>
<p>name: req.session.name</p>
<p>},</p>
<p>posts</p>
<p>});</p>
<p>});</p>
<p>// Spara en ny kommentar till ett inlägg</p>
<p>app.post('/comment', async (req, res) =&gt; {</p>
<p>if (!req.session.uid) return res.status(401).redirect('/login');</p>
<p>const { pid, comment } = req.body;</p>
<p>if (comment &amp;&amp; comment.trim() !== '') {</p>
<p>const sql = 'INSERT INTO comment (pid, uid, comment_txt, date) VALUES (?, ?, ?, NOW())';</p>
<p>await pool.execute(sql, [pid, req.session.uid, comment.trim()]);</p>
<p>}</p>
<p>res.redirect('/');</p>
<p>});</p></td>
</tr>
</tbody>
</table>

**Frontend** – www/views/private.ejs:

<table style="width:98%;">
<colgroup>
<col style="width: 98%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;!DOCTYPE html&gt;</p>
<p>&lt;html lang="sv"&gt;</p>
<p>&lt;head&gt;</p>
<p>&lt;meta charset="UTF-8"&gt;</p>
<p>&lt;title&gt;EGY Talk – Mina inlägg&lt;/title&gt;</p>
<p>&lt;/head&gt;</p>
<p>&lt;body&gt;</p>
<p>&lt;p&gt;Inloggad som: &lt;strong&gt;&lt;%= user.name %&gt;&lt;/strong&gt; (&lt;%= user.username %&gt;)&lt;/p&gt;</p>
<p>&lt;p&gt;User-ID: &lt;%= user.uid %&gt;&lt;/p&gt;</p>
<p>&lt;form method="POST" action="/logout"&gt;</p>
<p>&lt;button type="submit"&gt;Logga ut&lt;/button&gt;</p>
<p>&lt;/form&gt;</p>
<p>&lt;% posts.forEach(post =&gt; { %&gt;</p>
<p>&lt;article&gt;</p>
<p>&lt;p&gt;&lt;strong&gt;&lt;%= post.firstname %&gt; &lt;%= post.surname %&gt;&lt;/strong&gt;&lt;/p&gt;</p>
<p>&lt;p&gt;&lt;%= post.post_txt %&gt;&lt;/p&gt;</p>
<p>&lt;p class="time"&gt;&lt;time&gt;&lt;%= post.date %&gt;&lt;/time&gt;&lt;/p&gt;</p>
<p>&lt;section&gt;</p>
<p>&lt;% post.comments.forEach(c =&gt; { %&gt;</p>
<p>&lt;article&gt;</p>
<p>&lt;p&gt;&lt;strong&gt;&lt;%= c.firstname %&gt; &lt;%= c.surname %&gt;:&lt;/strong&gt; &lt;%= c.comment_txt %&gt;&lt;/p&gt;</p>
<p>&lt;p class="time"&gt;&lt;time&gt;&lt;%= c.date %&gt;&lt;/time&gt;&lt;/p&gt;</p>
<p>&lt;/article&gt;</p>
<p>&lt;% }) %&gt;</p>
<p>&lt;/section&gt;</p>
<p>&lt;%- include('partials/commentForm', { pid: post.pid }) %&gt;</p>
<p>&lt;/article&gt;</p>
<p>&lt;% }) %&gt;</p>
<p>&lt;/body&gt;</p>
<p>&lt;/html&gt;</p></td>
</tr>
</tbody>
</table>

**Kommentarformulär som partial** – www/views/partials/commentForm.ejs**:**

<table style="width:98%;">
<colgroup>
<col style="width: 98%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;form action="/comment" method="POST"&gt;</p>
<p>&lt;textarea placeholder="Skriv en kommentar..." cols="35" rows="2" name="comment" required&gt;&lt;/textarea&gt;&lt;br&gt;</p>
<p>&lt;input type="hidden" name="pid" value="&lt;%= pid %&gt;"&gt;</p>
<p>&lt;button type="submit"&gt;Kommentera&lt;/button&gt;</p>
<p>&lt;/form&gt;</p></td>
</tr>
</tbody>
</table>

Lägg märke till det dolda fältet (type="hidden") med namnet pid. På så sätt vet servern exakt vilket inlägg kommentaren hör till, medan uid hämtas säkert från req.session.uid på servern.

## 5. REST API (JSON) med Express ⬈

Ett **REST API** (Application Programming Interface) kännetecknas bland annat av att kommunikationen mellan program sker med webbens eget protokoll, det vill säga med **HTTP-anrop** (GET, POST m.fl.). Ett enkelt GET-API är smidigt att testa direkt i webbläsaren eftersom det bara är att skriva in anropet i adressfältet. I större eller publika API:er används ibland API-nycklar för att förhindra otillåten användning.

Våra API:er kommer att leverera resultatet som ren data i **JSON-formatet**. Senare är detta tänkt att kunna kopplas ihop med kursen **Webbutveckling 2**.

### API – en separation mellan backend och frontend

Tanken med API:er är att helt separera **frontend** från **backend**. Framöver, i Webbutveckling 2, kommer våra webbsidor enbart att byggas med HTML, CSS och JavaScript på klientsidan. All data hämtas då från servern med fetch() och renderas i webbläsaren med JavaScript eller ett frontend-ramverk som **SvelteKit** (eller React) i stället för att servern renderar färdig HTML med EJS.

Vår server i **Node.js och Express** kommer då enbart att leverera rådata till frontend via API:er i JSON-formatet – samma backend kan dessutom användas av en mobilapp eller andra system. Framöver blir det alltså ganska "torrt" på serversidan, eftersom våra endpoints enbart kommer att "spotta ut" rådata.

![](../../.img/06-nodejs-och-mariadb/nodejs-och-mariadb-1.png)

### 

### Exempel på API:er i Express

I Express är det mycket smidigt att skapa JSON-API:er. Metoden res.json(data) omvandlar automatiskt JavaScript-objekt och arrayer till JSON-text och sätter HTTP-headern Content-Type: application/json; charset=utf-8.

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>// GET /api/countries – Returnerar alla länder i databasen world som JSON</p>
<p>app.get('/api/countries', async (req, res) =&gt; {</p>
<p>const sql = 'SELECT Code, Name, Population FROM country ORDER BY Name';</p>
<p>const [rows] = await pool.execute(sql);</p>
<p>res.json(rows);</p>
<p>});</p>
<p>// GET /api/countries/search?name=sw – Läser query-parametern req.query.name</p>
<p>app.get('/api/countries/search', async (req, res) =&gt; {</p>
<p>const name = req.query.name?.trim() || '';</p>
<p>const sql = 'SELECT Code, Name, Population FROM country WHERE Name LIKE ? ORDER BY Name';</p>
<p>const [rows] = await pool.execute(sql, [`${name}%`]);</p>
<p>res.json(rows);</p>
<p>});</p>
</blockquote></td>
</tr>
</tbody>
</table>

**Query-parametrar vs Route-parametrar i Express:**

| **Typ** | **Exempel på URL** | **Route i Express** | **Läses av med** |
|----|----|----|----|
| Query-parameter | /api/cities?code=swe | /api/cities | req.query.code |
| Route-parameter | /api/posts/4f999910-... | /api/posts/:uid | req.params.uid |

### CRUD med REST API (POST, GET, PUT, DELETE)

I ett komplett REST API kopplar vi de fyra grundoperationerna **CRUD** (*Create, Read, Update, Delete*) till motsvarande HTTP-metod och SQL-kommando:

|                      |                |                                |         |
|----------------------|----------------|--------------------------------|---------|
| **Operation**        | **HTTP-metod** | **Exempel på endpoint**        | **SQL** |
| **C**reate (Skapa)   | POST           | /api/posts                     | INSERT  |
| **R**ead (Hämta)     | GET            | /api/posts och /api/posts/:pid | SELECT  |
| **U**pdate (Ändra)   | PUT / PATCH    | /api/posts/:pid                | UPDATE  |
| **D**elete (Ta bort) | DELETE         | /api/posts/:pid                | DELETE  |

För att Express ska kunna läsa inkommande JSON-data i req.body måste du först aktivera JSON-middleware i www/server.js:

|                          |
|--------------------------|
| app.use(express.json()); |

Nedan ser du ett komplett CRUD-exempel för resursen **inlägg** (post) i databasen egytalk *(i ett skarpt system ska användarens uid hämtas från sessionen och behörighet kontrolleras vid ändring och radering)*:

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr>
<td><p>// CREATE – Skapa ett nytt inlägg (POST /api/posts)</p>
<p>app.post('/api/posts', async (req, res) =&gt; {</p>
<p>const { uid, post_txt } = req.body;</p>
<p>if (!uid || !post_txt?.trim()) {</p>
<p>return res.status(400).json({ error: 'uid och post_txt krävs.' });</p>
<p>}</p>
<p>const sql = 'INSERT INTO post (uid, post_txt, date) VALUES (?, ?, NOW())';</p>
<p>const [result] = await pool.execute(sql, [uid, post_txt.trim()]);</p>
<p>res.status(201).json({</p>
<p>message: 'Inlägg skapat',</p>
<p>pid: result.insertId</p>
<p>});</p>
<p>});</p>
<p>// READ (alla) – Hämta samtliga inlägg (GET /api/posts)</p>
<p>app.get('/api/posts', async (req, res) =&gt; {</p>
<p>const sql = 'SELECT pid, uid, post_txt, date FROM post ORDER BY date DESC';</p>
<p>const [rows] = await pool.execute(sql);</p>
<p>res.json(rows);</p>
<p>});</p>
<p>// READ (ett specifikt) – Hämta ett enskilt inlägg via pid (GET /api/posts/:pid)</p>
<p>app.get('/api/posts/:pid', async (req, res) =&gt; {</p>
<p>const { pid } = req.params;</p>
<p>const sql = 'SELECT pid, uid, post_txt, date FROM post WHERE pid = ?';</p>
<p>const [rows] = await pool.execute(sql, [pid]);</p>
<p>if (rows.length === 0) {</p>
<p>return res.status(404).json({ error: 'Inlägget hittades inte.' });</p>
<p>}</p>
<p>res.json(rows[0]);</p>
<p>});</p>
<p>// UPDATE – Uppdatera texten i ett befintligt inlägg (PUT /api/posts/:pid)</p>
<p>app.put('/api/posts/:pid', async (req, res) =&gt; {</p>
<p>const { pid } = req.params;</p>
<p>const { post_txt } = req.body;</p>
<p>if (!post_txt?.trim()) {</p>
<p>return res.status(400).json({ error: 'post_txt krävs.' });</p>
<p>}</p>
<p>const sql = 'UPDATE post SET post_txt = ? WHERE pid = ?';</p>
<p>const [result] = await pool.execute(sql, [post_txt.trim(), pid]);</p>
<p>if (result.affectedRows === 0) {</p>
<p>return res.status(404).json({ error: 'Inlägget hittades inte.' });</p>
<p>}</p>
<p>res.json({ message: 'Inlägg uppdaterat' });</p>
<p>});</p>
<p>// DELETE – Ta bort ett inlägg (DELETE /api/posts/:pid)</p>
<p>app.delete('/api/posts/:pid', async (req, res) =&gt; {</p>
<p>const { pid } = req.params;</p>
<p>const sql = 'DELETE FROM post WHERE pid = ?';</p>
<p>const [result] = await pool.execute(sql, [pid]);</p>
<p>if (result.affectedRows === 0) {</p>
<p>return res.status(404).json({ error: 'Inlägget hittades inte.' });</p>
<p>}</p>
<p>res.json({ message: 'Inlägg borttaget' });</p>
<p>});</p></td>
</tr>
</tbody>
</table>

**Testa API:et:** Medan GET-anropen kan testas direkt i webbläsarens adressfält behöver du ett verktyg för att skicka POST, PUT och DELETE med JSON-body – till exempel tillägget **Thunder Client** eller **REST Client** direkt i VS Code.

### Testa ditt CRUD-API i webbläsaren

<table>
<tbody>
<tr>
<td><strong>Viktigt om kursinnehåll:</strong> Att skriva JavaScript i webbläsaren (fetch()) för att hämta data och uppdatera HTML-sidan dynamiskt <strong>ingår inte i kursen<br />
Webbserverprogrammering 1</strong>, utan är något vi arbetar med i kursen<br />
<strong>Webbutveckling 2</strong>. Koden nedan är enbart en färdig testklient som du kan kopiera för att enkelt testa dina API-routes (POST, GET, PUT, DELETE).</td>
</tr>
</tbody>
</table>

Spara koden nedan i filen **www/public/test-api.html**. Eftersom mappen www/public/ redan delas ut som statiska filer av Express behöver du inte ändra något i www/server.js. Surfa därefter till **http://localhost/test-api.html** (eller http://localhost:3000/test-api.html).

**Frontend** – www/public/test-api.html**:**

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;!DOCTYPE html&gt;</p>
<p>&lt;html lang="sv"&gt;</p>
<p>&lt;head&gt;</p>
<p>&lt;meta charset="UTF-8"&gt;</p>
<p>&lt;title&gt;Testa REST API (CRUD)&lt;/title&gt;</p>
<p>&lt;/head&gt;</p>
<p>&lt;body&gt;</p>
<p>&lt;h1&gt;Testklient för REST API – EGY Talk&lt;/h1&gt;</p>
<p>&lt;p&gt;</p>
<p>&lt;strong&gt;OBS!&lt;/strong&gt; Klientsides-JavaScript (&lt;code&gt;fetch()&lt;/code&gt;) ingår &lt;strong&gt;inte&lt;/strong&gt; i kursen</p>
<p>&lt;em&gt;Webbserverprogrammering 1&lt;/em&gt;, utan behandlas i &lt;em&gt;Webbutveckling 2&lt;/em&gt;.</p>
<p>Den här färdiga sidan används enbart som ett testverktyg för att prova dina API-routes.</p>
<p>&lt;/p&gt;</p>
<p>&lt;fieldset&gt;</p>
<p>&lt;legend&gt;1. CREATE – Skapa nytt inlägg (POST /api/posts)&lt;/legend&gt;</p>
<p>&lt;label&gt;Användar-ID (uid): &lt;input type="text" id="create-uid" placeholder="t.ex. 4f999910-..."&gt;&lt;/label&gt;&lt;br&gt;&lt;br&gt;</p>
<p>&lt;label&gt;Inläggstext (post_txt): &lt;input type="text" id="create-text" size="40" placeholder="Skriv ett inlägg..."&gt;&lt;/label&gt;&lt;br&gt;&lt;br&gt;</p>
<p>&lt;button type="button" onclick="createPost()"&gt;Skapa (POST)&lt;/button&gt;</p>
<p>&lt;/fieldset&gt;</p>
<p>&lt;br&gt;</p>
<p>&lt;fieldset&gt;</p>
<p>&lt;legend&gt;2. READ – Hämta alla inlägg (GET /api/posts)&lt;/legend&gt;</p>
<p>&lt;button type="button" onclick="getAllPosts()"&gt;Hämta alla (GET)&lt;/button&gt;</p>
<p>&lt;/fieldset&gt;</p>
<p>&lt;br&gt;</p>
<p>&lt;fieldset&gt;</p>
<p>&lt;legend&gt;3. READ / UPDATE / DELETE – Hantera ett specifikt inlägg (:pid)&lt;/legend&gt;</p>
<p>&lt;label&gt;Inläggs-ID (pid): &lt;input type="text" id="post-pid" placeholder="Klistra in ett pid..."&gt;&lt;/label&gt;</p>
<p>&lt;button type="button" onclick="getOnePost()"&gt;Hämta ett (GET)&lt;/button&gt;</p>
<p>&lt;button type="button" onclick="deletePost()"&gt;Ta bort (DELETE)&lt;/button&gt;</p>
<p>&lt;br&gt;&lt;br&gt;</p>
<p>&lt;label&gt;Ny inläggstext: &lt;input type="text" id="update-text" size="40" placeholder="Ny text vid uppdatering..."&gt;&lt;/label&gt;</p>
<p>&lt;button type="button" onclick="updatePost()"&gt;Uppdatera (PUT)&lt;/button&gt;</p>
<p>&lt;/fieldset&gt;</p>
<p>&lt;h2&gt;Svar från servern (JSON)&lt;/h2&gt;</p>
<p>&lt;pre id="output"&gt;Klicka på en knapp ovan för att skicka ett anrop...&lt;/pre&gt;</p>
<p>&lt;!-- Klientsides-JavaScript nedan tillhör Webbutveckling 2 och behöver inte skrivas själv i denna kurs --&gt;</p>
<p>&lt;script&gt;</p>
<p>const output = document.getElementById('output');</p>
<p>async function showResponse(res) {</p>
<p>const text = await res.text();</p>
<p>try {</p>
<p>const data = JSON.parse(text);</p>
<p>output.textContent = `HTTP-status: ${res.status} ${res.statusText}\n\n` + JSON.stringify(data, null, 2);</p>
<p>} catch {</p>
<p>output.textContent = `HTTP-status: ${res.status} ${res.statusText}\n\n${text}`;</p>
<p>}</p>
<p>}</p>
<p>// CREATE – POST /api/posts</p>
<p>async function createPost() {</p>
<p>const uid = document.getElementById('create-uid').value.trim();</p>
<p>const post_txt = document.getElementById('create-text').value;</p>
<p>const res = await fetch('/api/posts', {</p>
<p>method: 'POST',</p>
<p>headers: { 'Content-Type': 'application/json' },</p>
<p>body: JSON.stringify({ uid, post_txt })</p>
<p>});</p>
<p>await showResponse(res);</p>
<p>}</p>
<p>// READ (alla) – GET /api/posts</p>
<p>async function getAllPosts() {</p>
<p>const res = await fetch('/api/posts');</p>
<p>await showResponse(res);</p>
<p>}</p>
<p>// READ (ett) – GET /api/posts/:pid</p>
<p>async function getOnePost() {</p>
<p>const pid = document.getElementById('post-pid').value.trim();</p>
<p>if (!pid) return (output.textContent = 'Ange ett pid först.');</p>
<p>const res = await fetch(`/api/posts/${encodeURIComponent(pid)}`);</p>
<p>await showResponse(res);</p>
<p>}</p>
<p>// UPDATE – PUT /api/posts/:pid</p>
<p>async function updatePost() {</p>
<p>const pid = document.getElementById('post-pid').value.trim();</p>
<p>const post_txt = document.getElementById('update-text').value;</p>
<p>if (!pid) return (output.textContent = 'Ange ett pid först.');</p>
<p>const res = await fetch(`/api/posts/${encodeURIComponent(pid)}`, {</p>
<p>method: 'PUT',</p>
<p>headers: { 'Content-Type': 'application/json' },</p>
<p>body: JSON.stringify({ post_txt })</p>
<p>});</p>
<p>await showResponse(res);</p>
<p>}</p>
<p>// DELETE – DELETE /api/posts/:pid</p>
<p>async function deletePost() {</p>
<p>const pid = document.getElementById('post-pid').value.trim();</p>
<p>if (!pid) return (output.textContent = 'Ange ett pid först.');</p>
<p>const res = await fetch(`/api/posts/${encodeURIComponent(pid)}`, {</p>
<p>method: 'DELETE'</p>
<p>});</p>
<p>await showResponse(res);</p>
<p>}</p>
<p>&lt;/script&gt;</p>
<p>&lt;/body&gt;</p>
<p>&lt;/html&gt;</p></td>
</tr>
</tbody>
</table>

## 6. Renodlad backend med MVC ⬆⬈

När applikationen växer blir server.js snabbt rörig om all SQL, all logik och alla routes ligger i samma fil. Därför delar vi upp projektet enligt **MVC (Model–View–Controller)**:\
\
![](../../.img/06-nodejs-och-mariadb/nodejs-och-mariadb-1.png)

| **Del i MVC** | **Roll i applikationen** | **Motsvarighet i Projektet** |
|----|----|----|
| **Model** | All kommunikation med databasen (SQL-frågor som läser och skriver data). | www/models/egytalkModel.js och www/models/db.js |
| **Controller / API** | Tar emot HTTP-anrop, kontrollerar indata/session, anropar modellen och skickar svar (vy eller JSON). | www/routes/apiRoutes.js (och ev. www/controllers/) |
| **View** | Gränssnittet mot användaren (HTML/CSS/JS). | www/views/\*.ejs (eller en fristående frontend i t.ex. SvelteKit) |

### 

### 6.1 Ett första API och modell (GET /api/posts)

Börja med att skapa modellen www/models/egytalkModel.js som importerar databasanslutningen pool från www/models/db.js (inställd på databasen egytalk) och tillhandahåller återanvändbara databasfunktioner:

**Model – www/models/egytalkModel.js:**

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr>
<td><p>import { pool } from './db.js';</p>
<p>/**</p>
<p>* Hämtar alla statusuppdateringar i tabellen post</p>
<p>* @returns {Promise&lt;Array&gt;} Array med alla inlägg inklusive skribentens namn</p>
<p>*/</p>
<p>export async function getAllPosts() {</p>
<p>const sql = `</p>
<p>SELECT post.*, user.firstname, user.surname, user.username</p>
<p>FROM post</p>
<p>JOIN user ON post.uid = user.uid</p>
<p>ORDER BY post.date DESC</p>
<p>`;</p>
<p>const [rows] = await pool.execute(sql);</p>
<p>return rows;</p>
<p>}</p>
<p>/**</p>
<p>* Hämtar alla inlägg för en specifik användare</p>
<p>* @param {string} uid Användarens unika ID</p>
<p>* @returns {Promise&lt;Array&gt;} Array med användarens inlägg</p>
<p>*/</p>
<p>export async function getPostsByUid(uid) {</p>
<p>const sql = 'SELECT pid, uid, post_txt, date FROM post WHERE uid = ? ORDER BY date DESC';</p>
<p>const [rows] = await pool.execute(sql, [uid]);</p>
<p>return rows;</p>
<p>}</p>
<p>/**</p>
<p>* Hämtar alla kommentarer till ett specifikt inlägg</p>
<p>* @param {number} pid Inläggets ID</p>
<p>* @returns {Promise&lt;Array&gt;} Array med kommentarer inklusive skribentens namn</p>
<p>*/</p>
<p>export async function getCommentsByPid(pid) {</p>
<p>const sql = `</p>
<p>SELECT comment.cid, comment.pid, comment.uid, comment.comment_txt, comment.date,</p>
<p>user.firstname, user.surname</p>
<p>FROM comment</p>
<p>JOIN user ON comment.uid = user.uid</p>
<p>WHERE comment.pid = ?</p>
<p>ORDER BY comment.date ASC</p>
<p>`;</p>
<p>const [rows] = await pool.execute(sql, [pid]);</p>
<p>return rows;</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Skapa därefter katalogen www/routes/ och filen www/routes/apiRoutes.js med Express inbyggda Router(). Här skapar vi API-routen GET /posts (som blir /api/posts när routern monteras i server.js):

**Controller / API – www/routes/apiRoutes.js:**

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr>
<td><p>import express from 'express';</p>
<p>import { getAllPosts } from '../models/egytalkModel.js';</p>
<p>const router = express.Router();</p>
<p>// GET /api/posts – Returnerar alla inlägg som JSON</p>
<p>router.get('/posts', async (req, res) =&gt; {</p>
<p>const result = await getAllPosts();</p>
<p>res.json(result);</p>
<p>});</p>
<p>export default router;</p></td>
</tr>
</tbody>
</table>

Koppla in express.json() och din nya router i www/server.js:

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr>
<td><p>import apiRoutes from './routes/apiRoutes.js';</p>
<p>app.use(express.json());</p>
<p>app.use('/api', apiRoutes);</p></td>
</tr>
</tbody>
</table>

*Observera: När frontend i Webbutveckling 2 körs på en egen utvecklingsserver och egen port (t.ex. via SvelteKit) behöver backend även tillåta CORS med cookies via paketet cors och credentials: true.*

Man kan undra vad som skiljer API:et/controllern från modellen förutom att controllern skickar tillbaka resultatet som JSON med res.json() i stället för return. I API:et/controllern kontrollerar vi även att inkommande data (via req.query, req.params eller req.body) är korrekt och att användaren är inloggad. Vid fel returnerar controllern en lämplig HTTP-statuskod (t.ex. 400 eller 401) och ett felmeddelande i JSON-format.

**Testa API:et i webbläsaren** genom att surfa till http://localhost/api/posts!

### 6.2 Autentisering via API (POST /api/auth)

Nu ska vi skapa en API-endpoint för att autentisera en användare som försöker logga in via ett JSON-anrop. Först lägger vi till funktionen auth(username, password) i modellen www/models/egytalkModel.js. Funktionen kontrollerar användarnamn och lösenord med bcrypt.compare() och returnerar användaruppgifterna (utan lösenordshashen!) om allt stämmer:

**Model** – utökning av www/models/egytalkModel.js:

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr>
<td><p>import bcrypt from 'bcrypt';</p>
<p>import { pool } from './db.js';</p>
<p>/**</p>
<p>* Kontrollerar användarnamn och lösenord mot databasen egytalk.</p>
<p>* @param {string} username Användarnamn</p>
<p>* @param {string} password Lösenord i klartext</p>
<p>* @returns {Promise&lt;Object|null&gt;} Användardata eller null vid fel uppgifter</p>
<p>*/</p>
<p>export async function auth(username, password) {</p>
<p>const cleanUser = username?.trim() || '';</p>
<p>const sql = 'SELECT * FROM user WHERE username = ?';</p>
<p>const [rows] = await pool.execute(sql, [cleanUser]);</p>
<p>if (rows.length === 1) {</p>
<p>const dbUser = rows[0];</p>
<p>const match = await bcrypt.compare(password, dbUser.password);</p>
<p>if (match) {</p>
<p>// Returnera aldrig lösenordshashen</p>
<p>return {</p>
<p>uid: dbUser.uid,</p>
<p>username: dbUser.username,</p>
<p>firstname: dbUser.firstname,</p>
<p>surname: dbUser.surname</p>
<p>};</p>
<p>}</p>
<p>}</p>
<p>return null;</p>
<p>}</p></td>
</tr>
</tbody>
</table>

I www/routes/apiRoutes.js skapar vi sedan routen POST /api/auth. Om användaren redan har en aktiv session (req.session.uid) hämtar vi användaruppgifterna med getUserFromUid(req.session.uid), och annars kontrollerar vi inskickat username och pwd med auth():

**Controller / API** – POST /api/auth i www/routes/apiRoutes.js:

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr>
<td><p>import express from 'express';</p>
<p>import { auth, getUserFromUid, getAllPosts } from '../models/egytalkModel.js';</p>
<p>const router = express.Router();</p>
<p>// POST /api/auth – Loggar in användaren eller kontrollerar aktiv session</p>
<p>router.post('/auth', async (req, res) =&gt; {</p>
<p>const response = {</p>
<p>auth: false,</p>
<p>userdata: null</p>
<p>};</p>
<p>let user = null;</p>
<p>// Om användaren redan är inloggad hämtas uppgifterna via sessionens uid</p>
<p>if (req.session.uid) {</p>
<p>user = await getUserFromUid(req.session.uid);</p>
<p>} else if (req.body.username &amp;&amp; req.body.pwd) {</p>
<p>user = await auth(req.body.username, req.body.pwd);</p>
<p>}</p>
<p>if (user) {</p>
<p>return req.session.regenerate((err) =&gt; {</p>
<p>if (err) return res.status(500).json({ error: 'Sessionsfel' });</p>
<p>req.session.uid = user.uid;</p>
<p>response.auth = true;</p>
<p>response.userdata = user;</p>
<p>res.json(response);</p>
<p>});</p>
<p>}</p>
<p>res.status(401).json(response);</p>
<p>});</p></td>
</tr>
</tbody>
</table>

Skapa själv funktionen getUserFromUid(uid) i www/models/egytalkModel.js (se **Uppgift 8**) och gärna fler modellfunktioner för ett framtida projekt. I kursen **Webbutveckling 2** är det meningen att vi ska använda detta och skapa en frontend till ett nytt projekt.

### 6.3 Skydda API:er som kräver inloggning

Tänk på att skydda alla API:er där autentisering är nödvändig för att komma åt eller ändra datan. Ett enkelt sätt är att utgå från mallen nedan i dina routes:

**API-mall till EGY Talk** (www/routes/apiRoutes.js):

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr>
<td><p>router.get('/exempel', async (req, res) =&gt; {</p>
<p>const response = {</p>
<p>auth: false,</p>
<p>userdata: null</p>
<p>};</p>
<p>if (req.session.uid) {</p>
<p>response.auth = true;</p>
<p>// KOD! Hämta data från modellen och lägg i response.userdata</p>
<p>}</p>
<p>res.json(response);</p>
<p>});</p></td>
</tr>
</tbody>
</table>

**Ny skyddad variant av API som returnerar alla inlägg (GET /api/posts):**

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr>
<td><p>router.get('/posts', async (req, res) =&gt; {</p>
<p>const response = {</p>
<p>auth: false,</p>
<p>userdata: null</p>
<p>};</p>
<p>if (req.session.uid) {</p>
<p>response.auth = true;</p>
<p>response.userdata = await getAllPosts();</p>
<p>}</p>
<p>res.json(response);</p>
<p>});</p></td>
</tr>
</tbody>
</table>

<!-- cspell:ignore reate pdate elete -->
