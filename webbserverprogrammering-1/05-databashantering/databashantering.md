# Databashanterare (DBMS)

En databashanterare hanterar databaser. I kursen kommer vi använda MySql som databashanterare. MySql är en så kallad relationsdatabashanterare (RDBMS).

## Relationsdatabas

Lagrar data i tabellstrukturer. En databas består av en eller flera tabeller.

### Tabell (relation)

- Här lagras själva datan.

- En rad kallas för en post.

- En kolumn kallas för ett fält.

- Varje fält har ett namn, en vald datatyp och storlek.

- Första fältet i tabellen bör vara en så kallad primärnyckel (primary key). Detta skall vara ett unikt värde för varje post. Bra exempel på primärnycklar är personnummer och ISBN-nummer. Vi kommer ofta använda en räknare som primärnyckel. Den skapar automatiskt ett nytt unikt värde för varje post. Alternativt kan man skapa autogenererade unika id:n, s.k. uuid.

- En främmande nyckel (foreign key) används för att koppla ihop en tabell med en annan genom den andra tabellens primärnyckel.

- Ett fält kan tilldelas ett index för att göra sökningar snabbare på det fältet. Med ökat antal index ökar databasen i storlek och kan därmed också bli långsammare. Med andra ord indexera endast det som är nödvändigt.

I tabellen nedan är ***uid*** primärnyckel.

![](../.img/05-databashantering/databashantering-1.png)

***Formatet på samma tabell***.

|              |         |                 |           |
|--------------|---------|-----------------|-----------|
| **Fältnamn** | **Typ** | **Längd/värde** | **Index** |
| uid          | CHAR    | 36              | PRIMARY   |
| firstname    | VARCHAR | 40              |           |
| surname      | VARCHAR | 40              |           |
| username     | VARCHAR | 30              | UNIQUE    |
| password     | VARCHAR | 80              |           |

### Kopplingar (samband) mellan tabeller

Detta sker mellan en primärnyckel i en tabell och en främmande nyckel i en annan tabell. I tabellen ***user*** kan vi se att sista postens **primärnyckel** är markerad. I tabellen ***post*** är två **främmande nycklar** markerad.

![](../.img/05-databashantering/databashantering-2.png)

I tabellen user är uid primärnyckel och i tabellen post är uid en främmande nyckel. Här kan man se kopplingen. Användaren Julia Mak har postat två inlägg i tabellen post.

Denna typ av koppling kallas “en-till-många-samband” eller “1:N samband”. En användare kan kopplas till flera poster, men en post kan endast kopplas till en användare.

Alternativ representation av sambandet mellan tabellerna.

![](../.img/05-databashantering/databashantering-3.png)

## MySQL med phpMyAdmin ![](../.img/05-databashantering/databashantering-4.png)

Detta avsnitt görs sig bäst på film. Jag rekommenderar att titta på mina filmer för att hänga med på alla steg.

\
För att administrera MySQL kommer vi använda det webbaserade verktyget phpMyAdmin.

**XAMPP:** För att öppna phpMyAdmin skriver man localhost i adressfältet och öppnar där via länken ”phpMyAdmin”.

**Docker**: För att öppna phpMyAdmin skriver man localhost**:8080** i adressfältet

Det vi skall kunna är

- Importera färdig databas

- Skapa användare med begränsade rättigheter

- Skapa egen databas med tabeller

- Skapa referensintegritet

### Importera databas till MySQL

1.  Börja med att hämta filen *world database (Zip)* från [<u>http://dev.mysql.com/doc/index-other.html</u>](http://dev.mysql.com/doc/index-other.html). Ligger under "**Example Databases**". Packa upp filen!\
    ![](../.img/05-databashantering/databashantering-5.png)

2.  Klicka på fliken ”Databases” och skapa en tom databas med namnet ”world”.![](../.img/05-databashantering/databashantering-6.png)

3.  I det vänstra fältet syns nu databasen. Klicka på ”world” och därefter öppna fliken ”Import”. Klicka på knappen ”Välj fil” och leta reda på filen *world-db.sql*. Välj "Import" längst ner på sidan.![](../.img/05-databashantering/databashantering-7.png)

Nu är alla tabeller till world importerade.

#### Användare och rättigheter

Skapa användare med rättigheter till databasen *world*. Brukligt är att döpa användaren till samma namn som databasen.

1.  Öppna fliken ”User Accounts” på startsidan och klicka på ”Add user account”.\
    ![](../.img/05-databashantering/databashantering-8.png)

2.  Fyll i formuläret som bilden visar. Gå sedan längst ner på sidan och klicka på ”Go”.\
    ![](../.img/05-databashantering/databashantering-9.png)

3.  Klicka på knappen ”Database”.\
    ![](../.img/05-databashantering/databashantering-10.png)

4.  I det nya formuläret på samma sida fyller du i som bilden visar och klickar på ”Kör”.\
    ![](../.img/05-databashantering/databashantering-11.png)

5.  I nästa ruta markerar du endast det bilden nedan visar. Övrigt lämnas omarkerat! Klicka på ”Kör”.\
    \
    ![](../.img/05-databashantering/databashantering-12.png)

Nu har vi skapat en användare, *world*, som endast har rättigheter till databasen *world*.

Prova att logga ut och logga in som *world*.

#### \

### Skapa en databas med tabeller (egytalk)

1.  För att skapa en ny databas börjar vi som när vi importerade databasen *world*. I rutan ”Kollationering” skall man välja utf-8mb4_swedish_ci. Kollationeringen används för att sortering skall fungera med våra svenska tecken. Exempelvis sorterar Tyskarna på ett annat sätt och med vissa andra tecken.![](../.img/05-databashantering/databashantering-13.png)

2.  Vi skall nu skapa en tabell med namnet *user* med 5 kolumner. Klicka på databasen "egytalk" i listan till vänster. Om du inte har möjlighet att skapa en tabell här klickar man på fliken ”Operationer”.\
    ![](../.img/05-databashantering/databashantering-14.png)

3.  Därefter ska vi skapa strukturen för tabellen.![](../.img/05-databashantering/databashantering-15.png)Om vi nu vill ändra, så går det bra att göra i efterhand.

4.  Vi kan nu lägga till ett par poster. Klicka på fliken "Lägg till". Ange UUID under "Funktion" för **uid** (se bilden nedan). Inget värde skall skrivas in, detta genereras av phpMyAdmin när posten sparas.\
    Lösenordet som skall krypteras, genererar du i VS Code genom att köra:\
    \
    \<?php echo *password_hash("12345", PASSWORD_DEFAULT); ?\>*\
    \
    i PHP. Där 12345 är lösenordet som skall krypteras.![](../.img/05-databashantering/databashantering-16.png)

####

### Referensintegritet

Innan du går igenom detta bör du göra <span class="mark">de två första punkterna i **uppgift 2**</span> i dokumentet med [<u>uppgifter</u>](https://docs.google.com/document/d/1V8nmRAyxMl7BvW224E2-fuWgEmx3au1THICkcPp79lI/edit?usp=sharing). Detta eftersom det krävs två tabeller för att skapa referensintegritet. Lösningen till <span class="mark">tredje punkten i uppgift 2</span> beskrivs nedan.

Referensintegritet gör att databashanterare har koll på kopplingar mellan olika tabeller. För att skapa en sådan koppling (samband) gör vi följande.

1.  Klicka på databasnamnet i högra listan. Klicka sedan på fliken ”Mera” och välj alternativet ”Designer”.

2.  Välj verktyget ”Skapa relation”.\
    ![](../.img/05-databashantering/databashantering-17.png)

3.  Klicka först på primärnyckeln i *user, uid*, och sedan på den främmande nyckeln i *post, uid*.

4.  I rutan nedan väljer du som bilden visar. Detta val gör att alla poster i status raderas om en användare tas bort. Om primärnyckeln uppdateras så uppdateras även den främmande nyckeln.\
    ![](../.img/05-databashantering/databashantering-18.png)

5.  Det bör nu se ut som på bilden nedan, vårt databasschema. Designverktyget i phpMyAdmin är inte det bästa. Ofta syns inte kopplingen direkt. Lämna då designverktyget och gå tillbaka, så uppdateras vyn och linjerna visas.\
    ![](../.img/05-databashantering/databashantering-3.png)

Fördelen med detta är att om vi tar bort en användare från tabellen user så tas även hens poster bort från tabellen post.

## SQL med en tabell

SQL (Structured Query Language) är ett standardiserat [<u>programspråk</u>](https://sv.wikipedia.org/wiki/Programspr%C3%A5k) för att hämta och modifiera data i en [<u>relationsdatabas</u>](https://sv.wikipedia.org/wiki/Relationsdatabas). Vi kommer hantera informationen i vår databas med hjälp av SQL och senare även PHP.

De fyra vanligaste satserna är

- SELECT\
  Filtrerar ut information från en eller flera tabeller. Vanligast!

- INSERT\
  Lägger till en ny post i en tabell

- UPDATE\
  Uppdaterar en eller flera poster i en tabell med ny information.

- DELETE\
  Tar bort en eller flera poster i en tabell.

Eftersom SELECT är den vanligast sql-frågan lägger jag krutet på den. Vi testar olika frågor i phpMyAdmin.

Gå in i databasen world, öppna tabellen city och välj fliken SQL. Skriv in nedanstående uttryck (klistra in en rad i taget) och notera resultaten. Learning by doing!

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>SELECT * FROM city</p>
<p>SELECT * FROM city LIMIT 0,5</p>
<p>SELECT Name, Population FROM city</p>
<p>SELECT Name, Population FROM city ORDER BY Population</p>
<p>SELECT Name, Population FROM city ORDER BY Population DESC</p>
<p>SELECT Name, Population FROM city WHERE Name LIKE 'Stockholm'</p>
<p>SELECT Name, Population FROM city WHERE Name LIKE 'St%'</p>
<p>SELECT Name FROM city WHERE Name LIKE '%city'</p>
<p>SELECT Name, Population FROM city WHERE Population&gt;5000000</p>
<p>SELECT Name, Population FROM city WHERE Population&gt;3000000 AND Population&lt;4000000</p>
<p>SELECT COUNT(*) FROM city WHERE Population&gt;3000000 AND Population&lt;4000000</p>
<p>SELECT COUNT(*) AS Antal FROM city WHERE Population&gt;3000000 AND Population&lt;4000000</p>
<p>SELECT SUM(Population) AS Summa FROM city WHERE CountryCode = 'SWE'</p>
<p>INSERT INTO city (Name ,CountryCode ,District ,Population) VALUES( 'Ängelholm', 'SWE', 'Skåne län', '22532')</p>
<p>UPDATE city SET Population = '22532' WHERE Name = 'Ängelholm'</p>
<p>DELETE FROM city WHERE Name='Ängelholm'</p></td>
</tr>
</tbody>
</table>

##

## \*SQL med flera tabeller

### INNER JOIN

Med *INNER JOIN* kan man “slå ihop” två tabeller till en, om två kolumner i vardera tabell matchar varandra. Här skall primärnyckel i ena tabellen matcha den främmande nyckeln i den andra tabellen.

Vi tittar på exemplet med databasen *egytalk*. Vi slår ihop tabellerna *user* och *post* med fälten *uid*.

Vi måste nu använda tabellnamnet tillsammans med fältnamnet (*tabellnamn.fältnamn*) för att separera tabellerna åt.

**user**\
![](../.img/05-databashantering/databashantering-19.png)

**post**

![](../.img/05-databashantering/databashantering-20.png)

|                                                      |
|------------------------------------------------------|
| SELECT \* FROM user JOIN post ON user.uid = post.uid |

Ger resultatet

![](../.img/05-databashantering/databashantering-21.png)\
\
Lägg märke till att Felix med *uid = 1180012d-57f3-4dc4-…* inte finns med i resultatet. Detta beror på att hans *uid* inte finns med i tabellen post. Därmed finns det ingen koppling.

Vill man endast få ut statusuppdateringar från “Henrik Bygren” sorterade med senaste överst kan man skriva.

|  |
|----|
| SELECT post.post_txt, post.date FROM user JOIN post ON user.uid = post.uid WHERE user.firstname = 'Henrik' AND user.surname = 'Bygren' ORDER By post.date DESC |

Brukligt är att man använder användarens unika id, uid, när man hämtar poster från tabellen på detta sätt- Det kan finnas flera användare med samma namn.

Om vi i databasen ***world*** vill plocka ut alla städer i Sverige kan vi skriva.

|  |
|----|
| SELECT city.Name FROM city JOIN country ON city.CountryCode = country.Code WHERE country.Name = 'Sweden' |

Några fler exempel med JOIN

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><em>-- Hämta alla användare och deras inlägg i databasen egytalk</em><br />
<strong>SELECT</strong> * <strong>FROM</strong> <strong>user</strong> <strong>JOIN</strong> post <strong>ON</strong> user.uid = post.uid;<br />
<br />
<em>-- Hämta statusinlägg från en specifik användare, sorterade med nyaste först</em><br />
<strong>SELECT</strong> post.post_txt, post.date<br />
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

### RIGHT JOIN och LEFT JOIN

I förra exemplet föll Felix bort eftersom hans *uid* inte matchade *uid* i tabellen *post* . Detta är vettigt om vi endast vill publicera statusuppdateringar.

Om vi nu vill ha med alla poster från tabellen *user* även om koppling saknas, kan vi göra detta med LEFT eller RIGHT JOIN. Vilken vi väljer beror på om tabellen *user* ligger till höger eller vänster om JOIN i SQL-satsen. I Detta fall ligger *user* till vänster om JOIN och *status* till höger.

|                                                           |
|-----------------------------------------------------------|
| SELECT \* FROM user LEFT JOIN post ON user.uid = post.uid |

Ger resultatet

![](../.img/05-databashantering/databashantering-22.png)

Där NULL kommer in där post-tabellens fält står för Felix.

##
