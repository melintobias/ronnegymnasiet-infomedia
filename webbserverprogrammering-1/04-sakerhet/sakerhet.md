# Säkerhet allmänt

Med att säkra en webbplats menas inte enbart att skydda sig mot olika former av attacker. Det viktiga är att applikationen fungerar och inte kraschar på grund av felaktigt handhavande av en användare.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>Tänk alltid: vad får skickas och i vilket format, till vår webbplats.</strong></p>
<p>I stället för: vad får <u>inte</u> komma in.</p></td>
</tr>
</tbody>
</table>

## Placera filer utanför webbrooten

Filer som inte skall kunna besökas direkt av en användare bör placeras utanför webbroten. Exempel på detta är våra filer vi inkluderade i vår PHP-mall. Dessa sidor blir då endast nåbara genom vår PHP-mall.

## Sanera och verifiera

För att sanera mot skadlig kod (XSS) finns en rad olika funktioner i PHP. En ny variant som samlar dessa under samma funktion är filter_input. Funktionen kan filtrera de superglobala variablerna som POST och GET. Hur filtreringen skall ske beror på vilken eller vilka filter man väljer.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td>&lt;?php<br />
// Filtrerar $_GET['info']. Om POST, använd INPUT_POST.<br />
$safeData = filter_input(INPUT_GET, 'info',FILTER_SANITIZE_FULL_SPECIAL_CHARS);<br />
echo $safeData;<br />
?&gt;</td>
</tr>
</tbody>
</table>

Här använder vi flaggan *FILTER_SANITIZE_FULL_SPECIAL_CHARS*. Den är ekvivalent med funktionen *htmlspecialchars().* Om indatan innehåller felaktig teckenkodning så returneras en tom sträng.

Med funktionen kan du även verifiera om en sträng innehåller en giltig e-post adress eller om datan är ett giltigt heltal mm.

När man skall ”säkra” indata från ett formulärfält, bör man utgå ifrån vad som kan stå i fältet och inte i första hand sanera. Ett epost- fält bör kontrolleras om det är en giltig e-postadress och inte börja saneras.

För att kontrollera en vanlig variabel, här *\$data*, i PHP använder man funktionen *filter_var*.

|                                                         |
|---------------------------------------------------------|
| \$safeData = filter_var(\$data,FILTER_SANITIZE_STRING); |

Fler filter hittar du på [<u>https://www.alphacodingskills.com/php/notes/php-filter-types.php</u>](https://www.alphacodingskills.com/php/notes/php-filter-types.php)

## Kryptera lösenord

Självklart skall alltid lösenord och känslig data krypteras. En metod att göra detta är att använda funktionerna ***password_hash*** och ***password_verify***. Här används bcrypt som krypteringsalgoritm i defaultläge.

För att kryptera lösenordet ”12345” kan vi skriva

|                                                    |
|----------------------------------------------------|
| echo **password_hash("12345", PASSWORD_DEFAULT);** |

Detta genererar i mitt fall

|                                                                 |
|-----------------------------------------------------------------|
| \$2y\$10\$YcT3gCMi2H9KZcFQHw0kfOzG.FdWeQqkcjr9mPsWAKxVNTZRWJZWy |

För att kontrollera ett lösenord kan vi skriva

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td>&lt;?php<br />
// Hashkoden för lösenordet '12345'<br />
$hashCode = '$2y$10$YcT3gCMi2H9KZcFQHw0kfOzG.FdWeQqkcjr9mPsWAKxVNTZRWJZWy';<br />
<br />
if(password_verify('12345', $hashCode)){<br />
echo "Rätt lösenord";<br />
}<br />
?&gt;</td>
</tr>
</tbody>
</table>

Se filmen för ett konkret exempel!

## Sessionskapning

Sessionskapning bygger på att en person utifrån kommer över det sessionsid som servern använder i sin kommunikation med klienten. För att försvåra detta bör man förnya denna nyckel vid in- och ut-loggning. I PHP använder man funktionen ***session_regenerate_id***.\
\
**inloggning**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>if(password_verify($_POST['password'], $hashCode) &amp;&amp; $_POST['username']=='admin'){<br />
session_regenerate_id(true);<br />
<br />
$_SESSION['inloggad'] = true;</p>
<p>$_SESSION['user'] = $_POST['username'];<br />
}</p></td>
</tr>
</tbody>
</table>

**Utloggning**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td>&lt;?php<br />
session_start();<br />
<br />
$_SESSION = array(); // Tömmer sessionsarrayen<br />
session_regenerate_id(true); // Kör även session_destroy()<br />
<br />
header("Location: index.php");<br />
?&gt;</td>
</tr>
</tbody>
</table>

## Krypterad kommunikation (TSL eller SSL)

Vi har kvar ett problem att lösa. När man skriver in ett lösenord i ett formulär, så skickas detta okrypterat till servern. För att undvika detta bör man skapa en krypterad anslutning mellan klienten och servern.

I dagsläget är TLS (Transport Layer Security) ett protokoll som stödjer krypterad kommunikation. För att kunna använda detta måste TLS installeras på servern. Man anger då vilka kataloger som skall upprätta en säker anslutning med TLS-protokollet. Eftersom detta ligger utanför denna kurs, kan jag rekommendera att ni gör detta på era serverkurser.

När man besöker en sida med stöd för krypterad kommunikation ser man det i adressfältet. Här står det https istället för http.

# Attacker ![](../.img/04-sakerhet/sakerhet-1.png)

## XSS (Cross Site Scripting)

Denna typ av attack bygger på att man skriver in skadlig kod i ett formulär på exempelvis vårt klotterplank.

När nya besökare besöker klotterplanket kan koden köras. Koden kan radera filer på servern eller dirigera om till en annan webbplats.

Se filmen **“XSS i praktiken”**!

## CSRF (Cross-Site Request Forgery)

Attacker av detta slag bygger på att en person som är inloggad med en aktiv session. Blir omdirigerad till en ny server där data postas till webbplatsen man är inloggad på. Eftersom sessionen säger att allt är ok, är detta möjligt.

### Exempel

Under tiden man sitter inloggad på någon webbplats får man ett mail som ber er klicka på en länk för att titta på nya tillägg på webbplatsen. Länken pekar dock till en sida på en helt annan server som postar ett inlägg på klotterplanket.

#### Åtgärd

Ett enkelt sätt att försvåra detta är att skapa en sessionvariabel med en slumpad sträng, en så kallad “token”.

|                                                         |
|---------------------------------------------------------|
| \$\_SESSION\['CSRFToken'\] = bin2hex(random_bytes(32)); |

I formuläret skapar man sedan ett gömt fält som tilldelas samma värde som sessionsvariabeln.

|  |
|----|
| \<input type = "hidden" name = "CSRFToken" value = \<?php echo \$\_SESSION\['CSRFToken'\] ?\> \> |

När formulärdatan sedan postas kontrollerar man att sessionsvariabelns värde och det postade värdet överenstämmer.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td>if($_SESSION['CSRFToken'] === $_POST['CSRFToken']){<br />
echo "OK!";<br />
}else{<br />
echo "Inte OK!";<br />
}</td>
</tr>
</tbody>
</table>

Det kommer nu bli svårt för en utomstående att gissa vad det gömda fältet <u>måste</u> innehålla eftersom värdet ständigt ändras.

Se filmen **“CSRF i praktiken”** för fullständig kod

Metoden gör att även problemet med siduppdateringar försvinner.

### Problem

<span class="mark">Det kan ibland uppstå problem med sessionsvariabeln som lagrar CSRFToken värdet då man "mixar" html och php.</span>

<span class="mark">Detta beror på att favicon-bilden saknas och då körs ett nytt anrop i bakgrunden. Värdet på sessionsvariabeln förändras och kontrollen kommer misslyckas.</span>

<span class="mark">Om ni får problem med detta är det bara att inuti head-taggen lägga till:\
</span>

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>&lt;head&gt;<br />
&lt;link href="data:," rel="icon"&gt;<br />
&lt;/head&gt;</p>
</blockquote></td>
</tr>
</tbody>
</table>

<span class="mark">\
eller helt enkelt lägga till en favicon.\
</span>

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>&lt;head&gt;<br />
&lt;link href="./favicon.png" rel="icon" type="image/png"&gt;<br />
&lt;/head&gt;</p>
</blockquote></td>
</tr>
</tbody>
</table>

<span class="mark">\
OBS! Detta händer enbart om sesssionsvariabeln skapas av php inuti html-kod.</span>

## LFI (Local File Inclusion)

Denna typ av attack används för att komma åt lokala filer på servern. Om vi vår PHP-mall hade inkluderat filer på följande sätt hade vi fått problem Om någon anropar sidan med

index.php?page=../../../include/pwd.php

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>&lt;main&gt;</p>
<p>&lt;section&gt;</p>
<p>&lt;!-- Lägg in innehållet här --&gt;</p>
<p>&lt;?php</p>
<p>$page = "start.php";</p>
<p>if (isset($_GET ['page']))</p>
<p>$page = $_GET ['page'];</p>
<p>include ($page);</p>
<p>?&gt;</p>
<p>&lt;/section&gt;</p>
<p>&lt;/main&gt;</p></td>
</tr>
</tbody>
</table>

Det som hade inkluderats är lösenordsfilen som ligger utanför webbrooten. Inte bra!
