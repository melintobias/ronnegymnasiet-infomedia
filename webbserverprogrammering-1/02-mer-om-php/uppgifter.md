##  Teoriuppgifter

*Lämnas in dessa uppgifter i Fronter.*

1.  Beskriv likheter och skillnader mellan UTF-8 och ASCII.

2.  Vad är mb\_-funktioner i PHP?

3.  Visa med exempel hur du

    1.  skapar och lägger till värden i en associativ-array

    2.  skriver ut alla värden och nycklar i en associativ-array

4.  Vad gör funktionen ***htmlspecialchars***?

5.  Om jag endast skall skriva ut siffror, behöver jag då ange vilken teckenkodning som används? Motivera! Här får du undersöka och tänka, alternativt använda google.

## Praktiska uppgifter

När du är färdig med uppgifterna skall dessa redovisas för din lärare. Se till att du blir markerad som färdig i fronter.

### Uppgift 1

Visa hur funktionen strip_tags fungerar om du vill tillåta vissa taggar. Vilken nackdel finns det med att tillåta vissa taggar? [<u>Exempel</u>](https://www.w3schools.com/php/func_string_strip_tags.asp)

### Uppgift 2

Gör ett program i PHP som skriver ut talen 1.0 till 5.0 i steg om 0.1. D v s 1.0, 1.1, 1.2, …, 5.0.\
Använd **for** och **while** loopen. D.v.s. samma sak två gånger!

### Uppgift 3

<table>
<tbody>
<tr>
<td><blockquote>
<p>$page["head"] = "&lt;h1&gt;Välkommen&lt;/h1&gt;";<br />
$page["main"] = "&lt;p&gt;Detta är innehållet på min sida&lt;/p&gt;";<br />
$page["footer"] = "&lt;hr&gt;&lt;p&gt;Min sidfoot&lt;/p&gt;";</p>
</blockquote></td>
</tr>
</tbody>
</table>

Ta koden ovan och skapa en PHP-sida som skriver ut allt innehåll i den associativa arrayen med en foreach-loop.

### Uppgift 4

Fortsätt på teorins matematikfunktioner. Lägg till funktioner för division och subtraktion. Alla matematikfunktioner skall ligga i en och samma separata fil. Skapa sedan en php-fil som inkluderar och använder funktionerna.

### Uppgift 5

Skapa ett formulär som läser in användardata om en person som skall ha ett tänkt konto på er webbplats.

Följande data är lämplig

- Förnamn

- Efternamn

- Användarnamn

- Lösenord

När man klickar på skicka knappen skall all information skickas till en PHP-sida som.

- Säkrar att anropet av PHP-sidan anropas från rätt sida (sidan med formuläret). Använd ***isset()***.

- Skyddar mot skadlig kod (strip_tags eller htmlspecialchars) och filtrerar bort mellanslag och backslash-tecken.

- Omdirigeras tillbaka till sidan med formuläret om något går fel. header("location: ...");

- Skriver ut förnamn, efternamn, användarnamn och lösenord

### Uppgift 6

Skapa i en separat fil en funktion med namnet ***cleanData(\$data)*** som tar emot parametern ***\$data***. Funktionen skall rensa ***\$data*** från skadlig kod och ta bort eventuella mellanslag och backslash-tecken. Därefter returneras den filtrerade datan.

Du skall nu använda funktionen i **uppgift 5** istället för att rensa den skadlig kod direkt i koden.

### Uppgift 7

Gör samma sida som i **uppgift 5/6**, men nu skall php-koden ligga på samma sida som formuläret. När man klickar på skicka-knappen skall sidan anropa sig själv.

Självklart skall du fortfarande includera funktionen ***cleanData***.

Tips!

Om man i form taggen inte anger action, så anropar sidan sig självt.

### Uppgift 8

***Gör endast denna uppgift om du inte vill göra uppgifterna nedan av svårare karaktär.***

Implementera exemplet i filmen [<u>Login med PHP</u>](https://youtu.be/w87N5kpxzvQ).

Lägg till så att du filtrera bort mellanslag, backlslash-tecken och skadlig kod från användarnamnet.

### ↗Uppgift 8

Gör samma sida som i uppgiften ovan, men skapa en klass ***User*** som används till att lagra användardata.

### ↑Uppgift 9

Här får du stor frihet i hur du löser uppgiften.

- Använd klassen Person eller egen klass. Dock skall användarnamn och lösenord ingå som egenskaper

- Skapa en fil med ett antal användare, se exemplet i slutet av teorin.\
  *Om detta blir för svårt kan du skapa en php-fil där ett antal instanser av klassen skapas i en array, se filmen [<u>Login med PHP</u>](https://youtu.be/w87N5kpxzvQ).*

- Skapa ett formulär som gör det möjligt att man kan logga in med användarnamn och lösen.

- Formulärets användarnamn och lösenord skall testas. Om användare med rätt lösenord finns i filen skall du skriva ut all information om den användaren. I annat fall skall man omdirigeras till formuläret.

- Beakta olika säkerhetsaspekter.

#### Frivillig uppgift för bedömning enligt kunskapskraven C-A

- Placera filen med användare utanför webbroten (public) men innanför www-katalogen..

- Vidareutveckla så att ny användare kan läggas till i filen.\
  Detta sker med ett formulär där nya användare kan skrivas in. PHP-koden skall därefter ta information från formuläret och lägga till användaren i filen.

***För att lägga in nya användare i filen. Kort pseudokod***

- Läs in namn, användarnamn och lösenord från formuläret i nya variabler.

- Läs in filen (med användare) i en array (personArray).

- Skapa en ny instans av klassen Person (eller vad du döpt din klass till).

- Lägg till den nya instansen till arrayen (personArray)

- Spara arrayen (personArray) till fil (med samma namn som tidigare)
