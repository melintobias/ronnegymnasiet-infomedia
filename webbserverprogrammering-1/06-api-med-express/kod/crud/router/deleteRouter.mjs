import express from 'express'
import users from '../data.mjs'

const router = express.Router()

router.delete('/api/users', async function (req, res) {
   const index = users.findIndex(user => user.uid === Number(req.body?.uid))

   if (index === -1) {
      res.status(404).json({ success: false })
      return
   }

   users.splice(index, 1)
   res.json({ success: true })
})

export default router
