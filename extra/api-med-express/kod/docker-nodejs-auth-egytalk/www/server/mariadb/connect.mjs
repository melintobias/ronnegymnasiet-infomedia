import mysql from 'mysql2/promise'
import 'dotenv/config'

/**
 * Ansluter till databasen med uppgifterna i .env.
 *
 * @returns {Promise<mysql.Connection>} Anslutningen
 */
export default async function connectToDB() {
   return mysql.createConnection({
      host: process.env.DB_HOST,
      user: process.env.DB_USER,
      password: process.env.DB_PASSWORD,
      database: process.env.DB_NAME
   })
}
