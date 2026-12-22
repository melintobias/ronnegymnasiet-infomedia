---
titel: Node.js, Express och MariaDB
kurs: webbserverprogrammering-1
moment: 06-nodejs-och-mariadb
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: original
taggar: [nodejs, express, mysql2, mariadb, sql-injektion, sessioner, api, json, crud, mvc]
licens: CC-BY-NC-SA-4.0
---

# Node.js, Express och MariaDB

I det här momentet kopplar du webbservern i Node.js och Express till databaserna från [moment 5](../05-databashantering/databashantering.md). Exemplen i början är avskalade så att du kan fokusera på det viktigaste i varje steg. När du bygger en större webbplats, som slutprojektet EGY Talk, delar du upp koden i moduler enligt MVC.

Webbapplikationen byggs i tre skikt. Klienten, alltså webbläsaren, visar gränssnittet med HTML, CSS och JavaScript. Servern innehåller logiken i Node.js och Express. Databashanteraren MariaDB lagrar data. Klienten kommunicerar bara med servern, och servern ansluter till databasen med ett eget databaskonto.

```mermaid
flowchart LR
    K["Klient<br/>HTML, CSS, JavaScript"] <--> S["Server<br/>Node.js och Express"] <--> D[("Databas<br/>MariaDB")]
```

Node.js kommunicerar med MariaDB via npm-paketet 🌐 [mysql2](https://sidorares.github.io/node-mysql2/docs) och dess promise-gränssnitt `mysql2/promise`.[^pakethanterare] Med det kan du skriva asynkron kod med `async` och `await`. Paketet har också stöd för förberedda frågor (_prepared statements_) med platshållaren `?`, som skyddar mot SQL-injektioner.

Du kommer att

- skapa en återanvändbar databasanslutning med en anslutningspool
- hämta och söka efter data i databasen `world` och visa resultatet i EJS-vyer
- lägga databaskoden i en egen modul
- registrera användare med hashade lösenord i databasen `egytalk`
- bygga inloggning med sessioner och visa och spara inlägg och kommentarer
- skapa REST API:er som svarar med JSON
- dela upp koden enligt MVC.

Exemplen fungerar med både 💻 [nodejs-moment_3-mall](https://github.com/ByHe/nodejs-moment_3-mall) och grundmallen 💻 [docker-node-mysql-basic](https://github.com/ByHe/docker-node-mysql-basic). Fortsätt i projektmappen från [moment 5](../05-databashantering/README.md), så att databaserna och databasanvändarna finns kvar. Den här mappstrukturen rekommenderas:

| Fil eller mapp | Ansvar |
|---|---|
| `www/server.js` | Startar Express, ställer in middleware (`express.urlencoded`, `express-session`, EJS) och kopplar in routes. |
| `www/models/db.js` | Skapar och exporterar anslutningspoolen till databasen `world`. |
| `www/models/egytalkDb.js` | Skapar och exporterar anslutningspoolen till databasen `egytalk`. |
| `www/models/worldModel.js` och `www/models/egytalkModel.js` | Innehåller återanvändbara funktioner med SQL-frågor (modellen i MVC). |
| `www/routes/` | Tar emot HTTP-anrop och anropar modellen (kontrollern eller API:et i MVC). |
| `www/views/` | EJS-mallar och delmallar (_partials_) som skapar HTML till webbläsaren (vyn i MVC). |

`package.json` i mallen innehåller `"type": "module"`, så du kan använda `import` och `export`. Mallen har redan paketen `mysql2` och `express-session`. Om du inte installerade bcrypt i [moment 4](../04-sakerhet/sakerhet.md#hasha-lösenord-med-bcrypt) gör du det nu:[^npm]

```bash
docker compose exec node-server npm install bcrypt
```

I båda mallarna bevakar Nodemon bara `server.js`, `views` och `public`. Lägg till mapparna för modeller och routes i `www/nodemon.json`, så att servern startar om även när du ändrar i dem:

```json
"watch": [
  "server.js",
  "models",
  "routes",
  "views",
  "public"
],
```

Skapa mapparna `www/models` och `www/routes` och starta om servern, så att ändringen börjar gälla:

```bash
docker compose restart node-server
```

Exempel som du bör testa själv är markerade med 🛠️.

## Kommunikation mellan Node.js och MariaDB

### Ansluta till databasen

Skapa först en modul som ansluter till databasservern och databasen `world`. Du importerar den sedan i servern och i modellerna. I stället för en enstaka anslutning skapar du en anslutningspool med `createPool()`. Poolen håller flera anslutningar öppna och delar ut dem till samtidiga besökare.

**www/models/db.js**

```js
import mysql from 'mysql2/promise';

export const pool = mysql.createPool({
  host: 'mariadb',
  user: 'world',
  password: '12345',
  database: 'world',
  charset: 'utf8mb4'
});
```

Tänk på det här:

- Användarnamnet och lösenordet ska vara desamma som för användaren `world` som du skapade i [moment 5](../05-databashantering/databashantering.md#användare-och-rättigheter-️).
- I Docker är `host` namnet på databastjänsten i `docker-compose.yml`, alltså `mariadb`. Kör du Node.js utan Docker används `localhost`.
- Anslut aldrig som `root` från webbapplikationen. Om någon kommer åt källkoden blir skadan mindre när användaren bara har rättigheter till en databas. I produktion ska uppgifterna dessutom hämtas från miljövariabler (`process.env`) i stället för att stå i koden.

### Hämta data från databasen

Exemplet hämtar alla länder i Europa som börjar på S, sorterade efter namn. Bara landets namn och antal invånare visas.

Har du redan en `server.js` från [moment 3](../03-mallar-och-sessioner/README.md) och [4](../04-sakerhet/README.md) behåller du den. Lägg till importen av `pool`, raden med `express.json()` om den saknas och routen `/countries`. Exemplet visar en hel fil, så att du ser var delarna ska stå. Varje import, `const app` och inställning får bara finnas en gång i filen.

**www/server.js**

```js
import express from 'express';
import path from 'node:path';
import { pool } from './models/db.js';

const app = express();

app.set('view engine', 'ejs');
app.set('views', path.join(import.meta.dirname, 'views'));
app.use(express.static(path.join(import.meta.dirname, 'public')));
app.use(express.urlencoded({ extended: true }));
app.use(express.json());

app.get('/countries', async (req, res) => {
  // SQL-frågan
  const sql = "SELECT Name, Population FROM country WHERE Name LIKE 'S%' AND Continent = 'Europe' ORDER BY Name";

  // Kör frågan mot tabellen country i databasen world
  const [rows] = await pool.execute(sql);

  // Skickar resultatet till mallen views/countries.ejs
  res.render('countries', { countries: rows });
});

app.listen(3000, () => {
  console.log('Servern lyssnar på port 3000');
});
```

De routes som visas i de följande exemplen lägger du före `app.listen()`.

Så fungerar koden:

1. `import { pool } from './models/db.js'` hämtar anslutningspoolen.
2. Routens funktion är markerad med `async`, så du kan använda `await` medan du väntar på svar från databasen.
3. `pool.execute(sql)` kör frågan och returnerar en array med två element: posterna och information om kolumnerna. Med destrukturering, `const [rows]`, plockar du ut posterna.
4. Varje post i `rows` är ett objekt med kolumnnamnen som nycklar, till exempel `row.Name` och `row.Population`.

Om en fråga misslyckas, till exempel för att databasen inte är igång, kastar `pool.execute()` ett fel. I Express 4 kraschar då servern.[^async]

**www/views/countries.ejs**

```ejs
<!DOCTYPE html>
<html lang="sv">
<head>
  <meta charset="UTF-8">
  <title>Länder i Europa på S</title>
</head>
<body>
  <h1>Länder i Europa som börjar på S</h1>
  <% for (const row of countries) { %>
    <p><strong>Land:</strong> <%= row.Name %> – <strong>Antal invånare:</strong> <%= row.Population %></p>
  <% } %>
</body>
</html>
```

Skriv alltid ut data från databasen med `<%= ... %>`. Då gör EJS om specialtecken till HTML-entiteter, vilket skyddar mot XSS, som i [moment 4](../04-sakerhet/sakerhet.md#1-xss-cross-site-scripting).

### Söka i databasen

Nu skapar du ett sökformulär där användaren skriver början på ett landsnamn. Sätt aldrig in användarens text direkt i SQL-frågan, till exempel med `` `WHERE Name LIKE '${country}%'` ``. Då kan en angripare skriva SQL-kod i formuläret och ändra frågan. Det kallas _SQL-injektion_.

Använd i stället en förberedd fråga. Skriv ett frågetecken (`?`) som platshållare i frågan och skicka värdet i en array som andra argument till `pool.execute()`. Databasen tar emot frågan och värdena var för sig, så värdet tolkas alltid som data och aldrig som SQL.

**www/views/search.ejs**

```ejs
<!DOCTYPE html>
<html lang="sv">
<head>
  <meta charset="UTF-8">
  <title>Sök länder</title>
</head>
<body>
  <h1>Sök länder</h1>
  <form method="POST" action="/search">
    <label for="country">Land:</label>
    <input type="text" id="country" name="country" value="<%= searchWord %>" size="20" required>
    <button type="submit">Sök</button>
  </form>
  <% if (countries.length > 0) { %>
    <h2>Sökresultat</h2>
    <% countries.forEach(row => { %>
      <p>
        <strong>Land:</strong> <%= row.Name %>
        <strong>Antal invånare:</strong> <%= row.Population %>
      </p>
    <% }) %>
  <% } else if (searchWord) { %>
    <p>Inga länder matchade "<%= searchWord %>".</p>
  <% } %>
</body>
</html>
```

**www/server.js**

```js
// Ger värdet som text utan blanksteg i början och slutet,
// eller en tom sträng om värdet saknas eller inte är text
function toText(value) {
  return typeof value === 'string' ? value.trim() : '';
}

// Visar sökformuläret (GET)
app.get('/search', (req, res) => {
  res.render('search', { countries: [], searchWord: '' });
});

// Tar emot sökningen och frågar databasen (POST)
app.post('/search', async (req, res) => {
  const country = toText(req.body.country);

  // ? är en platshållare som ersätts med värdet i arrayen
  const sql = 'SELECT Name, Population FROM country WHERE Name LIKE ? ORDER BY Name';
  const [rows] = await pool.execute(sql, [`${country}%`]);

  res.render('search', { countries: rows, searchWord: country });
});
```

Ett anrop kan innehålla annat än text, till exempel en lista. `trim()` finns bara på strängar och skulle då kasta ett fel. Därför går all text från besökaren genom `toText()`. Du använder funktionen i flera routes nedan.

Om användaren skriver `Sw` skickas strängen `Sw%` som värde till platshållaren. Om frågan har flera `?` ersätts de i samma ordning som värdena står i arrayen.

### Lägg databaskoden i en egen fil 🛠️

I exemplet ligger SQL-frågan direkt i routen. Behöver en annan route samma sökning måste du kopiera frågan, och ändras tabellen måste du rätta på flera ställen. Därför samlar du databaskoden i egna moduler och anropar den med funktioner.

Skapa modulen `worldModel.js` i `www/models` och lägg frågan i en funktion där.

**www/models/worldModel.js**

```js
import { pool } from './db.js';

/**
 * Hämtar länder vars namn börjar på en viss text.
 * @param {string} name Början av landets namn
 * @returns {Promise<Array>} Ländernas namn och antal invånare
 */
export async function getCountriesByName(name) {
  const sql = 'SELECT Name, Population FROM country WHERE Name LIKE ? ORDER BY Name';
  const [rows] = await pool.execute(sql, [`${name}%`]);
  return rows;
}
```

Importera funktionen överst i `server.js` och ändra routen så att den anropar funktionen.

**www/server.js**

```js
import { getCountriesByName } from './models/worldModel.js';

// Tar emot sökningen och anropar modellen (POST)
app.post('/search', async (req, res) => {
  const country = toText(req.body.country);
  const countries = await getCountriesByName(country);

  res.render('search', { countries, searchWord: country });
});
```

Nu har filerna olika ansvar:

| Fil | Ansvar |
| --- | --- |
| `www/models/db.js` | Ansluter till databasen. |
| `www/models/worldModel.js` | Kör SQL-frågor och returnerar data, men skapar ingen HTML. |
| `www/server.js` | Tar emot sökordet, anropar funktionen och väljer vy. Routen innehåller ingen SQL. |
| `www/views/search.ejs` | Visar resultatet. |

Att hålla isär olika slags logik kallas _separation av logik_ och gör koden lättare att ändra, testa och återanvända. Modulen i `www/models` motsvarar modellen i _Model-View-Controller_ (MVC), ett vanligt sätt att bygga upp webbapplikationer. Slutet av genomgången visar ⭐ [MVC](#renodlad-back-end-med-mvc-fördjupning) i sin helhet.

De följande exemplen har SQL-frågorna direkt i `server.js` för att vara korta. Lägg dem i funktioner när du bygger en egen webbplats.

### Lägga till data i en tabell

Nu använder du databasen `egytalk` från [moment 5](../05-databashantering/README.md). Skapa en användare `egytalk` med rättigheter till databasen, på samma sätt som användaren `world`. Lägg anslutningen i en egen modul, så att sidorna som använder `world` fortsätter att fungera. Om du i stället skapar ett nytt projekt för EGY Talk behöver du exportera `egytalk` från det gamla projektet, skapa en tom databas med samma namn och kollationeringen `utf8mb4_swedish_ci` i det nya projektet och importera databasen där. Installera sedan bcrypt i containern med `docker compose exec node-server npm install bcrypt` från projektmappen.

**www/models/egytalkDb.js**

```js
import mysql from 'mysql2/promise';

export const pool = mysql.createPool({
  host: 'mariadb',
  user: 'egytalk',
  password: '12345',
  database: 'egytalk',
  charset: 'utf8mb4'
});
```

Båda modulerna exporterar `pool`. I `server.js` ger du därför den nya poolen namnet `egytalkPool` med `as` när du importerar den.

När en ny användare registreras i tabellen `user` händer två saker:

- MariaDB skapar ett unikt användar-id med SQL-funktionen `UUID()`.
- Lösenordet hashas med `bcrypt.hash(password, 10)` innan det sparas, så att det aldrig lagras i klartext.

💻 [bcrypt](https://github.com/kelektiv/node.bcrypt.js) ignorerar den del av lösenordet som kommer efter 72 byte. Därför kontrollerar vi längden med `Buffer.byteLength()` både vid registrering och vid inloggning. Ett tecken kan ta flera byte i UTF-8.

Du ska redovisa [moment 3](../03-mallar-och-sessioner/README.md) och [4](../04-sakerhet/README.md) senare, så spara en commit eller en kopia av projektmappen innan du fortsätter. Har du gjort uppgift 6 i [moment 3](../03-mallar-och-sessioner/README.md) finns `/register` redan. Ta då bort routerna `GET /register` och `POST /register` ur `server.js` och ersätt `register.ejs`. Annars är det de gamla routerna som svarar, och användaren sparas i JSON-filen i stället för i databasen.

**www/views/register.ejs**

```ejs
<!DOCTYPE html>
<html lang="sv">
<head>
  <meta charset="UTF-8">
  <title>Lägg till användare</title>
</head>
<body>
  <h1>Skapa nytt konto</h1>
  <% if (error) { %>
    <p style="color: red;"><%= error %></p>
  <% } %>
  <form method="POST" action="/register">
    <label>Förnamn: <input type="text" name="firstName" required></label><br>
    <label>Efternamn: <input type="text" name="surName" required></label><br>
    <label>Användarnamn: <input type="text" name="userName" required></label><br>
    <label>Lösenord: <input type="password" name="password" required></label><br>
    <button type="submit">Skapa konto</button>
  </form>
</body>
</html>
```

**www/server.js**

```js
import bcrypt from 'bcrypt';
import { pool as egytalkPool } from './models/egytalkDb.js';

app.get('/register', (req, res) => {
  res.render('register', { error: null });
});

app.post('/register', async (req, res) => {
  const firstName = toText(req.body.firstName);
  const surName = toText(req.body.surName);
  const userName = toText(req.body.userName);
  const { password } = req.body;

  // Kontrollerar att alla fält är ifyllda
  if (!firstName || !surName || !userName || !password || typeof password !== 'string') {
    return res.status(400).render('register', { error: 'Alla fält måste fyllas i.' });
  }

  if ([...firstName].length > 40 || [...surName].length > 40 || [...userName].length > 30) {
    return res.status(400).render('register', { error: 'Förnamn och efternamn får ha högst 40 tecken var och användarnamnet högst 30.' });
  }

  if (Buffer.byteLength(password) > 72) {
    return res.status(400).render('register', { error: 'Lösenordet får vara högst 72 byte långt.' });
  }

  // Hashar lösenordet med kostnadsfaktorn 10
  const hashedPassword = await bcrypt.hash(password, 10);

  try {
    const sql = 'INSERT INTO user (uid, firstname, surname, username, password) VALUES (UUID(), ?, ?, ?, ?)';
    await egytalkPool.execute(sql, [firstName, surName, userName, hashedPassword]);

    // Registreringen lyckades, skicka användaren till inloggningen
    res.redirect('/login');
  } catch (err) {
    // Användarnamnet finns redan (UNIQUE)
    if (err.code === 'ER_DUP_ENTRY') {
      return res.status(400).render('register', { error: 'Användarnamnet är redan upptaget.' });
    }
    throw err;
  }
});
```

Lägg `import`-raderna överst i `server.js`, tillsammans med de andra. Hoppa över dem som redan finns där.[^register]

## Inloggning, inlägg och kommentarer i EGY Talk

### Sessioner och startsida

Startsidan och inloggningen ersätter dem som du byggde i [moment 3](../03-mallar-och-sessioner/README.md) och [4](../04-sakerhet/README.md). Ta bort routerna `GET /`, `GET /login`, `POST /login` och `/logout` ur `server.js`. Annars är det de gamla som svarar. Klotterplanket och övriga sidor kan ligga kvar. Finns importen av `express-session` och `app.use(session(…))` redan i filen behåller du dem och hoppar över motsvarande rader nedan.

Börja med att slå på sessioner och skapa en startsida (`/`). Den visar olika innehåll beroende på om användaren är inloggad, alltså om `req.session.uid` finns.

**www/server.js**

```js
import session from 'express-session';

app.use(session({
  secret: process.env.SESSION_SECRET || 'utvecklingsnyckel-byt-mig',
  resave: false,
  saveUninitialized: false,
  cookie: { httpOnly: true, sameSite: 'lax' }
}));

// Visar en privat vy om användaren är inloggad och annars en publik vy
app.get('/', (req, res) => {
  if (req.session.uid) {
    // I avsnittet om inlägg och kommentarer hämtar routen även inlägg
    res.render('private', {
      user: {
        uid: req.session.uid,
        username: req.session.username,
        name: req.session.name
      },
      posts: []
    });
  } else {
    res.render('public');
  }
});
```

Vyn `private.ejs` skapar du i avsnittet [Visa inlägg och spara kommentarer](#visa-inlägg-och-spara-kommentarer). Innan dess visar startsidan ett fel när du har loggat in.

Inställningarna för sessionscookien är desamma som i [moment 4](../04-sakerhet/sakerhet.md#sessionskapning).[^session]

**www/views/public.ejs** (visas för utloggade)

```ejs
<!DOCTYPE html>
<html lang="sv">
<head>
  <meta charset="UTF-8">
  <title>EGY Talk</title>
</head>
<body>
  <h1>Välkommen till EGY Talk</h1>
  <p>Detta innehåll är offentligt och kan ses av alla.</p>
  <a href="/login">Logga in</a> | <a href="/register">Skapa konto</a>
</body>
</html>
```

### Inloggning och utloggning

Vid inloggning hämtar servern användaren i tabellen `user` med hjälp av `username`. `bcrypt.compare()` jämför det inskrivna lösenordet med hashen i databasen. Om de stämmer skapar `req.session.regenerate()` ett nytt sessions-id, som skydd mot sessionsfixering (_session fixation_). Därefter sparas användarens uppgifter i sessionen.

Ersätt innehållet i `login.ejs` från [moment 3](../03-mallar-och-sessioner/README.md) med det här:

**www/views/login.ejs**

```ejs
<!DOCTYPE html>
<html lang="sv">
<head>
  <meta charset="UTF-8">
  <title>Logga in – EGY Talk</title>
</head>
<body>
  <h1>Logga in</h1>
  <% if (error) { %>
    <p style="color: red;"><%= error %></p>
  <% } %>
  <form method="POST" action="/login">
    <label>Användarnamn: <input type="text" name="userName" required></label><br>
    <label>Lösenord: <input type="password" name="password" required></label><br>
    <button type="submit">Logga in</button>
  </form>
</body>
</html>
```

**www/server.js**

```js
app.get('/login', (req, res) => {
  res.render('login', { error: null });
});

app.post('/login', async (req, res) => {
  const userName = toText(req.body.userName);
  const { password } = req.body;
  const [rows] = await egytalkPool.execute('SELECT * FROM user WHERE username = ?', [userName]);

  if (rows.length === 1 && typeof password === 'string' && Buffer.byteLength(password) <= 72) {
    const dbUser = rows[0];
    const match = await bcrypt.compare(password, dbUser.password);

    if (match) {
      return req.session.regenerate((err) => {
        if (err) return res.status(500).send('Sessionsfel');
        req.session.uid = dbUser.uid;
        req.session.username = dbUser.username;
        req.session.name = `${dbUser.firstname} ${dbUser.surname}`;
        res.redirect('/');
      });
    }
  }

  res.status(401).render('login', { error: 'Felaktigt användarnamn eller lösenord.' });
});

app.post('/logout', (req, res) => {
  req.session.destroy(() => {
    res.redirect('/');
  });
});
```

`toText()` och `typeof` behövs om någon skickar anropet utan formuläret. mysql2 godtar inte `undefined` som värde, och `bcrypt.compare()` kräver text. Felen skulle krascha servern.[^async]

Klotterplanket och de andra sidorna från [moment 3](../03-mallar-och-sessioner/README.md) och [4](../04-sakerhet/README.md) läser `req.session.inloggad` och `req.session.user`. Har du kvar sådana sidor lägger du till de här raderna efter `req.session.name` i `POST /login`. Annars räknas användaren som utloggad på de sidorna:

```js
req.session.inloggad = true;
req.session.user = dbUser.username;
```

### Visa inlägg och spara kommentarer

Nu bygger du ut startsidan. I stället för en tom array hämtar routen den inloggade användarens inlägg med en `JOIN` mellan `post` och `user`. För varje inlägg hämtar den sedan kommentarerna, som är kopplade via `pid`. Kommentarerna läggs i arrayen `post.comments` innan allt skickas till `views/private.ejs`. Ersätt den tidigare routen `GET /` med den här. Ligger båda kvar svarar den som registrerades först, och då visas inga inlägg.

**www/server.js**

```js
// Visar inloggade användares inlägg och annars den publika sidan
app.get('/', async (req, res) => {
  if (!req.session.uid) {
    return res.render('public');
  }

  // 1. Hämtar den inloggade användarens inlägg
  const postSql = `
    SELECT post.*, user.firstname, user.surname, user.username
    FROM post
    JOIN user ON post.uid = user.uid
    WHERE post.uid = ?
    ORDER BY post.date DESC
    LIMIT 30
  `;
  const [posts] = await egytalkPool.execute(postSql, [req.session.uid]);

  // 2. Hämtar kommentarerna till varje inlägg
  const commentSql = `
    SELECT comment.*, user.firstname, user.surname
    FROM comment
    JOIN user ON comment.uid = user.uid
    WHERE comment.pid = ?
    ORDER BY comment.date ASC
  `;
  for (const post of posts) {
    const [comments] = await egytalkPool.execute(commentSql, [post.pid]);
    post.comments = comments;
  }

  res.render('private', {
    user: {
      uid: req.session.uid,
      username: req.session.username,
      name: req.session.name
    },
    posts
  });
});

// Sparar en ny kommentar till ett inlägg
app.post('/comment', async (req, res) => {
  if (!req.session.uid) return res.redirect('/login');

  const comment = toText(req.body.comment);
  const { pid } = req.body;

  // pid är INT UNSIGNED i databasen och kan vara högst 4294967295
  if (typeof pid !== 'string' || !/^[1-9][0-9]*$/.test(pid) || Number(pid) > 4294967295) {
    return res.status(400).send('Ogiltigt inlägg.');
  }

  if (comment) {
    try {
      const sql = 'INSERT INTO comment (pid, uid, comment_txt, date) VALUES (?, ?, ?, NOW())';
      await egytalkPool.execute(sql, [pid, req.session.uid, comment]);
    } catch (err) {
      if (err.code === 'ER_DATA_TOO_LONG') {
        return res.status(400).send('Kommentaren är för lång.');
      }
      // Inlägget finns inte (främmande nyckel)
      if (err.code === 'ER_NO_REFERENCED_ROW_2') {
        return res.status(400).send('Inlägget finns inte.');
      }
      throw err;
    }
  }

  res.redirect('/');
});
```

`NOW()` låter databasen sätta datum och tid.

**www/views/private.ejs**

```ejs
<!DOCTYPE html>
<html lang="sv">
<head>
  <meta charset="UTF-8">
  <title>EGY Talk – Mina inlägg</title>
</head>
<body>
  <p>Inloggad som: <strong><%= user.name %></strong> (<%= user.username %>)</p>
  <p>User-ID: <%= user.uid %></p>
  <form method="POST" action="/logout">
    <button type="submit">Logga ut</button>
  </form>
  <% posts.forEach(post => { %>
    <article>
      <p><strong><%= post.firstname %> <%= post.surname %></strong></p>
      <p><%= post.post_txt %></p>
      <p class="time"><time><%= post.date.toLocaleString('sv-SE') %></time></p>
      <section>
        <% post.comments.forEach(c => { %>
          <article>
            <p><strong><%= c.firstname %> <%= c.surname %>:</strong> <%= c.comment_txt %></p>
            <p class="time"><time><%= c.date.toLocaleString('sv-SE') %></time></p>
          </article>
        <% }) %>
      </section>
      <%- include('partials/commentForm', { pid: post.pid }) %>
    </article>
  <% }) %>
</body>
</html>
```

mysql2 gör om fält av typen `DATETIME` till JavaScript-objekt av typen `Date`. `toLocaleString('sv-SE')` skriver ut dem som till exempel `2026-12-09 22:57:19`.[^date]

Kommentarsformuläret ligger i en delmall.

**www/views/partials/commentForm.ejs**

```ejs
<form action="/comment" method="POST">
  <textarea placeholder="Skriv en kommentar..." cols="35" rows="2" name="comment" required></textarea><br>
  <input type="hidden" name="pid" value="<%= pid %>">
  <button type="submit">Kommentera</button>
</form>
```

Det dolda fältet (`type="hidden"`) `pid` talar om för servern vilket inlägg kommentaren hör till. `uid` hämtas däremot från `req.session.uid` på servern, så användaren kan inte kommentera i någon annans namn.

## REST API med Express (fördjupning)

Ett REST API låter program kommunicera med webbens protokoll, alltså med HTTP-anrop som GET och POST. Du kan testa ett GET-API direkt i webbläsaren genom att skriva anropet i adressfältet. Större och publika API:er kräver ibland en API-nyckel för att förhindra otillåten användning.

API:erna i momentet svarar med 📖 [JSON](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/JSON). Tanken är att du ska kunna använda dem i kursen Webbutveckling 2.

### Ett API skiljer front-end från back-end

Med API:er kan du helt separera front-end och back-end. I Webbutveckling 2 skriver du webbsidorna med HTML, CSS och JavaScript. JavaScript i webbläsaren hämtar data med `fetch()`, och JavaScript eller ett ramverk som SvelteKit eller React bygger sidan. Servern skapar alltså inte längre färdig HTML med EJS.

Servern i Node.js och Express skickar då bara rådata som JSON via API:er. Samma back-end kan också användas av en mobilapp eller andra system.

```mermaid
sequenceDiagram
    participant W as Webbläsaren<br/>HTML, CSS och JavaScript
    participant S as Servern<br/>Node.js och Express
    W->>S: API-anrop: localhost/api/countries/search?name=swe
    S-->>W: API-svar: [{"Name": "Sweden"}]
```

### API:er i Express 🛠️

I Express är det enkelt att skapa JSON-API:er. `res.json(data)` gör om objekt och arrayer till JSON och sätter rubriken `Content-Type: application/json; charset=utf-8`.

De två första exemplen hämtar länder ur databasen `world` med `pool`. CRUD-exemplen längre ned använder `egytalkPool`.

**www/server.js**

```js
// GET /api/countries – returnerar alla länder i databasen world som JSON
app.get('/api/countries', async (req, res) => {
  const sql = 'SELECT Code, Name, Population FROM country ORDER BY Name';
  const [rows] = await pool.execute(sql);
  res.json(rows);
});

// GET /api/countries/search?name=sw – läser parametern name i adressen
app.get('/api/countries/search', async (req, res) => {
  const name = toText(req.query.name);
  const sql = 'SELECT Code, Name, Population FROM country WHERE Name LIKE ? ORDER BY Name';
  const [rows] = await pool.execute(sql, [`${name}%`]);
  res.json(rows);
});
```

Testa med `http://localhost/api/countries/search?name=sw`.

Data i adressen kan skickas som frågeparametrar (_query parameters_) eller som routeparametrar (_route parameters_):

| Typ | Exempel på adress | Route i Express | Läses med |
|---|---|---|---|
| Frågeparameter | `/api/cities?code=swe` | `/api/cities` | `req.query.code` |
| Routeparameter | `/api/users/4f999910-…/posts` | `/api/users/:uid/posts` | `req.params.uid` |

### CRUD med REST API

I ett komplett REST API motsvarar de fyra grundoperationerna CRUD (_create, read, update, delete_) varsin HTTP-metod och SQL-sats:

| Operation | HTTP-metod | Exempel på endpoint | SQL |
|---|---|---|---|
| Create (skapa) | `POST` | `/api/posts` | `INSERT` |
| Read (hämta) | `GET` | `/api/posts` och `/api/posts/:pid` | `SELECT` |
| Update (ändra) | `PUT` eller `PATCH` | `/api/posts/:pid` | `UPDATE` |
| Delete (ta bort) | `DELETE` | `/api/posts/:pid` | `DELETE` |

För att Express ska kunna läsa JSON i `req.body` behövs middleware-funktionen `express.json()`. Den finns redan i `server.js` i projektmallen:

```js
app.use(express.json());
```

Exemplet nedan är ett komplett CRUD-API för inlägg i databasen `egytalk`. I ett riktigt system ska användarens `uid` hämtas från sessionen, och servern ska kontrollera att användaren får ändra eller ta bort inlägget.

**www/server.js**

```js
// CREATE – skapar ett nytt inlägg (POST /api/posts)
app.post('/api/posts', async (req, res) => {
  const uid = toText(req.body.uid);
  const post_txt = toText(req.body.post_txt);

  if (!uid || !post_txt) {
    return res.status(400).json({ error: 'uid och post_txt krävs.' });
  }

  try {
    const sql = 'INSERT INTO post (uid, post_txt, date) VALUES (?, ?, NOW())';
    const [result] = await egytalkPool.execute(sql, [uid, post_txt]);

    res.status(201).json({
      message: 'Inlägg skapat',
      pid: result.insertId
    });
  } catch (err) {
    if (err.code === 'ER_DATA_TOO_LONG') {
      return res.status(400).json({ error: 'För långt användar-id eller inlägg.' });
    }
    // Användaren finns inte (främmande nyckel)
    if (err.code === 'ER_NO_REFERENCED_ROW_2') {
      return res.status(400).json({ error: 'Användaren finns inte.' });
    }
    throw err;
  }
});

// READ – hämtar alla inlägg (GET /api/posts)
app.get('/api/posts', async (req, res) => {
  const sql = 'SELECT pid, uid, post_txt, date FROM post ORDER BY date DESC';
  const [rows] = await egytalkPool.execute(sql);
  res.json(rows);
});

// READ – hämtar ett inlägg med ett visst pid (GET /api/posts/:pid)
app.get('/api/posts/:pid', async (req, res) => {
  const { pid } = req.params;
  if (!/^[1-9][0-9]*$/.test(pid) || Number(pid) > 4294967295) {
    return res.status(400).json({ error: 'Ogiltigt id för inlägget.' });
  }
  const sql = 'SELECT pid, uid, post_txt, date FROM post WHERE pid = ?';
  const [rows] = await egytalkPool.execute(sql, [pid]);

  if (rows.length === 0) {
    return res.status(404).json({ error: 'Inlägget hittades inte.' });
  }

  res.json(rows[0]);
});

// UPDATE – ändrar texten i ett inlägg (PUT /api/posts/:pid)
app.put('/api/posts/:pid', async (req, res) => {
  const { pid } = req.params;
  if (!/^[1-9][0-9]*$/.test(pid) || Number(pid) > 4294967295) {
    return res.status(400).json({ error: 'Ogiltigt id för inlägget.' });
  }
  const post_txt = toText(req.body.post_txt);

  if (!post_txt) {
    return res.status(400).json({ error: 'post_txt krävs.' });
  }

  try {
    const sql = 'UPDATE post SET post_txt = ? WHERE pid = ?';
    const [result] = await egytalkPool.execute(sql, [post_txt, pid]);

    if (result.affectedRows === 0) {
      return res.status(404).json({ error: 'Inlägget hittades inte.' });
    }

    res.json({ message: 'Inlägg uppdaterat' });
  } catch (err) {
    if (err.code === 'ER_DATA_TOO_LONG') {
      return res.status(400).json({ error: 'Inlägget är för långt.' });
    }
    throw err;
  }
});

// DELETE – tar bort ett inlägg (DELETE /api/posts/:pid)
app.delete('/api/posts/:pid', async (req, res) => {
  const { pid } = req.params;
  if (!/^[1-9][0-9]*$/.test(pid) || Number(pid) > 4294967295) {
    return res.status(400).json({ error: 'Ogiltigt id för inlägget.' });
  }
  const sql = 'DELETE FROM post WHERE pid = ?';
  const [result] = await egytalkPool.execute(sql, [pid]);

  if (result.affectedRows === 0) {
    return res.status(404).json({ error: 'Inlägget hittades inte.' });
  }

  res.json({ message: 'Inlägg borttaget' });
});
```

### Testa API:et

GET-anropen kan du testa i webbläsarens adressfält. För `POST`, `PUT` och `DELETE` med JSON behöver du ett verktyg, till exempel tillägget Thunder Client eller REST Client i VS Code, eller `curl` i terminalen:[^curl]

```bash
curl -X PUT -H "Content-Type: application/json" -d '{"post_txt": "Ny text"}' http://localhost/api/posts/1
```

Du kan också använda testsidan nedan.

> [!NOTE]
> JavaScript i webbläsaren som hämtar data med `fetch()` och uppdaterar sidan ingår inte i Webbserverprogrammering 1. Det tar du upp i Webbutveckling 2. Testsidan är en färdig testklient som du kan kopiera för att prova dina API-routes.

Spara sidan som `www/public/test-api.html`. Express delar redan ut filerna i `www/public/`, så du behöver inte ändra i `server.js`. Öppna sedan `http://localhost/test-api.html`.[^port]

**www/public/test-api.html**

```html
<!DOCTYPE html>
<html lang="sv">
<head>
  <meta charset="UTF-8">
  <title>Testa REST API (CRUD)</title>
</head>
<body>
  <h1>Testklient för REST API – EGY Talk</h1>
  <p>
    <strong>OBS!</strong> Klientsides-JavaScript (<code>fetch()</code>) ingår <strong>inte</strong> i kursen
    <em>Webbserverprogrammering 1</em>, utan behandlas i <em>Webbutveckling 2</em>.
    Den här färdiga sidan används enbart som ett testverktyg för att prova dina API-routes.
  </p>

  <fieldset>
    <legend>1. CREATE – Skapa nytt inlägg (POST /api/posts)</legend>
    <label>Användar-ID (uid): <input type="text" id="create-uid" placeholder="t.ex. 4f999910-..."></label><br><br>
    <label>Inläggstext (post_txt): <input type="text" id="create-text" size="40" placeholder="Skriv ett inlägg..."></label><br><br>
    <button type="button" onclick="createPost()">Skapa (POST)</button>
  </fieldset>
  <br>
  <fieldset>
    <legend>2. READ – Hämta alla inlägg (GET /api/posts)</legend>
    <button type="button" onclick="getAllPosts()">Hämta alla (GET)</button>
  </fieldset>
  <br>
  <fieldset>
    <legend>3. READ / UPDATE / DELETE – Hantera ett specifikt inlägg (:pid)</legend>
    <label>Inläggs-ID (pid): <input type="text" id="post-pid" placeholder="Klistra in ett pid..."></label>
    <button type="button" onclick="getOnePost()">Hämta ett (GET)</button>
    <button type="button" onclick="deletePost()">Ta bort (DELETE)</button>
    <br><br>
    <label>Ny inläggstext: <input type="text" id="update-text" size="40" placeholder="Ny text vid uppdatering..."></label>
    <button type="button" onclick="updatePost()">Uppdatera (PUT)</button>
  </fieldset>

  <h2>Svar från servern (JSON)</h2>
  <pre id="output">Klicka på en knapp ovan för att skicka ett anrop...</pre>

  <!-- Klientsides-JavaScript nedan tillhör Webbutveckling 2 och behöver inte skrivas själv i denna kurs -->
  <script>
    const output = document.getElementById('output');

    async function showResponse(res) {
      const text = await res.text();
      try {
        const data = JSON.parse(text);
        output.textContent = `HTTP-status: ${res.status} ${res.statusText}\n\n` + JSON.stringify(data, null, 2);
      } catch {
        output.textContent = `HTTP-status: ${res.status} ${res.statusText}\n\n${text}`;
      }
    }

    // CREATE – POST /api/posts
    async function createPost() {
      const uid = document.getElementById('create-uid').value.trim();
      const post_txt = document.getElementById('create-text').value;
      const res = await fetch('/api/posts', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ uid, post_txt })
      });
      await showResponse(res);
    }

    // READ (alla) – GET /api/posts
    async function getAllPosts() {
      const res = await fetch('/api/posts');
      await showResponse(res);
    }

    // READ (ett) – GET /api/posts/:pid
    async function getOnePost() {
      const pid = document.getElementById('post-pid').value.trim();
      if (!pid) return (output.textContent = 'Ange ett pid först.');
      const res = await fetch(`/api/posts/${encodeURIComponent(pid)}`);
      await showResponse(res);
    }

    // UPDATE – PUT /api/posts/:pid
    async function updatePost() {
      const pid = document.getElementById('post-pid').value.trim();
      const post_txt = document.getElementById('update-text').value;
      if (!pid) return (output.textContent = 'Ange ett pid först.');
      const res = await fetch(`/api/posts/${encodeURIComponent(pid)}`, {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ post_txt })
      });
      await showResponse(res);
    }

    // DELETE – DELETE /api/posts/:pid
    async function deletePost() {
      const pid = document.getElementById('post-pid').value.trim();
      if (!pid) return (output.textContent = 'Ange ett pid först.');
      const res = await fetch(`/api/posts/${encodeURIComponent(pid)}`, {
        method: 'DELETE'
      });
      await showResponse(res);
    }
  </script>
</body>
</html>
```

## Renodlad back-end med MVC (fördjupning)

När applikationen växer blir `server.js` snabbt rörig om all SQL, all logik och alla routes ligger i samma fil. Därför delar du upp projektet enligt _Model-View-Controller_ (MVC).[^mvc]

```mermaid
flowchart LR
    V["<b>View</b><br/>Gränssnittet mot användaren<br/>HTML och JavaScript<br/>SvelteKit"]
    C["<b>Controller</b><br/>Logik<br/>JavaScript och API"]
    M["<b>Model</b><br/>JavaScript-funktioner<br/>som läser och skriver<br/>i databasen"]
    V <--> C <--> M
```

| Del i MVC | Roll i applikationen | I projektet |
|---|---|---|
| Model | All kommunikation med databasen, alltså SQL-frågor som läser och skriver data. | `www/models/egytalkModel.js` och `www/models/egytalkDb.js` |
| Controller eller API | Tar emot HTTP-anrop, kontrollerar indata och session, anropar modellen och skickar ett svar (en vy eller JSON). | `www/routes/apiRoutes.js` (och eventuellt `www/controllers/`) |
| View | Gränssnittet mot användaren (HTML, CSS och JavaScript). | `www/views/*.ejs` eller en fristående front-end, till exempel i SvelteKit |

### Ett första API med en modell 🛠️

Skapa modellen `www/models/egytalkModel.js`. Den importerar `pool` från `www/models/egytalkDb.js` och innehåller återanvändbara databasfunktioner.

**www/models/egytalkModel.js**

```js
import { pool } from './egytalkDb.js';

/**
 * Hämtar alla statusuppdateringar i tabellen post
 * @returns {Promise<Array>} Array med alla inlägg inklusive skribentens namn
 */
export async function getAllPosts() {
  const sql = `
    SELECT post.*, user.firstname, user.surname, user.username
    FROM post
    JOIN user ON post.uid = user.uid
    ORDER BY post.date DESC
  `;
  const [rows] = await pool.execute(sql);
  return rows;
}

/**
 * Hämtar alla inlägg för en viss användare
 * @param {string} uid Användarens unika id
 * @returns {Promise<Array>} Array med användarens inlägg
 */
export async function getPostsByUid(uid) {
  const sql = 'SELECT pid, uid, post_txt, date FROM post WHERE uid = ? ORDER BY date DESC';
  const [rows] = await pool.execute(sql, [uid]);
  return rows;
}

/**
 * Hämtar alla kommentarer till ett visst inlägg
 * @param {number} pid Inläggets id
 * @returns {Promise<Array>} Array med kommentarer inklusive skribentens namn
 */
export async function getCommentsByPid(pid) {
  const sql = `
    SELECT comment.cid, comment.pid, comment.uid, comment.comment_txt, comment.date,
           user.firstname, user.surname
    FROM comment
    JOIN user ON comment.uid = user.uid
    WHERE comment.pid = ?
    ORDER BY comment.date ASC
  `;
  const [rows] = await pool.execute(sql, [pid]);
  return rows;
}
```

Skapa sedan filen `www/routes/apiRoutes.js`. Med Express inbyggda `Router()` skapar du routen `GET /posts`, som blir `/api/posts` när routern kopplas in i `server.js`.

**www/routes/apiRoutes.js**

```js
import express from 'express';
import { getAllPosts } from '../models/egytalkModel.js';

const router = express.Router();

// GET /api/posts – returnerar alla inlägg som JSON
router.get('/posts', async (req, res) => {
  const result = await getAllPosts();
  res.json(result);
});

export default router;
```

Koppla in routern i `www/server.js`:

```js
import apiRoutes from './routes/apiRoutes.js';

app.use('/api', apiRoutes);
```

Routern ersätter `GET /api/posts` i `server.js` från avsnittet om CRUD. Ta bort den routen därifrån. Annars är det den som svarar, eftersom Express använder den route som registrerades först. De övriga CRUD-routerna är övningsexempel utan krav på inloggning. Ta bort eller skydda dem innan du använder projektet vidare; se [Skydda API:er som kräver inloggning](#skydda-apier-som-kräver-inloggning).

> [!NOTE]
> När front-end i Webbutveckling 2 körs på en egen utvecklingsserver med en egen port, till exempel med SvelteKit, behöver back-end även tillåta CORS med cookies. Det gör du med paketet 📖 [cors](https://expressjs.com/en/resources/middleware/cors.html) och inställningarna `origin`, med adressen till front-end, och `credentials: true`. I front-end skickar `fetch()` med cookies när du anger `credentials: 'include'`. 📖 [CORS](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS).

Vad skiljer då API:et, alltså kontrollern, från modellen, förutom att kontrollern skickar resultatet som JSON med `res.json()` i stället för `return`? Kontrollern kontrollerar också att inkommande data i `req.query`, `req.params` eller `req.body` är korrekt och att användaren är inloggad. Vid fel svarar den med en lämplig statuskod, till exempel 400 eller 401, och ett felmeddelande som JSON.

Testa API:et genom att öppna `http://localhost/api/posts` i webbläsaren.

### Autentisering via API

Nu skapar du ett API för att logga in en användare med ett JSON-anrop. Lägg först till funktionen `auth(username, password)` i modellen. Den kontrollerar användarnamnet och lösenordet med `bcrypt.compare()` och returnerar användarens uppgifter, utan lösenordshashen, om de stämmer.

**www/models/egytalkModel.js**

```js
import bcrypt from 'bcrypt';
import { pool } from './egytalkDb.js';

/**
 * Kontrollerar användarnamn och lösenord mot databasen egytalk.
 * @param {string} username Användarnamn
 * @param {string} password Lösenord i klartext
 * @returns {Promise<Object|null>} Användardata eller null vid fel uppgifter
 */
export async function auth(username, password) {
  if (typeof password !== 'string' || Buffer.byteLength(password) > 72) return null;
  const cleanUser = username.trim();
  const sql = 'SELECT * FROM user WHERE username = ?';
  const [rows] = await pool.execute(sql, [cleanUser]);

  if (rows.length === 1) {
    const dbUser = rows[0];
    const match = await bcrypt.compare(password, dbUser.password);

    if (match) {
      // Returnera aldrig lösenordshashen
      return {
        uid: dbUser.uid,
        username: dbUser.username,
        firstname: dbUser.firstname,
        surname: dbUser.surname
      };
    }
  }

  return null;
}
```

`import`-raderna ska stå överst i filen, och raden som importerar `pool` finns redan där.

Skapa sedan routen `POST /api/auth` i `www/routes/apiRoutes.js`. Om användaren redan har en session hämtar routen användarens uppgifter med `getUserFromUid(req.session.uid)`. Annars kontrollerar den det inskickade `userName` och `password` med `auth()`. Vid en ny inloggning sparar den samma uppgifter i sessionen som `POST /login`, eftersom startsidan använder dem. Har du lagt till `inloggad` och `user` i `POST /login` lägger du till dem även här, med värdena `true` och `user.username`.

Ändra först raden som importerar modellfunktionerna:

**www/routes/apiRoutes.js**

```js
import { auth, getUserFromUid, getAllPosts } from '../models/egytalkModel.js';
```

Lägg sedan till routen före `export default router;`:

```js
// POST /api/auth – loggar in användaren eller kontrollerar en aktiv session
router.post('/auth', async (req, res) => {
  const response = {
    auth: false,
    userdata: null
  };
  let user = null;

  // Om användaren redan är inloggad hämtas uppgifterna med sessionens uid
  if (req.session.uid) {
    user = await getUserFromUid(req.session.uid);
    if (user) {
      response.auth = true;
      response.userdata = user;
      return res.json(response);
    }
  } else if (typeof req.body.userName === 'string' && typeof req.body.password === 'string') {
    user = await auth(req.body.userName, req.body.password);
  }

  if (user) {
    return req.session.regenerate((err) => {
      if (err) return res.status(500).json({ error: 'Sessionsfel' });
      req.session.uid = user.uid;
      req.session.username = user.username;
      req.session.name = `${user.firstname} ${user.surname}`;
      response.auth = true;
      response.userdata = user;
      res.json(response);
    });
  }

  res.status(401).json(response);
});
```

Funktionen `getUserFromUid(uid)` skriver du själv i modellen i uppgift 8. Servern startar inte förrän funktionen finns, eftersom routern importerar den. Skriv gärna fler modellfunktioner. I Webbutveckling 2 är tanken att du ska bygga en front-end till ett nytt projekt med dem.

### Skydda API:er som kräver inloggning

Skydda alla API:er där användaren måste vara inloggad för att läsa eller ändra data. Du kan utgå från den här mallen. Den svarar med statuskoden 401 om användaren inte är inloggad:

**www/routes/apiRoutes.js**

```js
router.get('/exempel', async (req, res) => {
  const response = {
    auth: false,
    userdata: null
  };

  if (!req.session.uid) {
    return res.status(401).json(response);
  }

  response.auth = true;
  // Hämta data från modellen och lägg den i response.userdata

  res.json(response);
});
```

Så här blir en skyddad variant av API:et som returnerar alla inlägg (`GET /api/posts`). Ersätt den tidigare routen med den. Express använder den första route som matchar, så om båda finns kvar är inläggen fortfarande oskyddade:

```js
router.get('/posts', async (req, res) => {
  const response = {
    auth: false,
    userdata: null
  };

  if (!req.session.uid) {
    return res.status(401).json(response);
  }

  response.auth = true;
  response.userdata = await getAllPosts();

  res.json(response);
});
```

För ett API som ändrar eller tar bort data räcker det inte att användaren är inloggad. Kontrollera också att inlägget är användarens eget. Det gör du med ett villkor för `uid` i SQL-frågan:

**www/models/egytalkModel.js**

```js
/**
 * Tar bort ett inlägg om det tillhör användaren.
 * @param {string} pid Inläggets id
 * @param {string} uid Den inloggade användarens id
 * @returns {Promise<boolean>} true om inlägget togs bort
 */
export async function deletePost(pid, uid) {
  const sql = 'DELETE FROM post WHERE pid = ? AND uid = ?';
  const [result] = await pool.execute(sql, [pid, uid]);
  return result.affectedRows > 0;
}
```

Importera `deletePost` i routern och lägg till routen:

**www/routes/apiRoutes.js**

```js
// DELETE /api/posts/:pid – tar bort ett av användarens egna inlägg
router.delete('/posts/:pid', async (req, res) => {
  if (!req.session.uid) {
    return res.status(401).json({ error: 'Du måste logga in.' });
  }

  const { pid } = req.params;
  if (!/^[1-9][0-9]*$/.test(pid) || Number(pid) > 4294967295) {
    return res.status(400).json({ error: 'Ogiltigt id för inlägget.' });
  }

  const deleted = await deletePost(pid, req.session.uid);

  if (!deleted) {
    return res.status(404).json({ error: 'Du har inget sådant inlägg.' });
  }

  res.json({ message: 'Inlägg borttaget' });
});
```

Ta bort motsvarande CRUD-route i `server.js`. Skydda routerna för `POST`, `PUT` och `GET /api/posts/:pid` på samma sätt. Hämta alltid `uid` från `req.session.uid` och aldrig från anropet, så att ingen kan skriva eller ändra i någon annans namn.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Externa resurser

- 🌐 [Dokumentationen för mysql2](https://sidorares.github.io/node-mysql2/docs) beskriver bland annat anslutningspooler och förberedda frågor.
- 📖 [Routing](https://expressjs.com/en/guide/routing.html) i Express dokumentation beskriver routeparametrar och `express.Router()`.
- 📖 [OWASP SQL Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html) beskriver hur du skyddar dig mot SQL-injektioner.

[^pakethanterare]: Frivillig fördjupning: npm är inte den enda pakethanteraren för JavaScript. 🌐⭐ [pnpm](https://pnpm.io/motivation) sparar varje paketversion en gång på datorn och delar den mellan projekten, vilket sparar tid och diskutrymme. 🌐⭐ [Yarn](https://yarnpkg.com/) är ett äldre alternativ som många befintliga projekt använder. 🌐⭐ [Bun](https://bun.sh/) och 🌐⭐ [Deno](https://deno.com/) är egna JavaScript-körmiljöer med inbyggd pakethanterare. Alla läser `package.json` men har egna kommandon och låsfiler, till exempel `pnpm-lock.yaml` i stället för `package-lock.json`. Kursen använder npm eftersom det följer med Node.js.

[^npm]: I Docker körs kommandot i containern `node-server`, som i [moment 4](../04-sakerhet/sakerhet.md#hasha-lösenord-med-bcrypt).

[^async]: Express 4, som projektmallen använder, fångar inte fel från `async`-funktioner. Felet blir ett ohanterat avvisat löfte (_unhandled rejection_), och Node.js avslutar då processen. Lägg till parametern `next` i routen, omslut koden med `try`/`catch` och anropa `next(err)` i `catch`, så svarar Express med statuskoden 500 i stället. Express 5 skickar sådana fel vidare till felhanteringen automatiskt. Se 📖 [Error Handling](https://expressjs.com/en/guide/error-handling.html) i Express dokumentation.

[^register]: Felkoden `ER_DUP_ENTRY` betyder att användarnamnet är upptaget. Andra fel kastas vidare. Se 📖 [Error 1062: Duplicate entry for key](https://mariadb.com/docs/server/reference/error-codes/mariadb-error-codes-1000-to-1099/e1062) i MariaDB:s dokumentation.

[^session]: Se 💻 [express-session: cookie](https://github.com/expressjs/session#cookie).

[^date]: Med bara `<%= post.date %>` visas datumet i JavaScripts långa format, till exempel `Wed Dec 09 2026 22:57:19 GMT+0100 (Central European Standard Time)`. Se 📖 [Date.prototype.toLocaleString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/toLocaleString) på MDN.

[^curl]: `curl` finns i Windows 10 och 11, macOS och de flesta Linuxdistributioner. I Windows PowerShell 5.1 är `curl` ett alias för `Invoke-WebRequest`, så skriv `curl.exe` där. PowerShell 5.1 tar dessutom bort citattecknen inuti JSON-texten, så kör kommandot i Git Bash eller WSL eller använd testsidan. Se 📖 [curl shipped by Microsoft](https://curl.se/windows/microsoft.html).

[^port]: Express lyssnar på port 3000 i containern, men `docker-compose.yml` i mallen kopplar den till port 80 på datorn (`${PORT:-80}:3000`). Port 3000 fungerar bara om du kör Node.js utan Docker.

[^mvc]: Se 📖 [MVC](https://developer.mozilla.org/en-US/docs/Glossary/MVC) på MDN.
