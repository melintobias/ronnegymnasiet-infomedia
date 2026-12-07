# Teckenkodning

En dator förstår inte tecken utan tal. Därför har varje tecken och bokstäver en egen sifferkod. Det finns tyvärr olika teckentabeller att brottas med som programmerare. Nedan presenteras några viktiga.

## Ascii

En gammal teckenkodning som endast klara 127 tecken. Här finns inte å, ä och ö med.

## ISO-8859-1

Kallas även Latin 1 och klarar 191 tecken. Finns vissa nackdelar då inte alla tecken som €-tecknet finns med.

## Windows-1252

Detta är en utökning av ISO-8859-1. Det är vanligt att sidor gjorda i med Windowsverktyg använder denna teckenkodning, men anger att det är ISO-8859-1.

## UTF-8

Är standardiserad och är en teckenkodning som i dagsläget rymmer mer än 100 000 tecken. Tecken i UTF-8 lagras i 1 till 4 bytes. De övriga teckenkoderna jag nämnt, lagrar sina tecken i 1 byte. De koder som lagras i Ascii-tabellen lagras också i UTF-8 som 1 byte vilket ger en viss bakåtkompabilitet. Tecken som å, ä, och ö lagras dock som 2 bytes i UTF-8 vilket leder till en del bekymmer. Ofta ser man felet när en sida visar två ”konstiga” tecken för dessa bokstäver.

Eftersom UTF-8 är senaste standarden med alla idag kända tecken bör vi använda den teckenkodningen. Men vi måste känna till de övriga så vi kan hantera eventuella konflikter mellan olika teckentabeller.

## PHP och teckenkodning

Eftersom PHP skapades innan UTF-8 bygger många funktioner för stränghantering på ISO-8859-1. Exempelvis ger utskriften nedan 6 istället för 3. Det p g a. att ö lagras i UTF-8 som 2 bytes.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>&lt;?php</p>
<p>echo strlen("ööö"); // Ger utskriften 6 istället för 3</p>
<p>?&gt;</p>
</blockquote></td>
</tr>
</tbody>
</table>

För att åtgärda detta finns numera de så kallade mb-funktionerna. De gamla funktionerna för stränghantering får tillägget mb\_.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>&lt;?php<br />
echo mb_strlen("ööö","utf-8"); // Ger utskriften 3<br />
?&gt;</p>
</blockquote></td>
</tr>
</tbody>
</table>

En annan bra funktion är ***utf8_encode***(*det som skall konverteras*) som konverterar från ISO-8859 till UTF-8.

### Tips för att slippa de vanligaste felen

1.  Ha alltid med

<table style="width:88%;">
<colgroup>
<col style="width: 88%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>&lt;head&gt;<br />
&lt;meta charset="UTF-8"&gt;<br />
&lt;/head&gt;</p>
</blockquote></td>
</tr>
</tbody>
</table>

2.  Se till att din IDE är inställd på utf-8 när du “kodar”.

3.  När du skriver ut med PHP och ingen html-kod är med använd header-funktionen för att ange utf-8.

<table style="width:88%;">
<colgroup>
<col style="width: 88%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>&lt;?php</p>
</blockquote>
<p>header('Content-Type: text/html; charset=utf-8');<br />
echo $data;<br />
?&gt;</p></td>
</tr>
</tbody>
</table>

4.  Ange alltid i PHP vilken teckenkodning du använder.

<table style="width:88%;">
<colgroup>
<col style="width: 88%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>&lt;?php</p>
<p>// För att förenkla användandet av mb_ funktioner<br />
mb_internal_encoding("UTF-8");<br />
?&gt;</p>
</blockquote></td>
</tr>
</tbody>
</table>

5.  Sök och öppna konfigurantionsfilen ***php.ini***. Se till att denna rad finns med.

|                               |
|-------------------------------|
| **default_charset = "utf-8"** |

# PHP som programmeringsspråk

## Repetitionssatser

Repetitionssatserna i PHP fungerar på samma sätt som i java.

### For

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>&lt;?php<br />
for($i = 0; $i &lt; 10; $i++ ){<br />
echo $i . "&lt;br&gt;";<br />
}<br />
?&gt;</p>
</blockquote></td>
</tr>
</tbody>
</table>

### While

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>&lt;?php<br />
$i = 0;<br />
while($i &lt; 10){<br />
echo $i . "&lt;br&gt;";<br />
$i++;<br />
}<br />
?&gt;</p>
</blockquote></td>
</tr>
</tbody>
</table>

##

## Funktioner/metoder

En funktion i PHP fungerar på samma sätt som Java’s metoder.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>&lt;?php<br />
function sum($t1, $t2){</p>
<p>$sum = $t1 + $t2;<br />
return $sum;<br />
}<br />
<br />
$summa = sum(2, 5); // Här anropas funktionen sum</p>
<p>header('Content-Type: text/html; charset=utf-8');<br />
echo "Summan av 2 och 5 är $summa";<br />
?&gt;</p>
</blockquote></td>
</tr>
</tbody>
</table>

Bäst är att separera funktioner och skriva dessa i en separat fil för att sedan inclidera filen där de används.

Skapa en separat katalog för php-filer med funktioner. Använd gärna namnet ***inc*** på katalogen.

**Filen *math.php* i underkatalogen *inc***

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>&lt;?php<br />
function sum($t1, $t2){</p>
<p>$sum = $t1 + $t2;<br />
return $sum;<br />
}<br />
<br />
function multiply($t1, $t2){</p>
<p>$prod = $t1 * $t2;<br />
return $prod;<br />
}</p>
</blockquote></td>
</tr>
</tbody>
</table>

**\**

**Filen som använder funktionerna**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>&lt;?php<br />
<strong>include</strong>('inc/math.php');</p>
<p>$summa = sum(2, 5); // Här anropas funktionen sum<br />
$prod = multiply(2, 5);</p>
<p>header('Content-Type: text/html; charset=utf-8');<br />
echo "Summan av 2 och 5 är $summa&lt;br&gt;";</p>
<p>echo "Produkten av 2 och 5 är $prod";<br />
?&gt;</p>
</blockquote></td>
</tr>
</tbody>
</table>

\
Arrayer
-------

En array är en variabel som kan innehålla flera värden. Dessa värden är kopplade till ett index eller en nyckel.

Arbete med arrayer kan ske på olika sätt, varför det gäller att hitta sin egna metod. Naturligtvis måste man känna till andra metoder för att förstå andras php-kod.

### Indexerad array

Varje värde får ett index med början på 0.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>&lt;?php<br />
$name = array("Henrik", "Gabriella", "Hans Erik");</p>
<p>header('Content-Type: text/html; charset=utf-8');<br />
echo "Namn i array: " . $name[0] . ", " . $name[1] . ", " . $name[2];<br />
?&gt;</p>
</blockquote></td>
</tr>
</tbody>
</table>

För att lägga till ett enstaka värde i slutet av arrayen skriver man

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>$name[] = "Pia";</p>
</blockquote></td>
</tr>
</tbody>
</table>

Här tilldelas \$name värdet ”Pia” med index 3.

Funktionen count() returnerar antal värden i arrayen.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>&lt;?php<br />
$name = array("Henrik", "Gabriella", "Hans Erik");<br />
$name[] = "Pia";</p>
<p>header('Content-Type: text/html; charset=utf-8');<br />
echo count($name); // Skriver ut 4<br />
?&gt;</p>
</blockquote></td>
</tr>
</tbody>
</table>

För att loopa igenom en indexerad array med en for-loop, kan man göra på följande vis:

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>&lt;?php<br />
$name = array("Henrik", "Gabriella", "Hans Erik");</p>
<p>header('Content-Type: text/html; charset=utf-8');<br />
for($i = 0; $i &lt; count($name); $i++){<br />
echo $name[$i] . "&lt;br&gt;";<br />
}<br />
?&gt;</p>
</blockquote></td>
</tr>
</tbody>
</table>

### Associativa arrayer

**Detta avsnitt kan vara lite jobbigt att komma in i. Inte för att det är svårt utan mer beroende på att man kan göra samma sak på flera olika sätt i PHP vad gäller associativa arrayer. Se därför gärna filmen om detta (7:35 in i filmen) [<u>https://youtu.be/Lg2JRA-rMGI</u>](https://youtu.be/Lg2JRA-rMGI).**

Associativa arrayer kopplar värdena till en namngiven nyckel. Liknar HashMap i Java.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>&lt;?php<br />
$property = array("name" =&gt; "Gabriella", "age" =&gt; 18, "phone" =&gt; "090 12 12 12");</p>
<p>header('Content-Type: text/html; charset=utf-8');<br />
echo "Namn: " . $property["name"] . "&lt;br&gt;";<br />
echo "Ålder: " . $property["age"] . "&lt;br&gt;";<br />
echo "Telefon: " . $property["phone"];<br />
?&gt;</p>
</blockquote></td>
</tr>
</tbody>
</table>

För att lägga till ett värde i arrayen skriver man

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>$property["password"] = "qwerty";</p>
</blockquote></td>
</tr>
</tbody>
</table>

#### \
foreach-loop

För att loopa igenom en associativ array med en for-loop, kan man göra på följande vis:

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>&lt;?php<br />
$property = array("name" =&gt; "Gabriella", "age" =&gt; 18, "phone" =&gt; "090 12 12 12");</p>
<p>header('Content-Type: text/html; charset=utf-8');<br />
echo "Namn: " . $property["name"] . "&lt;br&gt;";<br />
echo "Ålder: " . $property["age"] . "&lt;br&gt;";<br />
echo "Telefon: " . $property["phone"];</p>
</blockquote>
<p>foreach($property as $value) {<br />
echo $value . "&lt;br&gt;";<br />
}<br />
?&gt;</p></td>
</tr>
</tbody>
</table>

Ett alternativt sätt till foreach-loopen ovan om du även vill skriva ut värdet på nyckel/index.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>&lt;?php<br />
$property = array("name" =&gt; "Gabriella", "age" =&gt; 18, "phone" =&gt; "090 12 12 12");<br />
$property["password"] = "qwerty";</p>
<p>header('Content-Type: text/html; charset=utf-8');</p>
<p>foreach($property as $key =&gt; $value) {<br />
echo $key . ": " . $value . "&lt;br&gt;";<br />
}<br />
?&gt;</p>
</blockquote></td>
</tr>
</tbody>
</table>

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>$property = array("name" =&gt; "Ewa", "age" =&gt; 18, "phone" =&gt; "12 12 12");</p>
</blockquote></td>
</tr>
</tbody>
</table>

och

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>$property["name"] = "Gabriella";<br />
$property["age"] = 18;<br />
$property["phone"] = "12 12 12";</p>
</blockquote></td>
</tr>
</tbody>
</table>

## Villkorssatser

Tänk på att vid jämförelse finns även en variant med tre tecken för att testa om likhet gäller. Prova och ändra i koderna!

### if-satsen

Här är det viktigt att påminna om det trippla likhetstecknet, som testar om likhet gäller och att datatypen är lika.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>&lt;?php<br />
$talEtt = "5";<br />
$talTva = 5;</p>
<p>header('Content-Type: text/html; charset=utf-8');</p>
<p>if($talEtt <strong>===</strong> $talTva)<br />
echo "Likhet&lt;br&gt;";<br />
else<br />
echo "Olikhet&lt;br&gt;";</p>
<p><strong><u>// Ger utskriften "Olikhet"</u></strong><br />
?&gt;</p>
</blockquote></td>
</tr>
</tbody>
</table>

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>&lt;?php<br />
$talEtt = "5";<br />
$talTva = 5;</p>
<p>header('Content-Type: text/html; charset=utf-8');</p>
<p>if($talEtt <strong>==</strong> $talTva)<br />
echo "Likhet&lt;br&gt;";<br />
else<br />
echo "Olikhet&lt;br&gt;";</p>
<p><strong><u>// Ger utskriften "Likhet"</u></strong><br />
?&gt;</p>
</blockquote></td>
</tr>
</tbody>
</table>

### switch-satsen

Fungerar på samma sätt som i java.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>&lt;?php<br />
$name = "Kalle";</p>
<p>header('Content-Type: text/html; charset=utf-8');<br />
switch ($name){<br />
case "Johan": echo "Hej Johan";<br />
break;<br />
<br />
case "Kalle": echo "Hej Kalle";<br />
break;<br />
<br />
case "Lisa": echo "Hej Lisa";<br />
break;<br />
<br />
default:echo "FEL!!!";<br />
}<br />
?&gt;</p>
</blockquote></td>
</tr>
</tbody>
</table>

#

# Säkerhet

Det finns mycket att tänka på och lära sig för att få en bra och säker sida. Här börjar vi med några sätt att säkra sig mot skadlig indata.

Data som kommer från formulär eller länkar med metoderna GET eller POST bör alltid ses som en risk. Det är vanligt att skicka så kallade injektioner med dessa metoder. ***Se exemplen i filmen för utförligare beskrivningar!***

### Kontrollera att data är i UTF-8

Data som inte är i UTF-8 kan ha koder för farliga tecken som inte upptäcks när datan skall filtreras vidare. Detta kallas malformed.

För att skyddas mot dessa attacker kan man använda funktionen ***mb_check encoding()***.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>&lt;?php<br />
mb_internal_encoding("UTF-8"); // För att förenkla användandet av mb_ funktioner<br />
<br />
$data = post['text'];</p>
<p>header('Content-Type: text/html; charset=utf-8');</p>
<p>if(!mb_check_encoding($data)){<br />
echo "Fel format på texten";<br />
}<br />
?&gt;</p>
</blockquote></td>
</tr>
</tbody>
</table>

### Filtrera bort eventuell skadlig kod

När man fyller i ett formulär kan en användare skriva in skadlig html eller javascript. En funktion för att rena från skript är htmlspecialchars(). Den funktionen omvandlar farliga tecken till entiteter. Tecknet \< omvandlas till entiteten \&lt; som är ofarlig men visar samma tecken på skärmen.

Denna typ av injektioner kallas för XSS, Cross Site Scripting.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>// Gör om skadlig kod till specialtecken. Koden syns men är ofarlig.</p>
<p>$data = htmlspecialchars($data);</p>
<p>// Eller om du helt vill ta bort eventuellt skadlig kod/taggar.</p>
<p>$data = strip_tags($data);</p>
</blockquote></td>
</tr>
</tbody>
</table>

Brukligt är att också ta bort eventuella mellanslag i början och i slutet av strängen.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>$data = trim($data);</p>
</blockquote></td>
</tr>
</tbody>
</table>

Även backslash “\\” är kutym att blocka bort eftersom det tecknet anger att ett specialtecken kommer direkt efter. Jag kommer använda funktionen ***stripslashes*** för detta.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>$data = stripslashes($data);</p>
</blockquote></td>
</tr>
</tbody>
</table>

### Kontrollera att data kommer från formuläret

Om ett PHP-skript skall ta emot data från ett formulär är det bra att kontrollera att det verkligen är sidan med formuläret som anropar PHP-sidan.

Ett enkelt sätt att göra detta på är att använda funktionen isset som kontrollerar om en variabel är ”satt” eller inte. Hur den fungerar visas i exemplet nedan.

### \
Exempel

Här visas ett enkelt exempel som består av två sidor. En html-sida med ett formulär och en ren PHP-sida som endast visar vad man skrev in i formuläret.

**index.html**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>&lt;!DOCTYPE html&gt;<br />
&lt;html&gt;<br />
&lt;head lang = "sv"&gt;<br />
&lt;meta charset="UTF-8"&gt;<br />
&lt;title&gt;Test PHP&lt;/title&gt;<br />
&lt;/head&gt;<br />
&lt;body&gt;<br />
&lt;form action = "test.php" method = "post"&gt;<br />
&lt;label&gt;Mata in text&lt;/label&gt;&lt;br&gt;<br />
&lt;textarea rows="10" cols="80" name = "text"&gt;&lt;/textarea&gt;<br />
&lt;input type = "submit" name = "submit" value = "Kör"&gt;<br />
&lt;/form&gt;<br />
&lt;/body&gt;<br />
&lt;/html&gt;</p>
</blockquote></td>
</tr>
</tbody>
</table>

**test.php** (i samma katalog som index.html)

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>&lt;?php</p>
<p>// För att förenkla användandet av mb_ funktioner<br />
mb_internal_encoding("UTF-8");</p>
<p>if(isset($_POST['text'])){ // Kontrollerar att data kommer<br />
$data = $_POST['text'];</p>
<p>if(!mb_check_encoding($data)){<br />
header('Location: index.html');<br />
}<br />
<br />
$data = htmlspecialchars($data);</p>
<p>// Eller $data = strip_tags($data);</p>
<p>$data = trim($data);</p>
<p>$data = stripslashes($data);</p>
<p>header('Content-Type: text/html; charset=utf-8');<br />
echo $data;<br />
}<br />
?&gt;</p>
</blockquote></td>
</tr>
</tbody>
</table>

Eftersom formuläret innehåller ett textfält med namnet ”text” kommer jag kontrollera att detta skickas till test.php med metoden post. Detta kan man göra med funktionen isset().

Kontrollera att variabeln ***\$\_POST\[’text’\]*** existerar. Om den inte gör det är sidan inte anropat från sidan med formuläret

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>if(isset($_POST['text']))</p>
</blockquote></td>
</tr>
</tbody>
</table>

Om detta är sant är det troligt att anropet kommer från sidan med formuläret, men inte helt säkert :-(.

Här använder jag ***header('Content-Type: text/html; charset=utf-8')*** för att tala om för webbläsaren att det som skrivs ut är i html-format och utf-8 kodat.

# \*OOP med PHP

Vi kommer inte fokusera på OOP i denna kurs eftersom vissa elevgrupper inte läser programmering 2. Däremot kan vi göra enkla klasser för att strukturera vår programmeringskod.

Jag visar med ett exempel från Programmering 1 i Java översatt till PHP.

## Skapa en klass med php

Det som framförallt skiljer sig åt från Java är namngivningen av konstruktorn.

### Exempel

##### Person.php

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>&lt;?php<br />
class Person {<br />
<br />
private $firstName;<br />
private $surName;<br />
private $userName;<br />
private $passWord;<br />
<br />
/**<br />
* Person konstruktor.<br />
*/<br />
public function __construct($firstName, $surName, $userName, $passWord) {<br />
$this-&gt;firstName = $firstName;<br />
$this-&gt;surName = $surName;<br />
$this-&gt;userName = $userName;<br />
$this-&gt;passWord = $passWord;<br />
}<br />
<br />
public function getFirstName() {<br />
return $this-&gt;firstName;<br />
}<br />
<br />
public function getSurName() {<br />
return $this-&gt;surName;<br />
}<br />
<br />
public function getUserName() {<br />
return $this-&gt;userName;<br />
}<br />
<br />
public function getPassWord() {<br />
return $this-&gt;passWord;<br />
}<br />
<br />
public function setPassWord($passWord) {<br />
$this-&gt;passWord = $passWord;<br />
}<br />
}</p>
</blockquote></td>
</tr>
</tbody>
</table>

##

## Skapa en instans av klassen Person i PHP

##### Att skapa en instans en klass (objekt) ÄR IDENTISKT MED HUR MAN GÖR I JAVA.

### *Exempel*

***personTest.php***

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>&lt;!DOCTYPE html&gt;<br />
&lt;html lang="sv"&gt;<br />
&lt;head&gt;<br />
&lt;meta charset="UTF-8"&gt;<br />
&lt;title&gt;Testar Personklassen&lt;/title&gt;<br />
&lt;/head&gt;<br />
&lt;body&gt;<br />
&lt;?php<br />
include("Person.php");<br />
<br />
$person = new Person("Henrik", "Bygren", "ByHe","12345");</p>
<p>header('Content-Type: text/html; charset=utf-8');<br />
<br />
echo "&lt;h1&gt;" . $person-&gt;getFirstName() . " " . $person-&gt;getSurName() . "&lt;/h1&gt;";<br />
echo "&lt;p&gt;&lt;strong&gt;Användarnamn: &lt;/strong&gt;" . $person-&gt;getUserName() . "&lt;/p&gt;";<br />
echo "&lt;p&gt;&lt;strong&gt;Lösenord: &lt;/strong&gt;" . $person-&gt;getPassWord() . "&lt;/p&gt;";<br />
?&gt;<br />
<br />
&lt;/body&gt;<br />
&lt;/html&gt;</p>
</blockquote></td>
</tr>
</tbody>
</table>

Lägg märke till att vi använder ***-\>*** för att referera till en metod. I Java används en punkt.

För den som vill fördjupa sig i OOP med PHP kan jag rekommendera att börja med sidan [<u>https://code.tutsplus.com/tutorials/object-oriented-php-for-beginners--net-12762</u>](https://code.tutsplus.com/tutorials/object-oriented-php-for-beginners--net-12762).

## Spara array med objekt till fil

I php hanteras filer som textfiler. Om man vill spara ren “rådata” som en array med objekt, måste vi spara detta på ett annorlund sätt.

### Exempel

Innan du börjar med exemplet bör du ändra rättigheterna på mappen och dess innehåll, där filerna ligger.

**personWrite.php**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;!DOCTYPE html&gt;<br />
&lt;html lang="se"&gt;<br />
&lt;head&gt;<br />
&lt;meta charset="UTF-8"&gt;<br />
&lt;title&gt;Filhantering Skriv&lt;/title&gt;<br />
&lt;/head&gt;<br />
&lt;body&gt;<br />
<br />
&lt;?php<br />
include("Person.php");<br />
$personArray = array();<br />
<br />
$personArray[] = new Person("Kalle", "Nilsson", "NiKa","1234523");<br />
$personArray[] = new Person("Henrik", "Bygren", "ByHe","2222223");<br />
$personArray[] = new Person("Eva", "Jansson", "JaEv","33333343");<br />
<br />
$file = "person.dat";<br />
file_put_contents($file, serialize($personArray));</p>
<p>// Färdigt! Resten av koden gör enbart en utskrift av innehållet.</p>
<p>header('Content-Type: text/html; charset=utf-8');</p>
<p>for($i = 0; $i &lt; count($personArray); $i++){<br />
echo "&lt;h1&gt;" . $personArray[$i]-&gt;getFirstName() . " " . $personArray[$i]-&gt;getSurName() . "&lt;/h1&gt;";<br />
echo "&lt;p&gt;&lt;strong&gt;Användarnamn: &lt;/strong&gt;" . $personArray[$i]-&gt;getUserName() . "&lt;/p&gt;";<br />
echo "&lt;p&gt;&lt;strong&gt;Lösenord: &lt;/strong&gt;" . $personArray[$i]-&gt;getPassWord() . "&lt;/p&gt;";<br />
echo "&lt;hr&gt;";<br />
}<br />
?&gt;<br />
&lt;/body&gt;<mark><br />
</mark>&lt;/html&gt;</p></td>
</tr>
</tbody>
</table>

När du kör programmet skall filen “person.dat” skapas i samma katalog.

![](../.img/02-mer-om-php/mer-om-php-1.png) Om filen inte kan öppnas [<u>behövs rättigheterna ändras</u>](https://support.apple.com/sv-se/guide/mac-help/mchlp1203/mac),

## Läs in en array med objekt från fil

I php hanteras filer som textfiler. Om man vill spara ren “rådata” som en array med objekt, måste vi spara detta på ett annorlund sätt.

### Exempel

**personRead.php**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;!DOCTYPE html&gt;<br />
&lt;html lang="sv"&gt;<br />
&lt;head&gt;<br />
&lt;meta charset="UTF-8"&gt;<br />
&lt;title&gt;Filhantering Läs&lt;/title&gt;<br />
&lt;/head&gt;<br />
&lt;body&gt;<br />
&lt;?php<br />
include("Person.php");<br />
<br />
$file = "person.dat";</p>
<p>if(file_exists($file)){</p>
<p>$personArray = unserialize(file_get_contents($file));</p>
<p>}else{</p>
<p>// Filen finns ej!! Kör om programmet “personWrite.php”</p>
<p>}</p>
<p>header('Content-Type: text/html; charset=utf-8');</p>
<p>foreach($personArray as $person) {<br />
echo "&lt;h1&gt;" . $person-&gt;getFirstName() . " " . $person-&gt;getSurName() . "&lt;/h1&gt;";<br />
echo "&lt;p&gt;&lt;strong&gt;Användarnamn: &lt;/strong&gt;" . $person-&gt;getUserName() . "&lt;/p&gt;";<br />
echo "&lt;p&gt;&lt;strong&gt;Lösenord: &lt;/strong&gt;" . $person-&gt;getPassWord() . "&lt;/p&gt;";<br />
}<br />
?&gt;<br />
&lt;/body&gt;<br />
&lt;/html&gt;</p></td>
</tr>
</tbody>
</table>

I foreach-satsen utelämnar jag nyckeln.

## Lägg till ett objekt till filen med användare.

Eftersom filer lätt kan skrivas över använder jag mig av följande algoritm.

1.  Öppna filen om den finns.

2.  Läs in filen till en array.

3.  Skapa en ny instans av klassen Person med den nya användaren.

4.  Lägg in den nya användaren i arrayen.

5.  Spara arrayen till samma fil du öppnade.

I sista punkten skriver man över den gamla filen och därmed tömmer dess innehåll. Det är därför vi först läste in hela filen i en arrayen där vi sedan la till den ny användaren. I och med detta så försvinner inga användare.

Det finns naturligtvis andra metoder.

**addPerson.php**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;!DOCTYPE html&gt;<br />
&lt;html lang="sv"&gt;<br />
&lt;head&gt;<br />
&lt;meta charset="UTF-8"&gt;<br />
&lt;title&gt;Filhantering Läs&lt;/title&gt;<br />
&lt;/head&gt;<br />
&lt;body&gt;<br />
&lt;?php<br />
include("Person.php");</p>
<p>$file = "person.dat";</p>
<p>if(<em>file_exists</em>($file)){ <em>// 1.</em></p>
<p>$persons = <em>unserialize</em>(<em>file_get_contents</em>($file)); <em>// 2.</em></p>
<p>}else{</p>
<p>echo "Filen finns inte!!!";</p>
<p>exit;</p>
<p>}</p>
<p>$newPerson = new Person("Ann", "Jansson", "JaAn","ewrwer"); <em>// 3.</em></p>
<p>$persons[] = $newPerson; <em>// 4.</em></p>
<p><em>file_put_contents</em>($file, <em>serialize</em>($persons)); <em>// 5.</em><br />
?&gt;<br />
&lt;/body&gt;<br />
&lt;/html&gt;</p></td>
</tr>
</tbody>
</table>
