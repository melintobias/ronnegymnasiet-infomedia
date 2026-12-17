---
titel: Databashantering med Node.js
kurs: webbserverprogrammering-1
moment: 05-databashantering
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [mariadb, phpmyadmin, sql, relationsdatabas, referensintegritet, join, docker, nodejs]
---

# Databashantering med Node.js

_Webbserverprogrammering 1 · Moment 5 · Databashantering · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

En databashanterare (DBMS, _database management system_) lagrar och hanterar databaser. I kursen använder du MariaDB, som ingår i projektmallen 💻 [docker-node-mysql-basic](https://github.com/ByHe/docker-node-mysql-basic). MariaDB är en relationsdatabashanterare (RDBMS) och en öppen vidareutveckling av MySQL.[^mariadb]

Exempel som du bör testa själv är markerade med 🛠️.

## Relationsdatabaser

En relationsdatabas lagrar data i tabeller. En databas består av en eller flera tabeller som kan kopplas ihop med varandra.

### Tabeller

En tabell kallas också relation. Där lagras själva datan.

- En rad kallas post (_record_ eller _row_).
- En kolumn kallas fält (_field_ eller _column_).
- Varje fält har ett namn, en datatyp och ibland en längd.
- En _primärnyckel_ (_primary key_) identifierar varje post med ett unikt värde eller en unik kombination av värden. I exemplen nedan står primärnyckeln först i tabellen. Den består av ett fält, till exempel ett nummer som tilldelas automatiskt (`AUTO_INCREMENT`) eller ett unikt id, ett _UUID_ (`CHAR(36)`).
- En _främmande nyckel_ (_foreign key_) kan koppla två tabeller genom att hänvisa till den andra tabellens primärnyckel, som i exemplen nedan.[^fk]
- Ett fält kan få ett _index_, som gör sökningar på fältet snabbare. Fler index gör databasen större och gör det långsammare att skriva till den. Indexera därför bara fält som ofta används i sökningar och kopplingar.

Tabellen `user` innehåller användare. Fältet `uid` är primärnyckel. Id:na och hasharna är förkortade här.

| uid | username | firstname | surname | password |
| --- | --- | --- | --- | --- |
| 1180012d-… | byhe | Henrik | Bygren | $2b$10$… |
| 72036e5c-… | fefe | Felix | Fellert | $2b$10$… |
| 79a8c722-… | haev | Eva | Hansson | $2b$10$… |
| faffa3ed-… | maju | Julia | Mak | $2b$10$… |

Strukturen för tabellen `user`:

| Fältnamn | Typ | Längd | Index |
| --- | --- | --- | --- |
| uid | CHAR | 36 | PRIMARY |
| firstname | VARCHAR | 40 | |
| surname | VARCHAR | 40 | |
| username | VARCHAR | 30 | UNIQUE |
| password | VARCHAR | 255 | |

`UNIQUE` gör att två användare inte kan ha samma användarnamn. Fältet `password` innehåller en bcrypt-hash av lösenordet, som i [moment 4](../04-sakerhet/sakerhet.md#hasha-lösenord-med-bcrypt).[^varchar]

### Samband mellan tabeller

Ett samband kopplar en primärnyckel i en tabell till en främmande nyckel i en annan tabell. Tabellen `post` innehåller statusinlägg. Där är `pid` primärnyckel och `uid` en främmande nyckel som pekar på användaren som skrev inlägget.

| pid | uid | post_txt | date |
| --- | --- | --- | --- |
| 1 | faffa3ed-… | Jag mår bra i dag | 2022-10-27 20:22:34 |
| 2 | 1180012d-… | I morgon åker vi till Mallis | 2022-10-30 05:12:00 |
| 3 | faffa3ed-… | Kul fest i går | 2022-10-20 19:33:09 |
| 4 | 79a8c722-… | Det här tycker jag fler borde läsa | 2022-11-01 23:55:21 |
| 5 | 1180012d-… | Mycket för lite | 2022-11-02 07:55:58 |

Julia Mak har `uid` `faffa3ed-…` och har skrivit inlägg 1 och 3.

Sambandet kallas _ett-till-många_ (1:N). En användare kan skriva många inlägg, men varje inlägg hör till en enda användare. Så här ser sambandet ut som diagram:[^bilder]

```mermaid
erDiagram
    user ||--o{ post : skriver
    user {
        CHAR(36) uid PK
        VARCHAR(40) firstname
        VARCHAR(40) surname
        VARCHAR(30) username UK
        VARCHAR(255) password
    }
    post {
        INT pid PK
        CHAR(36) uid FK
        TEXT post_txt
        DATETIME date
    }
```

En databas beskriver en del av verkligheten. En e-handel kan till exempel ha tabellerna `product`, `category` och `tag` för sortimentet, `cart`, `cart_item`, `order` och `order_item` för kundvagnar och beställningar samt `user` och `transaction` för kunder och betalningar. Primärnycklar och främmande nycklar beskriver hur tabellerna hänger ihop.

## MariaDB med phpMyAdmin i Docker

Det här avsnittet blir tydligast på film. Se gärna filmerna i [momentets README](README.md#läs-mer) samtidigt som du läser.

I projektmallen körs MariaDB i containern `mariadb` och webbverktyget phpMyAdmin i containern `pma`.

- Starta miljön med `docker compose up -d` i projektmappen.
- Öppna phpMyAdmin på `http://localhost:8080`. Logga in med användaren `root` och lösenordet från `DB_ROOT_PASSWORD` i `.env`, i kursen `12345`.[^pma-port]
- Databasfilerna sparas i mappen `db/` i projektet. Därför följer databaserna med när du packar ihop projektmappen. Stoppa miljön med `docker compose down` innan du kopierar projektmappen.

Nedan står menyernas svenska namn, med de engelska inom parentes. phpMyAdmin följer webbläsarens språk.

Du ska kunna

- importera en färdig databas (`world`)
- skapa databasanvändare med begränsade rättigheter
- skapa en egen databas (`egytalk`) med tabeller och datatyper
- skapa referensintegritet mellan tabeller.

### Importera databasen world

1. Hämta _world database_ (Zip) under **Example Databases** på 📖 [MySQL:s dokumentationssida](https://dev.mysql.com/doc/index-other.html). Packa upp filen.
2. Öppna phpMyAdmin och klicka på fliken **Importera** (_Import_) på startsidan.
3. Klicka på **Välj fil** och välj filen `world.sql` i den uppackade mappen. Klicka på **Importera** längst ned på sidan.

Filen skapar själv databasen `world` med alla tabeller.[^world]

### Användare och rättigheter 🛠️

Av säkerhetsskäl ska en applikation inte ansluta som `root` i produktion. Skapa en användare som bara har rättigheter till databasen `world`. Det är vanligt att ge användaren samma namn som databasen.

1. Öppna fliken **Användarkonton** (_User accounts_) på startsidan och klicka på **Lägg till användarkonto** (_Add user account_).
2. Fyll i användarnamnet `world` och välj **Vilken värd som helst** (_Any host_), alltså `%`. Då kan Node.js-containern `node-server` ansluta. Ange ett lösenord och klicka på **Kör** (_Go_) längst ned på sidan.

   ![Formuläret Add user account med användarnamnet world, värden % (Any host) och ett lösenord som skrivs två gånger.](../../.img/05-databashantering/databashantering-lagg-till-anvandare.png)

3. Klicka på knappen **Databas** (_Database_) överst på användarens sida.
4. Välj databasen `world` i listan och klicka på **Kör**.
5. Under **Data** markerar du bara de rättigheter användaren behöver, till exempel `SELECT`, `INSERT`, `UPDATE` och `DELETE`. Lämna resten omarkerat och klicka på **Kör**.

Nu har användaren `world` rättigheter till databasen `world` och inget annat. Prova att logga ut och logga in som `world`.

### Skapa en egen databas med tabeller (egytalk)

Databasen `egytalk` används resten av kursen.

1. Öppna fliken **Databaser** (_Databases_). Skriv `egytalk` som namn och välj kollationeringen `utf8mb4_swedish_ci`. Klicka på **Skapa** (_Create_).

   Kollationeringen bestämmer hur text jämförs och sorteras. Med `utf8mb4_swedish_ci` sorteras å, ä och ö som i svenskan.

2. Klicka på `egytalk` i listan till vänster. Skriv `user` som tabellnamn under **Skapa tabell** (_Create table_). Välj 5 kolumner och klicka på **Kör**.
3. Fyll i fälten enligt strukturen i [Tabeller](#tabeller). Välj `PRIMARY` som index för `uid` och `UNIQUE` för `username`. Klicka på **Spara** (_Save_). Du kan ändra strukturen i efterhand under fliken **Struktur** (_Structure_).
4. Skapa en lösenordshash för varje testanvändare med Node.js och bcrypt. Kör kommandot i projektmappen, så att det körs i containern `node-server`:[^bcrypt]

   ```sh
   docker compose exec node-server node -e "import('bcrypt').then(async ({ default: b }) => console.log(await b.hash('12345', 10)))"
   ```

   Byt `12345` mot lösenordet du vill hasha.

5. Lägg till testanvändarna under fliken **Lägg till** (_Insert_). Klistra in respektive hash i fältet `password`. Välj `UUID` under **Funktion** för `uid` och lämna värdet tomt. MariaDB skapar då ett unikt id när posten sparas.[^uuid]

   ![Formuläret Lägg till med funktionen UUID för uid, namnet Henrik Bygren, användarnamnet byhe och en lösenordshash.](../../.img/05-databashantering/databashantering-lagg-till-post.png)

### Referensintegritet

Skapa tabellerna `user` och `post` enligt [uppgift 2](uppgifter.md#uppgift-2--skapa-databasen-egytalk-och-tabellerna-user-och-post) innan du skapar sambandet mellan dem.

Med _referensintegritet_ håller databashanteraren reda på sambanden mellan tabellerna. Den hindrar till exempel att ett inlägg saknar en giltig ägare.[^fk]

1. Klicka på `egytalk` i listan till vänster. Öppna fliken **Mera** (_More_) och välj **Designer**.
2. Välj verktyget **Skapa relation** (_Create relationship_).
3. Klicka först på primärnyckeln `uid` i `user` och sedan på den främmande nyckeln `uid` i `post`.
4. Välj `CASCADE` både för **on delete** och **on update**, och klicka på **OK**.
5. Nu syns en linje mellan tabellerna, som i diagrammet i [Samband mellan tabeller](#samband-mellan-tabeller). Syns inte linjen direkt kan du lämna designverktyget och öppna det igen.

Med `ON DELETE CASCADE` tas en användares inlägg bort automatiskt när användaren tas bort. Med `ON UPDATE CASCADE` ändras `uid` i `post` om primärnyckeln i `user` ändras.

Samma samband kan skapas med SQL i fliken **SQL**:

```sql
ALTER TABLE post
  ADD FOREIGN KEY (uid) REFERENCES user (uid)
  ON DELETE CASCADE ON UPDATE CASCADE;
```

## SQL med en tabell

SQL (_Structured Query Language_) är ett standardiserat språk för att hämta och ändra data i en relationsdatabas. I moment 6 kör du SQL-frågorna från Node.js med paketet `mysql2/promise`. Först övar du i fliken **SQL** i phpMyAdmin.

De fyra vanligaste satserna är

- `SELECT`, som hämtar och filtrerar data från en eller flera tabeller
- `INSERT`, som lägger till en ny post i en tabell
- `UPDATE`, som ändrar befintliga poster i en tabell
- `DELETE`, som tar bort poster ur en tabell.

Öppna databasen `world` i phpMyAdmin och välj fliken **SQL**. Kör frågorna nedan en i taget och titta på resultatet.

```sql
SELECT * FROM city;
SELECT * FROM city LIMIT 0, 5;
SELECT Name, Population FROM city;
SELECT Name, Population FROM city ORDER BY Population;
SELECT Name, Population FROM city ORDER BY Population DESC;
SELECT Name, Population FROM city WHERE Name LIKE 'Stockholm';
SELECT Name, Population FROM city WHERE Name LIKE 'St%';
SELECT Name FROM city WHERE Name LIKE '%city';
SELECT Name, Population FROM city WHERE Population > 5000000;
SELECT Name, Population FROM city WHERE Population > 3000000 AND Population < 4000000;
SELECT COUNT(*) FROM city WHERE Population > 3000000 AND Population < 4000000;
SELECT COUNT(*) AS Antal FROM city WHERE Population > 3000000 AND Population < 4000000;
SELECT SUM(Population) AS Summa FROM city WHERE CountryCode = 'SWE';
INSERT INTO city (Name, CountryCode, District, Population) VALUES ('Ängelholm', 'SWE', 'Skåne län', 22532);
UPDATE city SET Population = 28500 WHERE Name = 'Ängelholm';
DELETE FROM city WHERE Name = 'Ängelholm';
```

`%` i `LIKE` står för valfri text, så `'St%'` matchar alla namn som börjar på St. `LIMIT 0, 5` hoppar över noll poster och visar sedan fem, vilket ger samma resultat som `LIMIT 5`.[^limit]

## SQL med flera tabeller (fördjupning)

### INNER JOIN

Med `INNER JOIN`, eller bara `JOIN`, slår du ihop rader från två tabeller där primärnyckeln i den ena tabellen matchar den främmande nyckeln i den andra.

I databasen `egytalk` slår du ihop `user` och `post` med fälten `uid`. När två tabeller har fält med samma namn skriver du tabellnamnet framför, som `user.uid` och `post.uid`.

```sql
SELECT * FROM user JOIN post ON user.uid = post.uid;
```

Resultatet innehåller alla fält från båda tabellerna. Här visas bara några av dem:

| username | pid | post_txt |
| --- | --- | --- |
| byhe | 2 | I morgon åker vi till Mallis |
| byhe | 5 | Mycket för lite |
| haev | 4 | Det här tycker jag fler borde läsa |
| maju | 1 | Jag mår bra i dag |
| maju | 3 | Kul fest i går |

Felix (`fefe`) finns inte med i resultatet. Hans `uid` finns inte i tabellen `post`, så det finns ingen koppling.

### Fler exempel med JOIN

Hämta alla användare som har skrivit inlägg, tillsammans med inläggen, i databasen `egytalk`. Användare utan inlägg kommer inte med, se [`LEFT JOIN och RIGHT JOIN`](#left-join-och-right-join).

```sql
SELECT * FROM user JOIN post ON user.uid = post.uid;
```

Hämta statusinläggen från en viss användare, med de nyaste först:

```sql
SELECT post.post_txt, post.date, user.firstname, user.surname
FROM user
JOIN post ON user.uid = post.uid
WHERE user.firstname = 'Henrik' AND user.surname = 'Bygren'
ORDER BY post.date DESC;
```

Flera användare kan ha samma namn. Därför hämtar du oftast inlägg med användarens `uid` i stället.

Hämta kommentarerna till statusinlägget med `pid` 2. Tabellen `comment` skapar du i uppgift 4.

```sql
SELECT comment.comment_txt, comment.date, user.firstname, user.surname
FROM comment
JOIN user ON user.uid = comment.uid
WHERE comment.pid = 2
ORDER BY comment.date DESC;
```

Hämta alla städer i Sverige från databasen `world`:

```sql
SELECT city.Name
FROM city
JOIN country ON city.CountryCode = country.Code
WHERE country.Name = 'Sweden';
```

### LEFT JOIN och RIGHT JOIN

Med en vanlig `INNER JOIN` kommer användare som ännu inte har skrivit något inlägg inte med i resultatet. Vill du få med alla användare från den vänstra tabellen (`user`), även de som saknar matchande rader i `post`, använder du `LEFT JOIN`. Står `user` i stället till höger om `JOIN` använder du `RIGHT JOIN`.

```sql
SELECT * FROM user LEFT JOIN post ON user.uid = post.uid;
```

| username | pid | post_txt |
| --- | --- | --- |
| byhe | 2 | I morgon åker vi till Mallis |
| byhe | 5 | Mycket för lite |
| fefe | NULL | NULL |
| haev | 4 | Det här tycker jag fler borde läsa |
| maju | 1 | Jag mår bra i dag |
| maju | 3 | Kul fest i går |

För användare utan inlägg får kolumnerna från `post` värdet `NULL`.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Externa resurser

- 📖 [Setting Up the world Database](https://dev.mysql.com/doc/world-setup/en/) beskriver databasen `world`.
- 📖 [Import and export](https://docs.phpmyadmin.net/en/latest/import_export.html) i phpMyAdmins dokumentation.

[^mariadb]: MariaDB skapades av MySQL:s grundare och fungerar på samma sätt för det du gör i kursen. Se 🌐 [About MariaDB](https://mariadb.org/about/).

[^varchar]: Originalet angav 80 tecken för `password`. En bcrypt-hash är 60 tecken, men 255 tecken ger plats om du senare byter till en algoritm med längre hashar. Samma längd används i [Databashantering med PHP](../../php/05-databashantering/databashantering.md#tabeller).

[^bilder]: Originalet visade tabellerna och sambandet som skärmbilder från phpMyAdmin. Här visas de som tabeller och ett ER-diagram, som i [Databashantering med PHP](../../php/05-databashantering/databashantering.md). Skärmbilderna av stegen i phpMyAdmin är ersatta med beskrivningar, utom de två formulär som visas.

[^pma-port]: `PMA_PORT` i `.env` styr porten. Med `PMA_PORT=127.0.0.1:8080` nås phpMyAdmin bara från den egna datorn. Se [Introduktion till Node.js och Docker](../00-introduktion/nodejs-och-docker.md).


[^world]: Originalet skapade först en tom databas `world` och importerade filen i den. Filen innehåller `CREATE DATABASE` och skapar databasen själv. Se 📖 [Setting Up the world Database](https://dev.mysql.com/doc/world-setup/en/).

[^uuid]: Funktionen `UUID()` skapar ett 36 tecken långt id. Se 📖 [UUID](https://mariadb.com/docs/server/reference/sql-functions/secondary-functions/miscellaneous-functions/uuid) i MariaDB:s dokumentation.

[^bcrypt]: bcrypt installerades i [moment 4](../04-sakerhet/sakerhet.md#hasha-lösenord-med-bcrypt). Originalet angav att kommandot kunde köras i mappen `www/` på den egna datorn. Det kräver att Node.js och bcrypt finns installerade utanför containern.

[^fk]: Främmande nycklar med referensintegritet kräver lagringsmotorn InnoDB, som är standard i MariaDB. Se 📖 [Foreign Keys](https://mariadb.com/docs/server/ha-and-performance/optimization-and-tuning/optimization-and-indexes/foreign-keys) i MariaDB:s dokumentation.

[^limit]: Se 📖 [LIMIT](https://mariadb.com/docs/server/reference/sql-statements/data-manipulation/selecting-data/limit) i MariaDB:s dokumentation.
