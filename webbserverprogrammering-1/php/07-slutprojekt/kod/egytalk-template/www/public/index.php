<?php require __DIR__ . '/../inc/session.php'; ?>
<!DOCTYPE html>
<html lang="sv">
<head>
    <meta charset="utf-8">
    <title>EGY Talk</title>
    <link rel="stylesheet" href="/css/style.css">
    <link rel="icon" href="/favicon.png">
    <meta name="viewport" content="width=device-width, initial-scale=1">
</head>
<body>
    <?php include __DIR__ . '/../inc/header.php'; ?>

    <main>
    <?php
        if (isset($_SESSION['uid'])) {
            // Visa flödet
        } else {
            include __DIR__ . '/../inc/signUp.php';
        }
    ?>
    </main>
    <?php include __DIR__ . '/../inc/footer.php'; ?>
</body>
</html>
