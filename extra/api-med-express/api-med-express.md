---
titel: API med Express
kurs: extra
moment: api-med-express
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [nodejs, npm, express, rest-api, crud, mariadb, mongodb, bcrypt, jwt, cookie]
---

# API med Express

_Extra · API med Express · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Det här är en valfri fördjupning till moment 6 i Webbserverprogrammering 1, [PHP och MySQL](../../webbserverprogrammering-1/php/06-php-och-mysql/php-och-mysql.md) eller [Node.js, Express och MariaDB](../../webbserverprogrammering-1/nodejs/06-nodejs-och-mariadb/nodejs-och-mariadb.md). Du bygger REST API:er i JavaScript med Node.js och ramverket Express. Du kommer att

- köra JavaScript på datorn med Node.js och installera paket med npm
- skapa en webbserver med Express och förstå middleware-funktioner
- bygga ett REST API som skapar, läser, uppdaterar och tar bort data (CRUD)
- hämta data från MariaDB och MongoDB
- logga in användare med bcrypt, JWT och en cookie.

Installera 📖 [Node.js](https://nodejs.org/) innan du börjar. npm följer med Node.js.[^pakethanterare] Exemplen är testade med Node.js 26 och Express 5.[^express5]

## Node.js

Node.js kör JavaScript-program på datorn i stället för i webbläsaren. Därför går det att skriva back-end i JavaScript.

Kör ett program med `node` följt av sökvägen till filen. Om programmet heter `index.mjs` och ligger i den aktuella katalogen skriver du:

```bash
node index.mjs
```

Filändelsen `.mjs` talar om för Node.js att filen är en ES-modul, så att du kan använda `import` och `export`.[^mjs]

### npm

npm (_Node Package Manager_) installerar paket. Ett paket är färdig kod som du kan använda i dina program, ungefär som `import` av paket i Java. Du hittar paket på 💻 [npmjs.com](https://www.npmjs.com/).

Installera ett paket med `npm i` följt av paketets namn. Paketet `upper-case` installerar du med:

```bash
npm i upper-case
```

Importera paketet i JavaScript-filen innan du använder det. Du kan importera en enskild funktion eller hela paketet:

```js
import { upperCase } from 'upper-case' // En funktion
import * as uc from 'upper-case' // Hela paketet

const x = 12
const y = 10
const sum = x + y

console.log(upperCase('Summering'))
console.log(uc.upperCase('av talen 12 och 10'))
console.log(x + ' + ' + y + ' = ' + sum)
```

Programmet skriver ut:

```text
SUMMERING
AV TALEN 12 OCH 10
12 + 10 = 22
```

Exemplet importerar samma paket på två sätt för att visa båda. I ett riktigt program väljer du ett av dem.[^default-import]

## Kom igång med Express

Express är ett ramverk som förenklar back-end-programmering i JavaScript. Du installerar det som ett paket. Paketet `nodemon` startar om servern när du sparar en fil, vilket är praktiskt under utvecklingen.[^watch]

### Installera Express och nodemon

Öppna en tom katalog i VS Code och kör kommandona i terminalen:

```bash
npm init -y
npm i express
npm i -D nodemon
```

`npm init -y` skapar filen `package.json`, som beskriver projektet och dess paket. Flaggan `-D` gör `nodemon` till ett utvecklingsberoende, som inte behövs när servern körs i produktion.

Skapa filen `server.mjs`:

```js
console.log('Hello Express')
```

Lägg till skriptet `dev` under `scripts` i `package.json`:

```json
"scripts": {
  "dev": "nodemon server.mjs"
},
```

Starta programmet:

```bash
npm run dev
```

Ändra utskriften i `server.mjs` och spara. Programmet startar om. Avsluta nodemon med Ctrl+C.

### En enkel server

Med Express skapar du en server som lyssnar efter anrop på en port, här 5000. Du anropar servern från webbläsaren på `http://localhost:5000` och behöver ingen annan webbserver, som nginx, för att testa. Ersätt koden i `server.mjs`:

```js
import express from 'express'

const app = express()

// ---- Middleware ----
app.use(function (req, res, next) {
   console.log('Hello Express Server') // Utskrift i serverns terminal
   res.send('Hello Express Client') // Svar till klienten
})
// -- End Middleware --

/** Startar servern och lyssnar på port 5000 */
app.listen(5000)
```

Starta servern med `npm run dev` och öppna `http://localhost:5000` i webbläsaren.

`express()` skapar Express-applikationen, och `app.listen(5000)` på sista raden startar servern. `app.use()` registrerar en _middleware-funktion_ som körs vid varje anrop. Den skriver ut ”Hello Express Server” i serverns terminal och skickar ”Hello Express Client” till webbläsaren.

## Middleware-funktioner

Middleware-funktionerna är hjärtat i en Express-applikation. Namnet kommer av att de körs mellan anropet (_request_) och svaret (_response_). Vid ett anrop körs den först registrerade funktionen först. Varje funktion får tre parametrar:

| Parameter | Innehåll |
| --- | --- |
| `req` (_request_) | Ett objekt med information om anropet. |
| `res` (_response_) | Ett objekt som skickar svaret till klienten, till exempel med `res.send('...')` eller `res.json({...})`. |
| `next` | En funktion som går vidare till nästa middleware-funktion. Om funktionen varken skickar ett svar eller anropar `next()` stannar anropet. |

```mermaid
flowchart LR
    subgraph request[Request]
        req([req])
        res([res])
    end
    subgraph middleware[Middleware]
        m1["Middleware 1<br>. . .<br>res.send/next"]
        m2["Middleware 2<br>. . .<br>res.send/next"]
        m3["Middleware 3<br>. . .<br>res.send"]
        m1 -- next --> m2 -- next --> m3
    end
    request ==> m1
    m1 & m2 & m3 -- res.send --> response([response])
```

### Registrera middleware-funktioner

Du registrerar middleware-funktioner med `app.use()`, `app.get()`, `app.post()`, `app.put()`, `app.patch()` och `app.delete()`. Alla utom `app.use()` tar emot en sökväg och den funktion som ska köras för den sökvägen och HTTP-metoden.

| Kod | Körs |
| --- | --- |
| `app.use(function (req, res, next) { })` | vid alla anrop |
| `app.get('/', function (req, res, next) { })` | vid `GET` till `/`, till exempel `http://localhost:5000/` |
| `app.get('/api/users', function (req, res, next) { })` | vid `GET` till `/api/users`, till exempel `http://localhost:5000/api/users` |
| `app.post('/api/users', function (req, res, next) { })` | vid `POST` till `/api/users` |

![app.get('/api/users', function(req, res, next) med förklaringar: get är metoden, '/api/users' är sökvägen och funktionen är middleware-funktionen med request-objektet, response-objektet och referensen till nästa middleware-funktion.](../.img/api-med-express/api-med-express-middleware-funktion.svg)

## Ett enkelt REST API

Ett praktiskt exempel visar bäst hur middleware-funktioner fungerar. Installera först paketet `cors`, som tillåter anrop från andra domäner än serverns:

```bash
npm i cors
```

### data.mjs

Skapa filen `data.mjs` med testdata. Filen låtsas vara en databas som `server.mjs` importerar.

```js
const users = [
   {
      uid: 1,
      name: 'Henrik',
      mail: 'henrik@egyweb.se'
   },
   {
      uid: 2,
      name: 'Jan',
      mail: 'jan@egyweb.se'
   },
   {
      uid: 3,
      name: 'Lisa',
      mail: 'lisa@egyweb.se'
   }
]

export default users
```

### server.mjs

Skriv in koden i `server.mjs`. Den är grunden till ett enkelt REST API.

```js
import express from 'express'
import cors from 'cors'
import users from './data.mjs'

const app = express()

// ---- Middleware ----
app.use(cors()) // Tillåter anrop från andra domäner
app.use(express.urlencoded()) // Data från formulär
app.use(express.json()) // Data i JSON-format

app.use(function (req, res, next) {
   console.log('Hello Express Server')
   next() // Går vidare till nästa middleware-funktion
})

app.get('/', function (req, res) {
   res.json({ data: null })
})

app.get('/api/users', function (req, res) {
   res.json(users)
})

app.get('/api/users/:uid', function (req, res) {
   const user = users.find(user => user.uid === Number(req.params.uid))
   res.json(user ?? {})
})

app.post('/api/users', function (req, res) {
   const user = {
      uid: users.length + 1,
      name: req.body.name,
      mail: req.body.email
   }
   users.push(user)
   res.redirect('/api/users')
})
// -- End Middleware --

/** Startar servern och lyssnar på port 5000 */
app.listen(5000)
```

#### Förklaring av koden

```js
import users from './data.mjs'
```

Raden importerar arrayen `users` från `data.mjs`. Sökvägen börjar med `./` eftersom filen ligger i samma katalog som `server.mjs`.

```js
import cors from 'cors'
app.use(cors())
```

Raderna importerar middleware-funktionen `cors` och registrerar den för alla anrop. Den tillåter anrop från andra domäner (_origins_). Två adresser hör bara till samma domän om protokoll, värdnamn och port är lika.[^cors] Följande par är olika domäner:

- `http://egyweb.se` och `http://egyweb.se:5000`
- `http://egyweb.se` och `https://github.com`
- `http://localhost` och `http://egyweb.se`
- `http://localhost` och `http://localhost:5000`

```js
app.use(express.urlencoded())
app.use(express.json())
```

`express.urlencoded()` tolkar data från HTML-formulär och från JavaScript-objekten `FormData` och `URLSearchParams`. `express.json()` tolkar anrop med data i JSON-format. Båda lägger datan i `req.body`.[^urlencoded]

```js
app.use(function (req, res, next) {
   console.log('Hello Express Server')
   next() // Går vidare till nästa middleware-funktion
})
```

Funktionen skriver ut ”Hello Express Server” i serverns terminal vid varje anrop. Den måste avslutas med `next()`. Annars körs inga fler middleware-funktioner.

```js
app.get('/', function (req, res) {
   res.json({ data: null })
})
```

Funktionen körs vid `GET` till `http://localhost:5000/`. Den svarar med ett JSON-objekt utan data.

```js
app.get('/api/users', function (req, res) {
   res.json(users)
})
```

Funktionen körs när du skriver `http://localhost:5000/api/users` i webbläsarens adressfält. `res.json(users)` skickar arrayen till klienten i JSON-format. Svaret är det sista som händer, så funktionen behöver inte parametern `next`.

```js
app.get('/api/users/:uid', function (req, res) {
   const user = users.find(user => user.uid === Number(req.params.uid))
   res.json(user ?? {})
})
```

Funktionen tar emot parametern `:uid` i sökvägen. Testa med `http://localhost:5000/api/users/1` och byt `1` mot `2` eller `3`. `req.params.uid` innehåller värdet från sökvägen, som text. `Number()` gör om det till ett tal, och `find()` letar upp användaren med det `uid`:t. Om ingen användare finns svarar servern med ett tomt objekt.

```js
app.post('/api/users', function (req, res) {
   const user = {
      uid: users.length + 1,
      name: req.body.name,
      mail: req.body.email
   }
   users.push(user)
   res.redirect('/api/users')
})
```

Funktionen körs vid `POST` till `http://localhost:5000/api/users`. Du kan inte testa den i adressfältet, eftersom webbläsaren då skickar `GET`. `req.body.name` och `req.body.email` innehåller värdena från formulärfälten med namnen `name` och `email`. Funktionen lägger till användaren i arrayen och skickar webbläsaren vidare till `/api/users`, som visar alla användare.

Skapa ett formulär i en HTML-fil och öppna den i webbläsaren för att testa:

```html
<form action="http://localhost:5000/api/users" method="post">
    <label for="name">Namn</label><br>
    <input type="text" id="name" name="name"><br>
    <label for="email">E-post</label><br>
    <input type="email" id="email" name="email"><br>
    <input type="submit" value="Spara">
</form>
```

Användarna ligger bara i serverns minne. När nodemon startar om servern försvinner de nya användarna. Det är ett skäl till att riktiga API:er lagrar data i en databas.

## REST API med CRUD

CRUD står för _Create_, _Read_, _Update_ och _Delete_, de grundläggande operationerna på data i en databas. Ett REST API bör hantera alla fyra. Exemplet ovan hanterade redan Create och Read. API:et lagrar fortfarande datan i `data.mjs`, och senare i genomgången byter du till en databas.

| Operation | Gör | Metod |
| --- | --- | --- |
| Create | Skapar något nytt, till exempel en användare. Ofta från ett formulär. | `POST` |
| Read | Hämtar data, till exempel alla användare eller en användare. | `GET` |
| Update | Ändrar eller ersätter, till exempel en användares e-post. | `PATCH` eller `PUT` |
| Delete | Tar bort, till exempel en användare. | `DELETE` |

Länkar skickar alltid `GET`, och HTML-formulär skickar `GET` eller `POST`. Med JavaScript och `fetch()` kan du skicka alla metoder, så sidorna nedan testar API:et med `fetch()`.

Hela exemplet finns i 💻 [kod/crud](kod/crud/), med en 💻 [README](kod/crud/README.md) som visar hur du kör det. API:et kontrollerar indata och svarar med HTTP-statuskoder som `201 Created`, `400 Bad Request` och `404 Not Found`.[^status] Varje funktion avslutas med `return` efter ett felsvar, så att resten av funktionen inte körs.

```js
function findUser(uid) {
   return users.find(user => user.uid === Number(uid))
}
```

`findUser()` letar upp användaren med ett visst `uid`. Funktionerna nedan använder den.

### Create (POST)

```js
app.post('/api/users', function (req, res) {
   const name = req.body?.name?.trim()
   const mail = req.body?.email?.trim()

   if (!name || !mail) {
      res.status(400).json({ success: false })
      return
   }

   // Nästa lediga uid är det största uid:t plus 1
   const uid = Math.max(0, ...users.map(user => user.uid)) + 1
   users.push({ uid, name, mail })

   res.status(201).json({ success: true, uid })
})
```

Funktionen svarar nu med ett JSON-objekt i stället för att skicka webbläsaren vidare. `success` talar om att användaren skapades, och `uid` är den nya användarens id. Det nya `uid`:t blir det största befintliga `uid`:t plus 1, så att två användare aldrig får samma id.[^uid] `?.` gör att koden inte kraschar om ett fält saknas.[^body]

Sidan 💻 [create.html](kod/crud/html/create.html) skickar formulärets data med `fetch()`:

```html
<!DOCTYPE html>
<html lang="sv">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Create</title>
</head>
<body>
    <h1>Create</h1>
    <form id="userForm">
        <label for="name">Namn</label><br>
        <input type="text" id="name" name="name" required><br>
        <label for="email">E-post</label><br>
        <input type="email" id="email" name="email" required><br>
        <input type="submit" value="Skapa ny användare">
    </form>
    <output id="data"></output>

    <script>
        const userForm = document.getElementById('userForm')
        userForm.addEventListener('submit', createUser)

        async function createUser(e) {
            e.preventDefault() // Stoppar formuläret från att ladda om sidan

            const formData = new FormData(userForm)
            const data = new URLSearchParams(formData)

            const response = await fetch('http://localhost:5000/api/users', {
                method: 'POST',
                body: data
            })

            const result = await response.json()
            console.log('result: ' + result.success)

            if (result.success) {
                getUsers()
            }
        }

        async function getUsers() {
            const response = await fetch('http://localhost:5000/api/users')
            const users = await response.json()
            document.getElementById('data').innerText = JSON.stringify(users)
        }
    </script>
</body>
</html>
```

```js
const formData = new FormData(userForm)
const data = new URLSearchParams(formData)
```

`FormData` samlar formulärets fält, och `URLSearchParams` gör om dem till samma format som ett vanligt formulär skickar. `fetch()` skickar `GET` om du inte anger något annat, så anropet anger `method: 'POST'`. Sist anropar `createUser()` funktionen `getUsers()`, som hämtar alla användare med `GET` och visar dem i elementet `output`.

### Read (GET)

```js
app.get('/api/users', function (req, res) {
   res.json(users)
})

app.get('/api/users/:uid', function (req, res) {
   const user = findUser(req.params.uid)

   if (!user) {
      res.status(404).json({ success: false })
      return
   }

   res.json(user)
})
```

Om användaren inte finns svarar API:et med statuskoden 404. Sidan 💻 [read.html](kod/crud/html/read.html) fyller en lista med alla användare och visar den användare du väljer:

```html
<!DOCTYPE html>
<html lang="sv">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Read</title>
</head>
<body>
    <h1>Read</h1>
    <select id="userList">
        <option value="">Välj en användare</option>
    </select>
    <output id="data"></output>

    <script>
        const select = document.getElementById('userList')
        select.addEventListener('change', getUser)

        async function getUser(e) {
            const uid = e.target.value

            const response = await fetch('http://localhost:5000/api/users/' + uid)
            const user = await response.json()
            document.getElementById('data').innerText = JSON.stringify(user)
        }

        async function getUsers() {
            const response = await fetch('http://localhost:5000/api/users')
            const users = await response.json()

            users.forEach(user => {
                const option = document.createElement('option')
                option.value = user.uid
                option.innerText = user.name
                select.appendChild(option)
            })
        }

        getUsers()
    </script>
</body>
</html>
```

### Update (PATCH)

Update fungerar som Create, men ändrar en befintlig användare. API:et tar emot `uid` för användaren som ska ändras och nya värden för `name` och `email`. Tomma fält ändras inte.

```js
app.patch('/api/users', function (req, res) {
   const user = findUser(req.body?.uid)

   if (!user) {
      res.status(404).json({ success: false })
      return
   }

   // Tomma fält ändras inte
   const name = req.body?.name?.trim()
   const mail = req.body?.email?.trim()
   if (name) user.name = name
   if (mail) user.mail = mail

   res.json({ success: true })
})
```

Sidan 💻 [update.html](kod/crud/html/update.html) är en kopia av `create.html` med tre ändringar:

- Formuläret har ett fält för `uid`.
- Funktionen heter `updateUser()`.
- `fetch()` skickar metoden `PATCH`.

### Delete (DELETE)

För att ta bort en användare räcker det att skicka användarens `uid`. `findIndex()` ger användarens position i arrayen, och `splice()` tar bort den.

```js
app.delete('/api/users', function (req, res) {
   const index = users.findIndex(user => user.uid === Number(req.body?.uid))

   if (index === -1) {
      res.status(404).json({ success: false })
      return
   }

   users.splice(index, 1)
   res.json({ success: true })
})
```

Sidan 💻 [delete.html](kod/crud/html/delete.html) har bara ett fält för `uid` och skickar metoden `DELETE`.

### Routrar och async

När API:et växer blir `server.mjs` lång. Med klassen `Router` i Express delar du upp middleware-funktionerna i flera filer. Skapa katalogen `router` och en fil per operation: `createRouter.mjs`, `readRouter.mjs`, `updateRouter.mjs` och `deleteRouter.mjs`. Flytta middleware-funktionerna från `server.mjs` till rätt fil och byt `app` mot `router`.

**router/readRouter.mjs**

```js
import express from 'express'
import users from '../data.mjs'

const router = express.Router()

router.get('/', async function (req, res) {
   res.json({ data: null })
})

router.get('/api/users', async function (req, res) {
   res.json(users)
})

router.get('/api/users/:uid', async function (req, res) {
   const user = users.find(user => user.uid === Number(req.params.uid))

   if (!user) {
      res.status(404).json({ success: false })
      return
   }

   res.json(user)
})

export default router
```

Övriga filer skapar du på samma sätt. Funktionerna är nu deklarerade med `async`. En asynkron funktion kan vänta på något som tar tid, som ett databasanrop, med `await` utan att blockera servern under tiden. Det behövs i nästa avsnitt.

`server.mjs` importerar routrarna och registrerar dem med `app.use()`. Filen heter `server-router.mjs` i 💻 [kod/crud](kod/crud/):

```js
import express from 'express'
import cors from 'cors'
import createRouter from './router/createRouter.mjs'
import readRouter from './router/readRouter.mjs'
import updateRouter from './router/updateRouter.mjs'
import deleteRouter from './router/deleteRouter.mjs'

const app = express()

// ---- Middleware ----
app.use(cors()) // Tillåter anrop från andra domäner
app.use(express.urlencoded()) // Data från formulär
app.use(express.json()) // Data i JSON-format

app.use(function (req, res, next) {
   console.log(req.method, req.url)
   next() // Går vidare till nästa middleware-funktion
})

app.use(createRouter)
app.use(readRouter)
app.use(updateRouter)
app.use(deleteRouter)
// -- End Middleware --

/** Startar servern och lyssnar på port 5000 */
app.listen(5000)
```

## REST API med databaser

Nu bygger du två API:er med samma funktioner men olika databashanterare, MariaDB och MongoDB. Båda använder exempeldatabasen `world`, som du känner igen från [moment 5](../../webbserverprogrammering-1/php/05-databashantering/databashantering.md).

Du behöver:

- Docker-miljön 💻 [docker-nginx-node-mysql-mongo](https://github.com/ByHe/docker-nginx-node-mysql-mongo), som innehåller nginx, Node.js, MariaDB, phpMyAdmin och MongoDB.
- 🌐 [MongoDB Compass](https://www.mongodb.com/products/tools/compass), som du administrerar MongoDB med.

### Docker-miljön

Express-servern ligger i `www/server` och lyssnar på port 5000. Porten anges i `config/nginx/nginx.conf`. En front-end i vanlig HTML lägger du i `www/html`. En front-end i SvelteKit eller React lägger du i `www/client` och ändrar i `nginx.conf`.

```mermaid
flowchart LR
    rot["Projektrot"]
    rot --- n0["config/<br/>inställningar för nginx och MariaDB"]
    rot --- n1["db/<br/>MariaDB:s datafiler"]
    rot --- n2["mongodb/<br/>MongoDB:s datafiler"]
    rot --- n3["www/"]
    n3 --- n4["client/<br/>front-end i SvelteKit eller React"]
    n3 --- n5["html/<br/>webbroten för nginx"]
    n3 --- n6["server/<br/>Express-servern"]
    rot --- n7["docker-compose.yml"]
```

Installera paketen i `www/server`:

```bash
cd www/server
npm init -y
npm i express mysql2 mongodb dotenv cors
npm i -D nodemon
```

Lägg till skriptet `dev` i `package.json`. Docker-miljön startar servern med `npm run dev`.

```json
"scripts": {
  "dev": "nodemon server.mjs"
},
```

### Importera world till MariaDB

1. Hämta _world database_ (Zip) under **Example Databases** på 📖 [MySQL:s dokumentationssida](https://dev.mysql.com/doc/index-other.html) och packa upp filen.[^world-db]
2. Starta Docker-miljön i VS Codes terminal:

   ```bash
   docker compose up -d
   ```

3. Öppna `http://localhost:8080` och logga in i phpMyAdmin med användaren `root` och lösenordet `12345`.
4. Importera `world.sql` från den uppackade katalogen. Filen skapar själv databasen `world`.
5. Skapa användaren `world` med lösenordet `12345` och rättigheten `SELECT` till databasen `world`.

### Importera world till MongoDB

1. Hämta samlingarna `world.city.json`, `world.country.json` och `world.countrylanguage.json` från 💻 [data.egyweb.se/db/mongodb](https://data.egyweb.se/db/mongodb/).
2. Starta Docker-miljön om den inte redan är igång.
3. Starta MongoDB Compass och välj **Add new connection**.
4. Ange `mongodb://localhost:27017` och ett namn på anslutningen.
5. Öppna **Advanced Connection Options**, fliken **Authentication**, och välj **Username/Password**. Ange användaren `root` och lösenordet `12345`.
6. Välj **Save & Connect**.
7. Skapa databasen `world` med samlingarna `country`, `city` och `countrylanguage`.
8. Importera JSON-filerna till respektive samling.

### Frågor i MongoDB

I [moment 5](../../webbserverprogrammering-1/php/05-databashantering/databashantering.md#sql-med-en-tabell) ställde du SQL-frågor till databasen `world`. Här är samma frågor i MongoDB. Välj databasen `world` i Compass och öppna **MongoDB Shell** (`>_`). Skriv frågorna i skalet. Varje SQL-fråga står som en kommentar ovanför motsvarande fråga i MongoDB.

```js
// SELECT * FROM city
db.city.find({})

// SELECT * FROM city LIMIT 0, 5
db.city.find({}).limit(5)

// SELECT Name, Population FROM city
db.city.find({}, { Name: 1, Population: 1, _id: 0 })

// SELECT Name, Population FROM city ORDER BY Population
db.city.find({}, { Name: 1, Population: 1, _id: 0 }).sort({ Population: 1 })

// SELECT Name, Population FROM city ORDER BY Population DESC
db.city.find({}, { Name: 1, Population: 1, _id: 0 }).sort({ Population: -1 })

// SELECT Name, Population FROM city WHERE Name LIKE 'Stockholm'
db.city.find({ Name: 'Stockholm' }, { Name: 1, Population: 1, _id: 0 })

// SELECT Name, Population FROM city WHERE Name LIKE 'St%'
db.city.find({ Name: { $regex: '^St' } }, { Name: 1, Population: 1, _id: 0 })

// SELECT Name FROM city WHERE Name LIKE '%city'
db.city.find({ Name: { $regex: 'city$', $options: 'i' } }, { Name: 1, _id: 0 })

// SELECT Name, Population FROM city WHERE Population > 5000000
db.city.find({ Population: { $gt: 5000000 } }, { Name: 1, Population: 1, _id: 0 })

// SELECT Name, Population FROM city WHERE Population > 3000000 AND Population < 4000000
db.city.find({ Population: { $gt: 3000000, $lt: 4000000 } }, { Name: 1, Population: 1, _id: 0 })

// SELECT COUNT(*) AS Antal FROM city WHERE Population > 3000000 AND Population < 4000000
db.city.countDocuments({ Population: { $gt: 3000000, $lt: 4000000 } })

// SELECT SUM(Population) AS Summa FROM city WHERE CountryCode = 'SWE'
db.city.aggregate([
   { $match: { CountryCode: 'SWE' } },
   { $group: { _id: null, Summa: { $sum: '$Population' } } }
])

// INSERT INTO city (Name, CountryCode, District, Population) VALUES ('Ängelholm', 'SWE', 'Skåne län', 22532)
db.city.insertOne({ Name: 'Ängelholm', CountryCode: 'SWE', District: 'Skåne län', Population: 22532 })

// UPDATE city SET Population = 23000 WHERE Name = 'Ängelholm'
db.city.updateOne({ Name: 'Ängelholm' }, { $set: { Population: 23000 } })

// DELETE FROM city WHERE Name = 'Ängelholm'
db.city.deleteOne({ Name: 'Ängelholm' })
```

MongoDB skiljer på stora och små bokstäver, men det gör inte `LIKE` i MariaDB med en skiftlägesokänslig kollationering, som i `world`. `'^St'` hittar därför inte städer som börjar på ”st”. `$options: 'i'` gör jämförelsen skiftlägesokänslig.[^regex]

### API:et

API:et har följande ändpunkter:

| Adress | Returnerar |
| --- | --- |
| `http://localhost/api/countries` | Alla länder i Europa |
| `http://localhost/api/countries/:continent` | Alla länder i en världsdel. Ersätt `:continent` med till exempel `Asia` eller `Africa`. |
| `http://localhost/api/country/:code` | Ett land. Ersätt `:code` med en landskod, till exempel `SWE`, `FIN` eller `USA`. |
| `http://localhost/api/cities/:code` | Städerna i ett land. Ersätt `:code` med en landskod. |

Alla adresser börjar med `http://localhost/api`, eftersom nginx skickar alla anrop till `/api` vidare till Express-servern. nginx tar samtidigt bort `/api` från sökvägen, så Express tar emot `http://localhost/api/countries` som `/countries`. Se `location /api` i `nginx.conf`.

När allt är klart har `www/server` följande filer:

```mermaid
flowchart LR
    n0["server/"]
    n0 --- n1["mariadb/"]
    n1 --- n2["connect.mjs"]
    n1 --- n3["router.mjs"]
    n0 --- n4["mongodb/"]
    n4 --- n5["connect.mjs"]
    n4 --- n6["router.mjs"]
    n0 --- n7["node_modules/"]
    n0 --- n8[".env"]
    n0 --- n9["package-lock.json"]
    n0 --- n10["package.json"]
    n0 --- n11["server.mjs"]
```

#### Paketet dotenv

Paketet `dotenv` läser in inställningar från filen `.env` till `process.env`. Där lagrar du känsliga uppgifter, som användarnamn och lösenord, utanför koden. Lägg `.env` i `.gitignore` så att filen inte hamnar i ett publikt repo. Skapa filen `.env` i `www/server`:

```dotenv
DB_HOST="mariadb"
DB_NAME="world"
DB_USER="world"
DB_PASSWORD="12345"
MONGO_URL="mongodb://root:12345@mongodb"
```

Filer som läser `.env` importerar `dotenv/config`, som läser in filen direkt.[^dotenv]

#### Ansluta till MariaDB

Skapa katalogen `mariadb` i `www/server` och filen `connect.mjs`:

**mariadb/connect.mjs**

```js
import mysql from 'mysql2/promise'
import 'dotenv/config'

export default async function connectToDB() {
   return mysql.createConnection({
      host: process.env.DB_HOST,
      user: process.env.DB_USER,
      password: process.env.DB_PASSWORD,
      database: process.env.DB_NAME
   })
}
```

#### Ansluta till MongoDB

Skapa katalogen `mongodb` i `www/server` och filen `connect.mjs`:

**mongodb/connect.mjs**

```js
import { MongoClient } from 'mongodb'
import 'dotenv/config'

const client = new MongoClient(process.env.MONGO_URL)
await client.connect()

const db = client.db('world')
export const country = db.collection('country')
export const city = db.collection('city')
```

Filen ansluter en gång när servern startar och exporterar samlingarna `country` och `city`.

#### Router med MariaDB

Skapa filen `router.mjs` i katalogen `mariadb`. Funktionen `query()` öppnar en anslutning, kör frågan och stänger anslutningen även om frågan misslyckas. Frågorna använder platshållare (`?`) för värden från sökvägen, som skyddar mot SQL-injektioner.

**mariadb/router.mjs**

```js
import express from 'express'
import connectToDB from './connect.mjs'

const router = express.Router()

/**
 * Kör en SQL-fråga och stänger anslutningen.
 *
 * @param {string} sql Frågan
 * @param {Array} values Värden till frågans platshållare
 * @returns {Promise<Array>} Posterna i resultatet
 */
async function query(sql, values = []) {
   const connection = await connectToDB()
   try {
      const [rows] = await connection.execute(sql, values)
      return rows
   } finally {
      await connection.end()
   }
}

/**
 * Anropas med domän/api/countries, till exempel localhost/api/countries
 * Returnerar länderna i Europa.
 */
router.get('/countries', async function (req, res) {
   const rows = await query("SELECT * FROM country WHERE Continent = 'Europe' ORDER BY Name")
   res.json(rows)
})

/**
 * Anropas med domän/api/countries/:continent, till exempel localhost/api/countries/Asia
 * Returnerar länderna i en världsdel.
 */
router.get('/countries/:continent', async function (req, res) {
   const rows = await query('SELECT * FROM country WHERE Continent = ? ORDER BY Name', [req.params.continent])
   res.json(rows)
})

/**
 * Anropas med domän/api/country/:code, till exempel localhost/api/country/SWE
 * Returnerar landet med en viss landskod.
 */
router.get('/country/:code', async function (req, res) {
   const rows = await query('SELECT * FROM country WHERE Code = ?', [req.params.code])

   if (rows.length === 0) {
      res.status(404).json({ success: false })
      return
   }

   res.json(rows[0])
})

/**
 * Anropas med domän/api/cities/:code, till exempel localhost/api/cities/SWE
 * Returnerar städerna i landet med en viss landskod.
 */
router.get('/cities/:code', async function (req, res) {
   const rows = await query('SELECT * FROM city WHERE CountryCode = ? ORDER BY Name', [req.params.code])
   res.json(rows)
})

/**
 * Övriga anrop till domän/api
 */
router.get('/{*splat}', function (req, res) {
   res.status(404).json({ success: false })
})

export default router
```

`/country/:code` returnerar ett objekt och inte en array, eftersom en landskod bara hör till ett land. Den sista funktionen fångar alla andra sökvägar och svarar med 404.[^splat]

#### Router med MongoDB

Skapa filen `router.mjs` i katalogen `mongodb`:

**mongodb/router.mjs**

```js
import express from 'express'
import { country, city } from './connect.mjs'

const router = express.Router()

router.get('/countries', async function (req, res) {
   const result = await country.find({ Continent: 'Europe' }).sort({ Name: 1 }).toArray()
   res.json(result)
})

router.get('/countries/:continent', async function (req, res) {
   const result = await country.find({ Continent: req.params.continent }).sort({ Name: 1 }).toArray()
   res.json(result)
})

router.get('/country/:code', async function (req, res) {
   const result = await country.findOne({ Code: req.params.code.toUpperCase() })

   if (!result) {
      res.status(404).json({ success: false })
      return
   }

   res.json(result)
})

router.get('/cities/:code', async function (req, res) {
   const result = await city.find({ CountryCode: req.params.code.toUpperCase() }).sort({ Name: 1 }).toArray()
   res.json(result)
})

router.get('/{*splat}', function (req, res) {
   res.status(404).json({ success: false })
})

export default router
```

`find()` returnerar en markör (_cursor_) som `toArray()` gör om till en array. `findOne()` returnerar ett dokument eller `null`. Landskoder görs om till versaler med `toUpperCase()`, så både `swe` och `SWE` fungerar. Världsdelen måste däremot skrivas exakt, till exempel `Asia` och inte `asia`. Med MariaDB fungerar båda.

#### server.mjs

Skapa filen `server.mjs` i `www/server`. Välj databas genom att kommentera bort en av importraderna.

**server.mjs**

```js
import express from 'express'
import cors from 'cors'
import router from './mongodb/router.mjs'
// import router from './mariadb/router.mjs'

const app = express()

// ---- Middleware ----
app.use(cors()) // Tillåter anrop från andra domäner
app.use(router)
// -- End Middleware --

/** Startar servern och lyssnar på port 5000 */
app.listen(5000)
```

Starta miljön med `docker compose up -d` och testa API:et i webbläsaren, till exempel med `http://localhost/api/country/SWE`.

## Autentisering med bcrypt, JWT och cookie

I det här avsnittet arbetar du mot databasen `egytalk` från [moment 5](../../webbserverprogrammering-1/php/05-databashantering/databashantering.md). API:et ska kunna

- lägga till användare
- logga in användare och skapa en JWT i en cookie
- verifiera användare med cookien
- hämta alla användare om du är inloggad
- logga ut.

Projektet 💻 [docker-nodejs-auth-egytalk](kod/docker-nodejs-auth-egytalk/) innehåller hela koden och en Docker-miljö. 💻 [README](kod/docker-nodejs-auth-egytalk/README.md) visar hur du startar det, och 💻 [TUTORIAL](kod/docker-nodejs-auth-egytalk/TUTORIAL.md) förklarar autentiseringen steg för steg.

Genomgången fokuserar på filen `www/server/router.mjs`, som innehåller API:ets ändpunkter. Resten av tekniken har du redan gått igenom. nginx tar bort `/api` från sökvägen, så `http://localhost/api/users` heter `/users` i `router.mjs`.

### Lägga till användare med hashade lösenord

Det nya är att lösenordet hashas innan det sparas i tabellen `user`. Projektet använder paketet `bcryptjs`.[^bcryptjs] Så här hashar du lösenordet `12345`:

```js
import bcrypt from 'bcryptjs'

const cost = 12 // Lösenordet hashas 2^12 = 4 096 gånger
const password = '12345'
const passwordHash = await bcrypt.hash(password, cost)
```

`passwordHash` innehåller sedan en sträng som liknar den här:

```text
$2b$12$TLum88j.6DSVoEVdpizL..3KdTXH2DOCd3S/HMqaHQnPRLvbSzLvS
```

`$2b$` anger algoritmen och `12$` kostnaden. Sedan följer ett slumpat _salt_ och själva hashen. Saltet gör att två användare med samma lösenord får olika hashar. `cost` anger hur mycket arbete hashningen kräver. Ett högre värde gör det svårare att gissa lösenord, men kräver mer processorkraft.[^cost]

Ändpunkten som lägger till en användare:

```js
/**
 * Middleware för att lägga till en användare i tabellen user.
 * Endpoint: /api/users
 * Method: POST
 */
router.post('/users', async function (req, res) {
   const result = { success: false }
   const cost = 12

   // Alternativt: const { firstName, surName, userName, password } = req.body
   const firstName = req.body.firstName
   const surName = req.body.surName
   const userName = req.body.userName
   const password = req.body.password

   let connection
   try {
      const passwordHash = await bcrypt.hash(password, cost)
      connection = await connectToDB()
      const sql = 'INSERT INTO user (uid, firstname, surname, username, password) VALUES (UUID(), ?, ?, ?, ?)'
      await connection.execute(sql, [firstName, surName, userName, passwordHash])
      result.success = true
   } catch (err) {
      console.error(err)
   } finally {
      await connection?.end()
   }

   res.json(result)
})
```

Användarens `uid` skapas av MariaDB med `UUID()`. `finally` stänger anslutningen även om något går fel, och `?.` gör att `end()` bara anropas om anslutningen hann öppnas.

### Logga in

```mermaid
sequenceDiagram
    participant W as Webbläsare
    participant S as Server
    W->>S: userName=byhe, password=12345
    Note over S: JWT cookie
    S->>W: JWT cookie
    W->>S: JWT cookie
```

När en användare loggar in händer följande:

1. Webbläsaren skickar användarnamn och lösenord till `http://localhost/api/auth` med `POST`.
2. Servern kontrollerar användarnamnet och lösenordet med bcrypt.
3. Om inloggningen lyckas skapar servern en JWT med användarens `uid` och skickar den i en cookie. Servern svarar även med användarens uppgifter från tabellen `user`.

#### JWT

En JWT (_JSON Web Token_) autentiserar användare utan att servern behöver lagra sessionsdata. Projektet använder paketet `jsonwebtoken`. En JWT består av tre delar som skiljs åt med punkter:

1. **Header** anger typen av token och algoritmen som signerar den, till exempel `{ "alg": "HS256", "typ": "JWT" }`.
2. **Payload** innehåller informationen som du vill överföra, till exempel `{ "uid": "4bc4d238-816d-11ef-adc1-0242ac143004" }`.
3. **Signature** visar att ingen har ändrat innehållet. Servern skapar den av header och payload med en hemlig nyckel.

Header och payload är Base64url-kodade. Så här ser en JWT ut:

```text
eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1aWQiOiI0YmM0ZDIzOC04MTZkLTExZWYtYWRjMS0wMjQyYWMxNDMwMDQiLCJpYXQiOjE3MjkwNTkyODMsImV4cCI6MTcyOTA3MzY4M30.nIfO1N8dBl3feKMGC8ahAY6DL-goPqIevZG-50_0_K8
```

`jsonwebtoken` lägger även till när JWT:n skapades (`iat`) och när den går ut (`exp`). Med den hemliga nyckeln kan servern kontrollera att den själv har skapat JWT:n och läsa ut `uid`. Kodningen är inte kryptering, så vem som helst kan läsa innehållet. Lägg aldrig lösenord eller andra hemligheter i en JWT.[^jwt]

Så här skapar `jsonwebtoken` en JWT som gäller i fyra timmar:

```js
import jwt from 'jsonwebtoken'

const uid = '4bc4d238-816d-11ef-adc1-0242ac143004'
const token = jwt.sign({ uid }, process.env.JWT_SECRET, { expiresIn: '4h' })
```

Koden anger ingen header, eftersom `jsonwebtoken` använder `{ "alg": "HS256", "typ": "JWT" }` som standard. Den hemliga nyckeln `JWT_SECRET` ligger i `.env`.

#### Cookie

En cookie är en liten mängd data som servern ber webbläsaren att spara. Webbläsaren skickar sedan med cookien vid varje anrop till samma server. Så skickas JWT:n fram och tillbaka när användaren är inloggad. Express skapar cookies med `res.cookie()`:[^cookie]

```js
const cookieOptions = {
   httpOnly: true, // JavaScript i webbläsaren kan inte läsa cookien
   secure: process.env.NODE_ENV === 'production', // Bara via HTTPS i produktion
   sameSite: 'strict', // Skickas bara från den egna webbplatsen
   path: '/'
}
```

`httpOnly` hindrar JavaScript i webbläsaren från att läsa cookien, vilket skyddar JWT:n mot XSS-attacker. `secure` gör att cookien bara skickas över HTTPS. Under utvecklingen körs miljön utan HTTPS, så `secure` gäller bara när `NODE_ENV` är `production`. `sameSite: 'strict'` skickar bara cookien vid anrop från den egna webbplatsen, vilket skyddar mot CSRF-attacker.

Ändpunkten som loggar in användaren:

```js
/**
 * Middleware för att autentisera en användare med användarnamn och lösenord.
 * Om autentiseringen lyckas skapas en cookie med en JWT.
 * Endpoint: /api/auth
 * Method: POST
 */
router.post('/auth', async function (req, res) {
   // Alternativt: const { userName, password } = req.body
   const userName = req.body.userName
   const password = req.body.password

   const result = await authenticateUser(userName, password)

   if (!result.success) {
      res.json(result)
      return
   }

   const uid = result.userInfo.uid
   const token = jwt.sign({ uid }, process.env.JWT_SECRET, { expiresIn: '4h' })

   res.cookie('jwt', token, { ...cookieOptions, maxAge: 4 * 60 * 60 * 1000 }) // 4 timmar
   res.json(result)
})
```

`maxAge` anges i millisekunder i Express. Cookien gäller i fyra timmar, lika länge som JWT:n. Funktionen `authenticateUser()` kontrollerar användarnamnet och lösenordet:

```js
/**
 * Autentiserar en användare med användarnamn och lösenord.
 * Returnerar användarens uppgifter (utan lösenord) om autentiseringen lyckas.
 *
 * @param {string} userName
 * @param {string} password
 * @returns {Promise<Object>} { success: true/false, userInfo: {} }
 */
async function authenticateUser(userName, password) {
   const result = { success: false, userInfo: {} }

   let connection
   try {
      connection = await connectToDB()
      const sql = 'SELECT uid, firstname AS firstName, surname AS surName, username AS userName, password FROM user WHERE username = ?'
      const [rows] = await connection.execute(sql, [userName ?? ''])

      if (rows.length === 1 && await bcrypt.compare(password ?? '', rows[0].password)) {
         result.success = true
         result.userInfo = rows[0]
         delete result.userInfo.password
      }
   } catch (err) {
      console.error(err)
   } finally {
      await connection?.end()
   }

   return result
}
```

`bcrypt.compare()` hashar lösenordet med saltet från den sparade hashen och jämför resultatet. Lösenordshashen tas bort innan användarens uppgifter skickas till klienten.

### Verifiera en JWT-cookie

Webbläsaren skickar nu cookien vid varje anrop. För varje ändpunkt som ska vara skyddad måste servern

1. kontrollera att cookien finns och att JWT:n är signerad med den hemliga nyckeln `JWT_SECRET`
2. läsa ut `uid` från JWT:n.

Paketet `cookie-parser` lägger webbläsarens cookies i `req.cookies`. Det registreras i `server.mjs` med `app.use(cookieParser())`. Funktionen `getUserFromCookie()` verifierar JWT:n och hämtar användaren:

```js
/**
 * Hämtar användaren som JWT:n i cookien tillhör.
 * Returnerar användarens uppgifter (utan lösenord) om JWT:n är giltig.
 *
 * @param {string} token JWT från cookien
 * @returns {Promise<Object>} { success: true/false, userInfo: {} }
 */
async function getUserFromCookie(token) {
   const response = { success: false, userInfo: {} }

   if (!token) {
      return response
   }

   let decodedJWT
   try {
      // Verifierar att JWT:n är signerad med JWT_SECRET och inte har gått ut
      decodedJWT = jwt.verify(token, process.env.JWT_SECRET)
   } catch (err) {
      console.error(err.message)
      return response
   }

   let connection
   try {
      connection = await connectToDB()
      const sql = 'SELECT uid, firstname AS firstName, surname AS surName, username AS userName FROM user WHERE uid = ?'
      const [rows] = await connection.execute(sql, [decodedJWT.uid])

      if (rows.length === 1) {
         response.success = true
         response.userInfo = rows[0]
      }
   } catch (err) {
      console.error(err)
   } finally {
      await connection?.end()
   }

   return response
}
```

`jwt.verify()` kastar ett fel om JWT:n är ändrad, signerad med en annan nyckel eller har gått ut. Ändpunkten `GET /api/auth` svarar med den inloggade användaren:

```js
/**
 * Middleware för att autentisera mot en JWT-cookie.
 * Endpoint: /api/auth
 * Method: GET
 */
router.get('/auth', async function (req, res) {
   const result = await getUserFromCookie(req.cookies.jwt)

   res.json(result)
})
```

### Logga ut

Servern loggar ut användaren genom att be webbläsaren ta bort cookien. `res.clearCookie()` måste få samma inställningar som cookien skapades med. Annars tas den inte bort.

```js
/**
 * Middleware för att logga ut en användare.
 * Endpoint: /api/logout
 * Method: POST
 */
router.post('/logout', function (req, res) {
   res.clearCookie('jwt', cookieOptions)
   res.json({ success: true })
})
```

JWT:n i sig gäller fortfarande tills den går ut. Därför är det viktigt att den inte gäller längre än nödvändigt.

## Läs mer

Fler filmer och länkar för gruppen finns under [`Läs mer`](README.md#läs-mer) i gruppens `README.md`.

### Externa resurser

- 📖 [Express](https://expressjs.com/) har guider och API-referens.
- 📖 [Using middleware](https://expressjs.com/en/guide/using-middleware/) beskriver hur du registrerar och använder middleware-funktioner i Express.
- 📖 [MongoDB CRUD Operations](https://www.mongodb.com/docs/manual/crud/) går igenom hur du skapar, läser, uppdaterar och tar bort dokument i MongoDB.
- 🌐 [Introduction to JSON Web Tokens](https://www.jwt.io/introduction) förklarar hur en JWT är uppbyggd och när den används.
- 📖 [Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html) från OWASP beskriver hur lösenord bör lagras.

[^pakethanterare]: Frivillig fördjupning: npm är inte den enda pakethanteraren för JavaScript. 🌐⭐ [pnpm](https://pnpm.io/motivation) sparar varje paketversion en gång på datorn och delar den mellan projekten, vilket sparar tid och diskutrymme. 🌐⭐ [Yarn](https://yarnpkg.com/) är ett äldre alternativ som många befintliga projekt använder. 🌐⭐ [Bun](https://bun.sh/) och 🌐⭐ [Deno](https://deno.com/) är egna JavaScript-körmiljöer med inbyggd pakethanterare. Alla läser `package.json` men har egna kommandon och låsfiler, till exempel `pnpm-lock.yaml` i stället för `package-lock.json`. Materialet använder npm eftersom det följer med Node.js.

[^express5]: Tidigare använde exemplen Express 4. Express 5 kräver Node.js 18 eller senare och ändrar bland annat hur sökvägar med jokertecken skrivs. Se 📖 [Migrating to Express 5](https://expressjs.com/en/guide/migrating-5/).

[^mjs]: Med filändelsen `.js` behöver `package.json` raden `"type": "module"` för att `import` ska fungera utan varningar. Se 📖 [Modules: Packages](https://nodejs.org/api/packages.html#determining-module-system) i Node.js dokumentation.

[^default-import]: Tidigare importerades hela paketet med `import uc from 'upper-case'`. Det fungerar inte i version 3 av paketet, som saknar standardexport (_default export_). `import * as uc` importerar alla exporterade funktioner. Se 📖 [import](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/import) på MDN.

[^watch]: Node.js har även en inbyggd bevakning, `node --watch server.mjs`, som startar om programmet när du sparar. Se 📖 [`--watch`](https://nodejs.org/api/cli.html#--watch) i Node.js dokumentation.

[^cors]: Se 📖 [Same-origin policy](https://developer.mozilla.org/en-US/docs/Web/Security/Defenses/Same-origin_policy) och 📖 [Cross-Origin Resource Sharing (CORS)](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS) på MDN.

[^urlencoded]: Tidigare skrevs `express.urlencoded({ extended: true })`. I Express 5 är `extended` som standard `false`, vilket räcker för vanliga formulär. Se 📖 [Migrating to Express 5](https://expressjs.com/en/guide/migrating-5/).

[^status]: Se 📖 [HTTP response status codes](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status) på MDN.

[^uid]: Tidigare fick nya användare `users.length + 1` som `uid`, och Read, Update och Delete letade upp användaren på positionen `uid - 1` i arrayen. När en användare togs bort stämde positionerna inte längre, och två användare kunde få samma `uid`. Nu letar API:et upp användaren med `find()` och `findIndex()`.

[^body]: I Express 5 är `req.body` `undefined` när anropet saknar data. Tidigare var `req.body` alltid ett objekt. Se 📖 [Migrating to Express 5](https://expressjs.com/en/guide/migrating-5/).

[^regex]: Se 📖 [`$regex`](https://www.mongodb.com/docs/manual/reference/operator/query/regex/) i MongoDB:s dokumentation.

[^dotenv]: Tidigare importerades `dotenv` och anropades `dotenv.config()`, och variablerna hette `HOST`, `DB`, `USER` och `PASSWORD`. `USER` finns redan i Linux och macOS och innehåller användarnamnet på datorn. `dotenv` skriver inte över befintliga variabler, så anslutningen kunde använda fel användare. Node.js kan även läsa `.env` själv med `node --env-file=.env server.mjs`. Se 💻 [dotenv](https://www.npmjs.com/package/dotenv) och 📖 [`--env-file`](https://nodejs.org/api/cli.html#--env-filefile) i Node.js dokumentation.

[^splat]: Tidigare skrevs sökvägen `'/*'`. Express 5 kräver att jokertecken har ett namn, till exempel `'/{*splat}'`. Tidigare svarade API:et dessutom med statuskoden 200 och `/countries/:continent` returnerade bara det första landet. Se 📖 [Migrating to Express 5](https://expressjs.com/en/guide/migrating-5/).

[^bcryptjs]: Tidigare användes paketet `bcrypt`, som innehåller kod som kompileras vid installationen. `bcryptjs` är skrivet i JavaScript och kan även kontrollera lösenord som PHP har hashat med `password_hash()`, så användarna från [PHP och MySQL](../../webbserverprogrammering-1/php/06-php-och-mysql/php-och-mysql.md) kan logga in. Se 💻 [bcryptjs](https://www.npmjs.com/package/bcryptjs).

[^cost]: Tidigare användes kostnaden 10. PHP använder 12 som standard sedan version 8.4. Se 📖 [`password_hash`](https://www.php.net/manual/en/function.password-hash.php) och OWASP:s 📖 [Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html).

[^jwt]: Se 📖 [RFC 7519](https://www.rfc-editor.org/rfc/rfc7519.html) och 🌐 [Introduction to JSON Web Tokens](https://www.jwt.io/introduction).

[^cookie]: Tidigare skapades cookien med funktionen `serialize()` i paketet `cookie` och skickades med `res.setHeader('Set-Cookie', ...)`. Cookien lästes med `parse(req.headers.cookie)`. Express inbyggda `res.cookie()` och `res.clearCookie()` tillsammans med `cookie-parser` gör samma sak med mindre kod. Se 📖 [`res.cookie()`](https://expressjs.com/en/5x/api/response/#rescookie) och 📖 [Using HTTP cookies](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Cookies) på MDN.

[^world-db]: Originalet hämtade en kopia av databasen från data.egyweb.se och skapade först en tom databas `world`. Se 📖 [Setting Up the world Database](https://dev.mysql.com/doc/world-setup/en/).
