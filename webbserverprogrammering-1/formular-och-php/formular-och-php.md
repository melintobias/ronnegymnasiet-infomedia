# Vad är PHP?

- PHP betyder “Hypertext Preprocessor”.

- PHP är ett serverskriptspråk. Detta innebär att koden har webbservern som exekveringsmiljö.

- PHP kan ta emot och behandla data från formulär, filer och databaser*.\*

Vi kommer i detta moment använda PHP för att ta emot och behandla formulärdata. Om du vill köra php-program lokalt på din dator, så kan du hämta och installera xampp. Xampp innehåller en webbserver med stöd för bl a. PHP. Senare under kursen kommer ni få tillgång till en egen linuxserver.

# Formulär

Ett formulär består oftast av ett antal [<u>inmatningselement</u>](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/input) och en "skicka-knapp".

![](../img/formular-och-php/formular-och-php-1.png)

## Formulär med enkla textrutor

Samtliga formulär kommer ha en skicka knapp, även om den i nuläget inte används. Placera koden där du vill att formuläret skall ligga på sidan. För bättre utseende krävs css!

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>&lt;form&gt;<br />
&lt;label&gt;Namn&lt;/label&gt;&lt;br&gt;<br />
&lt;input type="text"&gt;<br />
&lt;br&gt;<br />
&lt;input type="submit" value="Skicka"&gt;<br />
&lt;/form&gt;<img src="../img/formular-och-php/formular-och-php-2.png" /></p>
</blockquote></td>
</tr>
</tbody>
</table>

I nästa exempel kommer jag använda attributet name för att senare kunna skilja på datan som skrivs in i de två textrutorna.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>&lt;form&gt;<br />
&lt;label&gt;Namn&lt;/label&gt;&lt;br&gt;<br />
&lt;input type="text" name="namn"&gt;<br />
&lt;br /&gt;<br />
&lt;label&gt;Telefon&lt;/label&gt;&lt;br /&gt;<br />
&lt;input type="text" name="telefon"&gt;<br />
&lt;br /&gt;<br />
&lt;input type="submit" value="Skicka"&gt;<br />
&lt;/form&gt;<img src="../img/formular-och-php/formular-och-php-3.png" /></p>
</blockquote></td>
</tr>
</tbody>
</table>

## Formulär med textyta

I en textyta eller textarea kan man mata in större texter på flera rader. Den är användbar om användaren skall skicka ett meddelande eller liknande.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>&lt;form action="sidor/nysida.php" method="post"&gt;<br />
&lt;label&gt;Namn&lt;/label&gt;&lt;br&gt;<br />
&lt;input type="text" name="namn"&gt;<br />
&lt;br&gt;<br />
&lt;label&gt;Meddelande&lt;/label&gt;&lt;br&gt;<br />
&lt;textarea name="meddelande" cols="45" rows="5"&gt;<br />
&lt;/textarea&gt;<br />
&lt;br&gt;<br />
&lt;input type="submit" value="Skicka"&gt;<br />
&lt;/form&gt;<img src="../img/formular-och-php/formular-och-php-4.png" /></p>
</blockquote></td>
</tr>
</tbody>
</table>

## Skicka formulärdata

När man klickar på knappen ”Skicka” skall formulärets indata skickas och behandlas. Formulärdata kan skickas med metoderna ***post*** och ***get***. Vi måste ange vart datan skall skickas. Lämpligen till en ny sida. Här visas hur man skickar datan till en ny sida. För att bearbeta datan krävs att vi kan lite PHP, vilket jag tar upp i nästa avsnitt.

Följande attribut måste anges i form-taggen.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>&lt;form action="sidor/nysida.php" method="post"&gt;</p>
</blockquote></td>
</tr>
</tbody>
</table>

Nu kommer sidan ***nysida.php*** som ligger i underkatalogen ***sidor*** att anropas. Metoden för att skicka formulärdatan anges här till *post*.

Prova att byta ut metoden till **get**. När du klickar på skickaknappen hämtas *nysida.php* från webbservern, om du skapat denna sida. Lägg märke till adressen i adressfältet. Hur skiljer sig den åt jämfört med när du använder metoden **post**.

# PHP

Namnet ***PHP*** betyder PHP: hypertext preprocessor och är ett så kallat serverskriptspråk.

Språket PHP är i sin syntax ganska likt C++ och Java, vilket underlättar om man tidigare programmerat i något av de språken. För att kunna använda PHP krävs det att din server stödjer PHP. En bra PHP-dokumentation finns på sidan [<u>www.php.net</u>](http://www.php.net/).

Så här fungerar en PHP-sida

1.  PHP-sidan anropas av en dator (klient).

2.  Innan sidan skickas från servern, tolkas och exekveras all php-kod på sidan.

3.  Därefter skickas den bearbetade sidan till den klient som anropat den.

En konsekvens av detta är att den klient som anropar sidan inte kan se php-koden, bara resultatet av den.

## Kom igång med PHP

Om din sida innehåller PHP-kod skall sidan ha suffixet php (t ex. index.php). I html-koden ska PHP-kod inneslutas mellan taggarna ***\<?php*** och ***?\>***. Alla satser avlutas med ett semikolon (;). Kommentarer skrivs ut efter ***//*** på samma rad eller mellan ***/\**** och ***\*/***.

För att skriva text på en webbsida finns en rad olika funktioner. Den vanligaste är ***echo*** som gör en utskrift. För C programmerare kan nämnas att även ***printf*** fungerar utmärkt liksom print. Vi tittar på ett enkelt exempel.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>&lt;body&gt;<br />
&lt;h1&gt;PHP kod&lt;/h1&gt;<br />
&lt;p&gt;Det går bra att blanda htmlkod med phpkod!&lt;/p&gt;<br />
&lt;?php<br />
/* Mitt första php första php-program */<br />
echo("&lt;h1&gt;Hello PHP&lt;/h1&gt;");<br />
?&gt;<br />
&lt;/body&gt;</p>
</blockquote></td>
</tr>
</tbody>
</table>

Spara som phptest.php i din webbkatalog och testkör på din server. Välj att visa källa i din webbläsare och notera resultatet.

### Variabler

En variabel kan liknas vid ett minne på en miniräknare. Man kan lagra olika värden av varierande typ som heltal, flyttal, text mm. En och samma variabel kan innehålla både text och tal, (fast inte samtidigt förstås).

Decimaltal skrivs med en punkt som decimalavskiljare: 3,34 skrivs 3.34. Nedan visas ett exempel med några olika variabler. Tänk på att ***\$nr1*** är inte samma variabel som ***\$Nr1***. PHP skiljer på små och stora bokstäver.

Strängar, text, slår man ihop olika delar med tecknet ”.” och **inte** med + tecknet som i Java.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>&lt;body&gt;<br />
&lt;?php<br />
$name = "Kalle";<br />
echo("Hej ".$name); // Sammanslagnig av "hej " och $name<br />
echo("&lt;br&gt;&lt;br&gt;"); // två radbrytningar för att få lite luft<br />
$Nr1 = 5;<br />
$Nr2 = 3;<br />
$sum = $Nr1 + $Nr2;<br />
echo("Summan av " . $Nr1 . " och " . $Nr2 . " är " . $sum);<br />
echo("&lt;br&gt;&lt;br&gt;");<br />
$div=$Nr1/$Nr2;<br />
echo("Kvoten av " . $Nr1 . " och " . $Nr2 . " är " . $div);<br />
echo("&lt;br&gt;&lt;br&gt;");<br />
?&gt;<br />
&lt;/body&gt;</p>
</blockquote></td>
</tr>
</tbody>
</table>

Vid många tillfällen vill man öka eller minska en variabels värde. I tabellen visas de olika varianter som finns i php.

|                         |                  |                  |
|-------------------------|------------------|------------------|
| **Operation**           | **Alternativ 1** | **Alternativ 2** |
| Variabeln ökas med 1    | \$x = \$x+1;     | \$x++;           |
| Variabeln minskas med 1 | \$x = \$x-1;     | \$x--;           |
| Variabeln ökar med 5    | \$x = \$x+5      | \$x+=5;          |
| Variabeln fördubblas    | \$x = 2\*\$x;    | \$x\*=2          |

### 

# Formulär och php

Vi ska nu skapa en sida med ett formulär. När man klickar på “Skicka” knappen skall en sida med php-kod anropas. PHP-sidan skall endast skriva ut den data som tagits emot.

Skapa sidan med formuläret och döp sidan med valfritt namn.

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
&lt;title&gt;Formulär och PHP&lt;/title&gt;<br />
&lt;/head&gt;<br />
&lt;body&gt;<br />
&lt;h1&gt;Namntest&lt;/h1&gt;<br />
&lt;form action="wellCome.php" method="post"&gt;<br />
&lt;label&gt;Förnamn&lt;/label&gt;&lt;br /&gt;<br />
&lt;input name="forNamn" type="text" size="20"&gt; &lt;br&gt;<br />
&lt;label&gt;Efternamn&lt;/label&gt;&lt;br /&gt;<br />
&lt;input name="efterNamn" type="text" size="20"&gt;&lt;br&gt;<br />
&lt;input name="submit" type="submit" value="Skicka"&gt;<br />
&lt;/form&gt;<br />
&lt;/body&gt;<br />
&lt;/html&gt;</p>
</blockquote></td>
</tr>
</tbody>
</table>

Eftersom formuläret anropar sidan ***wellCome.php***, så *måste* vår php-sida döpas till samma namn och placeras i samma katalog (ingen sökväg är angiven).

***wellCome.php***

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
&lt;title&gt;Formulär och PHP&lt;/title&gt;<br />
&lt;/head&gt;<br />
&lt;body&gt;<br />
&lt;h1&gt;Namn kul&lt;/h1&gt;<br />
&lt;?php<br />
$fnamn = $_POST['forNamn']; // forNamn och efterNamn kommer<br />
$enamn = $_POST['efterNamn']; // från formuläret<br />
<br />
echo 'Hej '.$fnamn.', '.$enamn;<br />
?&gt;<br />
&lt;/body&gt;<br />
&lt;/html&gt;</p>
</blockquote></td>
</tr>
</tbody>
</table>

## Exempel med en quiz

I exemplet kommer vi använda radioknappar i formuläret. Det speciella med radioknappar är att man grupperar dom och att endast en knapp i gruppen kan vara markerad.

***quiz.html***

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
&lt;meta charset="UTF-8" /&gt;<br />
&lt;title&gt;Quiz med Formulär och PHP&lt;/title&gt;<br />
&lt;/head&gt;<br />
&lt;body&gt;<br />
&lt;h1&gt;Quiz&lt;/h1&gt;<br />
&lt;form action="result.php" method="post"&gt;<br />
&lt;label&gt;I vilket språk programmerar vi i på kursen?&lt;br&gt;<br />
&lt;input type="radio" name="qOne" value="php"&gt;PHP&lt;br&gt;<br />
&lt;input type="radio" name="qOne" value="asp"&gt;ASP&lt;br&gt;<br />
&lt;input type="radio" name="qOne" value="jsp"&gt;JSP&lt;br&gt;&lt;br&gt;</p>
<p>&lt;/label&gt;<br />
&lt;label&gt;Vilket språk är ett klientskriptspråk&lt;br&gt;<br />
&lt;input type="radio" name="qTwo" value="jsp"&gt;JSP&lt;br&gt;<br />
&lt;input type="radio" name="qTwo" value="js"&gt;JavaScript&lt;br&gt;<br />
&lt;input type="radio" name="qTwo" value="basic"&gt;Basic&lt;br&gt;&lt;br&gt;</p>
<p>&lt;/label&gt;<br />
&lt;input type="submit" value="Skicka" /&gt;<br />
&lt;/form&gt;<br />
&lt;/body&gt;<br />
&lt;/html&gt;</p>
</blockquote></td>
</tr>
</tbody>
</table>

Radio-grupperna hålls samman av attributen *name="qOne"* och *name="qTwo"*.

Sidan som formuläret anropar skall heta ***result.php***.

***result.php***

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
&lt;meta charset="UTF-8" /&gt;<br />
&lt;title&gt;Quiz med Formulär och PHP&lt;/title&gt;<br />
&lt;/head&gt;<br />
&lt;body&gt;<br />
&lt;h1&gt;Resultat&lt;/h1&gt;<br />
&lt;?php<br />
$points = 0;<br />
$ansOne = $_POST['qOne'];<br />
$ansTwo = $_POST['qTwo'];<br />
<br />
if($ansOne == 'php')<br />
$points++;<br />
if($ansTwo == 'js')<br />
$points++;<br />
<br />
echo '&lt;strong&gt;Du fick '.$points.' av 2 möjliga&lt;/strong&gt;';<br />
?&gt;<br />
&lt;/body&gt;<br />
&lt;/html&gt;</p>
</blockquote></td>
</tr>
</tbody>
</table>

## Skicka data via länkar

Ibland är det inte praktiskt att skicka information med post-metoden via formulär. I stället kan man använda metoden ***get*** och skicka vidare information till en ny sida via en länk.

För att göra detta skriver man efter länkadressen ett frågetecken och namnet på den blivande variabeln samt tilldelar den ett värde.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>&lt;a href="page.php?<strong>id=21</strong>"&gt;Nästa&lt;/a&gt;</p>
</blockquote></td>
</tr>
</tbody>
</table>

För att skicka flera variabler separerar man de olika variablerna med ett ***&***-tecken.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>&lt;a href="page.php?<strong>id=21&amp;name=kalle&amp;age=13</strong>"&gt;Nästa&lt;/a&gt;</p>
</blockquote></td>
</tr>
</tbody>
</table>

I detta fall skickas och skapas tre nya variabler: id, name och age som lagrar värdena "21", "kalle" och "13".

Istället för att variabelvärden kommer i \$\_POST får vi dem nu i \$\_GET.

<table style="width:96%;">
<colgroup>
<col style="width: 49%" />
<col style="width: 3%" />
<col style="width: 43%" />
</colgroup>
<tbody>
<tr>
<td><p><em><strong>index.php</strong></em></p></td>
<td></td>
<td><p><em><strong>page.php</strong></em></p></td>
</tr>
<tr>
<td><blockquote>
<p>&lt;a href="page.php?<strong>id=21</strong>"&gt;Nästa&lt;/a&gt;</p>
</blockquote></td>
<td></td>
<td><blockquote>
<p>&lt;?php<br />
$info = $_GET['id'];<br />
echo 'id = '.$info;<br />
?&gt;</p>
</blockquote></td>
</tr>
</tbody>
</table>

# Mer om utskrifter

## Utskrift av speciella tecken

Om man vill skriva ut texten: Detta är ett "citat" eller?. Kan man inte skriva på följande sätt i PHP

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>echo("Detta är ett "citat" eller?");</p>
</blockquote></td>
</tr>
</tbody>
</table>

Citattecken i PHP talar om att en textsträng kommer. Om man i strängen vill skriva ut ett

"-tecken måste man skriva \\". Föregående kod skrivs ut på följande sätt

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>echo("Detta är ett \"citat\" eller?");</p>
</blockquote></td>
</tr>
</tbody>
</table>

Om dollartecknet (\$) skall skrivas ut skriver man ut ***\\\$*** eftersom \$ tolkas som en variabel i PHP. Backslash säger i PHP att ett specialtecken kommer. Detta innebär att så fort ett "\\" kommer så tolkar PHP-tolken att ett nu är det frågan om ett specialtecken. Om man skall skriva ut en sökväg som c:\program\iexplorer.exe. Så får man i PHP skriva

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>echo("c:\\program\\iexplorer.exe");</p>
</blockquote></td>
</tr>
</tbody>
</table>

I PHP och C++ används detta till en rad olika funktioner i strängar. En viktig funktion är att skapa radbrytningar ("\n") för att skapa snygg kod på sidan.

Testa följande

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>echo("Hej alla\n");</p>
<p>echo("Kom hem till mig");</p>
</blockquote></td>
</tr>
</tbody>
</table>

På hemsidan kommer utskriften ge följande resultat

|                          |
|--------------------------|
| Hej allaKom hem till mig |

Men i HTML koden kommer följande att synas när man väljer “Visa källa” i webbläsaren.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td>Hej alla<br />
Kom hem till mig</td>
</tr>
</tbody>
</table>

## Utskrift med " eller '

I Java liksom PHP skrivs text ut mellan två citattecken ("). Det gåt i PHP även att skriva ut text mellan enkla citattecken ('). Men vad är då skillnaden?

Vid dubbelcitat tolkas innehållet som specialtecken och variabler.

Singelcitat presenterar texten "som den är".

Testa koden nedan för att förstå skillnaden.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>$nr = 3;</p>
<p>echo("talet är \n $nr");</p>
<p>echo('talet är \n $nr');</p>
</blockquote></td>
</tr>
</tbody>
</table>

Ett alternativ om en text skall renderas direkt efter variabeln utan mellanrum.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>$temp = 23;</p>
<p>echo("Temperaturen är {$temp}˚"); // Grader-tecknet direkt intill $temp</p>
</blockquote></td>
</tr>
</tbody>
</table>
