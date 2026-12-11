# Tutorial: inloggning med bcrypt, JWT och cookie

_Tutorial av gpt.ri.se med korrigeringar och tillägg av Henrik Bygren._

Den här tutorialen går igenom en Node.js-applikation som använder `bcryptjs` för att hasha lösenord, `jsonwebtoken` för autentisering och en cookie för att hålla användaren inloggad. Bara filen `www/server/router.mjs` gås igenom.

## Konfiguration

Gå till katalogen `www/server` och kopiera `.env.example` till `.env`:

```dotenv
DB_HOST="mariadb"
DB_NAME="egytalk"
DB_USER="egytalk"
DB_PASSWORD="12345"
JWT_SECRET="byt-mot-en-lång-slumpad-sträng"
```

Byt `JWT_SECRET` mot en egen lång slumpad sträng. Du kan skapa en med:

```bash
node -e "console.log(require('crypto').randomBytes(64).toString('hex'))"
```

Filen `.env` innehåller lösenord och nycklar och ska inte läggas i Git. Den finns därför i `.gitignore`.

## Förutsättningar

Starta miljön i projektets rotkatalog:

```bash
docker compose up -d
```

Containern `server` installerar npm-paketen och startar servern.[^pakethanterare] Du behöver inte köra `npm install` på datorn.

Öppna phpMyAdmin på `http://localhost:8080` och importera databasen `egytalk`. Skapa också användaren som står i `.env`.

Användare som du har skapat med PHP fungerar också. PHP:s hashar börjar med `$2y$`, och `bcryptjs` kan kontrollera dem.

## Test

Öppna `http://localhost`. Sidorna som du testar med ligger i katalogen `www/html`.

## Koden

Så här ser `router.mjs` ut:

```javascript
import express from 'express'
import bcrypt from 'bcryptjs'
import jwt from 'jsonwebtoken'
import 'dotenv/config'

import connectToDB from './mariadb/connect.mjs'

const router = express.Router()

/** Inställningar för cookien med JWT */
const cookieOptions = {
   httpOnly: true, // JavaScript i webbläsaren kan inte läsa cookien
   secure: process.env.NODE_ENV === 'production', // Bara via HTTPS i produktion
   sameSite: 'strict', // Skickas bara från den egna webbplatsen
   path: '/'
}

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

/**
 * Middleware för att logga ut en användare.
 * Endpoint: /api/logout
 * Method: POST
 */
router.post('/logout', function (req, res) {
   res.clearCookie('jwt', cookieOptions)
   res.json({ success: true })
})

/**
 * Middleware för att autentisera mot en JWT-cookie.
 * Endpoint: /api/auth
 * Method: GET
 */
router.get('/auth', async function (req, res) {
   const result = await getUserFromCookie(req.cookies.jwt)

   res.json(result)
})

/**
 * Middleware för att returnera alla användare om JWT-cookien kan verifieras.
 * Endpoint: /api/users
 * Method: GET
 */
router.get('/users', async function (req, res) {
   let result = await getUserFromCookie(req.cookies.jwt)

   if (!result.success) {
      res.json(result)
      return
   }

   let connection
   try {
      connection = await connectToDB()
      const sql = 'SELECT uid, firstname AS firstName, surname AS surName, username AS userName FROM user'
      const [rows] = await connection.execute(sql)

      result.success = true
      result.userInfo = rows
   } catch (err) {
      console.error(err)
      result = { success: false, userInfo: [] }
   } finally {
      await connection?.end()
   }

   res.json(result)
})

/**
 * Middleware för övriga anrop till domän/api.
 * Endpoint: /api/*
 * Method: GET
 */
router.get('/{*splat}', function (req, res) {
   res.status(404).json({ success: false })
})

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

export default router
```

## Förklaringar

### bcryptjs

`bcryptjs` hashar lösenord innan de sparas i databasen. Om någon kommer åt databasen är lösenorden då svåra att få fram.

```javascript
const passwordHash = await bcrypt.hash(password, cost)
```

Så fungerar bcrypt:

- **Salt:** bcrypt skapar ett unikt, slumpat salt för varje lösenord.
- **Hashning:** lösenordet kombineras med saltet och hashas i 2<sup>cost</sup> rundor. Med `cost` 12 blir det 4 096 rundor.
- **Resultat:** hashen sparas i databasen tillsammans med saltet och kostnaden.

När en användare loggar in hashar `bcrypt.compare()` det inskrivna lösenordet med samma salt och jämför resultatet med hashen i databasen. Här är `password` lösenordet som ska kontrolleras och `rows[0].password` hashen från databasen:

```javascript
await bcrypt.compare(password ?? '', rows[0].password)
```

### jsonwebtoken

`jsonwebtoken` skapar och verifierar JSON Web Tokens (JWT). Med en JWT kan servern känna igen användaren utan att spara sessionsdata.

```javascript
const token = jwt.sign({ uid }, process.env.JWT_SECRET, { expiresIn: '4h' })
```

### Cookie

Express skapar cookien med `res.cookie()` och tar bort den med `res.clearCookie()`. Paketet `cookie-parser` läser cookies i anropet och lägger dem i `req.cookies`.

```javascript
res.cookie('jwt', token, { ...cookieOptions, maxAge: 4 * 60 * 60 * 1000 })
```

`httpOnly` gör att JavaScript i webbläsaren inte kan läsa cookien, och `sameSite: 'strict'` gör att den bara skickas från den egna webbplatsen. `maxAge` anges i millisekunder.

## Sammanfattning

Tutorialen har visat hur `bcryptjs` hashar lösenord, hur `jsonwebtoken` skapar och verifierar en JWT och hur en cookie håller användaren inloggad i en Express-applikation.

[^pakethanterare]: Frivillig fördjupning: npm är inte den enda pakethanteraren för JavaScript. 📖⭐ [pnpm](https://pnpm.io/motivation) sparar varje paketversion en gång på datorn och delar den mellan projekten, vilket sparar tid och diskutrymme. 🌐⭐ [Yarn](https://yarnpkg.com/) är ett äldre alternativ som många befintliga projekt använder. 🌐⭐ [Bun](https://bun.sh/) och 🌐⭐ [Deno](https://deno.com/) är egna JavaScript-körmiljöer med inbyggd pakethanterare. Alla läser `package.json` men har egna kommandon och låsfiler, till exempel `pnpm-lock.yaml` i stället för `package-lock.json`. Materialet använder npm eftersom det följer med Node.js.
