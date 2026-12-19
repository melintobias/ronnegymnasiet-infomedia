<?php
// Uppgifter för att logga in i databasen
const DB_USER = 'egytalk';
define('DB_PASSWORD', getenv('DB_PASSWORD') ?: '12345'); // Läses från miljön i produktion
const DB_HOST = 'mariadb'; // Databastjänstens namn i docker-lemp-v-2.x
const DB_NAME = 'egytalk';

// Ansluter till MariaDB och databasen egytalk
$dsn = 'mysql:host=' . DB_HOST . ';dbname=' . DB_NAME . ';charset=utf8mb4';
$db = new PDO($dsn, DB_USER, DB_PASSWORD);
