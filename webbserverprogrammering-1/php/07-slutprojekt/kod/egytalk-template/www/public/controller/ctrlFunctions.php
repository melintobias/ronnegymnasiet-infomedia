<?php
if (session_status() === PHP_SESSION_NONE) {
    session_start();
}

require_once __DIR__ . '/../../model/dbFunctions.php';

/**
 * Kontrollerar användarnamn och lösenord.
 * Sparar användarens uppgifter i sessionen om inloggningen lyckas.
 *
 * @param string $username Användarnamnet
 * @param string $password Lösenordet
 * @return bool true om inloggningen lyckades, annars false
 */
function auth(string $username, #[SensitiveParameter] string $password): bool
{
    $db = connectToDb();
    $user = getUser($db, trim($username), $password);

    if (empty($user)) {
        return false;
    }

    // Nytt sessions-id efter inloggningen skyddar mot sessionsfixering
    session_regenerate_id(true);

    $_SESSION['uid'] = $user['uid'];
    $_SESSION['username'] = $user['username'];
    $_SESSION['firstname'] = $user['firstname'];
    $_SESSION['surname'] = $user['surname'];

    return true;
}

/**
 * Hämtar en användares inlägg i tabellen post.
 *
 * @param string $uid Användarens uid
 * @return array Inläggen, eller en tom array om ingen är inloggad
 */
function getPostsFromUser(string $uid): array
{
    if (!isset($_SESSION['uid'])) {
        return [];
    }

    $db = connectToDb();
    return getPosts($db, $uid);
}

/**
 * Loggar ut genom att ta bort sessionen.
 */
function logOut(): void
{
    $_SESSION = [];
    session_destroy();
}
