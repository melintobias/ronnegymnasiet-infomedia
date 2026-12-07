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
