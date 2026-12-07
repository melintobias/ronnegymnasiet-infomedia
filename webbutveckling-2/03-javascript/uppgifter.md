# DOM, API och JavaScript, uppgifter

## JavaScript Grunder

### **Uppgifter av repetitions lik karaktär (kan gå direkt till uppgift 6)**

### Uppgift 1

På denna uppgift går det bra om Javascripten ligger direkt i koden. Skapa en array med fem namn. Skriv sedan ut dessa så att varje namn hamnar inuti ett p-element (som du skapar i javascript-kod).

Placera koden där p-elementen skall ligga så blir livet enklare. Lösningen kan ske på olika sätt.

### Uppgift 2

Skapa en sida som visar en del av en text inuti ett aside-element. När musen placeras över texten skall den visas i sin helhet. Använd ***mouseenter*** och ***mouseleave***.

Exempel 6 i teorin är en bra utgångspunkt för att lösa denna uppgift.

Prova byta ut ***mouseenter*** mot ***mouseover***. Vad händer?

### Uppgift 3

Skapa ett formulär med två textfält. Formuläret skall beräkna summan av två heltal när man klickar på knappen.

### Uppgift 4

Skapa ett formulär med ett textfält och två lösenordsfält. När man klickar på knappen (submit) skall textfältet kontrolleras att det inte är tom. Du skall även kontrollera att de båda lösenordsfälten matchar varandra och inte är tomma. Om fel uppstår skall detta meddelas med en alert-ruta som talar om felet. Formuläret skall naturligtvis inte skicka något om fel uppstår.

### Uppgift 5

Skapa en html-sida med 5 p-element. Lägg in valfri text i dessa.

1)  Skriv i javascript så att elementen byter till grå bakgrundsfärg då man håller musen över ett specifikt p-element. Använd ***mouseenter*** och ***mouseleave*** som händelser.

2)  Du skall nu kunna lägga till nya p-element i din html-fil och dessa skall fungera utan att ändra i JavaScript-koden.

3)  Gör så att du använder anonyma arrow-funktioner istället.

##

## JavaScript Fördjupning

### Uppgift 6

Denna uppgift bygger på "Skapa html-element dynamiskt med JavaScript" i teorin. Du skall skapa en webbsida enligt DOM-trädet nedan. Rutor med heldragna kantlinjer skapar du med ren html. Med JavaScript skall du sedan lägga till de noder som har prickiga kantlinjer. Alla nya element skall ha någon form av text-innehåll.

**Tips!** Använd prepend för h2.

![](../.img/03-javascript/uppgifter-1.png)

### ⬈Uppgift 7

1)  Skapa en webbsida enligt DOM-trädet nedan. Rutor med heldragna kantlinjer skapar du med ren html. Med JavaScript skall du sedan lägga till de noder som har prickiga kantlinjer. Alla nya element skall ha någon form av text-innehåll.

2)  Se till att det nya innehållet skapas först då man "klickar" på något av webbsidans element. Valfritt hur du löser detta.

![](../.img/03-javascript/uppgifter-1.png)

### Uppgift 8

Skapa en enkel meny. Alla li eller a skall läsas in i en array. Skapa händelselyssnare till de olika menyalternativen som gör bakgrunden till grön då musen "hovrar" över. Händelselyssnare skall skapas med for-of eller forEach.

TIPS!

Använd Array.from() om du tänker använda forEach()

### Uppgift 9

Skapa och exportera en funktion ***sum*** som tar emot två parametrar i en separat fil, ***summa.js***. Funktionen skall vara asynkron. Utgå från koden nedan.

Skapa även en fil [***multiply.js***](http://multiply.js) som innehåller en anonym asynkron funktion som tar emot två tal och returnerar produkten. Utvidga så att applikationen även kan multiplicera två tal.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;!DOCTYPE html&gt;</p>
<p>&lt;html lang="sv"&gt;</p>
<p>&lt;head&gt;</p>
<p>&lt;meta charset="UTF-8"&gt;</p>
<p>&lt;meta name="viewport" content="width=device-width, initial-scale=1.0"&gt;</p>
<p>&lt;title&gt;Math&lt;/title&gt;</p>
<p>&lt;/head&gt;</p>
<p>&lt;body&gt;</p>
<p>&lt;main&gt;</p>
<p>&lt;input type="number" id="n1"&gt; + &lt;input type="number" id="n2"&gt; = &lt;output id="result"&gt;&lt;/output&gt;</p>
<p>&lt;button id="calcBtn"&gt;Summera&lt;/button&gt;</p>
<p>&lt;/main&gt;</p>
<p>&lt;/body&gt;</p>
<p>&lt;script&gt;</p>
<p>// Kod här!</p>
<p>&lt;/script&gt;</p>
<p>&lt;/html&gt;</p></td>
</tr>
</tbody>
</table>

## JavaScript och API

### Uppgift 10

Skapa och testa de olika endpointsen i API:et company. API:et är väl beskrivet i Teorin och i filmerna.

### Uppgift 11

Du skall nu hämta data från ett externt API. Uppgiften blir att hämta alla länder som börjar med bokstaven **S**. Skriv sedan ut länder med invånarantal som i uppgift 9.

För att anropa API:et och få ut alla länder skriver man

|                                                  |
|:-------------------------------------------------|
| https://data.egyweb.se/api/getCountry.php?name=s |

Börja med att testa anropet ovan direkt i webbläsaren.

### Uppgift 12

Uppgiften är att skapa en tabell över SDHL **eller** SHL. D.v.s hockeyligan för damer eller herrar.

API SHL: [<u>https://data.egyweb.se/api/shl/</u>](https://data.egyweb.se/api/shl/)\
API SDHL: [<u>https://data.egyweb.se/api/sdhl/</u>](https://data.egyweb.se/api/sdhl/)

Exempel SHL: [<u>https://data.egyweb.se/api/shl/exampleView.php</u>](https://data.egyweb.se/api/shl/exampleView.php)\
Exempel SDHL: [<u>https://data.egyweb.se/api/sdhl/exampleView.php</u>](https://data.egyweb.se/api/sdhl/exampleView.php).

Du kan utgå från mallen shl.html nedan.

**Tips!** För att förenkla när du skapar tabellrader kan varje tr populeras med hjälp av innerHTML.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>row.innerHTML = `</p>
<p>&lt;td&gt;${team.Rank}&lt;/td&gt;</p>
<p><strong>// Övrig data (td)</strong></p>
<p>&lt;td&gt;${team.Diff}&lt;/td&gt;</p>
<p>&lt;td&gt;${team.Points}&lt;/td&gt;</p>
<p>`;</p></td>
</tr>
</tbody>
</table>

**Mall (shl.html)**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;!DOCTYPE html&gt;</p>
<p>&lt;html lang="sv"&gt;</p>
<p>&lt;head&gt;</p>
<p>&lt;meta charset="UTF-8"&gt;</p>
<p>&lt;meta name="viewport" content="width=device-width, initial-scale=1.0"&gt;</p>
<p>&lt;title&gt;SHL eller SDHL Tabell&lt;/title&gt;</p>
<p>&lt;style&gt;</p>
<p>body {</p>
<p>font-family: Arial, sans-serif;</p>
<p>margin: 20px;</p>
<p>}</p>
<p>table {</p>
<p>width: 100%;</p>
<p>border-collapse: collapse;</p>
<p>margin-top: 20px;</p>
<p>}</p>
<p>th,</p>
<p>td {</p>
<p>border: 1px solid #ddd;</p>
<p>padding: 8px;</p>
<p>text-align: center;</p>
<p>}</p>
<p>th {</p>
<p>background-color: #f2f2f2;</p>
<p>font-weight: bold;</p>
<p>}</p>
<p>tr:nth-child(even) {</p>
<p>background-color: #f9f9f9;</p>
<p>}</p>
<p>tr:hover {</p>
<p>background-color: #f5f5f5;</p>
<p>}</p>
<p>.team-logo {</p>
<p>width: 30px;</p>
<p>height: 30px;</p>
<p>vertical-align: middle;</p>
<p>margin-right: 5px;</p>
<p>}</p>
<p>.team {</p>
<p>text-align: left;</p>
<p>}</p>
<p>&lt;/style&gt;</p>
<p>&lt;/head&gt;</p>
<p>&lt;body&gt;</p>
<p>&lt;h1&gt;SHL eller SDHL Tabell&lt;/h1&gt;</p>
<p>&lt;h2&gt;&lt;/h2&gt;</p>
<p>&lt;table id="standingsTable"&gt;</p>
<p>&lt;thead&gt;</p>
<p>&lt;tr&gt;</p>
<p>&lt;th&gt;Rank&lt;/th&gt;</p>
<p>&lt;th class="team"&gt;Lag&lt;/th&gt;</p>
<p>&lt;th&gt;GP&lt;/th&gt;</p>
<p>&lt;th&gt;W&lt;/th&gt;</p>
<p>&lt;th&gt;OTW&lt;/th&gt;</p>
<p>&lt;th&gt;L&lt;/th&gt;</p>
<p>&lt;th&gt;OTL&lt;/th&gt;</p>
<p>&lt;th&gt;G&lt;/th&gt;</p>
<p>&lt;th&gt;GA&lt;/th&gt;</p>
<p>&lt;th&gt;Diff&lt;/th&gt;</p>
<p>&lt;th&gt;Poäng&lt;/th&gt;</p>
<p>&lt;/tr&gt;</p>
<p>&lt;/thead&gt;</p>
<p>&lt;tbody id="standingsBody"&gt;&lt;/tbody&gt;</p>
<p>&lt;/table&gt;</p>
<p>&lt;/body&gt;</p>
<p>&lt;script&gt;</p>
<p>&lt;/script&gt;</p>
<p>&lt;/html&gt;</p></td>
</tr>
</tbody>
</table>

### Uppgift 13

Testa exemplet under rubriken "[<u>fetch med metoden post</u>](https://docs.google.com/document/d/1FUs6-Hs8lweHVFuIe0EV8_HBCQtxDc9PhQ4BJzQO-2c/edit#bookmark=id.28vdxu1564li)" i teorin.
