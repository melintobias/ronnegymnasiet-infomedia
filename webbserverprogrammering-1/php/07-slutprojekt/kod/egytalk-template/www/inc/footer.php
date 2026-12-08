<footer>
    <p>EGY TALK
    <?php if (isset($_SESSION['uid'])) echo 'Användare: ' . htmlspecialchars($_SESSION['firstname'] . ' ' . $_SESSION['surname']); ?>
    </p>
</footer>
