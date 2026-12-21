<?php
// Startar sessionen om den inte redan är igång
if (session_status() === PHP_SESSION_NONE) {
    session_start([
        'cookie_httponly' => true,  // JavaScript kan inte läsa cookien
        'cookie_samesite' => 'Lax', // Cookien skickas inte med POST-anrop från andra webbplatser
        'use_strict_mode' => true,  // Servern godtar bara sessions-id som den själv har skapat
    ]);
}
