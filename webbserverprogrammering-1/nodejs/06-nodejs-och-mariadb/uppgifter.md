# M6 Node.js, Express, EJS och MariaDB – Uppgifter att redovisa

Webbserverprogrammering 1 – Henrik Bygren

## Teoriuppgifter

Besvara följande frågor skriftligt och lämna in i lärplattformen.

1.  Vad är en SQL-injektion?

2.  Hur skyddar man sig mot SQL-injektioner i Node.js när man använder mysql2/promise och pool.execute()?

## Praktiska uppgifter

Utgå från projektmallen docker-node-mysql-basic. När du är färdig med uppgifterna ska dessa redovisas för din lärare.

### Uppgift 1 – Hämta städer på "Z"

Skapa en route i Express och en EJS-vy som hämtar och skriver ut alla städer i databasen world som börjar med bokstaven **Z**. Utgå från exemplet under avsnittet *2. Hämta data från en databas* i teoridokumentet.

### Uppgift 2 – Sök efter städer med Prepared Statements

Skapa en enkel webbplats (formulär i EJS + POST-route i server.js) där man kan söka efter städer i databasen world. Resultatet ska presentera stadens namn och antalet invånare, sorterat efter städernas namn. Använd prepared statements (?) enligt exemplet under *3. Söka i databasen med Prepared Statements*.

### Uppgift 3 – Registrera användare i databasen egytalk

Skapa ett registreringsformulär i EJS och en POST-route där man kan lägga till nya användare i tabellen user i databasen egytalk. Generera uid med SQL-funktionen UUID() och hasha lösenordet med bcrypt.hash() innan det sparas (se avsnittet *Lägg till data i en tabell (egytalk)*).

### Uppgift 4 – Inloggning mot databasen egytalk

Utgå från en tidigare inloggningsuppgift i Moment 3 eller 4, men byt ut den hårdkodade användarlistan mot tabellen user i databasen egytalk. Kontrollera lösenordet med bcrypt.compare() och förnya sessionen vid lyckad inloggning med req.session.regenerate() (se avsnittet *Inloggning och flöde i EGY Talk*).

## Uppgifter på REST API med databasen world

### Uppgift 5 – Hämta alla länder som JSON

Skapa en API-route (t.ex. GET /api/countries) som returnerar alla länder med namn, antal invånare och landskod i JSON-format med res.json() (se avsnittet *REST API (JSON)* i teoridokumentet).

### Uppgift 6 – Sök länder via query-parameter

Skapa en API-route som tar emot query-parametern name (req.query.name) och returnerar alla länder som börjar med name i JSON-format. Exempel på anrop i webbläsaren:

> http://localhost/api/countries/search?name=sw

### Uppgift 7 – Hämta städer utifrån landskod

Skapa en API-route som tar emot landskoden som parameter (t.ex. req.query.code eller route-parametern req.params.code) och returnerar alla städer i aktuellt land i JSON-format. Exempel på anrop:

> http://localhost/api/cities?code=swe

## Uppgifter på API och MVC med databasen egytalk

|  |
|----|
| **Dessa uppgifter kommer till direkt nytta i slutprojektet (EGY Talk) på de högsta betygsnivåerna.** |

Utgå från MVC-arkitekturen i projektmallen. Placera databasfunktionerna i modellen www/models/egytalkModel.js och låt dina Express-routes/controllers i www/routes/ (eller www/controllers/) anropa modellen och returnera JSON via res.json().

### Uppgift 8 – Modellfunktionen getUserFromUid(uid)

Skapa den asynkrona funktionen export async function getUserFromUid(uid) i www/models/egytalkModel.js som hämtar användarens uppgifter (uid, firstname, surname, username – men inte lösenordshashen!) utifrån ett angivet uid. Funktionen behövs senare i slutprojektet för att verifiera och hämta uppgifter om inloggade användare.

### Uppgift 9 – API som hämtar alla inlägg för en användare

Skapa en API-route (t.ex. GET /api/posts/:uid eller GET /api/posts?uid=...) som tar emot ett uid och returnerar alla postade inlägg av personen med angivet uid i JSON-format:

<table style="width:98%;">
<colgroup>
<col style="width: 98%" />
</colgroup>
<tbody>
<tr>
<td><p><mark>{</mark></p>
<p><mark>"posts": [</mark></p>
<p><mark>{</mark></p>
<p><mark>"pid": 3,</mark></p>
<p><mark>"uid": "4f999910-585e-11ed-807c-0242ac1e0003",</mark></p>
<p><mark>"post_txt": "Kalle!",</mark></p>
<p><mark>"date": "2022-10-27T15:01:54.000Z"</mark></p>
<p><mark>},</mark></p>
<p><mark>{</mark></p>
<p><mark>"pid": 8,</mark></p>
<p><mark>"uid": "4f999910-585e-11ed-807c-0242ac1e0003",</mark></p>
<p><mark>"post_txt": "Skall på konsert i kväll. Häng på!",</mark></p>
<p><mark>"date": "2022-11-01T17:39:15.000Z"</mark></p>
<p><mark>}</mark></p>
<p><mark>]</mark></p>
<p><mark>}</mark></p></td>
</tr>
</tbody>
</table>

### Uppgift 10 – API som hämtar inlägg inklusive kommentarer för en användare

Bygg vidare på Uppgift 9 så att API:et returnerar alla inlägg för ett visst uid inklusive tillhörande kommentarer (samt förnamn, efternamn och tidpunkt för varje kommentar).

**Algoritm i modellen/controllern:**

1.  Hämta alla inlägg för personen och spara i arrayen posts (await getPostsByUid(uid)).

2.  Loopa igenom arrayen posts (t.ex. med for (const post of posts)).

3.  Hämta alla kommentarer (inklusive user.firstname och user.surname via JOIN) till varje enskild post (post.pid).

4.  Lägg till egenskapen post.comments = comments; på varje post-objekt innan du skickar svaret med res.json(posts).

**Exempel:** http://localhost/api/getpostbyuid.php?uid=4f998b98-585e-11ed-807c-0242ac1e0003

Resultat

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr>
<td><p>[</p>
<p>{</p>
<p>"pid": 3,</p>
<p>"uid": "4f999910-585e-11ed-807c-0242ac1e0003",</p>
<p>"post_txt": "Kalle!",</p>
<p>"date": "2022-10-27T15:01:54.000Z",</p>
<p>"comments": [</p>
<p>{</p>
<p>"cid": 2,</p>
<p>"pid": 3,</p>
<p>"uid": "ffa6fbc4-59bf-11ed-bf0e-0242ac1f0002",</p>
<p>"comment_txt": "Bra",</p>
<p>"date": "2022-11-02T07:27:15.000Z",</p>
<p>"firstname": "Lisa",</p>
<p>"surname": "Svensson"</p>
<p>}</p>
<p>]</p>
<p>},</p>
<p>{</p>
<p>"pid": 8,</p>
<p>"uid": "4f999910-585e-11ed-807c-0242ac1e0003",</p>
<p>"post_txt": "Skall på konsert i kväll. Häng på!",</p>
<p>"date": "2022-11-01T17:39:15.000Z",</p>
<p>"comments": [</p>
<p>{</p>
<p>"cid": 3,</p>
<p>"pid": 8,</p>
<p>"uid": "4f998b98-585e-11ed-807c-0242ac1e0003",</p>
<p>"comment_txt": "Test 1",</p>
<p>"date": "2022-11-02T09:07:51.000Z",</p>
<p>"firstname": "Henrik",</p>
<p>"surname": "Bygren"</p>
<p>},</p>
<p>{</p>
<p>"cid": 5,</p>
<p>"pid": 8,</p>
<p>"uid": "9d6e1ae5-59ea-11ed-a460-0242c0a81002",</p>
<p>"comment_txt": "Jepp! Du har rätt.",</p>
<p>"date": "2022-12-02T08:24:17.000Z",</p>
<p>"firstname": "Björn",</p>
<p>"surname": "Åberg"</p>
<p>}</p>
<p>]</p>
<p>}</p>
<p>]</p></td>
</tr>
</tbody>
</table>

### Uppgift 11 – API som hämtar samtliga inlägg med kommentarer

Skapa en API-route (GET /api/posts) som returnerar samtliga inlägg i egytalk (inklusive skribentens firstname och surname) tillsammans med respektive inläggs kommentarer i JSON-format.

**Exempel:** http://localhost/api/getallposts.php

Resultat

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr>
<td><p>[</p>
<p>{</p>
<p>"pid": 3,</p>
<p>"uid": "4f999910-585e-11ed-807c-0242ac1e0003",</p>
<p>"post_txt": "Kalle!",</p>
<p>"date": "2022-10-27T15:01:54.000Z",</p>
<p>"firstname": "Anders",</p>
<p>"surname": "Larsson",</p>
<p>"comments": [</p>
<p>{</p>
<p>"cid": 2,</p>
<p>"pid": 3,</p>
<p>"uid": "ffa6fbc4-59bf-11ed-bf0e-0242ac1f0002",</p>
<p>"comment_txt": "Bra",</p>
<p>"date": "2022-11-02T07:27:15.000Z",</p>
<p>"firstname": "Lisa",</p>
<p>"surname": "Svensson"</p>
<p>}</p>
<p>]</p>
<p>},</p>
<p>{</p>
<p>"pid": 1,</p>
<p>"uid": "4f998b98-585e-11ed-807c-0242ac1e0003",</p>
<p>"post_txt": "Hej",</p>
<p>"date": "2022-10-30T15:01:02.000Z",</p>
<p>"firstname": "Henrik",</p>
<p>"surname": "Bygren",</p>
<p>"comments": [</p>
<p>{</p>
<p>"cid": 1,</p>
<p>"pid": 1,</p>
<p>"uid": "4f998b98-585e-11ed-807c-0242ac1e0003",</p>
<p>"comment_txt": "Kommentar från Henrik Bygren eller...",</p>
<p>"date": "2022-11-02T07:20:22.000Z",</p>
<p>"firstname": "Henrik",</p>
<p>"surname": "Bygren"</p>
<p>},</p>
<p>{</p>
<p>"cid": 6,</p>
<p>"pid": 1,</p>
<p>"uid": "4f998b98-585e-11ed-807c-0242ac1e0003",</p>
<p>"comment_txt": "asdas",</p>
<p>"date": "2024-01-24T08:14:32.000Z",</p>
<p>"firstname": "Henrik",</p>
<p>"surname": "Bygren"</p>
<p>}</p>
<p>]</p>
<p>},</p>
<p>{</p>
<p>"pid": 5,</p>
<p>"uid": "ffa6fbc4-59bf-11ed-bf0e-0242ac1f0002",</p>
<p>"post_txt": "Bra skrivet.",</p>
<p>"date": "2022-11-01T08:36:51.000Z",</p>
<p>"firstname": "Lisa",</p>
<p>"surname": "Svensson",</p>
<p>"comments": [</p>
<p>{</p>
<p>"cid": 4,</p>
<p>"pid": 5,</p>
<p>"uid": "4556c7b3-59c0-11ed-bf0e-0242ac1f0002",</p>
<p>"comment_txt": "Kul det du skriver!",</p>
<p>"date": "2022-12-02T09:21:52.000Z",</p>
<p>"firstname": "Filip",</p>
<p>"surname": "Älgström"</p>
<p>}</p>
<p>]</p>
<p>},</p>
<p>{</p>
<p>"pid": 6,</p>
<p>"uid": "ffa6fea0-59bf-11ed-bf0e-0242ac1f0002",</p>
<p>"post_txt": "Intressant inlägg!",</p>
<p>"date": "2022-11-01T09:36:51.000Z",</p>
<p>"firstname": "Mia",</p>
<p>"surname": "Johansson",</p>
<p>"comments": []</p>
<p>},</p>
<p>{</p>
<p>"pid": 7,</p>
<p>"uid": "ffa6fea0-59bf-11ed-bf0e-0242ac1f0002",</p>
<p>"post_txt": "KOmmer hem idag.",</p>
<p>"date": "2022-11-01T08:39:15.000Z",</p>
<p>"firstname": "Mia",</p>
<p>"surname": "Johansson",</p>
<p>"comments": []</p>
<p>},</p>
<p>{</p>
<p>"pid": 8,</p>
<p>"uid": "4f999910-585e-11ed-807c-0242ac1e0003",</p>
<p>"post_txt": "Skall på konsert i kväll. Häng på!",</p>
<p>"date": "2022-11-01T17:39:15.000Z",</p>
<p>"firstname": "Anders",</p>
<p>"surname": "Larsson",</p>
<p>"comments": [</p>
<p>{</p>
<p>"cid": 3,</p>
<p>"pid": 8,</p>
<p>"uid": "4f998b98-585e-11ed-807c-0242ac1e0003",</p>
<p>"comment_txt": "Test 1",</p>
<p>"date": "2022-11-02T09:07:51.000Z",</p>
<p>"firstname": "Henrik",</p>
<p>"surname": "Bygren"</p>
<p>},</p>
<p>{</p>
<p>"cid": 5,</p>
<p>"pid": 8,</p>
<p>"uid": "9d6e1ae5-59ea-11ed-a460-0242c0a81002",</p>
<p>"comment_txt": "Jepp! Du har rätt.",</p>
<p>"date": "2022-12-02T08:24:17.000Z",</p>
<p>"firstname": "Björn",</p>
<p>"surname": "Åberg"</p>
<p>}</p>
<p>]</p>
<p>},</p>
<p>{</p>
<p>"pid": 9,</p>
<p>"uid": "4556c4c5-59c0-11ed-bf0e-0242ac1f0002",</p>
<p>"post_txt": "Hej Test",</p>
<p>"date": "2023-03-31T08:49:47.000Z",</p>
<p>"firstname": "Ajna",</p>
<p>"surname": "Andersson",</p>
<p>"comments": []</p>
<p>},</p>
<p>{</p>
<p>"pid": 10,</p>
<p>"uid": "79e89465-5b5b-11ed-9e4f-0242c0a82002",</p>
<p>"post_txt": "Jobbigt med SQL-prov!!",</p>
<p>"date": "2023-05-15T08:17:48.000Z",</p>
<p>"firstname": "Börje",</p>
<p>"surname": "Nilsson",</p>
<p>"comments": []</p>
<p>},</p>
<p>{</p>
<p>"pid": 11,</p>
<p>"uid": "ffa6fbc4-59bf-11ed-bf0e-0242ac1f0002",</p>
<p>"post_txt": "Jag skall gå på Studentbalen om ni andra går.",</p>
<p>"date": "2023-05-07T08:13:18.000Z",</p>
<p>"firstname": "Lisa",</p>
<p>"surname": "Svensson",</p>
<p>"comments": []</p>
<p>},</p>
<p>{</p>
<p>"pid": 12,</p>
<p>"uid": "4556c4c5-59c0-11ed-bf0e-0242ac1f0002",</p>
<p>"post_txt": "Kul!",</p>
<p>"date": "2024-02-05T09:27:53.000Z",</p>
<p>"firstname": "Ajna",</p>
<p>"surname": "Andersson",</p>
<p>"comments": []</p>
<p>}</p>
<p>]</p></td>
</tr>
</tbody>
</table>

### Uppgift 12 – Sortera i datumordning

Se till att api:ets inlägg och kommentarer sorteras i datumordning.

<!-- cspell:ignore asdas -->
