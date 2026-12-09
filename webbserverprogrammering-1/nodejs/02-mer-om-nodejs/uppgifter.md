## Teoriuppgifter

Lämna in dessa uppgifter digitalt enligt instruktion i klassrummet.

1.  Beskriv likheter och skillnader mellan **UTF-8** och **ASCII**.

2.  Visa med kodexempel i JavaScript hur du:

    1.  skapar ett objekt och lägger till en ny egenskap (nyckel/värde)

    2.  skriver ut alla nycklar och värden i ett objekt i en EJS-vy med en loop.

3.  Vad är skillnaden mellan \<%= data %\> och \<%- data %\> i EJS, och vilken ska du alltid använda när du skriver ut data som en användare har matat in? Motivera!

4.  Om du endast ska skriva ut siffror på en webbsida, behöver du ändå ange vilken teckenkodning (\<meta charset="UTF-8"\>) som används? Motivera! Här får du undersöka och tänka.

## Praktiska uppgifter

Utgå från projektmallen docker-node-mysql-basic. När du är färdig med uppgifterna ska dessa redovisas för din lärare.

### Uppgift 1

Skapa en route i www/server.js och en EJS-vy som skriver ut talen 1.0 till 5.0 i steg om 0.1 (d.v.s. 1.0, 1.1, 1.2, …, 5.0).

Använd både en for-loop och en while-loop på samma sida – alltså samma utskrift två gånger! *(Tips: Använd .toFixed(1) för att undvika avrundningsfel med flyttal i JavaScript.)*

### Uppgift 1

Skriv ut innehållet i arrayen

|                                                             |
|:------------------------------------------------------------|
| **const** personArray = \["Henrik", "Lisa", "Jan", "Eva"\]; |

på en .ejs sida.

### Uppgift 3

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><strong>const</strong> page = {<br />
head: "Välkommen",<br />
main: "Detta är innehållet på min sida",<br />
footer: "Min sidfot"<br />
};</td>
</tr>
</tbody>
</table>

Ta objektet ovan, skicka det från en route i www/server.js till en EJS-vy och skriv ut allt innehåll i objektet med en loop.

### Uppgift 4

Fortsätt på teorins matematikfunktioner. Lägg till funktioner för **subtraktion** (subtract) och **division** (divide) och exportera dem med export. Alla matematikfunktioner ska ligga i en och samma separata modul (www/utils/math.js). Importera sedan funktionerna i www/server.js med import och skicka resultaten till en EJS-vy.

### Uppgift 5

Skapa ett formulär i en EJS-vy som läser in användardata om en person som ska ha ett tänkt konto på er webbplats. Följande fält ska finnas med:

- Förnamn (firstName)

- Efternamn (surName)

- Användarnamn (userName)

- Lösenord (passWord)

När man klickar på skicka-knappen ska datan skickas till en POST-route i www/server.js som:

- Kontrollerar att alla fält är ifyllda och inte bara innehåller mellanslag.

- Omdirigerar tillbaka till sidan med formuläret med res.redirect('/') om något fält saknas.

- Filtrerar bort mellanslag i kanterna (.trim()), backslash-tecken (\\) och HTML-taggar.

- Renderar en EJS-vy som säkert skriver ut förnamn, efternamn, användarnamn och lösenord med \<%= ... %\>.

### Uppgift 6

Gör endast denna uppgift om du inte vill göra uppgifterna nedan av svårare karaktär.

- Skapa ett inloggningsformulär med användarnamn och lösenord.

- I POST-routen i www/server.js kontrollerar mot ett hårdkodat, användarnamn och lösenord.

- Vid rätt uppgifter visas en välkomstsida; vid fel uppgifter omdirigeras man tillbaka till formuläret.

### ↗ Uppgift 6

Gör samma inloggningslösning som i uppgiften ovan, men lagra användarens uppgifter i ett JavaScript-objekt (med egenskaper som firstName, surName, userName och passWord).

### ↑ Uppgift 7

Här får du stor frihet i hur du löser uppgiften.

- Använd vanliga JavaScript-objekt där minst userName och passWord ingår som egenskaper.

- Skapa en JSON-fil (www/data/users.json) med ett antal användare, se exemplet i slutet av teorin. (Om detta blir för svårt kan du skapa en array med användarobjekt direkt i koden eller i en separat modul.)

- Skapa ett formulär som gör det möjligt att logga in med användarnamn och lösenord.

- Formulärets användarnamn och lösenord ska testas. Om en användare med rätt lösenord finns i listan/filen ska du skriva ut all information om den användaren i en EJS-vy. I annat fall ska man omdirigeras tillbaka till formuläret.

- Beakta olika säkerhetsaspekter (tvätta indata och använd \<%= ... %\> vid utskrift).

#### Frivillig uppgift för bedömning enligt betygskriterierna C–A

- Placera mappen med användarfilen (www/data/) utanför www/public/ så att filen inte kan nås direkt via webbläsaren.

- Vidareutveckla applikationen så att nya användare kan läggas till i JSON-filen via ett registreringsformulär.

**Kort pseudokod för att lägga in nya användare i filen:**

1.  Läs in namn, användarnamn och lösenord från formuläret och tvätta datan (.trim(), ta bort \\ och HTML-taggar).

2.  Läs in JSON-filen med användare till en array (personArray) med fs.readFile() och JSON.parse().

3.  Skapa ett nytt JavaScript-objekt med egenskaperna firstName, surName, userName och passWord.

4.  Lägg till det nya objektet i arrayen (personArray.push(...)).

5.  Spara arrayen (personArray) tillbaka till filen med fs.writeFile() och JSON.stringify(personArray, null, 2).
