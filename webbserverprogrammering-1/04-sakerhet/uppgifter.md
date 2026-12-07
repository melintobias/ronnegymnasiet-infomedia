## Teoriuppgifter

*Lämnas in dessa uppgifter i Fronter.\*

1.  Vad är en XSS-attack och hur kan man enkelt försvåra den. Varför skall man placera känsliga filer utanför webbroten?

2.  Varför skall man filtrera data från formulär och länkar (get)?

3.  Varför bör man använda ***PASSWORD_DEFAULT*** när man använder funktionen ***password_hash***?

4.  Ge exempel på hur man kan försvåra sessionskapningar?

5.  Vad är TSL (eller SSL)?

6.  Beskriv kortfattat följande attackmetoder.

    1.  XSS

    2.  CSRF

    3.  LFI

## Praktiska uppgifter

När du är färdig med uppgifterna skall dessa redovisas för din lärare. Se till att du blir markerad som färdig i fronter.

### Uppgift 1

Skapa en enkel inloggning med krypterat lösenord. Placera Lösenordet i en php-fil utanför webbrooten. Använd gärna en webbplats från tidigare moment.

I mitt fall blev sökvägen

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>include('../../../include/pwd.php');</p>
</blockquote></td>
</tr>
</tbody>
</table>

Min fil (pwd.php) ser ut som nedan

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td>&lt;?php<br />
$hashCode = '$2y$10$YcT3gCMi2H9KZcFQHw0kfOzG.FdWeQqkcjr9mPsWAKxVNTZRWJZWy';<br />
?&gt;</td>
</tr>
</tbody>
</table>

### Uppgift 2

Utgå från tidigare uppgift i momentet med formulär och sessioner. Se till att göra lämpliga filtreringar med ***filter_input*** och försvåra för *sessionskapning*.

Om du har för få formulär, så kan du alltid skapa nya!

### ↗Uppgift 3

Gör så att ditt klotterplank försvårar CSRF-attacker.

### ↑Uppgift 4

Skapa en associativ array med användarnamnet är nyckeln och det krypterade lösenordet dess innehåll. Arrayen skall placeras utanför webbrooten och innehålla minst 3 användare.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;?php<br />
$user['admin'] = '$2y$10$YcT3gCMi2H9KZcFQHw0kfOzG.FdWeQqkcjr9mPsWAKxVNTZRWJZWy';<br />
<br />
$user['hank'] = '$2y$10$tNz6IpDfK9MjRnRKphU2pucWS90LRIetR/8eKOItrNCbqQP0S5FOO';<br />
<br />
. . .</p>
<p>?&gt;</p></td>
</tr>
</tbody>
</table>

Gör nu om inloggningen så att olika personer kan logga in i systemet. På sidorna skall användarnamnet skrivas ut för den inloggade. Utgå helst från tidigare uppgift.

Om ett formulär skickar användarnamnet med nyckeln ”usr” kan man kontrollera att användaren existerar med

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td>$key = $_POST['usr'];<br />
if(isset($user[$key])){<br />
. . .<br />
}</td>
</tr>
</tbody>
</table>
