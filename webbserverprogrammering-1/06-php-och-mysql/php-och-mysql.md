# Introduktion till detta moment

Jag kommer visa ett antal mycket avskalade exempel. Detta för att fokusera på de som är viktigt i detta moment. Du får själv lägga till nödvändig html-kod till de olika exemplen.

När du sedan skall implementera detta på en webbplats, krävs en hel del strukturering. Se till att dela upp funktioner i olika filer.

Jag kommer använda PDO för att ansluta till MySQL. PDO är ett gränssnitt för php att kommunicera med databaser. Fördelarna med PDO (finns andra alternativ) är att man per automatik skyddas mot SQL-injektioner. Man kan även ansluta till andra databaser än MySQL utan att behövs skriva om koden.

Vi kommer

- via formulär skapa ny användare som sparas i databasen.

- spara poster och kommentarer

- visa poster och kommentarer

# Kommunikation mellan PHP och MySQL

## Kontakta databasen

Först skapar vi en fil som kommer användas i de flesta exemplen. Den sköter inloggningen till databasservern och databasen *world*. Denna fil kommer att inkluderas (include) i nästkommande exempel.

**db.inc.php**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td>&lt;?php<br />
// Definierar konstanter med användarinformation.<br />
define ('DB_USER', 'world');<br />
define ('DB_PASSWORD', '12345');<br />
define ('DB_HOST', 'mariadb'); // 'Om docker annars 'localhost'<br />
define ('DB_NAME', 'world');<br />
<br />
// Skapar en anslutning till MySql och databasen world<br />
$dsn = 'mysql:host=' . DB_HOST . ';dbname=' . DB_NAME . ';charset=utf8';<br />
$db = new PDO($dsn, DB_USER, DB_PASSWORD);<br />
?&gt;</td>
</tr>
</tbody>
</table>

Tänk på att användarnamn och lösen, skall vara densamma som du angav när du skapade en användare till *world*, i förra uppgiften.

Om du använder **docker** skall **localhost** ändras tilll **mariadb**.

Använd aldrig root vid anslutningar med PHP. Om någon kommer åt användarnamn och lösenord, som står i klartext ovan, blir skadan begränsad när du skapat en användare med begränsade rättigheter.

Filen ***db.inc.php*** sparas i underkatalogen ***inc***.

## Hämta data från en databas m.h.a. PHP

Exemplet hämtar alla länder som börjar med bokstaven S och ligger i Europa. Städerna sorteras efter namn. I exemplet visas endast ländernas namn och antalet invånare.

Som jag nämnt tidigare visas inte någon tillhörande html-kod.

**getCountries.php**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td>&lt;?php<br />
include_once('inc/db.inc.php');<br />
/* Bygger upp sql frågan */<br />
$sqlkod = "SELECT Name, Population FROM country WHERE Name LIKE 'S%' AND Continent = 'Europe'<br />
ORDER BY Name";<br />
<br />
/* Kör frågan mot databasen world och tabellen country */<br />
$stmt = $db-&gt;prepare($sqlkod);<br />
$stmt-&gt;execute();<br />
<br />
/* Anger teckenkodningen för webbläsaren */<br />
header('Content-Type: text/html; charset=utf-8');<br />
<br />
/* skriver ut resultatet på webbsidan. */<br />
while($row = $stmt-&gt;fetch(PDO::FETCH_ASSOC)){<br />
echo "&lt;strong&gt;Land: &lt;/strong&gt;".$row['Name'];<br />
echo " &lt;strong&gt;Antal invånare: &lt;/strong&gt;".$row['Population'];<br />
echo "&lt;br /&gt;&lt;hr /&gt;";<br />
}<br />
?&gt;</td>
</tr>
</tbody>
</table>

**För att skapa kontakt med databasen inkluderas *db.inc.php* som ligger i katalogen *inc*.**

|                                 |
|---------------------------------|
| include_once('inc/db.inc.php'); |

**Bygg upp en fråga som sparas i *\$sqlkod*.**

|  |
|----|
| \$sqlkod = "SELECT Name, Population FROM country WHERE Name LIKE 'S%' AND Continent = 'Europe' |

**Förbered frågan och kör den mot MySQL.**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td>$stmt = $db-&gt;prepare($sqlkod);<br />
$stmt-&gt;execute();</td>
</tr>
</tbody>
</table>

**Presentera resultatet.**

While-loopen exekveras så länge “rader” med data finns i ”tabellen”, som lagras i fältet *\$row*. I *\$row\['Namn'\]* ligger innehållet från fältet Namn. På samma sätt fungerar *\$row\['Population'\]*.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td>while($row = $stmt-&gt;fetch(PDO::FETCH_ASSOC)){<br />
echo "&lt;strong&gt;Land: &lt;/strong&gt;".$row['Name'];<br />
echo " &lt;strong&gt;Antal invånare: &lt;/strong&gt;".$row['Population'];<br />
echo "&lt;br /&gt;&lt;hr /&gt;";<br />
}</td>
</tr>
</tbody>
</table>

Ett alternativt sätt att presentera resultatet är att använda en foreach-loop istället. För att göra detta byter du ut while-loopen oven mot koden nedan.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>$result = $stmt-&gt;fetchAll(PDO::<em>FETCH_ASSOC</em>);</strong></p>
<p><strong>foreach</strong>( $result <strong>as</strong> $row ){<br />
echo "&lt;strong&gt;Land: &lt;/strong&gt;".$row['Name'];<br />
echo " &lt;strong&gt;Antal invånare: &lt;/strong&gt;".$row['Population'];<br />
echo "&lt;br /&gt;&lt;hr /&gt;";<br />
}</p></td>
</tr>
</tbody>
</table>

Detta sätt är att föredra. Jag kommer använda bägge sätten för att ni skall förstå bägge metoderna.

\
Söka i databasen
-----------------

För att göra detta kommer vi skapa ett formulär där användaren kan skriva in ett sökord. Formuläret kommer anropa en sida som sedan söker efter sökordet i databasen. Den sidan kommer vara mycket lik filen *showCountries.php* i förra avsnittet. Därför kommer jag använda samma namn.

**showForm.html**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td>&lt;!DOCTYPE html&gt;<br />
&lt;html lang = 'sv'&gt;<br />
&lt;head&gt;<br />
&lt;meta charset="UTF-8"&gt;<br />
&lt;title&gt;Sök länder&lt;/title&gt;<br />
&lt;/head&gt;<br />
&lt;body&gt;<br />
<br />
&lt;form method="post" action="showCountries.php"&gt;<br />
&lt;label&gt;Land: &lt;/label&gt;<br />
&lt;input type="text" name="country" size="20"&gt;<br />
<br />
&lt;input type="submit" value="Submit" name="Sök"&gt;<br />
&lt;/form&gt;<br />
<br />
&lt;/body&gt;<br />
&lt;/html&gt;</td>
</tr>
</tbody>
</table>

**showCountries.php**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td>&lt;?php<br />
include_once('inc/db.inc.php');<br />
<br />
if(isset($_POST['country'])){<br />
$country = filter_input(INPUT_POST, 'country',FILTER_SANITIZE_SPECIAL_CHARS);<br />
<br />
/**Kör frågan mot databasen world och tabellen country.<br />
* ? ERSÄTTS I RADEN UNDER MED EN PARAMETER<br />
*/<br />
$stmt= $db-&gt;prepare("SELECT Name, Population FROM country WHERE Name LIKE ? ORDER BY Name");<br />
$stmt-&gt;bindValue(1, "$country%", PDO::PARAM_STR);<br />
$stmt-&gt;execute();<br />
<br />
/* Anger teckenkodningen för webbläsaren */<br />
header('Content-Type: text/html; charset=utf-8');<br />
<br />
/* skriver ut resultatet på webbsidan. */<br />
while($row = $stmt-&gt;fetch(PDO::FETCH_ASSOC)){<br />
echo "&lt;strong&gt;Land: &lt;/strong&gt;".$row['Name'];<br />
echo " &lt;strong&gt;Antal invånare: &lt;/strong&gt;".$row['Population'];<br />
echo "&lt;br /&gt;&lt;hr /&gt;";<br />
}<br />
}<br />
?&gt;</td>
</tr>
</tbody>
</table>

Vi tittar på de 2 rader som skiljer sig åt från förra exemplet.

- Här hittar vi ett ?-tecken i sql-uttrycket. Detta kommer “ersättas” med innehållet i variabeln *\$country* (följt av ett %-tecken) som som i sin tur får sitt värde från *\$\_POST\['country'\]*.

|  |
|----|
| \$stmt= \$db-\>prepare("SELECT Name, Population FROM country WHERE Name LIKE ? ORDER BY Name"); |

- Denna rad “kopplar” "\$country%" till ?-tecknet i sql-uttrycket.

- 1:an betyder att det är det första ?-tecknet som skall ersättas. Kan finnas flera!\
  PDO::PARAM_STR anger att uttrycket är en sträng. Kan utelämnas eftersom det är default. Om man däremot skickat ett tal hade det varit nödvändigt att ange rätt typ.

|                                                      |
|------------------------------------------------------|
| \$stmt-\>bindValue(1, "\$country%", PDO::PARAM_STR); |

Ett bättre och tydligare sätt att skriva dessa rader är att i stället för ?-tecknet använda sig av parametrar.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td>$stmt= $db-&gt;prepare("SELECT Name, Population FROM country WHERE Name LIKE :country ORDER BY Name");<br />
<br />
$stmt-&gt;bindValue(":country", "$country%", PDO::PARAM_STR);</td>
</tr>
</tbody>
</table>

Detta kallas för **prepared statments**. ?-tecknet eller parametern, *“:country”* fungerar som en platshållare i sql-uttrycket. Fördelen med denna metod som PDO använder är att man förhindrar **sql-injektioner**, vilket tas upp i filmen.

En bra interaktiv sida som visar hur SQL-injektioner fungerar: [<u>https://sv.wikipedia.org/wiki/SQL-injektion</u>](https://sv.wikipedia.org/wiki/SQL-injektion)

## Lägg till data i en tabell med PHP ![](../.img/06-php-och-mysql/php-och-mysql-1.png)

**Tänk på att säkerheten är avskalad för att vi skall kunna fokusera på uppgiften.**

Vi kommer nu byta till databasen vi skapade i momentet om databashantering, ***egytalk***.

Skapa en ny katalog/projekt för detta samt skapa filen *db.inc.php* i en underkatalog som heter *inc.* Ange korrekt information för att ansluta till databasen.

Jag visar hur man kan lägga till en ny användare i tabellen *users*. Först behövs ett formulär, där data om en ny användare kan skrivas in. Därefter skapar vi php-kod för att lägga in formulärdatan i tabellen *user*.

#### Inmatningsformuläret

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td>&lt;!DOCTYPE html&gt;<br />
&lt;html lang = 'sv'&gt;<br />
&lt;head&gt;<br />
&lt;meta charset="utf-8"&gt;<br />
&lt;title&gt;Lägg till användare&lt;/title&gt;<br />
&lt;/head&gt;<br />
&lt;body&gt;<br />
&lt;form method="post" action="addUser.php"&gt;<br />
&lt;label&gt;Förnamn:&lt;/label&gt; &lt;input type="text" name="firstName" size="20"&gt;&lt;br&gt;<br />
&lt;label&gt;Efternamn:&lt;/label&gt; &lt;input type="text" name="surName" size="20"&gt;&lt;br&gt;<br />
&lt;label&gt;Användarnamn:&lt;/label&gt; &lt;input type="text" name="userName" size="20"&gt;&lt;br&gt;<br />
&lt;label&gt;Lösenord:&lt;/label&gt; &lt;input type="password" name="pwd" size="20"&gt;&lt;br&gt;<br />
<br />
&lt;input type="submit" value="Submit" name="Sök"/&gt;<br />
&lt;/form&gt;<br />
&lt;/body&gt;<br />
&lt;/html&gt;</td>
</tr>
</tbody>
</table>

#### Lägg till användare, addUser.php

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;?php<br />
if(isset($_POST['firstName'],$_POST['surName'],$_POST['userName'],$_POST['pwd'])){<br />
include_once('inc/db.inc.php');<br />
<br />
$fname = filter_input(INPUT_POST, 'firstName', FILTER_SANITIZE_SPECIAL_CHARS);<br />
$sname = filter_input(INPUT_POST, 'surName', FILTER_SANITIZE_SPECIAL_CHARS);<br />
$user = filter_input(INPUT_POST, 'userName', FILTER_SANITIZE_SPECIAL_CHARS);<br />
$pwd = password_hash($_POST['pwd'], PASSWORD_DEFAULT);<br />
<br />
/* Bygger upp sql frågan */<br />
$stmt= $db-&gt;prepare("INSERT INTO user(uid, firstname, surname, username, password) VALUES(UUID(), :fn, :sn,:user,:pwd)");<br />
<br />
$stmt-&gt;bindValue(":fn", $fname);<br />
$stmt-&gt;bindValue(":sn", $sname);<br />
$stmt-&gt;bindValue(":user", $user);<br />
$stmt-&gt;bindValue(":pwd", $pwd);<br />
<br />
// Om INSERT gick bra! Om man användarnamn är upptaget fungerar inte insert<br />
try{</p>
<p>$stmt-&gt;execute();<br />
header('Location: addUserForm.html'); // Borde visa att allt gick bra!<br />
}catch(Exception $e){<br />
header('Content-Type: text/html; charset=utf-8');<br />
echo "&lt;p&gt;Kunde inte lägga till användaren. Kontrollera användarnamnet&lt;/p&gt;";<br />
echo "&lt;a href = 'addUserForm.html'&gt;Försök igen&lt;/a&gt;";<br />
}<br />
}<br />
?&gt;</p></td>
</tr>
</tbody>
</table>

# Inloggning av användare i MariaDB ![](../.img/06-php-och-mysql/php-och-mysql-1.png)

Vi börjar med att skapa en enkel index-sida som kan visa två olika innehåll beroende på om man är inloggad eller inte.

**index.php**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>&lt;?php session_start(); ?&gt;</p>
<p>&lt;!DOCTYPE html&gt;</p>
<p>&lt;html lang="sv"&gt;</p>
<p>&lt;head&gt;</p>
<p>&lt;meta charset="utf-8" &gt;</p>
<p>&lt;title&gt;EGY Talk&lt;/title&gt;</p>
<p>&lt;/head&gt;</p>
<p>&lt;body&gt;</p>
<p>&lt;?php</p>
<p>if(isset($_SESSION['uid'])){</p>
<p>include 'private.php';</p>
<p>}else{</p>
<p>include 'public.php';</p>
<p>}</p>
<p>?&gt;</p>
<p>&lt;/body&gt;</p>
<p>&lt;/html&gt;</p></td>
</tr>
</tbody>
</table>

**public.php**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>&lt;h1&gt; Här skrivs kod som alla kan se&lt;/h1&gt;</p>
<p>&lt;p&gt;Offentligt!!&lt;/p&gt;</p>
<p>&lt;a href="loggIn.php"&gt;Logga in&lt;/a&gt;</p></td>
</tr>
</tbody>
</table>

Denna fil (den publika) har en länk till inloggningen.

**loggIn.php**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>&lt;?php</p>
<p>session_start();</p>
<p>if(isset($_POST['password'], $_POST['user'])){</p>
<p>include_once 'inc/db.inc.php';</p>
<p>$user = filter_input(INPUT_POST, 'user', FILTER_UNSAFE_RAW);</p>
<p>$pwd = $_POST['password'];</p>
<p>/* Bygger upp sql frågan */</p>
<p>$stmt= $db-&gt;prepare("SELECT * FROM user WHERE username = :user");</p>
<p>$stmt-&gt;bindValue(":user", $user);</p>
<p>$stmt-&gt;execute();</p>
<p>/** Kontroll att resultat finns */</p>
<p>if($stmt-&gt;rowCount() == 1){</p>
<p>// Hämtar användaren, kan endast kunna vara 1 person</p>
<p>$user = $stmt-&gt;fetch(PDO::FETCH_ASSOC);</p>
<p>// Kontrollerar lösenordet, och allt ok.</p>
<p>if(password_verify($pwd, $user['password'])){</p>
<p>session_regenerate_id(true);</p>
<p>$_SESSION['uid'] = $user['uid'];</p>
<p>$_SESSION['username'] = $user['username'];</p>
<p>$_SESSION['name'] = $user['surname']." ".$user['firstname'];</p>
<p>header("Location: index.php");</p>
<p>exit();</p>
<p>}</p>
<p>}</p>
<p>}</p>
<p>?&gt;</p>
<p>&lt;!DOCTYPE html&gt;</p>
<p>&lt;html lang="sv"&gt;</p>
<p>&lt;head&gt;</p>
<p>&lt;meta charset="utf-8" &gt;</p>
<p>&lt;title&gt;Sessioner&lt;/title&gt;</p>
<p>&lt;/head&gt;</p>
<p>&lt;body&gt;</p>
<p>&lt;form method="post" &gt;</p>
<p>Username: &lt;input type="text" name="user" size="20" /&gt;&lt;br /&gt;</p>
<p>Password: &lt;input type="password" name="password" size="20" /&gt;&lt;br /&gt;</p>
<p>&lt;input type="submit" value="Logga in" name="login"/&gt;</p>
<p>&lt;/form&gt;</p>
<p>&lt;/body&gt;</p>
<p>&lt;/html&gt;</p></td>
</tr>
</tbody>
</table>

Här ligger formuläret på samma sida som php-koden för att logga in. Här bör man egentligen separera php-koden från formuläret. Om inloggningen lyckas skapas fyra sessionsvariabler med användarinformation, därefter omdirigeras man till index.php. Om inloggningen misslyckas visas formuläret åter.\
\
**private.php**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td>&lt;?php<br />
include 'include/db.inc.php';<br />
echo "&lt;p&gt;user: " . $_SESSION['name'] . "&lt;/p&gt;";<br />
echo "&lt;p&gt;username: " . $_SESSION['username'] . "&lt;/p&gt;";<br />
echo "&lt;p&gt;user-id: " . $_SESSION['uid'] . "&lt;/p&gt;";<br />
<br />
$sqlkod = "SELECT post.*, user.firstname, user.surname, user.username FROM post NATURAL JOIN user WHERE post.uid = :uid ORDER BY post.date DESC LIMIT 0,30";<br />
<br />
$stmt = $db-&gt;prepare($sqlkod);<br />
$stmt-&gt;bindValue(":uid",$_SESSION['uid']);<br />
$stmt-&gt;execute();<br />
<br />
while($row = $stmt-&gt;fetch(PDO::FETCH_ASSOC)){<br />
echo "&lt;article&gt;";<br />
echo "&lt;p&gt;&lt;strong&gt;".$row['firstname'] . " " .$row['surname'] . "&lt;/strong&gt;&lt;/p&gt;";<br />
echo "&lt;p&gt;" . $row['post_txt'] . "&lt;/p&gt;";<br />
echo "&lt;p class='time'&gt;&lt;time&gt;" . $row['date'] . "&lt;time&gt;&lt;/p&gt;";<br />
<br />
/**<br />
* Hämta kommentarer till detta pid från egytalk<br />
*/<br />
<br />
echo "&lt;section&gt;";<br />
/**<br />
* Kommentarer skall visas här<br />
* Varje kommentar skall inneslutas i ett article-element<br />
*/<br />
echo "&lt;/section&gt;";<br />
echo "&lt;/article&gt;";<br />
<br />
include 'inc/commentForm.php';<br />
}<br />
?&gt;</td>
</tr>
</tbody>
</table>

Först visas innehållet i alla sessionsvariabler. Därefter publiceras alla inlägg gjorda av den inloggade användaren.

Svårigheten blir att visa tillhörande kommentarer. För varje nytt inlägg får vi söka efter tillhörande kommentarer. Se filmen för genomgång av hur koden fungerar.

Efter varje inlägg inkluderas ett formulär där man kan skriva in kommentarer till inlägget. *commentForm.php* ligger i underkatalogen *inc*.

**commentForm.php**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td>&lt;form action="inc/addComment.php" method="post"&gt;<br />
&lt;textarea placeholder="Skriv något här..." cols="35" rows="2" name="comment"&gt;&lt;/textarea&gt;<br />
&lt;input type="hidden" name="pid" value="&lt;?php echo $row['pid'] ?&gt;"&gt;<br />
&lt;input type="submit" value="Kommentera"&gt;<br />
&lt;br&gt;<br />
&lt;/form&gt;</td>
</tr>
</tbody>
</table>

Lägg märke till det gömda fältet “pid” som får värdet \$row\['pid'\]. På detta sätt kan vi skicka med vilket inlägg som skall kommenteras.

Formuläret anropar a*ddComment.php* i katalogen *inc*.

**addComment.php**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;?php<br />
session_start();<br />
<br />
if(isset($_POST['comment'], $_POST['pid'])){<br />
include 'db.inc.php';<br />
<br />
$pid = filter_input(INPUT_POST, 'pid', FILTER_SANITIZE_NUMBER_INT);<br />
$comment = filter_input(INPUT_POST, 'comment', FILTER_SANITIZE_SPECIAL_CHARS);<br />
<br />
<br />
$stmt= $db-&gt;prepare("INSERT INTO comment(pid, uid, comment_txt, date)<br />
VALUES(:pid, :uid, :com, :date)");<br />
<br />
$stmt-&gt;bindValue(":pid", $pid);</p>
<p>$stmt-&gt;bindValue(":uid", $_SESSION['uid']);<br />
$stmt-&gt;bindValue(":com", $comment);<br />
$stmt-&gt;bindValue(":date", date("Y-m-d h:i:s"));<br />
<br />
$stmt-&gt;execute();<br />
}<br />
<br />
/** Dirigerar om till index.php */<br />
header('Location: ../index.php');<br />
?&gt;</p></td>
</tr>
</tbody>
</table>

# REST API ⬈

*Rest API kännetecknas bl.a. av att kommunikationen mellan program sker med webbens protokoll, dvs med http-anrop. API är enkelt att testa direkt i webbläsaren då det bara är att skriva in anropet i adressfältet. Ibland används nycklar för att förhindra otillåten användning.*

*Våra API:n kommer att leverera resultat i [<u>json-formatet</u>](https://www.w3schools.com/whatis/whatis_json.asp). Senare är detta tänkt att kunna kopplas till kursen Webbutveckling 2.*

## API en separation mellan back-end och front-end

Tanken med API:er är att helt separera frontend från backen. Framöver, i webbutveckling 2, kommer våra webb-sidor enbart vara sidor skrivna med html, css och javascript. Alla data hämtas och renderas med JavaScript eller med något ramverk (SvelteKit) i stället för PHP.

PHP kommer enbart att leverera rådata till front-end via s.k. API:er och då i json-formatet. Framöver blir det ganska "torrt" då vi enbart kommer att "spotta" ut rådata.

![](../.img/06-php-och-mysql/php-och-mysql-2.png)

### Exempel på API:n

#### Konvertera till API

Enklast att visa hur det fungerar är genom ett enkelt exempel. Koden nedan (db.inc.php är inte med av utrymmesskäl) visar hur vi skapar en sida som renderar alla länder från databasen world.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td>&lt;?php<br />
include_once('../inc/db.inc.php');<br />
/* Bygger upp sql frågan */<br />
$sqlkod = "SELECT * FROM country ORDER BY Name";<br />
<br />
/* Kör frågan mot databasen world och tabellen country */<br />
$stmt = $db-&gt;prepare($sqlkod);<br />
$stmt-&gt;execute();<br />
<br />
/* Anger teckenkodningen för webbläsaren */<br />
header('Content-Type: text/html; charset=utf-8');<br />
<br />
/* skriver ut resultatet på webbsidan. */<br />
while($row = $stmt-&gt;fetch(PDO::FETCH_ASSOC)){<br />
echo "&lt;strong&gt;Land: &lt;/strong&gt;".$row['Name'];<br />
echo " &lt;strong&gt;Antal invånare: &lt;/strong&gt;".$row['Population'];<br />
echo "&lt;br /&gt;&lt;hr /&gt;";<br />
}<br />
?&gt;</td>
</tr>
</tbody>
</table>

Om vi skall göra om detta till ett API skall endast rådata spottas ut i json-formatet. Endast det grönmarkerade i koden ovan skall bytas ut mot det som visas i koden nedan. Markerad med gul färg.

Exemplet är placerat i ***www/public/api/countries.php*** och ***db.inc.php*** ligger i ***/www/inc***.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;?php</p>
<p>include_once('../../inc/db.inc.php');</p>
<p>/* Bygger upp sql frågan */</p>
<p>$sqlkod = "SELECT * FROM country ORDER BY Name";</p>
<p>/* Kör frågan mot databasen world och tabellen country */</p>
<p>$stmt = $db-&gt;prepare($sqlkod);</p>
<p>$stmt-&gt;execute();</p>
<p><mark>$result = $stmt-&gt;fetchAll(PDO::FETCH_ASSOC);</mark></p>
<p><mark>/* Anger att datan är i json-formatet */</mark></p>
<p><mark>header('Content-Type: application/json');</mark></p>
<p><mark>// Gör om arrayen till en array med json-objekt</mark></p>
<p><mark>echo json_encode($result, JSON_UNESCAPED_UNICODE);</mark></p></td>
</tr>
</tbody>
</table>

Testa genom att skriva in i webbläsarens adressfält: http://localhost/*api/countries.php*

**API med GET-metoden**

API:n kan ta emot parametrar med metoden GET. I exemplet skall API:et returnera alla städer som börjar med en eller flera bokstäver.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;?php</p>
<p>include_once('../../inc/db.inc.php');</p>
<p><mark>$country = $_GET['country']; // Läser in parameter</mark></p>
<p>/* Bygger upp sql frågan */</p>
<p>$sqlkod = "SELECT * FROM country WHERE <mark>name LIKE :country"</mark>;</p>
<p>/* Kör frågan mot databasen world och tabellen country */</p>
<p>$stmt = $db-&gt;prepare($sqlkod);</p>
<p><mark>$stmt-&gt;bindValue(":country", "$country%");</mark></p>
<p>$stmt-&gt;execute();</p>
<p>$result = $stmt-&gt;fetchAll(PDO::FETCH_ASSOC);</p>
<p>/* Anger att datan är i json-formatet */</p>
<p>header('Content-Type: application/json');</p>
<p>// Gör om arrayen till en array med json-objekt</p>
<p>echo json_encode($result, JSON_UNESCAPED_UNICODE);</p></td>
</tr>
</tbody>
</table>

Testa genom att skriva in i webbläsarens adressfält: http://localhost/*api/countries.php?country=sw*

**API med POST-metoden**

Själva API:et förändras inte mer än att GET byts ut mot POST i koden. Det går inte att testa genom att anropa via webbläsarens adressfält. Test får göras via JS- eller PHP-sidor.

# MVC-Arkitekturen, separation av logiken ⬆⬈

Model-View-Controller är en modell som används vid programvaruutveckling. Vid utveckling av stora program är det lämpligt att separera data (Model, Modell) och gränssnittet mot användaren (View, Vy) . Detta för att gränssnittet mot användaren skall kunna ändras och se olika ut för olika användare utan att exempelvis databasen struktur skall behöva ändras. MVC löser detta genom att introducera ett mellanliggande lager (Controller). Controllern sköter kommunikationen mellan Modellen och Vyn.

I kursen webbserverprogrammering blir detta ett naturligt upplägg. Här skapar vi vår html fil med ett eventuellt formulär (View). Formuläret skickar datan till en php-fil (Controller) som bearbetar informationen och kontaktar databas (Model). Databasen skickar tillbaka eventuell data till php filen som bearbetar datan och presenterar den i html-format.

## Model (modell)

Programmets bild av verkligheten. I Webbserverprogrammeringen är detta oftast databasen med dess tabeller. Förändringar i databasen skall inte medföra att förändringar måste göras i de övriga delarna. I modellen kan även PHP komma in med kod som hämtar, uppdaterar och tar bort data i databasen.

## View (gränssnitt/vy)

Gränssnittet mot användaren. I Webbserverprogrammeringen är detta html med formulär och JavaScript. Här kan även PHP användas för att presentera ett resultat.

## Controller (kontroller/logik)

Controllern är programmets logik och sköter samspelet mellan modellen och vyn. I Webbserverprogrammeringen är det oftast php-kod som skickar och tar emot information från databasen via modellen till vår front-end (gränssnittet/vyn).

![](../.img/06-php-och-mysql/php-och-mysql-2.png)

## Steg 1, förbättring av tidigare exempel ↗

Först skapar vi en fil med funktioner i PHP som kommer fungera som vår modell. Här skulle man med fördel skapa en klass med databas-metoder i stället. Placera filen ***dbFunctions.php*** utanför webbroten i en katalog med namnet ***model***.

**dbFunctions.php**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td>&lt;?php<br />
/**<br />
* Anluter till databasen och returnerar ett PDO-objekt<br />
* @return PDO Objektet som returneras<br />
*/<br />
function connectToDb(){<br />
// Definierar konstanter med användarinformation.<br />
define ('DB_USER', 'egytalk');<br />
define ('DB_PASSWORD', '12345');<br />
define ('DB_HOST', 'mariadb'); // mariadb om docker annars localhost<br />
define ('DB_NAME', 'egytalk');<br />
<br />
// Skapar en anslutning till MySql och databasen egytalk<br />
$dsn = 'mysql:host=' . DB_HOST . ';dbname=' . DB_NAME . ';charset=utf8';<br />
$db = new PDO($dsn, DB_USER, DB_PASSWORD);<br />
<br />
return $db;<br />
}<br />
<br />
/**<br />
* Hämtar alla status-uppdateringar i tabellen post<br />
*<br />
* @param $db PDO-objekt<br />
* @return array med alla status-uppdateringar<br />
*/<br />
function getAllPosts($db){<br />
$sqlkod = "SELECT post.*, user.firstname, user.surname, user.username FROM post NATURAL JOIN user ORDER BY post.date LIMIT 0,30";<br />
<br />
/* Kör frågan mot databasen egytalk och tabellen post */<br />
$stmt = $db-&gt;prepare($sqlkod);<br />
$stmt-&gt;execute();<br />
<br />
return $stmt-&gt;fetchAll(PDO::FETCH_ASSOC);<br />
}<br />
?&gt;</td>
</tr>
</tbody>
</table>

Därefter förändrar vi vår fil privat.php som kommer vara vår view (och controller). Här har jag gjort en liten förändring så att alla statusuppdateringar visas från alla användare. Dessutom är formuläret för kommentarer borta.

**privat.php**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;?php<br />
if(isset($_SESSION['uid'])){<br />
include_once '../model/dbFunctions.php';<br />
<br />
$db = connectToDb();<br />
$postRows = getAllPosts($db);<br />
<br />
foreach ($postRows as $row){<br />
echo "&lt;p&gt;&lt;strong&gt;".$row['firstname'] . " " .$row['surname'] . "&lt;/strong&gt;&lt;/p&gt;";<br />
echo "&lt;p&gt;" . $row['post_txt'] . "&lt;/p&gt;";<br />
echo "&lt;p class='time'&gt;&lt;time&gt;" . $row['date'] . "&lt;time&gt;&lt;/p&gt;";<br />
echo "&lt;hr&gt;";<br />
// Skapa funktionen getComments i dBFunctions.php.<br />
// $commentsRows = getComments($db, $row['pid']);</p>
<p>echo "&lt;section&gt;";<br />
/**<br />
* Kommentarer skall visas här<br />
* Varje kommentar skall inneslutas i ett article-element<br />
*/<br />
echo "&lt;/section&gt;";<br />
echo "&lt;/article&gt;";<br />
}<br />
}<br />
?&gt;</p></td>
</tr>
</tbody>
</table>

## Steg 2, renodlad back-end med PHP och MVC ￪

Detta avsnitt visar hur PHP kan användas som renodlad back-end. Detta innebär att vår front-end kommer att bestå av html, css och javascript. Tanken är att vi kopplar detta till kursen Webbutveckling 2 när vi arbetar mot API:er. Då kan vi skapa både egna API:er och front-end som kommunicerar med varandra. **I detta avsnitt visas ingen frontend.**

Du väljer själv om du vill jobba objektorienterat med filen ***DbEgyTalk.php*** eller med filen ***dbFunctions.php*** och då enbart med funktioner. Det är små skillnader i hur koden skall implementeras.

Föregående exemplet med MVC slogs view och controller ihop. I normala fall är view en html-sida med javascript. JavaScript hämtar datan från servern (controller och model) och bygger upp sidan utefter datan som hämtats. Här är SvelteKit och React bra ramverk för att förenkla arbetet med View, applikationens front-end. Här är controllern serverns gränssnitt mot front-end-koden. Kontrollern kan även kallas ett API.

![](../.img/06-php-och-mysql/php-och-mysql-3.png)

### REST API

Rest API kännetecknas bl.a. av att kommunikationen mellan program sker med webbens protokoll, d.v.s med http-anrop. API är enkelt att testa direkt i webbläsaren då det bara är att skriva in anropet i adressfältet. Ibland används nycklar för att förhindra otillåten användning.

Våra API:n kommer att leverera resultat i [<u>json-formatet</u>](https://www.w3schools.com/whatis/whatis_json.asp). Senare är detta tänkt att kunna kopplas till kursen ***Webbutveckling 2***.

#### Ett första API

Skapa katalogen API direkt under webbroten. I katalogen skapar du API:et nedan.

**getposts.php**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;?php</p>
<p>include_once('../../model/dbFunctions.php');</p>
<p>$db = connectToDb();</p>
<p>$result = getAllPosts($db);</p>
<p>// Behövs för session-cookies och anger att formatet är json</p>
<p>header('Access-Control-Allow-Credentials: true');</p>
<p>header('Content-Type: application/json');</p>
<p>// Gör om arrayen till en array med json-objekt</p>
<p>echo json_encode($result, JSON_UNESCAPED_UNICODE);</p></td>
</tr>
</tbody>
</table>

Man kan undra vad som skiljer API:et/kontrollern från modellen förutom att man gör om resultatet till ***json*** och använder ***echo*** istället för ***return***. I API:et/kontrollern kan man kontrollera att data som skickas med GET eller POST är korrekta. Vid fel skall lämpligt felmeddelande kunna returneras i lämpligt json-format.

***Testa API:et i webbläsaren!***

#### Autentisering

Detta exempel använder sig av en modell i form av en ***klass***. Den visas efter själva API:et. Vi skall helt enkelt autentisera en användare som försöker logga in.

Skapa filen ***auth.php*** i katalogen ***api***.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;?php</p>
<p>session_start();</p>
<p>include('../../model/DbEgyTalk.php');</p>
<p><mark>$db = new DbEgyTalk();</mark></p>
<p>$response['auth'] = false;</p>
<p>$response['userdata'] = null;</p>
<p>// Om redan inlogggad skicka data</p>
<p>if (isset($_SESSION['uid'])) {</p>
<p>$user = $db-&gt;getUserFromUid($_SESSION['uid']);</p>
<p>} else if (isset($_POST['username'], $_POST['pwd'])) {</p>
<p>$user = $db-&gt;auth($_POST['username'], $_POST['pwd']);</p>
<p>}</p>
<p>if (isset($user) &amp;&amp; !empty($user)) {</p>
<p>$response['auth'] = true;</p>
<p>$response['userdata'] = $user;</p>
<p>session_regenerate_id();</p>
<p>$_SESSION['uid'] = $user['uid'];</p>
<p>}</p>
<p>header('Access-Control-Allow-Credentials: true');</p>
<p>header('Content-Type: application/json');</p>
<p>echo json_encode($response, JSON_UNESCAPED_UNICODE);</p></td>
</tr>
</tbody>
</table>

I klassen ***DbEgyTalk.php*** visar jag endast konstruktorn och metoden ***auth*** och ***getAllPosts***. Självklart går det bra att lägga in metoden auth i filen dbFunctions.php om man inte vill arbeta objektorienterat.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;?php</p>
<p>/**</p>
<p>* Instans av klassen skapar en koppling till databasen egytalk</p>
<p>* och tillhandahåller ett antal metoder för att hämta och manipulera</p>
<p>* data i databasen.</p>
<p>*</p>
<p>*/</p>
<p>class DbEgyTalk {</p>
<p>/**</p>
<p>* Används i metoder genom $this-&gt;db&lt;/code&gt;</p>
<p>*/</p>
<p>private $db;</p>
<p>/**</p>
<p>* DbEgyTalk constructor.</p>
<p>*</p>
<p>* Skapar en koppling till databaseb egytalk</p>
<p>*/</p>
<p>public function __construct(){</p>
<p>// Definierar konstanter med användarinformation.</p>
<p>define('DB_USER', 'egytalk');</p>
<p>define('DB_PASSWORD', '12345');</p>
<p>define('DB_HOST', 'mariadb');</p>
<p>define('DB_NAME', 'egytalk');</p>
<p>// Skapar en anslutning till MySql och databasen world</p>
<p>$dsn = 'mysql:host=' . DB_HOST . ';dbname=' . DB_NAME . ';charset=utf8';</p>
<p>$this-&gt;db = new PDO($dsn, DB_USER, DB_PASSWORD);</p>
<p>}</p>
<p>/**</p>
<p>* Kontrollerar av användare och lösen.</p>
<p>* Skapar global sessions-array med användarinformation.</p>
<p>*</p>
<p>* @param $userName Användarnamn</p>
<p>* @param $passWord Lösenord</p>
<p>* @return $response användardata eller tom []</p>
<p>*/</p>
<p>function auth($userName, $passWord) {</p>
<p>$userName = trim(filter_var($userName, FILTER_UNSAFE_RAW));</p>
<p>$response = [];</p>
<p>/* Bygger upp sql frågan */</p>
<p>$stmt = $this-&gt;db-&gt;prepare("SELECT * FROM user WHERE username = :user");</p>
<p>$stmt-&gt;bindValue(":user", $userName);</p>
<p>$stmt-&gt;execute();</p>
<p>/** Kontroll att resultat finns */</p>
<p>if ($stmt-&gt;rowCount() == 1) {</p>
<p>// Hämtar användaren, kan endast vara 1 person</p>
<p>$user = $stmt-&gt;fetch(PDO::FETCH_ASSOC);</p>
<p>// Kontrollerar lösenordet, och allt ok.</p>
<p>if (password_verify($passWord, $user['password'])) {</p>
<p>$response['uid'] = $user['uid'];</p>
<p>$response['username'] = $user['username'];</p>
<p>$response['firstname'] = $user['firstname'];</p>
<p>$response['surname'] = $user['surname'];</p>
<p>}</p>
<p>}</p>
<p>return $response;</p>
<p>}</p>
<p>/**</p>
<p>* Hämtar alla status-uppdateringar i tabellen post</p>
<p>*</p>
<p>* @return array med alla status-uppdateringar</p>
<p>*/</p>
<p>function getAllPosts(){</p>
<p>$sqlkod = "SELECT post.*, user.firstname, user.surname, user.username FROM post NATURAL JOIN user ORDER BY post.date";</p>
<p>/* Kör frågan mot databasen egytalk och tabellen post */</p>
<p>$stmt = $this-&gt;db-&gt;prepare($sqlkod);</p>
<p>$stmt-&gt;execute();</p>
<p>return $stmt-&gt;fetchAll(PDO::FETCH_ASSOC);</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Skapa själv metoden ***getUserFromUid*** och gärna fler metoder för ett framtida projekt. I Kursen Webbutveckling 2 är det meningen att vi skall använda detta och skapa en front-end till ett nytt projekt.

Tänk på att skydda alla API:er där autentisering är nödvändig för att komma åt datan. Ett enkelt sätt är att utgå från mallen nedan.

API-mall till EGYTalk

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;?php</p>
<p>session_start();</p>
<p>$response['auth'] = false;</p>
<p>$response['userdata'] = null;</p>
<p>if (isset($_SESSION['uid'])) {</p>
<p>$response['auth'] = true;</p>
<p>/**</p>
<p>* KOD!</p>
<p>* Resultate läggs i $response['userdata']<br />
*/</p>
<p>}</p>
<p>echo json_encode($response, JSON_UNESCAPED_UNICODE);</p></td>
</tr>
</tbody>
</table>

#### Ny variant av API som returnerar alla poster

**getposts.php**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;?php</p>
<p>session_start();</p>
<p>$response['auth'] = false;</p>
<p>$response['userdata'] = null;</p>
<p>if (isset($_SESSION['uid'])) {</p>
<p>$response['auth'] = true;</p>
<p>include('../../model/DbEgyTalk.php');</p>
<p>$db = new DbEgyTalk();</p>
<p>$response['userdata'] = $db-&gt;getAllPosts();</p>
<p>}</p>
<p>// Behövs för session-cookies och anger att formatet är json</p>
<p>header('Access-Control-Allow-Credentials: true');</p>
<p>header('Content-Type: application/json');</p>
<p>// Gör om arrayen till en array med json-objekt</p>
<p>echo json_encode($response, JSON_UNESCAPED_UNICODE);</p></td>
</tr>
</tbody>
</table>
