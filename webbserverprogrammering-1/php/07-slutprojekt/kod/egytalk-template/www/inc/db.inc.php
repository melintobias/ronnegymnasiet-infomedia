<?php
// Uppgifter för att logga in i databasen
const DB_USER = 'egytalk';
const DB_PASSWORD = '12345';
const DB_HOST = 'mariadb'; // Databastjänstens namn i docker-lemp-v-2.x
const DB_NAME = 'egytalk';

// Ansluter till MariaDB och databasen egytalk
$dsn = 'mysql:host=' . DB_HOST . ';dbname=' . DB_NAME . ';charset=utf8mb4';
$db = new PDO($dsn, DB_USER, DB_PASSWORD);
