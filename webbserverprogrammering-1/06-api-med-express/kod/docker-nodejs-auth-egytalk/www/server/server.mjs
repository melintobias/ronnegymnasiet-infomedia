import express from 'express'
import cors from 'cors'
import cookieParser from 'cookie-parser'

import router from './router.mjs'

const app = express()

// ---- Middleware ----
app.use(cors()) // Tillåter anrop från andra domäner
app.use(express.urlencoded()) // Data från formulär
app.use(express.json()) // Data i JSON-format
app.use(cookieParser()) // Lägger cookies i req.cookies

app.use(function (req, res, next) {
   console.log(req.method, req.url)
   next() // Går vidare till nästa middleware-funktion
})

app.use(router)
// -- End Middleware --

/** Startar servern och lyssnar på port 5000 */
app.listen(5000)
