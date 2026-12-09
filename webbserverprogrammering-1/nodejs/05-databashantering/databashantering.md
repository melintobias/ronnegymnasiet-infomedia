## Databashanterare (DBMS)

En databashanterare (DBMS, *Database Management System*) hanterar och organiserar databaser. I kursen använder vi **MariaDB** som databashanterare (en öppen och modern vidareutveckling av MySQL). MariaDB är en så kallad relationsdatabashanterare (RDBMS).

## Relationsdatabas

En relationsdatabas lagrar data i tabellstrukturer. En databas består av en eller flera tabeller som kan kopplas samman med varandra.

### Tabell (relation)

- Här lagras själva datan.

- En rad kallas för en **post** (record / row).

- En kolumn kallas för ett **fält** (field / column).

- Varje fält har ett namn, en vald datatyp och en storlek.

- Första fältet i tabellen bör vara en **primärnyckel** (*primary key*). Detta ska vara ett unikt värde för varje post, exempelvis en automatisk räknare (AUTO_INCREMENT) eller ett unikt UUID (CHAR(36)).

- En **främmande nyckel** (*foreign key*) används för att koppla ihop en tabell med en annan genom den andra tabellens primärnyckel.

- Ett fält kan tilldelas ett **index** för att göra sökningar snabbare. Fler index gör dock databasen större och skrivningar långsammare, indexera därför endast fält som ofta används i sökningar och kopplingar.

Exempel med tabellen user där uid är primärnyckel:

![](../../.img/05-databashantering/databashantering-1.png)\
\
Strukturen för tabellen user.

| **Fältnamn** | **Typ** | **Längd/värde** | **Index** |
|--------------|---------|-----------------|-----------|
| uid          | CHAR    | 36              | PRIMARY   |
| firstname    | VARCHAR | 40              |           |
| surname      | VARCHAR | 40              |           |
| username     | VARCHAR | 30              | UNIQUE    |
| password     | VARCHAR | 80              |           |

### 

### Kopplingar (samband) mellan tabeller

Kopplingar sker mellan en primärnyckel i en tabell och en främmande nyckel i en annan tabell. I tabellen user är uid primärnyckel och i tabellen post är uid en främmande nyckel.

Denna typ av koppling kallas **en-till-många-samband** (**1:N**): en användare kan posta många inlägg, men varje inlägg tillhör endast en användare.

![](../../.img/05-databashantering/databashantering-2.png)\
-----------------------------------------------------------

## MariaDB med phpMyAdmin i Docker

I vår projektmall (docker-node-mysql-basic) körs MariaDB i containern mariadb och det webbaserade administrationsverktyget **phpMyAdmin** i containern pma.

- Starta miljön med docker compose up -d i projektmappen.

- Öppna phpMyAdmin i webbläsaren på adressen http://localhost:8080 (standardanvändare: root, lösenord: 12345 enligt .env).

- Databasfilerna lagras lokalt i mappen ./db i ditt projekt, vilket gör att dina databaser följer med om du packar ihop projektmappen.

Det vi ska kunna i phpMyAdmin är:

- Importera en färdig databas (world).

- Skapa databasanvändare med begränsade rättigheter.

- Skapa en egen databas (egytalk) med tabeller och datatyper.

- Skapa referensintegritet (Foreign Key-relationer) mellan tabeller.

### Importera databasen world

1.  Börja med att hämta filen world database (Zip) från [<u>http://dev.mysql.com/doc/index-other.html</u>](http://dev.mysql.com/doc/index-other.html). Ligger under "Example Databases.\
    ![](../../.img/05-databashantering/databashantering-3.png)

2.  Packa upp world.sql.

3.  Öppna phpMyAdmin (http://localhost:8080), klicka på fliken **Databaser** (Databases) och skapa en ny databas med namnet world.

4.  Klicka på databasen world i vänstermenyn och öppna fliken **Importera** (Import).

5.  Välj filen world.sql och klicka på **Importera** längst ner på sidan.

### Användare och rättigheter

Av säkerhetsskäl bör en applikation inte ansluta som root i produktion. Skapa en begränsad användare (t.ex. world) med rättigheter enbart till databasen world:

1.  Gå till startsidan i phpMyAdmin, öppna fliken **Användarkonton** (User Accounts) och klicka på **Lägg till användarkonto**.\
    ![](../../.img/05-databashantering/databashantering-4.png)

2.  Ange användarnamn (world), värdnamn (% så att Node.js-containern node-server kan ansluta) samt ett lösenord, och klicka på **Kör**.\
    ![](../../.img/05-databashantering/databashantering-5.png)

3.  Gå in på användarens inställningar under fliken **Databas**\
    ![](../../.img/05-databashantering/databashantering-6.png)

4.  Välj databasen world\
    ![](../../.img/05-databashantering/databashantering-7.png)

5.  Tilldela endast de rättigheter användaren behöver (t.ex. SELECT, INSERT, UPDATE, DELETE). Klicka på kör!\
    ![](../../.img/05-databashantering/databashantering-8.png)

### Skapa en egen databas med tabeller (egytalk)

1.  Skapa en ny databas med namnet egytalk och välj kollationering utf8mb4_swedish_ci så att sortering av svenska tecken (å, ä, ö) fungerar korrekt.\
    ![](../../.img/05-databashantering/databashantering-9.png)

2.  Skapa tabellen user med 5 kolumner (uid, firstname, surname, username, password) enligt tabellspecifikationen.\
    ![](../../.img/05-databashantering/databashantering-10.png)\
    ![](../../.img/05-databashantering/databashantering-11.png)

3.  Lägg till några testanvändare under fliken **Lägg till** (Insert). Välj funktionen UUID() för fältet uid så genereras ett unikt ID automatiskt.

4.  För att skapa ett hashat lösenord till kolumnen password kör du ett kort kommando i terminalen med Node.js och bcrypt:

<table style="width:93%;">
<colgroup>
<col style="width: 93%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><em># Kör i terminalen i mappen www/ (eller inne i node-server-containern):</em><br />
node -e "import('bcrypt').then(async ({default: b}) =&gt; console.log(await b.hash('12345', 10)))"</td>
</tr>
</tbody>
</table>

### Referensintegritet

Referensintegritet gör att databashanteraren övervakar kopplingarna mellan tabeller så att inga inlägg saknar giltig ägare:

1.  Klicka på databasen egytalk i vänstermenyn, öppna fliken **Mer** (More) och välj **Designer**.

2.  Välj verktyget **Skapa relation** (Create relationship).\
    ![](../../.img/05-databashantering/databashantering-12.png)

3.  Klicka först på primärnyckeln uid i tabellen user, och därefter på den främmande nyckeln uid i tabellen post.

4.  Välj CASCADE för ON DELETE och ON UPDATE. Om en användare tas bort raderas då även användarens inlägg automatiskt.\
    ![](../../.img/05-databashantering/databashantering-13.png)

5.  Nu bör det se ut som bilden nedan visar\
    ![](../../.img/05-databashantering/databashantering-14.png)

## SQL med en tabell

SQL (*Structured Query Language*) är ett standardiserat språk för att hämta och modifiera data i en relationsdatabas. I nästa moment (Moment 6) kommer vi att köra dessa SQL-frågor från Node.js med paketet mysql2/promise, men först övar vi direkt under SQL-fliken i phpMyAdmin.

- SELECT, Hämtar och filtrerar data från en eller flera tabeller.

- INSERT, Lägger till en ny post i en tabell.

- UPDATE, Uppdaterar befintliga poster i en tabell.

- DELETE, Tar bort poster ur en tabell.

Öppna databasen world i phpMyAdmin, välj fliken **SQL** och testa uttrycken nedan ett i taget:

<table style="width:98%;">
<colgroup>
<col style="width: 98%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><strong>SELECT</strong> * <strong>FROM</strong> city;<br />
<strong>SELECT</strong> * <strong>FROM</strong> city <strong>LIMIT</strong> 0, 5;<br />
<strong>SELECT</strong> <strong>Name</strong>, Population <strong>FROM</strong> city;<br />
<strong>SELECT</strong> <strong>Name</strong>, Population <strong>FROM</strong> city <strong>ORDER</strong> <strong>BY</strong> Population;<br />
<strong>SELECT</strong> <strong>Name</strong>, Population <strong>FROM</strong> city <strong>ORDER</strong> <strong>BY</strong> Population <strong>DESC</strong>;<br />
<strong>SELECT</strong> <strong>Name</strong>, Population <strong>FROM</strong> city <strong>WHERE</strong> <strong>Name</strong> <strong>LIKE</strong> 'Stockholm';<br />
<strong>SELECT</strong> <strong>Name</strong>, Population <strong>FROM</strong> city <strong>WHERE</strong> <strong>Name</strong> <strong>LIKE</strong> 'St%';<br />
<strong>SELECT</strong> <strong>Name</strong> <strong>FROM</strong> city <strong>WHERE</strong> <strong>Name</strong> <strong>LIKE</strong> '%city';<br />
<strong>SELECT</strong> <strong>Name</strong>, Population <strong>FROM</strong> city <strong>WHERE</strong> Population &gt; 5000000;<br />
<strong>SELECT</strong> <strong>Name</strong>, Population <strong>FROM</strong> city <strong>WHERE</strong> Population &gt; 3000000 <strong>AND</strong> Population &lt; 4000000;<br />
<strong>SELECT</strong> <strong>COUNT</strong>(*) <strong>FROM</strong> city <strong>WHERE</strong> Population &gt; 3000000 <strong>AND</strong> Population &lt; 4000000;<br />
<strong>SELECT</strong> <strong>COUNT</strong>(*) <strong>AS</strong> Antal <strong>FROM</strong> city <strong>WHERE</strong> Population &gt; 3000000 <strong>AND</strong> Population &lt; 4000000;<br />
<strong>SELECT</strong> <strong>SUM</strong>(Population) <strong>AS</strong> Summa <strong>FROM</strong> city <strong>WHERE</strong> CountryCode = 'SWE';<br />
<strong>INSERT</strong> <strong>INTO</strong> city (<strong>Name</strong>, CountryCode, District, Population) <strong>VALUES</strong> ('Ängelholm', 'SWE', 'Skåne län', 22532);<br />
<strong>UPDATE</strong> city <strong>SET</strong> Population = 28500 <strong>WHERE</strong> <strong>Name</strong> = 'Ängelholm';<br />
<strong>DELETE</strong> <strong>FROM</strong> city <strong>WHERE</strong> <strong>Name</strong> = 'Ängelholm';</td>
</tr>
</tbody>
</table>

\
-

## \*SQL med flera tabeller (JOIN)

### INNER JOIN

Med INNER JOIN (eller enbart JOIN) slår vi ihop rader från två tabeller där primärnyckeln i den ena tabellen matchar den främmande nyckeln i den andra. När två tabeller kombineras skriver vi tabellnamn.fältnamn för att undvika krockar.

Vi tittar på exemplet med databasen *egytalk* och slår ihop tabellerna ***user*** och ***post*** med fälten ***uid***.

Vi måste nu använda tabellnamnet tillsammans med fältnamnet (*tabellnamn.fältnamn*) för att separera tabellerna åt.

**user**\
![](../../.img/05-databashantering/databashantering-15.png)

**post**

![](../../.img/05-databashantering/databashantering-16.png)

|                                                      |
|------------------------------------------------------|
| SELECT \* FROM user JOIN post ON user.uid = post.uid |

Ger resultatet

![](../../.img/05-databashantering/databashantering-17.png)\
\
Lägg märke till att Felix med *uid = 1180012d-57f3-4dc4-…* inte finns med i resultatet. Detta beror på att hans *uid* inte finns med i tabellen post. Därmed finns det ingen koppling.

Några fler exempel med JOIN

<table style="width:98%;">
<colgroup>
<col style="width: 98%" />
</colgroup>
<tbody>
<tr>
<td><p><em>-- Hämta alla användare och deras inlägg i databasen egytalk</em><br />
<strong>SELECT</strong> * <strong>FROM</strong> <strong>user</strong> <strong>JOIN</strong> post <strong>ON</strong> user.uid = post.uid;<br />
<br />
<em>-- Hämta statusinlägg från en specifik användare, sorterade med nyaste först</em><br />
<strong>SELECT</strong> post.post_txt, post.date, user.firstname, user.surname<br />
<strong>FROM</strong> <strong>user</strong><br />
<strong>JOIN</strong> post <strong>ON</strong> user.uid = post.uid<br />
<strong>WHERE</strong> user.firstname = 'Henrik' <strong>AND</strong> user.surname = 'Bygren'<br />
<strong>ORDER</strong> <strong>BY</strong> post.date <strong>DESC</strong>;</p>
<p><em>-- Hämta kommentarer till ett specifikt statusinlägg me pid = 2</em><br />
<strong>SELECT</strong> comment.comment_txt, comment.date, user.firstname, user.surname<br />
<strong>FROM</strong> <strong>comment</strong><br />
<strong>JOIN</strong> <strong>user</strong> <strong>ON</strong> user.uid = comment.uid<br />
<strong>WHERE</strong> comment.pid = 2<br />
<strong>ORDER</strong> <strong>BY</strong> comment.date <strong>DESC</strong>;<br />
<br />
<em>-- Hämta alla städer i Sverige från databasen world</em><br />
<strong>SELECT</strong> city.Name<br />
<strong>FROM</strong> city<br />
<strong>JOIN</strong> country <strong>ON</strong> city.CountryCode = country.Code<br />
<strong>WHERE</strong> country.Name = 'Sweden';</p></td>
</tr>
</tbody>
</table>

### LEFT JOIN och RIGHT JOIN

Vid en vanlig INNER JOIN kommer användare som ännu inte har skrivit något inlägg inte med i resultatet. Vill vi få med **alla** användare från vänstertabellen (user), även om de saknar matchande rader i post, använder vi LEFT JOIN:

|  |
|:---|
| **SELECT** \* **FROM** **user** **LEFT** **JOIN** post **ON** user.uid = post.uid; |

För användare utan inlägg fylls kolumnerna från post i med värdet NULL.
