# Länka in sidor i en färdig mall (page controller) ![](../.img/03-mallar-och-sessioner/mallar-och-sessioner-1.png)

Börja med att ladda ner dockermiljön med mallen som detta avsnitt bygger på. Tänk på att mallen endast är en webbplats utan den teknik vi använder i detta avsnitt. Det innebär att koden i mallen kommer behöva ändras. [<u>https://github.com/ByHe/pagecontroller</u>](https://github.com/ByHe/pagecontroller)

För att göra detta kommer vi i menyn skicka information om vilken sida som skall länkas in i mallen. Vi behöver också PHP-funktionen include() som placeras där sidan/koden skall länkas in. Även sidhuvud, -fot, meny mm kommer länkas in med include().

Vår mall, index.php, kommer att anropa sig själv med information om vilken sida som skall länkas in.

**index.php**

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>&lt;!doctype html&gt;<br />
&lt;html lang="sv"&gt;<br />
&lt;head&gt;<br />
&lt;meta charset="UTF-8"&gt;<br />
&lt;title&gt;Länka in med PHP&lt;/title&gt;<br />
&lt;link href="css/styleSheet.css" rel="stylesheet" type="text/css"&gt;<br />
&lt;/head&gt;<br />
<br />
&lt;body&gt;<br />
&lt;div id="wrapper"&gt;<br />
&lt;header&gt;<br />
&lt;?php include("inc/header.php"); ?&gt;<br />
&lt;/header&gt;&lt;!-- header --&gt;<br />
<br />
&lt;section id="leftColumn"&gt;<br />
&lt;nav&gt;<br />
&lt;?php include("inc/meny.php"); ?&gt;<br />
&lt;/nav&gt;<br />
&lt;aside&gt;<br />
&lt;?php include("inc/aside.php"); ?&gt;<br />
&lt;/aside&gt;<br />
&lt;/section&gt;&lt;!-- End leftColumn --&gt;<br />
<br />
&lt;main&gt;<br />
&lt;section&gt;<br />
&lt;!-- Lägg in innehållet här --&gt;<br />
&lt;?php<br />
$page = "start";<br />
if(isset($_GET['page']))<br />
$page = $_GET['page'];<br />
<br />
switch($page){<br />
case 'blogg': include('pages/blogg.php');<br />
break;<br />
case 'bilder': include('pages/bilder.php');<br />
break;<br />
case 'kontakt':include('pages/kontakt.php');<br />
break;</p>
<p>default: include('pages/start.php');<br />
}<br />
?&gt;<br />
<br />
&lt;/section&gt;<br />
&lt;/main&gt;&lt;!-- End main --&gt;<br />
<br />
&lt;footer&gt;<br />
&lt;?php include('inc/footer.php'); ?&gt;<br />
&lt;/footer&gt;&lt;!-- End footer --&gt;<br />
&lt;/div&gt;&lt;!-- End wrapper --&gt;<br />
&lt;/body&gt;<br />
&lt;/html&gt;</p>
</blockquote></td>
</tr>
</tbody>
</table>

Efter detta skall följande filer skapas

- header.php, footer.php, meny.php och aside.php in katalogen ***inc***.

- start.php, blogg.php, bilder.php och kontakt.php i katalogen ***pages***.

Det går bra att döpa dessa sidor med suffixet .html om ingen php-kod finns på sidan. Sidorna placeras i underkatalogen ***pages***.

Nedan följer några exempel på hur filerna kan se ut.

**inc/header.php**

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>&lt;h1&gt;Webbserverprogrammering 1 med Bygren&lt;/h1&gt;<br />
&lt;?php<br />
$date = date("Y-m-d");<br />
echo "&lt;time&gt; $date &lt;/time&gt;";<br />
?&gt;</p>
</blockquote></td>
</tr>
</tbody>
</table>

**inc/meny.php**

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>&lt;h1&gt;Innehåll&lt;/h1&gt;<br />
&lt;ul&gt;<br />
&lt;li&gt;&lt;a href="index.php"&gt;Hem&lt;/a&gt;&lt;/li&gt;<br />
&lt;li&gt;&lt;a href="index.php?page=blogg"&gt;Blogg&lt;/a&gt;&lt;/li&gt;<br />
&lt;li&gt;&lt;a href="index.php?page=bilder"&gt;Bilder&lt;/a&gt;&lt;/li&gt;<br />
&lt;li&gt;&lt;a href="index.php?page=kontakt"&gt;Kontakt&lt;/a&gt;&lt;/li&gt;<br />
&lt;/ul&gt;</p>
</blockquote></td>
</tr>
</tbody>
</table>

**pages/start.php**

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>&lt;h1&gt;Välkommen till Webbserverprogrammering 1&lt;/h1&gt;<br />
&lt;h2&gt;Moment 2&lt;/h2&gt;<br />
&lt;p&gt;Vi kommer använda include() för att länka in sidor i vår mall.&lt;/p&gt;</p>
</blockquote></td>
</tr>
</tbody>
</table>

Eftersom filen länkas in i index.php så behövs inte taggar som html, head och body mm. Tänk på att eventuella sökvägar till bilder mm utgår från var index.php ligger. För att sidan skall fungera behövs även en css-fil.

## Page controllern, hur den fungerar

Menyn har ett speciellt utseende. Den anropar index.php och skickar med information med metoden get. m.a.o. lämnar vi aldrig index.php.

Vi tittar på en av länkarna i menyn och ser vad den gör, grönmarkerad

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>&lt;h1&gt;Innehåll&lt;/h1&gt;<br />
&lt;ul&gt;<br />
&lt;li&gt;&lt;a href="index.php"&gt;Hem&lt;/a&gt;&lt;/li&gt;<br />
&lt;li&gt;&lt;a href="index.php?page=blogg"&gt;Blogg&lt;/a&gt;&lt;/li&gt;<br />
&lt;li&gt;&lt;a href="index.php?page=bilder"&gt;Bilder&lt;/a&gt;&lt;/li&gt;<br />
&lt;li&gt;&lt;a href="index.php?page=kontakt"&gt;Kontakt&lt;/a&gt;&lt;/li&gt;<br />
&lt;/ul&gt;</p>
</blockquote></td>
</tr>
</tbody>
</table>

Länken anropar sig själv, index.php. Den skickar även med värdet ***blogg*** med nyckeln ***page***. När index.php laddas om har den detta tillgängligt via \$\_GET\['page'\] som nu har värdet **blogg**.

Detta värde kommer avgöra vad som skall laddas in som main på sidan. Detta gör vi via ***page controllern*** Den ligger placerad i ***main*** för att ladda in rätt innehåll på rätt plats.

> **\$page = "start";**
>
> Här skapas den variabel som skall lagra informationen om vilken sida som skall länkas in. Vi ger **\$page** värdet ***start*** som default-värde.
>
> **if(isset(\$\_GET\['page'\]))\
> \$page = \$\_GET\['page'\];**

Första gången vi besöker sidan kommer **\$\_GET\['page'\]** inte att existera. Då behåller variabeln **\$page** värdet ***start***. I annat fall kommer vi läsa in det värde som skickades via menyn. I vårt exempel blir det värdet ***blogg***.

**switch(\$page)**

Här avgörs nu vilken sida som skall länkas in.

**case 'blogg': include('pages/blogg.php');**

Om nu värdet i **\$page** är blogg. Då kommer sidan ***blogg.php*** i underkatalogen ***pages*** att länkas in i main.

# Inloggning med sessioner ![](../.img/03-mallar-och-sessioner/mallar-och-sessioner-1.png)

Ett stort problem med serverscript programmering är att allt man sparat i variabler “dör” efter att en php-sida körts färdigt. Nästa sida en besökare besöker kan inte kontrollera vad denna besökare gjort tidigare på webbplatsen. Exempelvis om personen loggat in vill man ha koll på detta via olika variabler. I nuläget blir det omöjligt med den teknik vi hitintills använt. Nu finns det dock en teknik som löser detta, ***sessionsvariabler***.

En sessionsvariabel är en superglobal variabel som ”lever kvar” mellan olika sidor på en webbplats. Detta är användbart om man vill skapa ett speciellt utseende och innehåll på sidor anpassat för besökare som loggar in på webbplatsen.

#### Exempel 1

Jag visar detta med ett exempel med följande steg.

1.  Starta sessioner (session_start())

2.  Kontroller om inloggning stämmer. Om den stämmer, sätt \$\_SESSION\['inLoggad'\]==true.

3.  Kontrollera om en viss sessionsvariabel är ”satt” (\$\_SESSION\['inLoggad'\]) till något värde. Om inloggningen stämmer visa en alternativ sida annars visa den vanliga sidan.

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>&lt;?php<br />
// PUNKT 1<br />
session_start();<br />
// PUNKT 2<br />
if(isset($_POST['password'])){<br />
if($_POST['password']=='12345' &amp;&amp; $_POST['username']=='admin'){<br />
$_SESSION['inLoggad'] = true;<br />
}<br />
}<br />
?&gt;<br />
&lt;!DOCTYPE html&gt;<br />
&lt;html lang="sv"&gt;<br />
&lt;head&gt;<br />
&lt;meta charset="utf-8" /&gt;<br />
&lt;title&gt;Sessioner&lt;/title&gt;<br />
&lt;/head&gt;<br />
&lt;body&gt;<br />
&lt;?php<br />
// PUNKT 3<br />
if(isset($_SESSION['inLoggad'])){<br />
?&gt;<br />
&lt;!-- Alternativ sida för inloggad --&gt;<br />
&lt;?php<br />
}else{<br />
?&gt;<br />
&lt;form method="post"&gt;<br />
Username: &lt;input type="text" name="username" size="20" /&gt;<br />
Password: &lt;input type="password" name="password" size="20" /&gt;<br />
&lt;input type="submit" value="Submit" name="login"/&gt;<br />
&lt;/form&gt;<br />
&lt;!-- Här kommer resten av sidan som vanliga besökare ser --&gt;<br />
&lt;?php } ?&gt;<br />
&lt;/body&gt;<br />
&lt;/html&gt;</p>
</blockquote></td>
</tr>
</tbody>
</table>

ALLA SIDOR MED SESSIONER MÅSTE BÖRJA MED session_start();

Lägg märke till att man kan ”avbryta” PHP-kod mitt i ett kodblock för att senare fortsätta efter html-kodning.

#### Exempel 2

I detta exempel har jag sidor för in- och utloggning.

**index.php**

Denna sida kommer inkludera olika sidor beroende på om man är inloggad eller inte. I sidan ***publik.php*** bör det finnas en länk till sidan ***loggIn.php*** och i privat.php länk till ***loggOut.php***.

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>&lt;?php session_start(); ?&gt;<br />
&lt;!DOCTYPE html&gt;<br />
&lt;html lang="sv"&gt;<br />
&lt;head&gt;<br />
&lt;meta charset="utf-8"&gt;<br />
&lt;title&gt;Sessioner&lt;/title&gt;<br />
&lt;/head&gt;<br />
&lt;body&gt;<br />
&lt;?php<br />
if(isset($_SESSION['inloggad'])){<br />
include 'privat.php';<br />
}else{<br />
include 'publik.php';<br />
}<br />
?&gt;<br />
&lt;/body&gt;<br />
&lt;/html&gt;</p>
</blockquote></td>
</tr>
</tbody>
</table>

**loggIn.php**

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>&lt;?php<br />
session_start();<br />
<br />
if(isset($_POST['password'],$_POST['username'])){<br />
<br />
if($_POST['password'] == '12345' &amp;&amp; $_POST['username']=='admin'){<br />
$_SESSION['inloggad'] = true; // Användaren har anget rätt uppgifter.<br />
$_SESSION['user'] = $_POST['username'];<br />
}<br />
}<br />
<br />
// Om lyckad inloggning gå till index.php. Annars gå vidare och visa formuläret.<br />
if(isset($_SESSION['inloggad'])){<br />
header("Location: index.php");<br />
}<br />
?&gt;<br />
&lt;!DOCTYPE html&gt;<br />
&lt;html lang="sv"&gt;<br />
<br />
&lt;head&gt;<br />
&lt;meta charset="utf-8" &gt;<br />
&lt;title&gt;Sessioner&lt;/title&gt;<br />
&lt;/head&gt;<br />
<br />
&lt;body&gt;<br />
&lt;form method="post" &gt;<br />
Username: &lt;input type="text" name="username" size="20" /&gt;&lt;br /&gt;<br />
Password: &lt;input type="password" name="password" size="20" /&gt;&lt;br /&gt;<br />
&lt;input type="submit" value="Logga in" name="login"/&gt;<br />
&lt;/form&gt;<br />
&lt;/body&gt;<br />
&lt;/html&gt;</p>
</blockquote></td>
</tr>
</tbody>
</table>

**loggOut.php**

Denna sida tömmer sessionsarrayen och dirigeras sedan om till loggIn.php

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>&lt;?php<br />
session_start();<br />
<br />
$_SESSION = array(); // Tömmer sessionsarrayen<br />
session_destroy();<br />
<br />
header("Location: loggIn.php");<br />
?&gt;</p>
</blockquote></td>
</tr>
</tbody>
</table>

**private.php**

Här skriver vi även ut användarnamnet på den som är inloggad.

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr>
<td>&lt;h1&gt;Här skrivs kod som bara inloggade kan se&lt;/h1&gt;<br />
<br />
&lt;p&gt;Hemligt värre&lt;/p&gt;<br />
&lt;a href="loggOut.php"&gt;Logga ut&lt;/a&gt;<br />
<br />
&lt;br&gt;<br />
&lt;?php<br />
echo "user:" . $_SESSION['user'];<br />
?&gt;</td>
</tr>
</tbody>
</table>

## Problem vid session_start()

Ibland uppstår ett fel "*A session had already been started*" som beror på att funktionen ***session_start()*** redan har körts. Det är tyvärr så att denna funktion endast kan köras en gång. Problemet uppstår ofta då man inkluderar olika filer som använder sessionsvariabler.

För att åtgärda detta se till att skriva följande kod överallt där *session_start()* måste köras.

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>&lt;?php</strong></p>
<p><strong>if (<em>session_status</em>() == <em>PHP_SESSION_NONE</em>) {</strong></p>
<p><strong><em>session_start</em>();</strong></p>
<p><strong>}</strong></p></td>
</tr>
</tbody>
</table>

Koden kontrollerar om session_start() redan har körts. Om inte så körs session_start(). På detta sätt slipper vi irriterande fel p.g.a. att funktionen körs flera gånger.

# Enkel filhantering

Visar här filhanteringen med ett par praktiskt exempel.

## Besöksräknare

Vi kommer göra en egen enkel besöksräknare i php med en fil som håller reda på antalet besökare. Förklaring till koden står som kommentarer i koden.

**count.php**

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>&lt;?php<br />
/**<br />
* Besöksräknare<br />
* Skapar filen hit.dat<br />
*<br />
* Skall inkluderas där antalet besökare skall skrivas ut<br />
* include_once("count.php");<br />
*<br />
* @auther Henrik Bygren<br />
*/<br />
<br />
$hit = 0; // Sparar antalet träffar<br />
<br />
/**<br />
* Om filen finns hämtas antalet besökare från den<br />
* Om den inte finns så skapas den som en tom fil<br />
*/<br />
if(file_exists("hit.dat")){<br />
$hit = file_get_contents("hit.dat");<br />
}<br />
<br />
$hit++; // Ökar antalet besökare med 1<br />
<br />
file_put_contents("hit.dat",$hit); // Skriver över filen med det nya antalet besökare<br />
<br />
echo $hit;<br />
?&gt;</p>
</blockquote></td>
</tr>
</tbody>
</table>

Programmet borde skapa filen ***hit.dat*** första gången den körs. Men på Mac-datorerna fungerar inte detta p.g.a filrättigheter. Du får därför skapa filen själv och lägga in talet 0. ***Ändra sedan rättigheterna för filen***. Var filen skall placeras beror på var ***count.php*** körs. Detta innebär att hit.dat skall ligga i ***samma katalog*** som den filen som inkluderar count.php.

![](../.img/03-mallar-och-sessioner/mallar-och-sessioner-2.png) Läs detta för att [<u>ändra rättigheterna</u>](https://support.apple.com/sv-se/guide/mac-help/mchlp1203/mac).

## Klotterplanket

Vi kommer här skapa ett mycket enkelt klotterplank. Här skall man kunna skriva in sitt namn och sedan skriva en kommentar som sparas på servern i en fil.

Först skapar vi själva gränssnittet mot användaren (klotter.php) och sedan sparafunktionen (saveMsg.php).

**klotter.php**

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>&lt;!DOCTYPE html&gt;<br />
&lt;html lang="sv"&gt;<br />
<br />
&lt;head&gt;<br />
&lt;meta charset="UTF-8" /&gt;<br />
&lt;title&gt;Klotterplank&lt;/title&gt;<br />
&lt;/head&gt;<br />
<br />
&lt;body&gt;<br />
&lt;h1&gt;Klotterplanket&lt;/h1&gt;<br />
<br />
&lt;form action="saveMsg.php" method="post"&gt;<br />
&lt;label&gt;Namn&lt;/label&gt;&lt;br&gt;<br />
&lt;input type="text" name="name"&gt;&lt;br /&gt;<br />
<br />
&lt;label&gt;Meddelande&lt;/label&gt;&lt;br&gt;<br />
&lt;textarea name="message" cols="45" rows="5"&gt;&lt;/textarea&gt;&lt;br /&gt;<br />
&lt;input type="submit" value="Skicka"&gt;<br />
&lt;/form&gt;<br />
<br />
&lt;?php<br />
/**<br />
* Om filen finns så skrivs innehållet ut<br />
* Om den inte finns så skapas en tom fil med namnet msg.dat</p>
<p>* Vid problem ändra rättigheterna på filen msg.dat.</p>
<p>*</p>
<p>* OBS! Sökvägen nedan till 'msg.dat' kan behövas ändras.<br />
*/<br />
if(file_exists("msg.dat")){<br />
echo file_get_contents("msg.dat");<br />
}<br />
?&gt;<br />
&lt;/body&gt;<br />
&lt;/html&gt;</p>
</blockquote></td>
</tr>
</tbody>
</table>

**saveMsg.php**

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>&lt;?php<br />
/**<br />
* Formaterar och sparar namn samt meddelande till filen<br />
* msg.dat<br />
*<br />
* Programmet saknar nödvändiga kontroller<br />
* @author Henrik Bygren<br />
*/<br />
<br />
$name = "&lt;hr&gt;&lt;p&gt;Från: " . $_POST['name'] . "&lt;/p&gt;";<br />
$msg = "&lt;p&gt;" . $_POST['message'] . "&lt;/p&gt;";<br />
<br />
file_put_contents("msg.dat",$name.$msg,FILE_APPEND);<br />
<br />
header("location: klotter.php"); //Omdirigerar till klotterplanket<br />
?&gt;</p>
</blockquote></td>
</tr>
</tbody>
</table>

Programmet borde skapa filen ***msg.dat*** första gången den körs. Men på Mac-datorerna fungerar inte detta p.g.a filrättigheter. Du får därför skapa filen själv utan något innehåll. ***Ändra sedan rättigheterna för filen***. Var filen skall placeras beror på var ***saveMsg.php*** ligger. Detta innebär att ***msg.dat*** skall ligga i ***samma katalog*** som ***saveMsg.php***.

![](../.img/03-mallar-och-sessioner/mallar-och-sessioner-2.png) Läs detta för att [<u>ändra rättigheterna</u>](https://support.apple.com/sv-se/guide/mac-help/mchlp1203/mac).
