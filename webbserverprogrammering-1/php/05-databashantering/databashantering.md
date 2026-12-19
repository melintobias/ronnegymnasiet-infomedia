---
titel: Databashantering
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
taggar: [databaser, sql, mariadb, phpmyadmin, join, referensintegritet]
licens: CC-BY-NC-SA-4.0
---

# Databashantering

_Webbserverprogrammering 1 · Moment 5 · Databashantering · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

En databashanterare (DBMS, _database management system_) lagrar och hanterar databaser. I kursen använder du MariaDB, som ingår i 💻 [docker-lemp-v-2.x](https://github.com/ByHe/docker-lemp-v-2.x). MariaDB är en relationsdatabashanterare (RDBMS) och en vidareutveckling av MySQL.[^mariadb]

Exempel som du bör testa själv är markerade med 🛠️.

## Relationsdatabaser

En relationsdatabas lagrar data i tabeller. En databas består av en eller flera tabeller.

### Tabeller

En tabell kallas också relation.

- En rad kallas post.
- En kolumn kallas fält.
- Varje fält har ett namn, en datatyp och ibland en längd.
- Tabellen bör ha en _primärnyckel_ (_primary key_), ett fält med ett unikt värde för varje post. Personnummer och ISBN är exempel på naturliga primärnycklar. Ofta används i stället en räknare som automatiskt ger varje ny post ett unikt nummer, eller ett slumpat unikt id, ett _UUID_.
- En _främmande nyckel_ (_foreign key_) kopplar en tabell till en annan genom att innehålla värden från den andra tabellens primärnyckel.
- Ett fält kan få ett _index_, som gör sökningar på fältet snabbare. Varje index tar plats och gör att det tar längre tid att lägga till och ändra poster. Indexera därför bara de fält som du ofta söker på.

Tabellen `user` innehåller användare. Fältet `uid` är primärnyckel. Id:na och hasharna är förkortade här.

| uid | username | firstname | surname | password |
| --- | --- | --- | --- | --- |
| 1180012d-… | byhe | Henrik | Bygren | $2y$12$… |
| 72036e5c-… | fefe | Felix | Fellert | $2y$12$… |
| 79a8c722-… | haev | Eva | Hansson | $2y$12$… |
| faffa3ed-… | maju | Julia | Mak | $2y$12$… |

Tabellens fält:

| Fältnamn | Typ | Längd | Index |
| --- | --- | --- | --- |
| uid | CHAR | 36 | PRIMARY |
| firstname | VARCHAR | 40 | |
| surname | VARCHAR | 40 | |
| username | VARCHAR | 30 | UNIQUE |
| password | VARCHAR | 255 | |

`UNIQUE` gör att två användare inte kan ha samma användarnamn. Fältet `password` innehåller en hash av lösenordet, som i [moment 4](../04-sakerhet/sakerhet.md#hasha-lösenord).[^varchar]

### Samband mellan tabeller

Ett samband kopplar en primärnyckel i en tabell till en främmande nyckel i en annan. Tabellen `post` innehåller statusinlägg. Där är `pid` primärnyckel och `uid` en främmande nyckel som pekar på användaren som skrev inlägget.

| pid | uid | post_txt | date |
| --- | --- | --- | --- |
| 1 | faffa3ed-… | Jag mår bra i dag | 2022-10-27 20:22:34 |
| 2 | 1180012d-… | I morgon åker vi till Mallis | 2022-10-30 05:12:00 |
| 3 | faffa3ed-… | Kul fest i går | 2022-10-20 19:33:09 |
| 4 | 79a8c722-… | Det här tycker jag fler borde läsa | 2022-11-01 23:55:21 |
| 5 | 1180012d-… | Mycket för lite | 2022-11-02 07:55:58 |

Julia Mak har `uid` `faffa3ed-…` och har skrivit inlägg 1 och 3.

Sambandet kallas _ett-till-många_ (1:N). En användare kan ha många inlägg, men varje inlägg hör till en enda användare. Så här ser sambandet ut som diagram:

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

## MariaDB med phpMyAdmin

Det här avsnittet blir tydligast på film. Se gärna filmerna under [Läs mer](#läs-mer) samtidigt som du läser.

Du administrerar MariaDB med webbverktyget phpMyAdmin. Starta docker-lemp-v-2.x och öppna `http://localhost/pma/`. Logga in med användaren `root` och lösenordet från `PASSWORD` i `.env`, i kursen `12345`.[^xampp] Se [Ställ in port och lösenord](../00-introduktion/php-och-docker.md#ställ-in-port-och-lösenord).

phpMyAdmin visar menyerna på engelska.[^pma-sprak] Nedan står de svenska namnen, med de engelska inom parentes.

Du ska kunna

- importera en färdig databas
- skapa användare med begränsade rättigheter
- skapa en egen databas med tabeller
- skapa referensintegritet.

### Importera en databas

1. Hämta _world database_ (Zip) under **Example Databases** på 📖 [MySQL:s dokumentationssida](https://dev.mysql.com/doc/index-other.html). Packa upp filen.
2. Klicka på fliken **Importera** (_Import_) på phpMyAdmins startsida.
3. Klicka på **Välj fil** och välj filen `world.sql` i den uppackade mappen. Klicka på **Importera** längst ned på sidan.

Filen skapar själv databasen `world` med alla tabeller.[^world]

### Användare och rättigheter 🛠️

Skapa en användare som bara har rättigheter till databasen `world`. Det är vanligt att ge användaren samma namn som databasen.

1. Öppna fliken **Användarkonton** (_User accounts_) på startsidan och klicka på **Lägg till användare** (_Add user account_).
2. Fyll i användarnamnet `world` och välj **Vilken värd som helst** (_Any host_). Ange ett lösenord. Klicka på **Kör** (_Go_) längst ned på sidan.

   ![Formuläret Add user account med användarnamnet world, värden % (Any host) och ett lösenord som skrivs två gånger.](../../.img/05-databashantering/databashantering-lagg-till-anvandare.png)

3. Klicka på knappen **Databas** (_Database_) överst på sidan.
4. Välj databasen `world` i listan och klicka på **Kör**.
5. Under **Data** markerar du bara `SELECT`, `INSERT`, `UPDATE` och `DELETE`. Lämna resten omarkerat och klicka på **Kör**.

Nu har användaren `world` rättigheter till databasen `world` och inget annat. Prova att logga ut och logga in som `world`.

### Skapa en databas med tabeller

Databasen `egytalk` används resten av kursen.

1. Öppna fliken **Databaser** (_Databases_). Skriv `egytalk` som namn och välj kollationeringen `utf8mb4_swedish_ci`. Klicka på **Skapa** (_Create_).

   Kollationeringen bestämmer hur text jämförs och sorteras. Med `utf8mb4_swedish_ci` sorteras Å, Ä och Ö som i svenskan. Andra språk sorterar på andra sätt.

2. Klicka på `egytalk` i listan till vänster. Skriv `user` som tabellnamn under **Skapa tabell** (_Create table_). Välj 5 kolumner och klicka på **Kör**.
3. Fyll i fälten enligt tabellen i [Tabeller](#tabeller). Välj `PRIMARY` som index för `uid` och `UNIQUE` för `username`. Klicka på **Spara** (_Save_). Du kan ändra strukturen i efterhand under fliken **Struktur** (_Structure_).
4. Lägg till några poster under fliken **Lägg till** (_Insert_). Välj `UUID` under **Funktion** för `uid` och lämna värdet tomt. MariaDB skapar ett unikt id när posten sparas.[^uuid]

   ![Formuläret Lägg till med funktionen UUID för uid, namnet Henrik Bygren, användarnamnet byhe och en lösenordshash.](../../.img/05-databashantering/databashantering-lagg-till-post.png)

   Skapa hashen till lösenordet med PHP. Lägg till exempel en fil `hash.php` i `www/public` och öppna den i webbläsaren:

   ```php
   <?php
   echo password_hash('12345', PASSWORD_DEFAULT);
   ```

   Byt `12345` mot lösenordet du vill hasha. Ta bort filen när du är klar.

### Referensintegritet

Gör de två första punkterna i uppgift 2 i [uppgifterna](uppgifter.md) innan du läser vidare. Det krävs två tabeller för att skapa referensintegritet. Här beskrivs lösningen på den tredje punkten.

Med _referensintegritet_ håller databashanteraren reda på sambanden mellan tabellerna. Den hindrar till exempel att ett inlägg pekar på en användare som inte finns.[^fk]

1. Klicka på `egytalk` i listan till vänster. Öppna fliken **Mera** (_More_) och välj **Designer**.
2. Välj verktyget **Skapa relation** (_Create relationship_).
3. Klicka först på primärnyckeln `uid` i `user` och sedan på den främmande nyckeln `uid` i `post`.
4. Välj `CASCADE` både för **on delete** och **on update**, och klicka på **OK**.
5. Nu syns en linje mellan tabellerna, som i diagrammet i [Samband mellan tabeller](#samband-mellan-tabeller). Syns inte linjen direkt kan du lämna designverktyget och öppna det igen.

Med `ON DELETE CASCADE` tas en användares inlägg bort när användaren tas bort. Med `ON UPDATE CASCADE` ändras `uid` i `post` om primärnyckeln i `user` ändras.

Samma samband kan skapas med SQL i fliken **SQL**:

```sql
ALTER TABLE post
  ADD FOREIGN KEY (uid) REFERENCES user (uid)
  ON DELETE CASCADE ON UPDATE CASCADE;
```

## SQL med en tabell

SQL (_Structured Query Language_) är ett standardiserat 🌐 [frågespråk](https://sv.wikipedia.org/wiki/SQL) för att hämta och ändra data i en 🌐 [relationsdatabas](https://sv.wikipedia.org/wiki/Relationsdatabas). Du använder SQL i phpMyAdmin nu och från PHP i nästa moment.

De fyra vanligaste satserna är

- `SELECT`, som hämtar data från en eller flera tabeller. Den är vanligast.
- `INSERT`, som lägger till en ny post i en tabell.
- `UPDATE`, som ändrar en eller flera poster i en tabell.
- `DELETE`, som tar bort en eller flera poster i en tabell.

Eftersom `SELECT` är vanligast får den mest utrymme här. Öppna databasen `world` och klicka på tabellen `city`. Välj fliken **SQL**. Kör frågorna nedan en i taget och titta på resultatet.

```sql
SELECT * FROM city;
SELECT * FROM city LIMIT 5;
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
UPDATE city SET Population = 23000 WHERE Name = 'Ängelholm';
DELETE FROM city WHERE Name = 'Ängelholm';
```

`%` i `LIKE` står för valfri text, så `'St%'` matchar alla namn som börjar på St. `LIMIT 5` visar de fem första posterna. `LIMIT 10, 5` hoppar över tio poster och visar sedan fem.[^limit]

## SQL med flera tabeller (fördjupning)

### JOIN

Med `JOIN` slår du ihop två tabeller till en, där värdena i ett fält i den ena tabellen matchar ett fält i den andra. Oftast matchar du primärnyckeln i den ena tabellen mot den främmande nyckeln i den andra.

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

Felix (`fefe`) finns inte med i resultatet. Hans `uid` finns inte i tabellen `post`, så det finns ingen matchning. `JOIN` är samma sak som `INNER JOIN`.

Så här hämtar du Henrik Bygrens inlägg med det senaste först:

```sql
SELECT post.post_txt, post.date
FROM user
JOIN post ON user.uid = post.uid
WHERE user.firstname = 'Henrik' AND user.surname = 'Bygren'
ORDER BY post.date DESC;
```

Flera användare kan ha samma namn. Därför hämtar du oftast inlägg med användarens `uid` i stället.

Så här hämtar du kommentarerna till inlägget med `pid` 2. Tabellen `comment` skapar du i uppgift 4.

```sql
SELECT comment.comment_txt, comment.date, user.firstname, user.surname
FROM comment
JOIN user ON user.uid = comment.uid
WHERE comment.pid = 2
ORDER BY comment.date DESC;
```

I databasen `world` hämtar du alla städer i Sverige så här:

```sql
SELECT city.Name
FROM city
JOIN country ON city.CountryCode = country.Code
WHERE country.Name = 'Sweden';
```

### LEFT JOIN och RIGHT JOIN

I exemplet ovan föll Felix bort eftersom han saknar inlägg. Det är rimligt om du bara vill visa inlägg.

Vill du få med alla poster från `user`, även de som saknar matchning, använder du `LEFT JOIN` eller `RIGHT JOIN`. Vilken du väljer beror på om `user` står till vänster eller höger om `JOIN` i frågan. Här står `user` till vänster:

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

Felix finns nu med, och fälten från `post` är `NULL` eftersom han saknar inlägg.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Externa resurser

- 📖 [Setting Up the world Database](https://dev.mysql.com/doc/world-setup/en/) beskriver databasen `world`.
- 📖 [Import and export](https://docs.phpmyadmin.net/en/latest/import_export.html) i phpMyAdmins dokumentation.

[^mariadb]: Tidigare användes MySQL i kursen. MariaDB skapades av MySQL:s grundare och fungerar på samma sätt för det du gör i kursen. Se 🌐 [About MariaDB](https://mariadb.org/about/).

[^varchar]: Tidigare var fältet `password` 80 tecken långt. En bcrypt-hash är 60 tecken, men `PASSWORD_DEFAULT` kan byta till en algoritm med längre hashar. PHP rekommenderar därför 255 tecken. Se 📖 [`password_hash()`](https://www.php.net/manual/en/function.password-hash.php).

[^xampp]: Tidigare beskrevs även XAMPP, där phpMyAdmin nås via `localhost`. I den tidigare miljön docker-lemp nåddes phpMyAdmin via `localhost:8080`. Kursen använder nu docker-lemp-v-2.x; se [PHP och Docker](../00-introduktion/php-och-docker.md).

[^pma-sprak]: docker-lemp-v-2.x låser språket med `$cfg['Lang'] = 'en'` i `config/pma/config.inc.php`, eftersom svenska (`sv_SE`) gav ett fel i MariaDB. Tidigare följde phpMyAdmin webbläsarens språk. Se 📖 [phpMyAdmin om `Lang`](https://docs.phpmyadmin.net/en/latest/config.html#cfg_Lang).

[^world]: Tidigare skapade du först en tom databas `world` och importerade filen i den. Den nuvarande filen innehåller `CREATE DATABASE` och skapar databasen själv. phpMyAdmin kan även importera komprimerade filer, men bara om namnet slutar på till exempel `.sql.zip`. Se 📖 [Setting Up the world Database](https://dev.mysql.com/doc/world-setup/en/) och 📖 [Import and export](https://docs.phpmyadmin.net/en/latest/import_export.html).

[^uuid]: Funktionen `UUID()` skapar ett 36 tecken långt id. Se 📖 [UUID](https://mariadb.com/docs/server/reference/sql-functions/secondary-functions/miscellaneous-functions/uuid) i MariaDB:s dokumentation.

[^fk]: Främmande nycklar med referensintegritet kräver lagringsmotorn InnoDB, som är standard i MariaDB. Se 📖 [Foreign Keys](https://mariadb.com/docs/server/ha-and-performance/optimization-and-tuning/optimization-and-indexes/foreign-keys) i MariaDB:s dokumentation.

[^limit]: Tidigare stod det `LIMIT 0,5` här, vilket ger samma resultat som `LIMIT 5`. Se 📖 [LIMIT](https://mariadb.com/docs/server/reference/sql-statements/data-manipulation/selecting-data/limit) i MariaDB:s dokumentation.
