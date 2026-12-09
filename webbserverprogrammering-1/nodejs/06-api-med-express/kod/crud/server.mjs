import express from 'express'
import cors from 'cors'
import users from './data.mjs'

const app = express()

// ---- Middleware ----
app.use(cors()) // Tillåter anrop från andra domäner
app.use(express.urlencoded()) // Data från formulär
app.use(express.json()) // Data i JSON-format

app.use(function (req, res, next) {
   console.log(req.method, req.url)
   next() // Går vidare till nästa middleware-funktion
})

/** Hittar användaren med ett visst uid */
function findUser(uid) {
   return users.find(user => user.uid === Number(uid))
}

// Startsidan svarar utan data
app.get('/', function (req, res) {
   res.json({ data: null })
})

// Read: alla användare
app.get('/api/users', function (req, res) {
   res.json(users)
})

// Read: en användare
app.get('/api/users/:uid', function (req, res) {
   const user = findUser(req.params.uid)

   if (!user) {
      res.status(404).json({ success: false })
      return
   }

   res.json(user)
})

// Create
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

// Update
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

// Delete
app.delete('/api/users', function (req, res) {
   const index = users.findIndex(user => user.uid === Number(req.body?.uid))

   if (index === -1) {
      res.status(404).json({ success: false })
      return
   }

   users.splice(index, 1)
   res.json({ success: true })
})
// -- End Middleware --

/** Startar servern och lyssnar på port 5000 */
app.listen(5000)
