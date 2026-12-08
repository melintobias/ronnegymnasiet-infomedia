import express from 'express'
import users from '../data.mjs'

const router = express.Router()

router.patch('/api/users', async function (req, res) {
   const user = users.find(user => user.uid === Number(req.body?.uid))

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

export default router
