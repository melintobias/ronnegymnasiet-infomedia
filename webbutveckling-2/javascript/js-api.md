**Börja med att i webbläsaren installera ett plugin som kan hantera json-formatet. Till Chrome/Chromium finns [<span class="mark"><u>JSON-formatter Chromium</u></span>](https://chromewebstore.google.com/detail/json-formatter/bcjindcccaagfpapjjmafapmmgkkhgoa)**[^1]**. Detta då vi kommer arbeta mycket med detta format i momentet.**

# API

Ett **API** (**A**pplication **P**rogramming **I**nterface) är ett gränssnitt som låter olika program eller system kommunicera med varandra. Det fungerar som en mellanhand som tillåter att data delas på ett strukturerat sätt, t.ex. att en webbsida hämtar data från en server.

## Rest API

Ett **Rest API** är ett sätt för olika system att kommunicera över internet, oftast med HTTP-förfrågningar.

Vid anrop används olika metoder, GET, POST, PUT, PATCH och DELETE. Metoden måste anges vid API-anrop. Default är GET-metoden som inte behöver anges vid anropet.

Många API:er går att testa direkt i webbläsaren (med metoden GET). Webbläsaren anropar API:et som levererar tillbaka ett resultat. Testa med kursens egna test-api:er.

**Exempel 1**

Nedan anropas [<u>https://data.egyweb.se/api/getName.php</u>](https://data.egyweb.se/api/getName.php). API:et returnerar namnet "Henrik Bygren".

![](../img/javascript/js-api-1.png)

**Exempel 2** (skicka data till API:et)

API-anropet [<u>https://data.egyweb.se/api/celsiusToFahrenheit.php?temp=20</u>](https://data.egyweb.se/api/celsiusToFahrenheit.php?temp=20) skickar temp = 20 med till API:et som konverterar temperaturen (20) till grader fahrenheit (68).

![](../img/javascript/js-api-2.png)

## End-points

För att klargöra begreppen kallas de olika sökvägarna för API:ets olika endpoints. Om man går in i [<u>https://data.egyweb.se/api/world/</u>](https://data.egyweb.se/api/world/) så utgör detta själva API:et. De tre filerna är API:ets olika endpoints.

![](../img/javascript/js-api-3.png)

## Postman och EchoAPI

För att testa olika API:er, med andra metoder än GET, kan man installera pluginet ***Postman*** eller EchoAPI i VS Code. Postman, som är det mest kända, kräver att man skapar ett konto. EhcoAPI kräver ingen inloggning och är den jag rekommenderar att använda i kursen.

## API med JavaScript

Vi kommer använda JavaScript för att "kommunicera" med API:n. I webbserverkursen skapar vi egna API i valfritt språk

**Arbetsgången**

En webbsida med JavaScript "anropar" ett API (eg. end point). API svarar med ett resultat på förfrågan i JSON-formatet. JavaScript:en uppdaterar sidan med datan från API:et.

# JSON (JavaScript Object Notation)

JSON är ett lättläst format för att skicka och ta emot data i REST API:er och strukturerar data och datautbyte. JSON är "de facto" standard för webbutvecklare och programmerare.

JSON är det format som JavaScript lagrar sina objekt.

## Struktur och enkla json-objekt

Vi kommer att fokusera på JSON eftersom det idag är det vanligaste formatet vid datautbyte. Vid ett API- anrop är det vanligt att resultatet levereras i json-format.

Därför är det viktigt att kunna hantera json med JavaScript.

Ett JSON-objekt skrivs mellan två klamrar ”{ }”.

I JSON struktureras objektets data med en tillhörande nyckel. Varje nyckel - data separeras med ett komma.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>{"nyckel": "värde"}</p>
</blockquote></td>
</tr>
</tbody>
</table>

Självklart kan ett objekt innehålla flera värden. Dessa separeras då med ett kommatecken.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>{"nyckel_1": "värde_1", "nyckel_2": "värde_2", "nyckel_3": "värde_3"}</p>
</blockquote></td>
</tr>
</tbody>
</table>

Samma som ovan men med ett verkligt innehåll.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>{<strong>"id"</strong>: <strong>1</strong>,<strong>"namn"</strong>:<strong>"Henrik Bygren"</strong>,<strong>"telefon"</strong>:<strong>"234 23"</strong>}</p>
</blockquote></td>
</tr>
</tbody>
</table>

För att konvertera en json-sträng till ett json-objekt i JavaScript skriver man

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p><strong>let <em>jsonObj </em></strong>= <em><strong>JSON</strong></em>.parse(<strong>'{"id": 1,"namn":"Henrik Bygren","telefon":"234 23"}'</strong>);</p>
</blockquote></td>
</tr>
</tbody>
</table>

För att komma åt de olika värdena i objektet

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p><em><strong>jsonObj</strong></em>.<strong>id</strong></p>
<p><em><strong>jsonObj</strong></em>.namn</p>
<p><em><strong>jsonObj</strong></em>.telefon</p>
</blockquote></td>
</tr>
</tbody>
</table>

### Exempel 1

Nedan visar ett praktiskt exempel på hur vi kan läsa in ett json-objekt och skriva ut innehållet. Funktionen JSON.parse() används för att omvandla vår sträng till ett JSON-objekt. Egentligen hade den i detta fall inte behövts.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>&lt;!DOCTYPE <strong>html</strong>&gt;<img src="../img/javascript/js-api-4.png" /></p>
<p>&lt;<strong>html lang="sv"</strong>&gt;</p>
<p>&lt;<strong>head</strong>&gt;</p>
<p>&lt;<strong>meta charset="UTF-8"</strong>&gt;</p>
<p>&lt;<strong>title</strong>&gt;JSON&lt;/<strong>title</strong>&gt;</p>
<p>&lt;/<strong>head</strong>&gt;</p>
<p>&lt;<strong>body</strong>&gt;</p>
<p>&lt;<strong>script</strong>&gt;</p>
<p><strong>let <em>jsonObj </em></strong>= <em><strong>JSON</strong></em>.parse(<strong>'{"id": 1,"namn":"Henrik Bygren","telefon":"234 23"}'</strong>);</p>
<p><em><strong>document</strong></em>.write(<em><strong>jsonObj</strong></em>.<strong>id</strong>);</p>
<p><em><strong>document</strong></em>.write(<strong>'&lt;br&gt;'</strong>);</p>
<p><em><strong>document</strong></em>.write(<em><strong>jsonObj</strong></em>.namn);</p>
<p><em><strong>document</strong></em>.write(<strong>'&lt;br&gt;'</strong>);</p>
<p><em><strong>document</strong></em>.write(<em><strong>jsonObj</strong></em>.telefon);</p>
<p>&lt;/<strong>script</strong>&gt;</p>
<p>&lt;/<strong>body</strong>&gt;</p>
<p>&lt;/<strong>html</strong>&gt;</p>
</blockquote></td>
</tr>
</tbody>
</table>

## JSON-array

Ofta kommer json i form av en array av json-objekt. En sådan array kan se ut som nedan

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>[{<strong>"id"</strong>:<strong>1</strong>,<strong>"namn"</strong>:<strong>"Henrik Bygren"</strong>,<strong>"telefon"</strong>:<strong>"234 23"</strong>},</p>
<p>{<strong>"id"</strong>:<strong>2</strong>,<strong>"namn"</strong>:<strong>"Mia Larsson"</strong>,<strong>"telefon"</strong>:<strong>"233 22"</strong>},</p>
<p>{<strong>"id"</strong>:<strong>3</strong>,<strong>"namn"</strong>:<strong>"Karl Johansson"</strong>,<strong>"telefon"</strong>:<strong>"322 33"</strong>}]</p>
</blockquote></td>
</tr>
</tbody>
</table>

Arrayen innesluts mellan \[ och \]. Varje json-objekt separeras med ett komma-tecken.

Koden nedan visar hur vi läser in en json-array.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p><strong>let <em>jsonObj </em></strong>= <em><strong>JSON</strong></em>.parse(<strong>'[{"id":1,"namn":"Henrik Bygren","telefon":"234 23"},{"id":2,"namn":"Mia Larsson","telefon":"233 22"},{"id":3,"namn":"Karl Johansson","telefon":"322 33"}]'</strong>);</p>
</blockquote></td>
</tr>
</tbody>
</table>

Fört att komma åt det tredje objektet med index "namn" skriver man

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p><em><strong>jsonObj</strong></em>[<em><strong>2</strong></em>].namn;</p>
</blockquote></td>
</tr>
</tbody>
</table>

### Exempel 2

Praktiskt exempel som kan testköras i webbläsaren

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>&lt;!DOCTYPE <strong>html</strong>&gt;<img src="../img/javascript/js-api-4.png" /></p>
<p>&lt;<strong>html lang="sv"</strong>&gt;</p>
<p>&lt;<strong>head</strong>&gt;</p>
<p>&lt;<strong>meta charset="UTF-8"</strong>&gt;</p>
<p>&lt;<strong>title</strong>&gt;JSON - Array&lt;/<strong>title</strong>&gt;</p>
<p>&lt;/<strong>head</strong>&gt;</p>
<p>&lt;<strong>body</strong>&gt;</p>
<p>&lt;<strong>script</strong>&gt;</p>
<p><strong>let <em>jsonObj </em></strong>= <em><strong>JSON</strong></em>.parse(<strong>'[{"id":1,"namn":"Henrik Bygren","telefon":"234 23"},{"id":2,"namn":"Mia Larsson","telefon":"233 22"},{"id":3,"namn":"Karl Johansson","telefon":"322 33"}]'</strong>);</p>
<p><strong>for</strong>(<strong>let <em>i </em></strong>= 0; <em><strong>i</strong></em> &lt; <em><strong>jsonObj</strong></em>.<strong>length</strong>; <em><strong>i</strong></em>++){</p>
<p><em><strong>document</strong></em>.write(<em><strong>jsonObj</strong></em>[<em><strong>i</strong></em>].<strong>id</strong>);</p>
<p><em><strong>document</strong></em>.write(<strong>'&lt;br&gt;'</strong>);</p>
<p><em><strong>document</strong></em>.write(<em><strong>jsonObj</strong></em>[<em><strong>i</strong></em>].namn);</p>
<p><em><strong>document</strong></em>.write(<strong>'&lt;br&gt;'</strong>);</p>
<p><em><strong>document</strong></em>.write(<em><strong>jsonObj</strong></em>[<em><strong>i</strong></em>].telefon);</p>
<p><em><strong>document</strong></em>.write(<strong>'&lt;hr&gt;'</strong>);</p>
<p>}</p>
<p>&lt;/<strong>script</strong>&gt;</p>
<p>&lt;/<strong>body</strong>&gt;</p>
<p>&lt;/<strong>html</strong>&gt;</p>
</blockquote></td>
</tr>
</tbody>
</table>

## Nästlade JSON-objekt

Många gånger när man anropar ett API får man tillbaka ett json-objekt som vid första anblick har en komplicerad struktur. Detta beroende på att det kan finnas objekt i objekt som i sin tur består av arrayer.

Nedan visas ett exempel på en mer sammansatt struktur. Jag har valt att själv skapa indrag från originalfilen för att få en enklare och mer läsbar struktur.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>[</strong></p>
<blockquote>
<p><strong>{</strong></p>
<p>"pid":2,</p>
<p>"uid":"faffa3ed-da9d-4c31-a655-5dd1ee1e47e9",</p>
<p>"post_txt":"Hej node","date":"2022-10-21 06:23:20",</p>
<p>"firstname":"Henrik",</p>
<p>"surname":"Bygren",</p>
<p>"comments": <strong>[</strong></p>
<p><strong>{</strong></p>
<p>"comment_txt":"Funkar",</p>
<p>"date":"2022-10-21 06:26:08",</p>
<p>"uid":"caada3ed-da9d-4c31-a655-5dd1ee1e47e9",</p>
<p>"firstname":"Lisa",</p>
<p>"surname":"Johansson"</p>
<p><strong>}</strong>,</p>
<p><strong>{</strong></p>
<p>"comment_txt":"Kul att det fungerar även för dig",</p>
<p>"date":"2022-10-18 03:01:15",</p>
<p>"uid":"faffa3ed-da9d-4c31-a655-5dd1ee1e47e9",</p>
<p>"firstname":"Henrik",</p>
<p>"surname":"Bygren"</p>
<p><strong>}</strong></p>
<p><strong>]</strong></p>
<p><strong>}</strong>,</p>
<p><strong>{</strong></p>
<p>"pid":7,</p>
<p>"uid":"faffa3ed-da9d-4c31-a655-5dd1ee1e47e9",</p>
<p>"post_txt":"I kväll skall jag på fest!",</p>
<p>"date":"2022-10-18 02:50:22",</p>
<p>"firstname":"Henrik",</p>
<p>"surname":"Bygren",</p>
<p>"comments": <strong>[</strong></p>
<p><strong>{</strong></p>
<p>"comment_txt":"Intressant!",</p>
<p>"date":"2022-10-18 03:01:15",</p>
<p>"uid":"caada3ed-da9d-4c31-a655-5dd1ee1e47e9",</p>
<p>"firstname":"Lisa",</p>
<p>"surname":"Johansson"</p>
<p><strong>}</strong></p>
<p><strong>]</strong></p>
<p><strong>}</strong></p>
</blockquote>
<p><strong>]</strong></p></td>
</tr>
</tbody>
</table>

Exemplet ovan visar resultatet av ett API-anrop från databasen EgyTalk som vi arbetar med i Webbserverkursen. Objektet eller rättare sagt arrayen med objekt innehåller alla postade inlägg av användaren "Henrik Bygren" med tillhörande kommentarer.

Ar estår av två poster (på position 0 och 1 i arrayen). Varje post har i sin tur en array med tillhörande kommentarer, comments.

För att skriva ut alla poster med tillhörande kommentarer. JSON-datan ovan är komprimerad och variabeln ***posts*** i koden nedan refererar till den.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;!DOCTYPE html&gt;<img src="../img/javascript/js-api-4.png" /></p>
<p>&lt;html lang="sv"&gt;</p>
<p>&lt;head&gt;</p>
<p>&lt;meta charset="UTF-8"&gt;</p>
<p>&lt;title&gt;Poster i json-format&lt;/title&gt;</p>
<p>&lt;/head&gt;</p>
<p>&lt;body&gt;</p>
<p>&lt;script&gt;</p>
<p>let posts = JSON.parse<br />
('[{"pid":2,"uid":"faffa3ed-da9d-4c31-a655-5dd1ee1e47e9","post_txt":"Hej node","date":"2022-10-21 06:23:20","firstname":"Henrik","surname":"Bygren","comments": [{"comment_txt":"Funkar","date":"2022-10-21 06:26:08","uid":"caada3ed-da9d-4c31-a655-5dd1ee1e47e9","firstname":"Lisa","surname":"Johansson"},{"comment_txt":"Kul att det fungerar även för dig","date":"2022-10-18 03:01:15","uid":"faffa3ed-da9d-4c31-a655-5dd1ee1e47e9","firstname":"Henrik","surname":"Bygren"}]},{"pid":7,"uid":"faffa3ed-da9d-4c31-a655-5dd1ee1e47e9","post_txt":"I kväll skall jag på fest!","date":"2022-10-18 02:50:22","firstname":"Henrik","surname":"Bygren","comments": [{"comment_txt":"Intressant!","date":"2022-10-18 03:01:15","uid":"caada3ed-da9d-4c31-a655-5dd1ee1e47e9","firstname":"Lisa","surname":"Johansson"}]}]');</p>
<p>for (let i = 0; i &lt; posts.length; i++) {</p>
<p>document.write("namn: " + posts[i].firstname + " " + posts[i].surname);</p>
<p>document.write('&lt;br&gt;');</p>
<p>document.write("datum: " + posts[i].date);</p>
<p>document.write('&lt;br&gt;');</p>
<p>document.write('---- TEXT ----&lt;br&gt;');</p>
<p>document.write("post: " + posts[i].post_txt) + "&lt;br&gt;";</p>
<p>// Skriver ut kommentarer</p>
<p>if (posts[i].comments.length != 0) {</p>
<p>document.write('&lt;br&gt;-- KOMMENTARER --');</p>
<p>}</p>
<p>for (let j = 0; j &lt; posts[i].comments.length; j++) {</p>
<p>document.write("&lt;br&gt;Kommentar: " +</p>
<p>posts[i].comments[j].comment_txt + "&lt;br&gt;");</p>
<p>document.write("Av: " + posts[i].comments[j].firstname + " " +</p>
<p>posts[i].comments[j].surname);</p>
<p>}</p>
<p>document.write('&lt;hr&gt;');</p>
<p>}</p>
<p>&lt;/script&gt;</p>
<p>&lt;/body&gt;</p>
<p>&lt;/html&gt;</p></td>
</tr>
</tbody>
</table>

Kopiera och klistra in i VS Code för bättre formatering och läsbarhet.

For-looparna kan skrivas mer sofistikerat enligt nedan.

Exempel 1 ( for - of)![](../img/javascript/js-api-4.png)

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>for (const post of posts) {</p>
<p>document.write("namn: " + post.firstname + " " + post.surname);</p>
<p>document.write('&lt;br&gt;');</p>
<p>document.write("datum: " + post.date);</p>
<p>document.write('&lt;br&gt;');</p>
<p>document.write('---- TEXT ----&lt;br&gt;');</p>
<p>document.write("post: " + post.post_txt) + "&lt;br&gt;";</p>
<p>// Skriver ut kommentarer</p>
<p>if (post.comments.length &gt; 0) {</p>
<p>document.write('&lt;br&gt;-- KOMMENTARER --');</p>
<p>}</p>
<p>for (const comment of post.comments) {</p>
<p>document.write("&lt;br&gt;Kommentar: " + comment.comment_txt + "&lt;br&gt;");</p>
<p>document.write("Av: " + comment.firstname + " " + comment.surname);</p>
<p>}</p>
<p>document.write('&lt;hr&gt;');</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Exempel 2 (forEach)![](../img/javascript/js-api-4.png)

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>posts.forEach(post =&gt; {</p>
<p>document.write("namn: " + post.firstname + " " + post.surname);</p>
<p>document.write('&lt;br&gt;');</p>
<p>document.write("datum: " + post.date);</p>
<p>document.write('&lt;br&gt;');</p>
<p>document.write('---- TEXT ----&lt;br&gt;');</p>
<p>document.write("post: " + post.post_txt) + "&lt;br&gt;";</p>
<p>if (post.comments.length != 0) {</p>
<p>document.write('&lt;br&gt;-- KOMMENTARER --');</p>
<p>}</p>
<p>post.comments.forEach(comment =&gt; {</p>
<p>document.write("&lt;br&gt;Kommentar: " + comment.comment_txt + "&lt;br&gt;");</p>
<p>document.write("Av: " + comment.firstname + " " + comment.surname);</p>
<p>});</p>
<p>document.write('&lt;hr&gt;');</p>
<p>});</p></td>
</tr>
</tbody>
</table>

# Javascript och API:er

## API

Vi kommer utgå från API:et [<u>https://data.egyweb.se/api/company</u>](https://data.egyweb.se/api/company). API:et har 4 stycken s.k. endpoints.

|                        |                                      |           |
|------------------------|--------------------------------------|-----------|
| **Endpoint**           | **Funktion**                         | **Metod** |
| **c**reateCustomer.php | Skapar en ny kund                    | POST      |
| **r**eadCustomer.php   | Hämtar en specifik eller alla kunder | GET       |
| **u**pdateCustomer.php | Uppdaterar en kunds data             | PUT       |
| **d**eleteCustomer.php | Tar bort en kund                     | DELETE    |

API:et är av typen ***CRUD*** (**c**reate, **r**ead, **u**pdate och **d**elete) vilket är den vanligaste typen av API. Man skall alltid ange vilken metod man använder, dock är GET default och behöver inte anges. Det är därför vi i tidigare exempel kunnat anropa AP:n via webbläsarens adressfält utan att ange metod.

Den data som API:et arbetar mot beskrivs i tabellen **customer** nedan.

| **id** | **name**         | **street**     | **zipcode** | **city**  | **phone**   |
|:------:|------------------|----------------|-------------|-----------|-------------|
|   1    | Anna Andersson   | Storgatan 12   | 111 52      | Stockholm | 070-1234567 |
|   2    | Benny Berg       | Kaptensgatan 5 | 413 02      | Göteborg  | 073-9876543 |
|   3    | Clara Dahl       | Sveavägen 78   | 113 59      | Stockholm | 076-5551234 |
|   4    | David Eriksson   | Lundavägen 22  | 212 24      | Malmö     | 070-4445678 |
|   5    | Emma Fredriksson | Kungsgatan 15  | 753 32      | Uppsala   | 072-32198   |

### Dokumentation

Ett API måste ha en dokumentation så att användare kan hantera API:et. Vid första anblicken kan dokumentationen verka obegripligt. Allteftersom vi lär oss kommunicera mot API:n kommer dokumentationen bli ett sätt att förstå hur anropen skall ske.

Dokumentation av vårt kundregister: [<u>https://data.egyweb.se/api/company/doc.html</u>](https://data.egyweb.se/api/company/doc.html)

## Fetch 

I JavaScript används **fetch** för att anropa ett API (eg. end-point). Anrop av ett API kan ske med metoderna get, post, put(,patch) och delete. Default är get-metoden och det är den vi har använt i tidigare exempel vid API-anrop via webbläsaren.

***Funktionen fetch är en asynkron funktion***. Vanligt är att använda ***await*** före ett fetch-anrop. Då väntar programmet på resultatet från fetch utan att gå vidare och exekvera kod. Problemet är att när man använder ***await*** måste det ligga i en s.k. ***async*** function.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>async function fetchCustomer() {</p>
<p>const url = "https://data.egyweb.se/api/company/readCustomer.php";</p>
<p>const response = await fetch(url);</p>
<p>}</p>
<p>fetchCustomer(); // kör anropet av API:et</p>
</blockquote></td>
</tr>
</tbody>
</table>

Resultatet från fetch innehåller inte enbart resultatet vi söker utan en hel del s.k. metadata. Den önskade json-datan hämta med ytterligare ett asynkront funktionsanrop, response.json().

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>async function fetchCustomer() {</p>
<p>const url = "https://data.egyweb.se/api/company/readCustomer.php";</p>
<p>const response = await fetch(url);</p>
<p>const customers = await response.json();</p>
<p>console.log(customers);</p>
<p>}</p>
<p>fetchCustomer(); // kör anropet av API:et</p>
</blockquote></td>
</tr>
</tbody>
</table>

### Endpoint readCustomer.php med fetch (READ - GET)

Här används endpointen [<u>https://data.egyweb.se/api/company/readCustomer.php</u>](https://data.egyweb.se/api/company/readCustomer.php). All data från API:et renderas i konsolen.\
\
**index.html**![](../img/javascript/js-api-4.png)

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
<p>&lt;title&gt;API i console&lt;/title&gt;</p>
<p>&lt;/head&gt;</p>
<p>&lt;body&gt;</p>
<p>&lt;h1&gt;Kunder&lt;/h1&gt;</p>
<p>&lt;main&gt;</p>
<p>&lt;p&gt;&lt;i&gt;Se reultatet i konsolen. Välj att inspektera i webbläsaren&lt;/i&gt;&lt;/p&gt;</p>
<p>&lt;/main&gt;</p>
<p>&lt;/body&gt;</p>
<p>&lt;script&gt;</p>
<p>async function getCustomer() {</p>
<p>const url = "<a href="https://data.egyweb.se/api/company/readCustomer.php"><u>https://data.egyweb.se/api/company/readCustomer.php</u></a>";</p>
<p>const response = await fetch(url);</p>
<p>const customerList = await response.json();</p>
<p>for (let customer of customerList) {</p>
<p>console.log("Namn: " + customer.name);</p>
<p>console.log("Adress: " + customer.address.street + ". " +</p>
<p>customer.address.zipcode + " " + customer.address.city);</p>
<p>console.log("Tele: " + customer.phone);</p>
<p>console.log("-------------------------------");</p>
<p>}</p>
<p>};</p>
<p>getCustomer();</p>
<p>&lt;/script&gt;</p>
<p>&lt;/html&gt;</p></td>
</tr>
</tbody>
</table>

I nästa exempel bygger JavaScripten upp synliga objekt på webbsidan. Detta är inte helt enkelt. Jag visar detta mest för att förstå varför man nästan uteslutande använder ramverk som SvelteKit, React, Angular eller Vue vid front-end-utveckling. Efter koden med ren JavaScript visar jag hur det skulle se ut i SvelteKit.

**index.html**![](../img/javascript/js-api-4.png)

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
<p>&lt;title&gt;API&lt;/title&gt;</p>
<p>&lt;style&gt;</p>
<p>article { border-bottom: 1px dashed gray; }</p>
<p>&lt;/style&gt;</p>
<p>&lt;/head&gt;</p>
<p>&lt;body&gt;</p>
<p>&lt;h1&gt;Kunder&lt;/h1&gt;</p>
<p>&lt;main&gt;</p>
<p>&lt;section id="customer"&gt;&lt;!-- Innehåll --&gt;&lt;/section&gt;</p>
<p>&lt;/main&gt;</p>
<p>&lt;/body&gt;</p>
<p>&lt;script&gt;</p>
<p>async function getCustomer() {</p>
<p>const url = "https://data.egyweb.se/api/company/readCustomer.php";</p>
<p>const response = await fetch(url);</p>
<p>const customerList = await response.json();</p>
<p>renderCustomer(customerList);</p>
<p>}</p>
<p>async function renderCustomer(customerList) {</p>
<p>let section = document.getElementById("customer");</p>
<p>let content = new DocumentFragment();</p>
<p>for (const customer of customerList) {</p>
<p>const articleCustomer = document.createElement("article");</p>
<p>const pName = document.createElement("p");</p>
<p>pName.textContent = "Namn: " + customer.name;</p>
<p>articleCustomer.appendChild(pName);</p>
<p>const customerAddress = document.createElement("address");</p>
<p>customerAddress.innerHTML = customer.address.street + "&lt;br&gt;" +</p>
<p>customer.address.zipcode + " " + customer.address.city;</p>
<p>articleCustomer.appendChild(customerAddress);</p>
<p>content.appendChild(articleCustomer);</p>
<p>}</p>
<p>section.appendChild(content);</p>
<p>}</p>
<p>getCustomer();</p>
<p>&lt;/script&gt;</p>
<p>&lt;/html&gt;</p></td>
</tr>
</tbody>
</table>

I ramverket SvelteKit hade det sett ut som nedan. Här är HTML och JavaScript i en och samma fil. Betydligt enklare, kompaktare och mer strukturerat. SvelteKit skapar vid kompilering kod liknande den ovan.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;script&gt;</p>
<p>async function getCustomer() {</p>
<p>const url = "https://data.egyweb.se/api/company/readCustomer.php";</p>
<p>const response = await fetch(url);</p>
<p>return await response.json();</p>
<p>}</p>
<p>&lt;/script&gt;</p>
<p>&lt;section&gt;</p>
<p>{#await getCustomer() then customerList}</p>
<p>{#each customerList as customer}</p>
<p>&lt;p&gt;{customer.name}&lt;/p&gt;</p>
<p>&lt;address&gt;</p>
<p>{customer.address.street} &lt;br /&gt;</p>
<p>{customer.address.zipcode + " " + customer.address.city}</p>
<p>&lt;/address&gt;</p>
<p>&lt;hr /&gt;</p>
<p>{/each}</p>
<p>{/await}</p>
<p>&lt;/section&gt;</p></td>
</tr>
</tbody>
</table>

### Endpoint createCustomer.php med fetch (CREATE - POST)

För att skicka data med metoden ***post*** till ett API, så skall metoden post och formulär-datan anges i form av ett objekt, till fetch().

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>const response = await fetch(url, <mark>{</mark></p>
<p><mark>method: "POST",<br />
body: data <em>//</em> formulär-datan</mark></p>
<p><mark>}</mark>);</p></td>
</tr>
</tbody>
</table>

Övriga endpoints kräver dessutom en autentiserings-nyckel (token). Detta för att skydda mot otillbörlig användning. Det finns en mängd olika sätt att autentisera mot ett API. Ett vanligt sätt är att ange nyckeln (token) för "Authorization" i "headers", se nedan.

**API-nyckel:** [<u>https://docs.google.com/document/d/11J6drwNrXKpwUTb_6kK3nO4l8x5yg6xd1VUMok3Zu0U/edit?usp=sharing</u>](https://docs.google.com/document/d/11J6drwNrXKpwUTb_6kK3nO4l8x5yg6xd1VUMok3Zu0U/edit?usp=sharing)

**Fetch med POST och formulär**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>const form = e.target; // Eller hämta formuläret med getElementById</p>
<p>const data = new FormData(form);</p>
<p>const apiKey = <a href="https://docs.google.com/document/d/11J6drwNrXKpwUTb_6kK3nO4l8x5yg6xd1VUMok3Zu0U/edit?usp=sharing"><u>"D...t"</u></a>;</p>
<p>const url = '<a href="https://data.egyweb.se/api/company/deleteCustomer.php"><u>https://data.egyweb.se/api/company/createCustomer.php</u></a>';</p>
<p>const response = await fetch(url, {</p>
<p><mark>headers: {</mark></p>
<p><mark>'Authorization': "Key " + apiKey</mark></p>
<p><mark>}</mark>,</p>
<p>method: "POST",<br />
body: data <em>//</em> formulär-datan</p>
<p>});</p></td>
</tr>
</tbody>
</table>

Exemplet visar hur man lägger till en kund med API:et.

![](../img/javascript/js-api-4.png)

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;!DOCTYPE html&gt;</p>
<p>&lt;html lang</p>
<p>&lt;head&gt;</p>
<p>&lt;meta charset="UTF-8"&gt;</p>
<p>&lt;meta name="viewport" content="width=device-width, initial-scale=1.0"&gt;</p>
<p>&lt;title&gt;CREATE&lt;/title&gt;</p>
<p>&lt;/head&gt;</p>
<p>&lt;body&gt;</p>
<p>&lt;h1&gt;Lägg till ny kund&lt;/h1&gt;</p>
<p>&lt;form id="addCustomerForm"&gt;</p>
<p>&lt;label for="name"&gt;Namn:&lt;/label&gt;</p>
<p>&lt;input type="text" id="name" name="name" required&gt;</p>
<p>&lt;label for="phone"&gt;Telefon:&lt;/label&gt;</p>
<p>&lt;input type="text" id="phone" name="phone" required&gt;</p>
<p>&lt;label for="street"&gt;Gatuadress:&lt;/label&gt;</p>
<p>&lt;input type="text" id="street" name="street" required&gt;</p>
<p>&lt;label for="zipcode"&gt;Postnummer:&lt;/label&gt;</p>
<p>&lt;input type="text" id="zipcode" name="zipcode" required&gt;</p>
<p>&lt;label for="city"&gt;Ort:&lt;/label&gt;</p>
<p>&lt;input type="text" id="city" name="city" required&gt;</p>
<p>&lt;button type="submit"&gt;Lägg till kund&lt;/button&gt;</p>
<p>&lt;/form&gt;</p>
<p>&lt;p&gt;Resultatet skrivs ut i konsolen!&lt;/p&gt;</p>
<p>&lt;/body&gt;</p>
<p>&lt;script type="module"&gt;</p>
<p>import { apiKey } from './js/apiKey.js';</p>
<p>const form = document.getElementById('addCustomerForm');</p>
<p>form.addEventListener('submit', createCustomer);</p>
<p>async function createCustomer(e) {</p>
<p>// Förhindra att formuläret laddar om sidan</p>
<p>e.preventDefault();</p>
<p>// Använd FormData för att skicka som 'multipart/form-data',</p>
<p>const data = new FormData(form);</p>
<p>const url = "https://data.egyweb.se/api/company/createCustomer.php";</p>
<p>const response = await fetch(url, {</p>
<p>headers: {</p>
<p>'Authorization': 'Key ' + apiKey</p>
<p>},</p>
<p>method: 'POST',</p>
<p>body: data</p>
<p>});</p>
<p>const result = await response.json();</p>
<p>if (response.ok) {</p>
<p>console.log("Kund tillagd med ID: " + result.id + " Namn: " + result.name);</p>
<p>form.reset(); // Rensa formuläret</p>
<p>} else {</p>
<p>console.log("Fel: Okänt serverfel.");</p>
<p>}</p>
<p>}</p>
<p>&lt;/script&gt;</p>
<p>&lt;/html&gt;</p></td>
</tr>
</tbody>
</table>

All data från API:et renderas i konsolen.\
\
Kontrollera att den eller de nya kunderna är tillagda genom att anropa [<u>https://data.egyweb.se/api/company/readCustomer.php</u>](https://data.egyweb.se/api/company/readCustomer.php) i webbläsaren. De nya kunderna hamnar sist i listan.

Fullständigt exempel med css och felhantering: [<u>https://docs.google.com/document/d/13N7J0BtXrgrCzlGZt-Aju_K5etKwBTt7py4hcZC9q8Y/edit?tab=t.0#bookmark=id.58rp4tbjomys</u>](https://docs.google.com/document/d/13N7J0BtXrgrCzlGZt-Aju_K5etKwBTt7py4hcZC9q8Y/edit?tab=t.0#bookmark=id.58rp4tbjomys)

***createCustomer.php kan även anropas med en s.k. json-body som beskrivs i nästa avsnitt.***![](../img/javascript/js-api-5.png)

### 

### Endpoint updateCustomer.php med fetch (UPDATE - PUT)

API:et uppdatera en kund i registret. Här kommer vi använda en så kallad json-body, vilket innebär att vi skickar datan till API:et i json-formatet. Detta är det vanligaste sättet att skicka data till API:er.

**Fetch med PUT**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>const data = { "id": 2, "name": "Lisa Lisadotter", "zipcode": "222 22" }</p>
<p>const apiKey = <a href="https://docs.google.com/document/d/11J6drwNrXKpwUTb_6kK3nO4l8x5yg6xd1VUMok3Zu0U/edit?usp=sharing"><u>"D...t"</u></a>; // Hämta API-nyckeln från teorin (länk).</p>
<p>const response = await fetch(url, {</p>
<p>headers: {</p>
<p>'Authorization': "Key " + apiKey</p>
<p>},</p>
<p>method: 'PUT',</p>
<p>body: JSON.stringify(data)</p>
<p>});</p></td>
</tr>
</tbody>
</table>

Exemplet ändrar "name" och "zipcode" för kund med id=2. Testa byta kund (id) och vad som ska ändras. **Be din lärare att återställa API:et efteråt!**

![](../img/javascript/js-api-4.png)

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
<p>&lt;title&gt;UPDATE PUT&lt;/title&gt;</p>
<p>&lt;/head&gt;</p>
<p>&lt;body&gt;</p>
<p>&lt;h1&gt;Testa uppdatering av kund (PUT)&lt;/h1&gt;</p>
<p>&lt;p&gt;Se resultatet: &lt;a href="https://data.egyweb.se/api/company/readCustomer.php?id=2"&gt;https://data.egyweb.se/api/company/readCustomer.php?id=2&lt;/a&gt;&lt;/p&gt;</p>
<p>&lt;/body&gt;</p>
<p>&lt;script&gt;</p>
<p>async function updateCustomer() {</p>
<p>// Byt värden på namn och zipcode då många använder samma anrop.</p>
<p>// RISK FÖR KROCKAR"</p>
<p>// Be läraren återställa API:et efter dina tester.</p>
<p>const data = { "id": 2, "name": "Lisa Lisadotter", "zipcode": "222 22" }</p>
<p>const url = '<a href="https://data.egyweb.se/api/company/updateCustomer.php"><u>https://data.egyweb.se/api/company/updateCustomer.php</u></a>';</p>
<p>const apiKey = <a href="https://docs.google.com/document/d/11J6drwNrXKpwUTb_6kK3nO4l8x5yg6xd1VUMok3Zu0U/edit?usp=sharing"><u>"D...t"</u></a>; // Hämta API-nyckeln från teorin (länk).</p>
<p>const response = await fetch(url, {</p>
<p>headers: {</p>
<p>'Authorization': "Key " + apiKey</p>
<p>},</p>
<p>method: 'PUT',</p>
<p>body: JSON.stringify(data)</p>
<p>});</p>
<p>const result = await response.json();</p>
<p>if (response.ok) {</p>
<p>console.log("Success");</p>
<p>} else {</p>
<p>console.log("Error");</p>
<p>}</p>
<p>}</p>
<p>updateCustomer();</p>
<p>&lt;/script&gt;</p>
<p>&lt;/html&gt;</p></td>
</tr>
</tbody>
</table>

Fullständigt exempel med css och felhantering: [<u>https://docs.google.com/document/d/13N7J0BtXrgrCzlGZt-Aju_K5etKwBTt7py4hcZC9q8Y/edit?tab=t.0#bookmark=id.cgbvq07mmf0b</u>](https://docs.google.com/document/d/13N7J0BtXrgrCzlGZt-Aju_K5etKwBTt7py4hcZC9q8Y/edit?tab=t.0#bookmark=id.cgbvq07mmf0b)

### Endpoint deletCustomer.php med fetch (DELETE - DELETE)

Denna endpoint tar bort en användare med ett specifikt "id". Metoden är DELETE och data skickas som en json-body.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>const data = { "id": 1 }</p>
<p>const apiKey = <a href="https://docs.google.com/document/d/11J6drwNrXKpwUTb_6kK3nO4l8x5yg6xd1VUMok3Zu0U/edit?usp=sharing"><u>"D...t"</u></a>; // Hämta API-nyckeln från teorin (länk).</p>
<p>const url = 'https://data.egyweb.se/api/company/deleteCustomer.php';</p>
<p>const response = await fetch(url, {</p>
<p>headers: {</p>
<p>'Authorization': "Key " + apiKey</p>
<p>},</p>
<p>method: 'DELETE',</p>
<p>body: JSON.stringify(data)</p>
<p>});</p></td>
</tr>
</tbody>
</table>

Exemplet tar bort användaren med id = 1.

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
<p>&lt;title&gt;DELETE DELETE&lt;/title&gt;</p>
<p>&lt;/head&gt;</p>
<p>&lt;body&gt;</p>
<p>&lt;h1&gt;Testa Radera kund (DELETE)&lt;/h1&gt;</p>
<p>&lt;p&gt;Se resultatet: &lt;a href="https://data.egyweb.se/api/company/readCustomer.php"&gt;https://data.egyweb.se/api/company/readCustomer.php&lt;/a&gt;&lt;/p&gt;</p>
<p>&lt;/body&gt;</p>
<p>&lt;script&gt;</p>
<p>async function deleteCustomer() {</p>
<p>// Byt värden på id då många använder samma anrop. RISK FÖR KROCKAR"</p>
<p>// Be läraren återställa API:et efter dina tester.</p>
<p>const data = { "id": 1 }</p>
<p>const apiKey = <a href="https://docs.google.com/document/d/11J6drwNrXKpwUTb_6kK3nO4l8x5yg6xd1VUMok3Zu0U/edit?usp=sharing"><u>"D...t"</u></a>; // Hämta API-nyckeln från teorin (länk).</p>
<p>const url = 'https://data.egyweb.se/api/company/deleteCustomer.php';</p>
<p>const response = await fetch(url, {</p>
<p>headers: {</p>
<p>'Authorization': "Key " + apiKey</p>
<p>},</p>
<p>method: 'DELETE',</p>
<p>body: JSON.stringify(data)</p>
<p>});</p>
<p>const result = await response.json();</p>
<p>if (response.ok) {</p>
<p>console.log("Success");</p>
<p>} else {</p>
<p>console.log("Error");</p>
<p>}</p>
<p>}</p>
<p>deleteCustomer();</p>
<p>&lt;/script&gt;</p>
<p>&lt;/html</p></td>
</tr>
</tbody>
</table>

\
-

## Auth Exempel med POST

Exemplet nedan visar hur det fungerar och bygger på ett nytt API. Sidan anropar API:et som endast returnerar ***{"success": false}*** eller ***{"success": true}***. Nycklarna som API:et tar emot och bearbetar är ***user*** och ***pwd***. Om user = admin och pwd = 12345 så blir resultatet true.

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
<p>&lt;title&gt;Auth Check&lt;/title&gt;</p>
<p>&lt;/head&gt;</p>
<p>&lt;body&gt;</p>
<p>&lt;form method="post" id="authform"&gt;</p>
<p>&lt;label for="user"&gt;Användarnamn&lt;/label&gt;</p>
<p>&lt;input type="text" name="user"&gt;</p>
<p>&lt;label for="pwd"&gt;&lt;/label&gt;</p>
<p>&lt;input type="password" name="pwd"&gt;</p>
<p>&lt;input type="submit" value="Check"&gt;</p>
<p>&lt;/form&gt;</p>
<p>&lt;/body&gt;</p>
<p>&lt;script&gt;</p>
<p>const form = document.getElementById('authform');</p>
<p>form.addEventListener('submit', (e) =&gt; {</p>
<p>e.preventDefault();</p>
<p>const user = document.getElementsByName('user')[0].value;</p>
<p>const pwd = document.getElementsByName('pwd')[0].value;</p>
<p>auth(user, pwd);</p>
<p>});</p>
<p>async function auth(user, pwd){</p>
<p>const data = new FormData();</p>
<p>data.append("user", user);</p>
<p>data.append("pwd", pwd);</p>
<p>const url = "<a href="https://data.egyweb.se/api/auth.php"><u>https://data.egyweb.se/api/auth.php</u></a>";</p>
<p>const response = await fetch(url, {</p>
<p>method: "post",<br />
body: data</p>
<p>});</p>
<p>const check = await response.json();</p>
<p>console.log(check.success);</p>
<p>}</p>
<p>&lt;/script&gt;</p>
<p>&lt;/html&gt;</p></td>
</tr>
</tbody>
</table>

Raderna med formData kan skrivas mer effektivt

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><del>const formData = new FormData();</del></p>
<p><del>formData.append("user", user);</del></p>
<p><del>formData.append("pwd", pwd);</del></p>
<p>const data = new FormData(<mark>form</mark>);</p></td>
</tr>
</tbody>
</table>

Om man skall använda sessioner och cookies, vilket är vanligt vid inloggning, skall man ange ytterligare ett direktiv.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>const response = await fetch(url, {</p>
<p>method: "post",<br />
body: data,</p>
<p><mark>credentials: 'include'</mark></p>
<p>});</p></td>
</tr>
</tbody>
</table>

[^1]: Numera finns det inbyggt en enkel formaterare för json i Chrome/Chromium.
