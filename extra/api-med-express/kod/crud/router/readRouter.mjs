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
