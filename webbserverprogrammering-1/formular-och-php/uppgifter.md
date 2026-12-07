## Teoriuppgifter

*Lämnas in dessa uppgifter i Fronter.\*

1.  Vad är ett formulär?

2.  Med vilka metoder kan man skicka data från ett formulär?

3.  Mellan vilka taggar skriver man php-kod?

4.  Visa hur man deklarerar och tilldelar en variabel värdet 12,5.

5.  Hur tar en php-sida emot data från ett formulär.

6.  Hur anger man till vilken sida ett formulärs data skall skickas?

7.  Ge exempel på hur man kan skicka värdena “Henrik” och 12,6 till en php-sida m.h.a en länk?

8.  Med vilken metod tar en php-sida emot data från en länk?

## Praktiska Uppgifter

När du är färdig med uppgifterna skall dessa redovisas för din lärare. Se till att du blir markerad som färdig i fronter.

### Uppgift 1

Skapa ett formulär där man kan mata in ett belopp i valutan dollar.

När man klickar på skicka-knappen skall en ny sida anropas som beräknar och skriver ut antalet kronor som beloppet motsvarar.\
![](../.img/formular-och-php/uppgifter-1.png)\
Inmatningsfältet i ditt formulär bör tilldelas namnet ***currency***.

Sidan som formuläret anropar skall ha följande kod.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;!DOCTYPE html&gt;</p>
<p>&lt;html lang="sv"&gt;</p>
<p>&lt;head&gt;</p>
<p>&lt;meta charset="utf-8"&gt;</p>
<p>&lt;title&gt;Valuta&lt;/title&gt;</p>
<p>&lt;/head&gt;</p>
<p>&lt;body&gt;</p>
<p>&lt;h1&gt;Valutan i kronor&lt;/h1&gt;</p>
<blockquote>
<p>&lt;?php</p>
<p>$dollar = $_POST['currency'];</p>
<p>$sek = $dollar * 9.7;</p>
<p>echo "&lt;p&gt;$dollar $ = $sek kr&lt;/p&gt;";</p>
<p>?&gt;</p>
</blockquote>
<p>&lt;/body&gt;</p>
<p>&lt;/html&gt;</p></td>
</tr>
</tbody>
</table>

Inmatningsfältet i ditt formulär bör tilldelas namnet ***currency***.

### Uppgift 2a

Gör ett formulär där man kan skriva in namn och ålder i.

### Uppgift 2b

Formuläret i ***uppgift 2a*** skall nu anropa en php-sida som

skriver ut namnet och antal år kvar till pension (antag att man går i pension vid 67 års ålder).

### Uppgift 3

Utgå från formuläret nedan.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;!doctype html&gt;</p>
<p>&lt;html&gt;</p>
<p>&lt;head lang="sv"&gt;&lt;/head&gt;</p>
<p>&lt;body&gt;</p>
<p>&lt;h1&gt;Matematik-test&lt;/h1&gt;</p>
<p>&lt;form action="calculate.php" method="post"&gt;</p>
<p>&lt;fieldset&gt;</p>
<p>&lt;legend&gt;Kalkylator&lt;/legend&gt;</p>
<p>&lt;input type="number" name="n1"&gt; +</p>
<p>&lt;input type="number" name="n2"&gt;</p>
<p>&lt;br&gt;</p>
<p>&lt;input type="submit" value="Beräkna"&gt;</p>
<p>&lt;/fieldset&gt;a</p>
<p>&lt;/form&gt;</p>
<p>&lt;/body&gt;</p></td>
</tr>
</tbody>
</table>

Skapa PHP-sidan som beräknar och skriver ut summan av de två talen.

### Uppgift 4

Skapa en sida med en länk som skickar ditt namn och födelseår till en PHP-sida. PHP-sidan skall skriva ut ditt namn och ditt ålder.

### Uppgift 5

Gör en egen quiz med minst 4 frågor. Utgå från exemplet i teorin.

### ↗ Uppgift 6

Utvidga uppgift 5 med ytterligare 2 frågor och så den ger beröm för olika antal poäng.

Exempelvis

0-2 Läs på mer och försök igen

3-4 Godkänd

5- Bra, du behärskar det mesta.

I teorin så beskrivs **inte** if-satsen, men den fungerar på samma sätt som i Java.
