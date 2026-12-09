## Teoriuppgifter

Besvara följande frågor skriftligt och lämna in i lärplattformen.

1.  Ge exempel på 3 andra relationsdatabashanterare förutom MariaDB och MySQL.

2.  Vad är en relationsdatabas?

3.  Vad är en post i en databastabell?

4.  Vad är ett fält i en databastabell?

5.  Förklara begreppen **primärnyckel** (Primary Key) och **främmande nyckel** (Foreign Key). Hur används dessa för att koppla ihop data i olika tabeller?

6.  Vad är fördelar respektive nackdelar med att tilldela fält ett **index**?

## Praktiska uppgifter

Starta din projektmiljö (docker-node-mysql-basic) med docker compose up -d och öppna phpMyAdmin via http://localhost:8080. När du är färdig med uppgifterna ska dessa redovisas för din lärare.

### Uppgift 1 Databasanvändare och rättigheter

Skapa databasanvändaren world i phpMyAdmin (med värdnamn % så att även Node.js-containern node-server kan ansluta) och konfigurera rättigheterna så att användaren world **inte** kan köra DELETE på databasen world.

### Uppgift 2 Skapa databasen egytalk och tabellerna user & post

- Skapa databasen egytalk (med kollationering utf8mb4_swedish_ci) om du inte redan gjort detta.

- Skapa tabellen user i databasen egytalk enligt tabellstrukturen i teoridokumentet och lägg till ett par testanvändare (med funktionen UUID() och lösenord hashade med Node.js och bcrypt).

- Skapa tabellen post i databasen egytalk enligt specifikationen nedan. Skapa därefter referensintegritet (Foreign Key-relation) mellan user.uid och post.uid i phpMyAdmin (Designer).

- Lägg även till ett antal testinlägg i tabellen post. Tänk på att uid måste matcha en befintlig användare i tabellen user.

| Fältnamn | Typ      | Längd/Värde | Attribut | Index   | A_I |
|----------|----------|:------------|----------|---------|-----|
| pid      | INT      |             | UNSIGNED | PRIMARY | X   |
| uid      | CHAR     | 36          |          | INDEX   |     |
| post_txt | TEXT     |             |          |         |     |
| date     | DATETIME |             |          |         |     |

### 

### Uppgift 3 SQL-frågor i databasen world

Innan du börjar med dessa uppgifter bör du gå igenom avsnittet *SQL med en tabell* i teoridokumentet (*M5 Grundläggande databashantering*). Testa dina SQL-frågor i phpMyAdmin och spara frågorna för redovisning:

1.  Skriv en SQL-fråga som filtrerar ut alla länder som slutar med land.

2.  Skriv en SQL-fråga som beräknar hur många länder som slutar med land.

3.  Skriv en SQL-fråga som beräknar summan av alla länders invånare.

4.  Skriv en SQL-fråga som sorterar alla städer i Sverige och Finland i bokstavsordning.

5.  Skriv en SQL-fråga som visar alla länder med en yta (SurfaceArea) mellan 500 och 1000, sorterade i storleksordning.

6.  Vad gör följande SQL-fråga? **Kör INTE frågan** om du inte har gjort Uppgift 1:\
    DELETE FROM country WHERE Name LIKE 'A%';

### Uppgift 4 Skapa tabellen comment med referensintegritet

- Skapa tabellen comment i databasen egytalk. Välj själv lämplig datatyp och längd där tabellen nedan är markerad med ....

- Skapa referensintegritet mellan tabellerna post och comment (via pid) i phpMyAdmin.

- Skapa referensintegritet mellan tabellerna user och comment (via uid) i phpMyAdmin.

- Lägg till några kommentarer i tabellen och ange giltiga värden för pid och uid (där uid är användaren som skrivit kommentaren).

| Fältnamn    | Typ  | Längd/Värde | Attribut | Index   | A_I |
|-------------|------|:------------|----------|---------|-----|
| cid         | ...  |             | UNSIGNED | PRIMARY | X   |
| pid         | ...  |             | UNSIGNED | INDEX   |     |
| comment_txt | ...  | ...         |          |         |     |
| date        | ...  |             |          |         |     |
| uid         | CHAR | 36          |          | INDEX   |     |

### 

### Uppgift 5 – SQL med JOIN i databasen egytalk

Utgå från exemplen under *SQL med flera tabeller (JOIN)* i teoridokumentet:

1.  Skriv en SQL-fråga som visar alla statusinlägg från en specifik person (där du filtrerar på ett befintligt uid från tabellen user).

2.  Skriv en SQL-fråga som visar alla kommentarer till ett specifikt inlägg (t.ex. pid = 3), inklusive förnamn och efternamn på den användare som skrivit varje kommentar.
