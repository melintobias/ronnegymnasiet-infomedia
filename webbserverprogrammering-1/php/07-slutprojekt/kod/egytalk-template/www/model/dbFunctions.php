<?php
// Uppgifter för att logga in i databasen
const DB_USER = 'egytalk';
define('DB_PASSWORD', getenv('DB_PASSWORD') ?: '12345'); // Läses från miljön i produktion
const DB_HOST = 'mariadb'; // Databastjänstens namn i docker-lemp-v-2.x
const DB_NAME = 'egytalk';

/**
 * Ansluter till databasen egytalk.
 *
 * @return PDO Anslutningen till databasen
 */
function connectToDb(): PDO
{
    $dsn = 'mysql:host=' . DB_HOST . ';dbname=' . DB_NAME . ';charset=utf8mb4';
    return new PDO($dsn, DB_USER, DB_PASSWORD);
}

/**
 * Kontrollerar användarnamn och lösenord.
 *
 * @param PDO $db Anslutningen till databasen
 * @param string $username Användarnamnet
 * @param string $password Lösenordet
 * @return array Användarens uppgifter utan lösenordshashen, eller en tom array om inloggningen misslyckas
 */
function getUser(PDO $db, string $username, #[SensitiveParameter] string $password): array
{
    $stmt = $db->prepare('SELECT * FROM user WHERE username = :username');
    $stmt->bindValue(':username', $username);
    $stmt->execute();
    $user = $stmt->fetch(PDO::FETCH_ASSOC);

    if ($user && strlen($password) <= 72
        && !str_contains($password, "\0")
        && password_verify($password, $user['password'])) {
        // Skicka aldrig hashen vidare
        unset($user['password']);
        return $user;
    }

    return [];
}

/**
 * Hämtar en användares inlägg i tabellen post.
 *
 * @param PDO $db Anslutningen till databasen
 * @param string $uid Användarens uid
 * @return array Inläggen
 */
function getPosts(PDO $db, string $uid): array
{
    $response = [];

    // Egen kod!

    return $response;
}

/**
 * Hämtar de 30 senaste inläggen och namnet på den som skrev dem.
 *
 * @param PDO $db Anslutningen till databasen
 * @return array Inläggen
 */
function getAllPosts(PDO $db): array
{
    $sql = 'SELECT post.*, user.firstname, user.surname, user.username
            FROM post
            JOIN user ON post.uid = user.uid
            ORDER BY post.date DESC
            LIMIT 30';

    $stmt = $db->prepare($sql);
    $stmt->execute();

    return $stmt->fetchAll(PDO::FETCH_ASSOC);
}
