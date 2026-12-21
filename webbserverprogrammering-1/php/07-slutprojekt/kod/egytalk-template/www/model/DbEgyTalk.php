<?php
/**
 * Ansluter till databasen egytalk och har metoder för att hämta
 * och ändra data i databasen.
 */
class DbEgyTalk
{
    private const DB_USER = 'egytalk';
    private const DB_HOST = 'mariadb'; // Databastjänstens namn i docker-lemp-v-2.x
    private const DB_NAME = 'egytalk';

    /** Anslutningen, som metoderna når med $this->db */
    private PDO $db;

    public function __construct()
    {
        $dsn = 'mysql:host=' . self::DB_HOST . ';dbname=' . self::DB_NAME . ';charset=utf8mb4';
        $password = getenv('DB_PASSWORD') ?: '12345'; // Läses från miljön i produktion
        $this->db = new PDO($dsn, self::DB_USER, $password);
    }

    /**
     * Hämtar de 30 senaste inläggen och namnet på den som skrev dem.
     *
     * @return array Inläggen
     */
    public function getAllPosts(): array
    {
        $sql = 'SELECT post.*, user.firstname, user.surname, user.username
                FROM post
                JOIN user ON post.uid = user.uid
                ORDER BY post.date DESC
                LIMIT 30';

        $stmt = $this->db->prepare($sql);
        $stmt->execute();

        return $stmt->fetchAll(PDO::FETCH_ASSOC);
    }

    /**
     * Hämtar en användares inlägg, sorterade efter datum.
     *
     * @param string $uid Användarens uid
     * @param int $limit Högsta antal inlägg
     * @return array Inläggen
     */
    public function getPosts(string $uid, int $limit = 10): array
    {
        $posts = [];

        // Egen kod!

        return $posts;
    }

    /**
     * Hämtar kommentarerna till ett inlägg, sorterade efter datum.
     *
     * @param int $pid Inläggets pid
     * @param int $limit Högsta antal kommentarer
     * @return array Kommentarerna
     */
    public function getComments(int $pid, int $limit = 5): array
    {
        $comments = [];

        // Egen kod!

        return $comments;
    }

    /**
     * Kontrollerar användarnamn och lösenord.
     *
     * @param string $username Användarnamnet
     * @param string $password Lösenordet
     * @return array Användarens uppgifter utan lösenordshashen, eller en tom array om inloggningen misslyckas
     */
    public function getUser(string $username, #[SensitiveParameter] string $password): array
    {
        $stmt = $this->db->prepare('SELECT * FROM user WHERE username = :username');
        $stmt->bindValue(':username', trim($username));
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
     * Hämtar användaren med ett visst uid.
     *
     * @param string $uid Användarens uid
     * @return array Användarens uppgifter utan lösenordshashen, eller en tom array om användaren inte finns
     */
    public function getUserFromUid(string $uid): array
    {
        $response = [];

        // Egen kod!

        return $response;
    }

    /**
     * Lägger till ett inlägg.
     *
     * @param string $uid Användarens uid
     * @param string $postTxt Inlägget
     * @return bool true om det lyckades, annars false
     */
    public function addPost(string $uid, string $postTxt): bool
    {
        try {
            $stmt = $this->db->prepare('INSERT INTO post (uid, post_txt, date) VALUES (:uid, :post, NOW())');
            $stmt->bindValue(':uid', $uid);
            $stmt->bindValue(':post', $postTxt);

            return $stmt->execute();
        } catch (PDOException $e) {
            return false;
        }
    }

    /**
     * Lägger till en kommentar till ett inlägg.
     *
     * @param string $uid Användarens uid, alltså den som skriver kommentaren
     * @param int $pid Inläggets pid
     * @param string $comment Kommentaren
     * @return bool true om det lyckades, annars false
     */
    public function addComment(string $uid, int $pid, string $comment): bool
    {
        // Egen kod! Returnera resultatet av execute() i ett try-block.
        // Fånga PDOException och returnera false som i addPost().

        return false;
    }

    /**
     * Lägger till en användare med ett hashat lösenord.
     *
     * @param string $firstname Förnamn
     * @param string $surname Efternamn
     * @param string $username Användarnamn
     * @param string $password Lösenord
     * @return bool true om det lyckades, annars false
     */
    public function addUser(string $firstname, string $surname, string $username, #[SensitiveParameter] string $password): bool
    {
        if (strlen($password) > 72 || str_contains($password, "\0")) {
            return false;
        }

        $passwordHash = password_hash($password, PASSWORD_DEFAULT);

        // Egen kod! Returnera resultatet av execute() i ett try-block.
        // Fånga PDOException och returnera false som i addPost().

        return false;
    }

    /**
     * Söker efter användare vars förnamn innehåller sökordet.
     *
     * @param string $search Sökordet
     * @return array Användarna, utan lösenordshashar
     */
    public function findUsers(string $search): array
    {
        $stmt = $this->db->prepare('SELECT uid, firstname, surname, username FROM user WHERE firstname LIKE :search');
        $stmt->bindValue(':search', '%' . $search . '%');
        $stmt->execute();

        return $stmt->fetchAll(PDO::FETCH_ASSOC);
    }
}
