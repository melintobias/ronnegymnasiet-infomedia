import express from 'express'
import users from '../data.mjs'

const router = express.Router()

router.post('/api/users', async function (req, res) {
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

export default router
