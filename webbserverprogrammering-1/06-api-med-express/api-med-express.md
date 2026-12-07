![](../.img/06-api-med-express/api-med-express-1.png)

Börja med att installera **nodejs** och **npm** på din dator. Detta kan se olika ut beroende på vilket OP eller distribution du använder.

Film jag rekommenderar: [<u>Learn Express JS In 35 Minutes</u>](https://youtu.be/SccSCuHhOw0?si=vDBvw5IP57LcHxyw)

# Node.js

|  |  |
|----|----|
| ![](../.img/06-api-med-express/api-med-express-2.png) | [<span class="mark"><u>NodeJS och npm introduktion</u></span>](https://youtu.be/6eTTKQsctCw) |

Node.js gör det möjligt att köra program skrivna i JavaScript på datorn. I och med Node började allt fler använda JavaScript som programmeringsspråk för back-end-utveckling. Vi kan m.a.o använda JavaScript i kursen Webbserverprogrammering 1.

För att köra ett JavaScript-program på datorn skriver man

|                                              |
|----------------------------------------------|
| node \<sökvägen till javascript-programmet\> |

Om programmet heter index.js och vi befinner i dess katalog skriver man i terminalen

|               |
|:--------------|
| node index.js |

## NPM

NPM står för **N**ode **P**ackage **M**anager och hanterar i första hand olika paket. Ett paket är en färdigskriven kod som kan användas för att förenkla programmering i JS. Hanteringen liknar Javas "import" av paket.

Tillgängliga paket kan man hitta på [<u>https://www.npmjs.com/</u>](https://www.npmjs.com/)

För att installera ett paket skriver man

|                     |
|---------------------|
| npm i \<paketnamn\> |

Exempel: För paketet ***upper-case*** skriver man

|                |
|----------------|
| npm upper-case |

För att använda paketet upper-case skall det importeras först i JS-filen. Detta kan ske på olika sätt. Nedan importerar jag av utrymmesskäl samma paket på två olika sätt i en och samma fil. Detta är naturligtvis helt olämpligt.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>import { <strong>upperCase</strong> } from "upper-case"; // (1)</p>
<p>import <strong>uc</strong> from "upper-case"; // (2)</p>
<p>const x = 12</p>
<p>const y = 10</p>
<p>let sum = x + y</p>
<p>console.log(<strong>upperCase</strong>("Summering")) // (1)</p>
<p>console.log(<strong>uc.upperCase</strong>("av talen 12 och 10")) // (2)</p>
<p>console.log(x + " + " + y + " = " + sum)</p></td>
</tr>
</tbody>
</table>

\
=

# Kom igång med Express

|  |  |
|----|----|
| ![](../.img/06-api-med-express/api-med-express-2.png) | [<u>Kom igång med Express JS</u>](https://youtu.be/qpKSDLJTJCE) |

**\
Express** är ett webb-ramverk som förenklar back-end-programmering i JavaScript. Express installeras som ett paket.

Vi kommer även installera paketet **nodemon** som gör att vår webbserver automatiskt startar om när vi sparar förändringar. Detta är praktiskt under utvecklingen.

## Installation av Express och nodemon

Öppna en tom katalog och terminalen i VS Code. Kör följande kommandon i terminalen.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>npm init -y</p>
<p>npm i express</p>
<p>npm i -D nodemon</p></td>
</tr>
</tbody>
</table>

Skapa filen ***server.mjs*** med koden

|                              |
|------------------------------|
| console.log("Hello Express") |

Skriv in det gulmarkerade i ***package.json***

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>{</p>
<p>"name": "express-1",</p>
<p>"version": "1.0.0",</p>
<p>"description": "",</p>
<p>"main": "index.js",</p>
<p>"scripts": {</p>
<p><mark>"dev": "nodemon server.mjs"</mark></p>
<p>},</p>
<p>"keywords": [],</p>
<p>"author": "",</p>
<p>"license": "ISC",</p>
<p>"dependencies": {</p>
<p>"express": "^4.18.2"</p>
<p>},</p>
<p>"devDependencies": {</p>
<p>"nodemon": "^3.0.1"</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Kör programmet från terminalen med

|             |
|-------------|
| npm run dev |

Ändra utskriften i server.mjs och spara. Programmet startar nu om. Avsluta nodemon i termin med Ctrl+C.

## Enkel server med Express

Med Express kan vi skapa en server som lyssnar efter anrop på en vald port (5000). Anropen av server kommer vi göra från webbläsaren (localhost:5000). Vi kommer m.a.o. inte behöva använda någon webbserver som nginx för att testa.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>import express from "express"</p>
<p>const app = express()</p>
<p>// ---- Middleware ----</p>
<p>app.use(function(req, res, next){</p>
<p>console.log("Hello Express Server") // Utskrift i serverns terminal</p>
<p>res.send("Hello Express Client") // Svar till klienten</p>
<p>})</p>
<p>// -- End Middleware --</p>
<p>/** Startar servern och lyssnar på port 5000 */</p>
<p>app.listen(5000)</p></td>
</tr>
</tbody>
</table>

Starta servern med

|             |
|-------------|
| npm run dev |

och öppna därefter webbläsaren och skriv in ***http://localhost:5000***.

### Förklaring av koden i server.mjs

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>const app = express()</p>
<p>. . .</p>
<p>app.listen(5000)</p></td>
</tr>
</tbody>
</table>

Skapas express-applikationen. På sista raden i server.mjs startas servern och lyssnar efter anrop på port 5000.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>app.use(function(req, res, next){</p>
<p>console.log("Hello Express Server") // Utskrift i serverns terminal</p>
<p>res.send("Hello Express Client") // Svar till klienten</p>
<p>})</p></td>
</tr>
</tbody>
</table>

Här skrivs "Hello Express Server" ut i serverns terminal och "Hello Express Client" skickas tillbaka till klienten/webbläsaren efter ett anrop.

***app.use*** registrerar en så kallad middleware-funktion. Middleware-funktioner körs vid anrop av servern.

# Middleware-funktioner i Express JS

|  |  |
|----|----|
| ![](../.img/06-api-med-express/api-med-express-2.png) | [<u>Middleware-funktioner i Express JS</u>](https://youtu.be/lNx4mnoaV_A) |

## Vad är en middleware-funktion

***Middleware-funktionerna*** är själva hjärtat i applikationen. Dessa körs vid ett serveranrop (ett s.k. request) med början av den första registrerade funktionen. Funktionerna tar emot objekten ***req*** och ***res*** samt funktionen ***next***.

<table style="width:96%;">
<colgroup>
<col style="width: 18%" />
<col style="width: 77%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>req</strong> (request)</p></td>
<td><p>Objekt med information om anropet/begäran.</p></td>
</tr>
<tr>
<td><p><strong>res</strong> (response)</p></td>
<td><p>Objekt som framförallt används för att skicka tillbaka data till klienten som anropade servern. Exempelvis med</p>
<p>res.send("...") eller res.json({...})</p></td>
</tr>
<tr>
<td><p><strong>next</strong></p></td>
<td><p>Referens till nästa listade middleware-funktion i koden. Om en funktion har aktiverats så avbryts körningen av middleware-funktionerna om man inte skriver in <em><strong>next()</strong></em>.</p></td>
</tr>
</tbody>
</table>

![](../.img/06-api-med-express/api-med-express-3.png)

## Registrera middleware-funktioner

Middleware-funktioner registreras med ***app.use***, ***app.get***, ***app.post***, ***app.put***, ***app.delete*** och ***app.patch***. Dessa kan ta emot en url och den middleware-funktion som ska köras.

Namnet middleware kommer av att funktionerna körs mellan ett "request" och ett "response".

**app.use(function(req, res, next){ })**\
Registrerar en funktion som alltid körs.

**app.get('/', function(req, res, next){ })\**
Registrerar en funktion som körs endast med url:n "/" och med metoden **get**. Exempelvis

http://localhost:5000/

**app.get('/api/users'', function(req, res, next){ })\**
Registrerar en funktion som körs endast med url "/api/users" och med metoden **get**. Exempelvis

http://localhost:5000/api/users

**app.post('/api/users'', function(req, res, next){ })\**
Registrerar en funktion som körs endast med url "/api/users" och med metoden **post**.

![](../.img/06-api-med-express/api-med-express-4.png)

## Enkelt REST API

Enklast att visa hur middleware-funktioner fungerar är att titta på ett praktiskt exempel.

Börja med att installera paketet ***cors***, som tillåter anrop från andra domäner än från den som servern använder. Kommer behövas då vi testar servern.

|            |
|------------|
| npm i cors |

### data.mjs

Börja med att skapa filen ***data.mjs*** i rotkatalogen med testdata enligt nedan. Filen är tänkt att simulera en databas som importeras in i server.mjs.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>const users = [</p>
<p>{</p>
<p>uid: 1,</p>
<p>name: "Henrik",</p>
<p>mail: "henrik@egyweb.se"</p>
<p>},</p>
<p>{</p>
<p>uid: 2,</p>
<p>name: "Jan",</p>
<p>mail: "jan@egyweb.se"</p>
<p>},</p>
<p>{</p>
<p>uid: 3,</p>
<p>name: "Lisa",</p>
<p>mail: "lisa@egyweb.se"</p>
<p>}</p>
<p>]</p>
<p>export default users;</p></td>
</tr>
</tbody>
</table>

### server.mjs

Skriv in koden nedan i filen server.mjs. Detta är en grundstomme till ett enkelt REST API. Förklaring kommer efter koden.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>import express from "express"</p>
<p>import users from "./data.mjs"</p>
<p>import cors from "cors"</p>
<p>const app = express()</p>
<p>// ---- Middleware ----</p>
<p>app.use(cors()) // Tillåter anrop från annan domän</p>
<p>app.use(express.urlencoded({extended: true})); // body urlencoded</p>
<p>app.use(express.json()) // body i json-formatet</p>
<p>app.use(function(req, res, next){</p>
<p>console.log("Hello Express Server")</p>
<p>next(); // Går vidare till nästa middleware-funktion</p>
<p>})</p>
<p>app.get('/', function(req, res){</p>
<p>res.json({data: null})</p>
<p>})</p>
<p>app.get('/api/users', function(req, res){</p>
<p>res.json(users)</p>
<p>})</p>
<p>app.get('/api/users/:uid', function(req, res){</p>
<p>res.json(users[(Number)(req.params.uid) - 1])</p>
<p>})</p>
<p>app.post('/api/users', function(req, res){</p>
<p>let user = {};</p>
<p>user.uid = users.length + 1</p>
<p>user.name = req.body.name</p>
<p>user.mail = req.body.email</p>
<p>users.push(user)</p>
<p>res.redirect("/api/users")</p>
<p>})</p>
<p>// -- End Middleware --</p>
<p>/** Startar servern och lyssnar på port 5000 */</p>
<p>app.listen(5000)</p></td>
</tr>
</tbody>
</table>

#### Förklaring av koden i server.mjs

|                               |
|-------------------------------|
| import data from "./data.mjs" |

Importerar datan från filen ***data.mjs***. Anledningen till att sökvägen börjar med "./" är att filen ligger i samma katalog som server.mjs.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>import cors from "cors"</p>
<p>app.use(cors())</p></td>
</tr>
</tbody>
</table>

Här importeras middleware-funktionen ***cors*** och registreras för alla anrop av servern. Cors-funktionen tillåter anrop från andra domäner. Exempelvis kommer inte ett anrop från localhost (port 80) inte tillåtas då olika portar inte anses tillhöra samma domän.

**Exempel på samma domän:**

- data.egyweb.se och egyweb.se (och samma port)

**Exempel på olika domän**

- egyweb.se egyweb.se:5000

- egyweb.se github.com

- localhost egyweb.se

- localhost localhost:5000

|                                                |
|------------------------------------------------|
| app.use(express.urlencoded({extended: true})); |

Behövs för att kunna hantera anrop med data från html-formulär eller JavaScript:s FormData-objekt.

|                         |
|-------------------------|
| app.use(express.json()) |

Behövs för att kunna hantera fetch-anrop med data i json-formatet.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>app.use((req, res, next)=&gt;{</p>
<p>console.log("Hello Express Server")</p>
<p>next(); // Går vidare till nästa middleware-funktion</p>
<p>})</p></td>
</tr>
</tbody>
</table>

Här skrivs "Hello Express Servert" ut vid samtliga anrop (request) i serverns terminal. Viktigt att avsluta med att anropa ***next()***. Annars kommer inga fler middleware-funktioner köras.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>app.get('/api/users', (req, res)=&gt;{</p>
<p>res.json(users)</p>
<p>})</p></td>
</tr>
</tbody>
</table>

Funktionen ovan körs om vi i webbläsarens adressfält skriver [***http://localhost:5000/api/users***](http://localhost:3000/api/users)

|                 |
|-----------------|
| res.json(users) |

Här skickas data tillbaka (response) till klienten i json-formatet. Detta är det sista som skall ske och därför behövs inte ***next*** anges som parameter till funktionen.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>app.get('/api/users/:uid', (req, res)=&gt;{</p>
<p>res.json(users[(Number)(req.params.uid) - 1])</p>
<p>})</p></td>
</tr>
</tbody>
</table>

Den här funktionen tar även emot en parameter (:uid) i url:n. Kan anropas i webbläsaren med\
[***http://localhost:5000/api/users/1***](http://localhost:3000/api/users)\
(**1** kan bytas ut mot **2** eller **3** i exemplet, se arrayen i ***data.mjs***)

Request-objektet (req)

|                |
|----------------|
| req.params.uid |

returnerar parametern som angavs i anropets url ([***1***](http://localhost:3000/api/users)).

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>app.post('/api/users', function(req, res){</p>
<p>let user = {};</p>
<p>user.uid = users.length + 1</p>
<p>user.name = req.body.<mark>name</mark></p>
<p>user.mail = req.body.<mark>email</mark></p>
<p>users.push(user)</p>
<p>res.redirect("/api/users")</p>
<p>})</p></td>
</tr>
</tbody>
</table>

Funktionen körs om anropet sker med metoden post och url:n är ***http://localhost/api/users***. Detta kan vi inte testa direkt i webbläsarens adressfält; skickar med metoden get.

Datan från post-anropet filtreras ut med

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>req.body.<mark>name</mark></p>
<p>req.body.<mark>email</mark></p></td>
</tr>
</tbody>
</table>

Syftet med funktionen är att lägga till en person i array:en ***data*** och omdirigera till "/api/users" som sker med metoden get. Detta för att visa alla användare i data-array:en.

Skapa formuläret nedan och öppna i webbläsaren för att testa.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;form action="http://localhost:5000/api/users" method="post"&gt;</p>
<p>&lt;label&gt;Namn&lt;/label&gt;&lt;br&gt;</p>
<p>&lt;input type="text" name="<mark>name</mark>"&gt;&lt;br&gt;</p>
<p>&lt;label&gt;mail&lt;/label&gt;&lt;br&gt;</p>
<p>&lt;input type="email" name="<mark>emai</mark>l"&gt;&lt;br&gt;</p>
<p>&lt;input type="submit" value="Spara"&gt;</p>
<p>&lt;/form&gt;</p></td>
</tr>
</tbody>
</table>

# Rest API med CRUD

|  |  |
|----|----|
| ![](../.img/06-api-med-express/api-med-express-2.png) | [<u>Rest API med CRUD</u>](https://youtu.be/i2YJcW23Wb4?si=NBswoZsn6OzOH9J-) |

**API:et kommer hantera data på samma sätt som i tidigare exempel, med datan lagrad i en separat fil (data.mjs). Senare kommer vi att lagra datan i en databas.**

CRUD står för **C**reate, **R**ead, **U**pdate och **D**elete och är de grundläggande funktionerna när man hanterar databaser. Ett API bör på samma sätt kunna hantera dessa funktioner. Faktum är att vi i avsnittet ovan testade både Create och Read.

Nedan en tabell som beskriver anop enligt CRUD från en klient.

<table style="width:96%;">
<colgroup>
<col style="width: 10%" />
<col style="width: 67%" />
<col style="width: 18%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>Namn</strong></p></td>
<td style="text-align: left;"><p><strong>Funktion</strong></p></td>
<td style="text-align: left;"><p><strong>Metod</strong></p></td>
</tr>
<tr>
<td style="text-align: left;"><p>Create</p></td>
<td style="text-align: left;"><p>Skapar nytt. Ex. lägger till en ny användare</p>
<p>Ofta via ett html-formulär.</p>
<p>Används även vid inloggning.</p></td>
<td style="text-align: left;"><p>POST</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>Read</p></td>
<td style="text-align: left;"><p>Hämtar data. Ex. Hämtar alla eller en användare</p></td>
<td style="text-align: left;"><p>GET</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>Update</p></td>
<td style="text-align: left;"><p>Uppdaterar eller ersätter. Ex. byter en användares e-post.</p></td>
<td style="text-align: left;"><p>PATCH/PUT</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>Delete</p></td>
<td style="text-align: left;"><p>Tar bort. Ex. Tar bort en användare.</p></td>
<td style="text-align: left;"><p>DELETE</p></td>
</tr>
</tbody>
</table>

Man behöver inte slaviskt använda de korrekta metoderna. Länkar skickar alltid med metoden GET och html-formulär med metoderna POST eller GET. Med JavaScript kan man däremot skicka med samtliga metoder.

## Create (post)

Gjordes i avsnittet "Enkelt REST API". Vi kommer nu istället skicka begäran m.h.a. JavaScript och funktionen fetch. Vi kommer att ändra lite i middleware-funktionen för ***post*** och routen ***/api/users***. Enda skillnaden är att vi skickar tillbaka ett json-objekt som bekräftar att åtgärden lyckades. ***users*** är den importerade json-arrayen.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>app.post('/api/users', function(req, res){</p>
<p>let user = {};</p>
<p>user.uid = users.length + 1</p>
<p>user.name = req.body.name</p>
<p>user.mail = req.body.email</p>
<p>users.push(user)</p>
<p><mark>res.json({success: true})</mark></p>
<p>})</p></td>
</tr>
</tbody>
</table>

I stället skapar vi front-end-kod för att testa vårt API.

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
<p>&lt;title&gt;Create&lt;/title&gt;</p>
<p>&lt;/head&gt;</p>
<p>&lt;body&gt;</p>
<p>&lt;h1&gt;Create&lt;/h1&gt;</p>
<p>&lt;form id="userForm"&gt;</p>
<p>&lt;label&gt;Namn&lt;/label&gt;&lt;br&gt;</p>
<p>&lt;input type="text" name="name"&gt;&lt;br&gt;</p>
<p>&lt;label&gt;mail&lt;/label&gt;&lt;br&gt;</p>
<p>&lt;input type="email" name="email"&gt;&lt;br&gt;</p>
<p>&lt;input type="submit" value="Skapa Ny Användare"&gt;</p>
<p>&lt;/form&gt;</p>
<p>&lt;output id="data"&gt;&lt;/output&gt;</p>
<p>&lt;/body&gt;</p>
<p>&lt;script&gt;</p>
<p>const userForm = document.getElementById('userForm')</p>
<p>userForm.addEventListener('submit', createUser)</p>
<p>async function createUser(e) {</p>
<p>e.preventDefault() // Stoppar formuläret från att ladda om sidan.</p>
<p>const formData = new FormData(userForm)</p>
<p>const data = new URLSearchParams(formData)</p>
<p>const response = await fetch('http://localhost:5000/api/users', {</p>
<p>method: "POST",</p>
<p>body: data</p>
<p>})</p>
<p>const result = await response.json()</p>
<p>console.log("result: " + result.<mark>success</mark>)</p>
<p>if(result.<mark>success</mark>)</p>
<p>getUsers()</p>
<p>}</p>
<p>async function getUsers() {</p>
<p>const response = await fetch('http://localhost:5000/api/users')</p>
<p>const users = await response.json()</p>
<p>document.getElementById('data').innerText = JSON.stringify(users)</p>
<p>}</p>
<p>&lt;/script&gt;</p>
<p>&lt;/html&gt;</p></td>
</tr>
</tbody>
</table>

Det som behövs för att ta hand om datan från formuläret

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>const formData = new FormData(userForm)</p>
<p>const data = new URLSearchParams(formData);</p></td>
</tr>
</tbody>
</table>

För att skicka begäran med fetch behövs nedanstående kod då metoden get är "default".

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>const response = await fetch('http://localhost:5000/api/users', {</p>
<p>method: "post",</p>
<p>body: data</p>
<p>})</p></td>
</tr>
</tbody>
</table>

Sist i funktionen ***createUser*** sker ett anrop av funktionen ***getUsers***, som begär alla användare, med metoden get (Read), från API:et och renderar ut dessa i div-taggen.

## Read (get)

Detta redovisades under avsnittet "Enkelt REST API" och innehåller inget nytt. Middleware-funktionerna i repris. ***users*** är den importerade json-arrayen.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>app.<strong>get</strong>('/', function(req, res){</p>
<p>res.json({data: null})</p>
<p>})</p>
<p>app.<strong>get</strong>('/api/users', function(req, res){</p>
<p>res.json(users)</p>
<p>})</p>
<p>app.<strong>get</strong>('/api/users/:uid', function(req, res){</p>
<p>res.json(users[(Number)(req.params.uid) - 1])</p>
<p>})</p></td>
</tr>
</tbody>
</table>

Neda front-end-kod som testar middleware-funktionerna för get-metoden.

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
<p>&lt;title&gt;Read&lt;/title&gt;</p>
<p>&lt;/head&gt;</p>
<p>&lt;body&gt;</p>
<p>&lt;h1&gt;Read&lt;/h1&gt;</p>
<p>&lt;select id="userList"&gt;</p>
<p>&lt;/select&gt;</p>
<p>&lt;output id="data"&gt;&lt;/output&gt;</p>
<p>&lt;/body&gt;</p>
<p>&lt;script&gt;</p>
<p>const select = document.getElementById('userList')</p>
<p>select.addEventListener("change", getUser)</p>
<p>async function getUser(e) {</p>
<p>const selection = document.getElementById('userList')</p>
<p>const uid = e.target.value;</p>
<p>const response = await fetch('http://localhost:5000/api/users/' + uid)</p>
<p>const user = await response.json()</p>
<p>document.getElementById('data').innerText = JSON.stringify(user)</p>
<p>}</p>
<p>async function getUsers() {</p>
<p>const selection = document.getElementById('userList')</p>
<p>const response = await fetch('http://localhost:5000/api/users')</p>
<p>const users = await response.json()</p>
<p>users.forEach(user =&gt; {</p>
<p>const option = document.createElement('option')</p>
<p>option.value = user.uid</p>
<p>option.innerText = user.name</p>
<p>selection.appendChild(option)</p>
<p>});</p>
<p>}</p>
<p>getUsers();</p>
<p>&lt;/script&gt;</p>
<p>&lt;/html&gt;</p></td>
</tr>
</tbody>
</table>

## Update (PATCH)

Tekniken är likt ***create***, POST. Skillnaden är metoden och att nu skall något ändras, inte skapa något nytt.

API:et tar emot ***uid***, den användare som skall ändras, samt ***name*** och ***email***. Om ***name*** eller ***email*** är tomt så ändras inte det värdet. Ingar inte med kontroller eller test av fel för att få rätt fokus.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>app.<strong>patch</strong>('/api/users', function(req, res){</p>
<p>let user = users[req.body.uid-1];</p>
<p>if(req.body.name.trim())</p>
<p>user.name = req.body.name.trim()</p>
<p>if(req.body.email.trim())</p>
<p>user.mail = req.body.email.trim()</p>
<p>res.json( {success: true} );</p>
<p>}</p></td>
</tr>
</tbody>
</table>

För att testa med formulär och JavaScript kan vi använda samma kod som i ***Create*** lite förändringar.

I formuläret läggs ett inmatningsfält till för ***uid***, den användare som ändringen gäller.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;label&gt;AnvändarID&lt;/label&gt;&lt;br&gt;</p>
<p>&lt;input type="number" name="uid"&gt;&lt;br&gt;</p></td>
</tr>
</tbody>
</table>

I Javascript-koden ändras metoden till ***PATCH*** och namnet på funktionen, av läsbarhetsskäl, till ***updateUser***.

Visar endast delar av koden, ändringarna, då resterande av koden är identisk med den i avsnittet Create.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;form id="userForm"&gt;</p>
<p>&lt;label&gt;AnvändarID&lt;/label&gt;&lt;br&gt;</p>
<p>&lt;input type="number" name="uid"&gt;&lt;br&gt;</p>
<p>&lt;label&gt;Namn&lt;/label&gt;&lt;br&gt;</p>
<p>&lt;input type="text" name="name"&gt;&lt;br&gt;</p>
<p>&lt;label&gt;mail&lt;/label&gt;&lt;br&gt;</p>
<p>&lt;input type="email" name="email"&gt;&lt;br&gt;</p>
<p>&lt;input type="submit" value="Uppdatera"&gt;</p>
<p>&lt;/form&gt;</p>
<p>&lt;script&gt;</p>
<p>const userForm = document.getElementById('userForm')</p>
<p>userForm.addEventListener('submit', <mark>updateUser</mark>)</p>
<p>async function <mark>updateUser</mark>(e) {</p>
<p>e.preventDefault() // Stoppar formuläret från att ladda om sidan.</p>
<p>const formData = new FormData(userForm)</p>
<p>const data = new URLSearchParams(formData);</p>
<p>const response = await fetch('http://localhost:5000/api/users', {</p>
<p>method: "<mark>PATCH</mark>",</p>
<p>body: data</p>
<p>})</p>
<p>const result = await response.json()</p>
<p>console.log("result: " + result.success)</p>
<p>if(result.success)</p>
<p>getUsers()</p>
<p>}<br />
// Klistra in kod från Create, getUsers()</p>
<p>&lt;/script&gt;</p></td>
</tr>
</tbody>
</table>

## Delete (DELETE)

Nu kommer bristen i vår enkla datalagring att visa sig. Kopplingen mellan en användares ***uid*** och ***positionen*** i array:en ***users*** kommer att fallera då vi plockar bort en användare. Vi fortsätter då det räcker , för att förstå principen, att visa hur man plockar bort en användare. I nästa avsnitt börjar vi med databaser och då försvinner detta problem

För att plocka bort en användare räcker det med att skicka en användares ***uid*** till API:et.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>app.delete('/api/users', function(req, res){</p>
<p>// Efter detta fungerar inte kopplingen mellan uid och pos i users</p>
<p>users.splice(req.body.uid-1,1)</p>
<p>res.json( {success: true} )</p>
<p>})</p></td>
</tr>
</tbody>
</table>

Visar åter endast det mest nödvändiga för i front-end-koden.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;form id="<mark>deleteForm</mark>"&gt;</p>
<p>&lt;label&gt;AnvändarID&lt;/label&gt;&lt;br&gt;</p>
<p>&lt;input type="number" name="uid"&gt;&lt;br&gt;</p>
<p>&lt;input type="submit" value="Radera"&gt;</p>
<p>&lt;/form&gt;</p>
<p>&lt;script&gt;</p>
<p>const <mark>deleteForm</mark> = document.getElementById('<mark>deleteForm</mark>')</p>
<p><mark>deleteForm</mark>.addEventListener('submit', <mark>deleteUser</mark>)</p>
<p>async function <mark>deleteUser</mark>(e) {</p>
<p>e.preventDefault(deleteForm)</p>
<p>const formData = new FormData(<mark>deleteForm</mark>)</p>
<p>const data = new URLSearchParams(formData)</p>
<p>const response = await fetch('http://localhost:5000/api/users', {</p>
<p>method: "<mark>DELETE</mark>",</p>
<p>body: data</p>
<p>})</p>
<p>const result = await response.json()</p>
<p>console.log("result: " + result.success)</p>
<p>if (result.success)</p>
<p>getUsers()</p>
<p>}</p>
<p>async function getUsers() {</p>
<p>const response = await fetch('http://localhost:5000/api/users')</p>
<p>const users = await response.json()</p>
<p>document.getElementById('data').innerText = JSON.stringify(users)</p>
<p>}</p>
<p>&lt;/script&gt;</p></td>
</tr>
</tbody>
</table>

## Koden i sin helhet

[<u>https://docs.google.com/document/d/11BcnmCJ86VznyVYClfR9sTmdU6gIJTBmCmCUvt7S-v4/edit?usp=sharing</u>](https://docs.google.com/document/d/11BcnmCJ86VznyVYClfR9sTmdU6gIJTBmCmCUvt7S-v4/edit?usp=sharing)

## Router och Async

Alla funktioner deklareras nu med ***async***. Detta för att inte blockera om funktionerna är tidskrävande. Asynkrona funktioner körs parallellt.

För att dela upp koden i mindre logiska delar kommer jag skapa instanser av klassen ***Router*** i ExpressJS.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><mark>import express from 'express'</mark></p>
<p><mark>const router = express.Router();</mark></p></td>
</tr>
</tbody>
</table>

Jag kommer dela upp middleware-funktionerna i 4 filer med namnen. createRouter.mjs, readRouter.mjs, updateRouter.mjs och deleteRouter.mjs. Middleware-funktionerna kopieras därefter från server.mjs till rätt fil och byter ut namnet ***app*** mot ***<span class="mark">router</span>*** i filerna.

Nedan visas ***readRouter.mjs***. Övriga filer kan enkelt skapas på samma sätt.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><mark>import express from 'express'</mark></p>
<p><mark>import users from '../data.mjs'</mark></p>
<p><mark>const router = express.Router();</mark></p>
<p><mark>router.get('/', async function(req, res){</mark></p>
<p><mark>res.json({data: null})</mark></p>
<p><mark>})</mark></p>
<p><mark>router.get('/api/users', async function(req, res){</mark></p>
<p><mark>res.json(users)</mark></p>
<p><mark>})</mark></p>
<p><mark>router.get('/api/users/:uid', async function(req, res){</mark></p>
<p><mark>res.json(users[(Number)(req.params.uid) - 1])</mark></p>
<p><mark>})</mark></p>
<p><mark>export default router</mark></p></td>
</tr>
</tbody>
</table>

Skapa katalogen ***router*** och placera övriga route-filer som du skapar i den. Filen ***server.mjs*** kommer nu få följande utseende.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>import express from "express"</p>
<p>import cors from "cors"</p>
<p>import createRouter from "./router/createRouter.mjs"</p>
<p>import readRouter from './router/readRouter.mjs'</p>
<p>import updateRouter from "./router/updateRouter.mjs"</p>
<p>import deleteRouter from "./router/deleteRouter.mjs"</p>
<p>const app = express()</p>
<p>// ---- Middleware ----</p>
<p>app.use(cors()) // Tillåter anrop från annan domän'</p>
<p>app.use(express.urlencoded({extended: true})) // body urlencoded</p>
<p>app.use(express.json()) // body i json-formatet</p>
<p>app.use(async function(req, res, next){</p>
<p>console.log("Hello Express Server")</p>
<p>next(); // Går vidare till nästa middleware-funktion</p>
<p>})</p>
<p>app.use(createRouter)</p>
<p>app.use(readRouter)</p>
<p>app.use(updateRouter)</p>
<p>app.use(deleteRouter)</p>
<p>// -- End Middleware --</p>
<p>/** Startar servern och lyssnar på port 5000 */</p>
<p>app.listen(5000)</p></td>
</tr>
</tbody>
</table>

# Rest API med databaser

Exemplet består av två API:er med samma funktionalitet men med två olika databaser.

Vi kommer använda MariaDB och MongoDB som databashanterare med exempeldatabasen WorldDB som kan hämtas från [<u>https://data.egyweb.se/db</u>](https://data.egyweb.se/db). Importen av dessa visas senare,![](../.img/06-api-med-express/api-med-express-5.png)

Det behövs även en färdig Docker-miljö som laddas ner på [<u>https://github.com/ByHe/docker-nginx-node-mysql-mongo</u>](https://github.com/ByHe/docker-nginx-node-mysql-mongo) ![](../.img/06-api-med-express/api-med-express-6.png)

Hämta och installera programmet ***MongoDB Compass*** på din dator; kommer användas till att administrera MongoDB.

## Docker-miljön

|  |  |
|----|----|
| ![](../.img/06-api-med-express/api-med-express-2.png) | [<u>Docker-miljö till Rest API med MongoDB och MariaDB</u>](https://youtu.be/30hCaU8qcKY) |

![](../.img/06-api-med-express/api-med-express-7.png)

***ExpressJS*** skall installeras i ***/www/server/*** och använda porten ***5000***. Kan ändras i */config/nginx/nginx.conf*.

Om du vill skapa en ***frontend*** skall den köras i ***/www/html/*** (default). Om du använder SvelteKit eller React skall dessa placeras i ***/www/client***. Glöm i så fall inte att ändra i nginx.conf.

### Installation av node-paket

Öppna en terminal och skriv in följande. Viktigt att byta till server-katalogen (*cd www/server*).

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>cd www/server</p>
<p>npm init -y</p>
<p>npm i express mysql2 mongodb dotenv cors</p>
<p>npm i -D nodemon</p></td>
</tr>
</tbody>
</table>

Öppna filen ***package.json*** och lägg till den gulmarkerade raden under scripts.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>"scripts": {</p>
<p><mark>"dev": "nodemon --inspect=0.0.0.0 server.mjs"</mark></p>
<p>},</p></td>
</tr>
</tbody>
</table>

## Databaserna

### Importera databasen World till MariaDB\

1.  Hämta databasen från [<u>https://data.egyweb.se/db/mariadb/mariadb-world-db.tar.gz</u>](https://data.egyweb.se/db/mariadb/mariadb-world-db.tar.gz) och packa upp.

2.  Starta docker i VS Codes terminal.

|                      |
|----------------------|
| docker compose up -d |

3.  Öppna webbläsaren och skriv in

|                |
|:---------------|
| localhost:8080 |

4.  Logga in med ***root*** och ***12345***.

5.  Skapa en ny databas med namnet ***world***.

6.  Importera från den uppackade katalogen (pkt. 1) ***world.sql***.

7.  Skapa en ny användare med namnet ***world*** (pw: ***12345***) med select-rättigheter till databasen med samma namn, ***world***.

### Importera databasen World till MongoDB

1.  Hämta databasens samlingar i json-formatet från [<u>https://data.egyweb.se/db/mongodb/</u>](https://data.egyweb.se/db/mongodb/)

2.  Starta docker i VS Codes terminal om det inte redan är gjort

|                      |
|----------------------|
| docker compose up -d |

3.  Starta MongoDB Compass och välj "New Connection".

4.  Fyll i lämpligt namn på anslutningen.

5.  Expandera "Advanced Connection Options" och markera "Username/Password". Ange\
    Username: ***root***\
    Password: ***12345***.

6.  Tryck "Save & Connect"

7.  Skapa en ny databas med namnet ***world***.

8.  Skapa samlingarna country, city (och ev. countrylanguage).

9.  Importera de nedladdade json-filerna (pkt. 1) till respektive samling.

## MongoDB, Queries med Compass

I momentet om databaser (Moment 5) fanns en grön ruta med ett antal sql-frågor till databasen "world". Nedan finns dessa sql-frågor anpassade till MongoDB.

Öppna Compass och välj databasen "world" som ligger till vänster. Välj knappen "\>\_ Open MongoDB Shell", uppe till vänster. I terminalen kan man skriva frågorna nedan.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>SELECT * FROM city</p>
<p>db.city.find({})</p>
<p>SELECT * FROM city LIMIT 0,5</p>
<p>db.city.find({}).limit(5)</p>
<p>SELECT Name, Population FROM city</p>
<p>db.city.find({}, { Name: 1, Population: 1, _id: 0 })</p>
<p>SELECT Name, Population FROM city ORDER BY Population</p>
<p>db.city.find({}, { Name: 1, Population: 1, _id: 0 }).sort({ Population: 1 })</p>
<p>SELECT Name, Population FROM city ORDER BY Population DESC</p>
<p>db.city.find({}, { Name: 1, Population: 1, _id: 0 }).sort({ Population: -1 })</p>
<p>SELECT Name, Population FROM city WHERE Name LIKE 'Stockholm'</p>
<p>db.city.find({ Name: 'Stockholm' }, { Name: 1, Population: 1, _id: 0 })</p>
<p>SELECT Name, Population FROM city WHERE Name LIKE 'St%'</p>
<p>db.city.find({ Name: { $regex: '^St' } }, { Name: 1, Population: 1, _id: 0 })</p>
<p>SELECT Name FROM city WHERE Name LIKE '%city'</p>
<p>db.city.find({ Name: { $regex: 'city$', $options: 'i' } }, { Name: 1, _id: 0 })</p>
<p>SELECT Name, Population FROM city WHERE Population&gt;5000000</p>
<p>db.city.find({ Population: { $gt: 5000000 } }, { Name: 1, Population: 1, _id: 0 })</p>
<p>SELECT Name, Population FROM city WHERE Population&gt;3000000 AND Population&lt;4000000</p>
<p>db.city.find({ Population: { $gt: 3000000, $lt: 4000000 } }, { Name: 1, Population: 1, _id: 0 })</p>
<p>SELECT COUNT(*) FROM city WHERE Population&gt;3000000 AND Population&lt;4000000</p>
<p>db.city.countDocuments({ Population: { $gt: 3000000, $lt: 4000000 } })</p>
<p>SELECT COUNT(*) AS Antal FROM city WHERE Population&gt;3000000 AND Population&lt;4000000</p>
<p>db.city.countDocuments({ Population: { $gt: 3000000, $lt: 4000000 } })</p>
<p>SELECT SUM(Population) AS Summa FROM city WHERE CountryCode = 'SWE'</p>
<p>db.city.aggregate([</p>
<p>{ $match: { CountryCode: 'SWE' } },</p>
<p>{ $group: { _id: null, Summa: { $sum: '$Population' } } }</p>
<p>])</p>
<p>INSERT INTO city (Name, CountryCode, District, Population) VALUES ('Ängelholm', 'SWE', 'Skåne län', '22 532')</p>
<p>db.city.insertOne({ Name: 'Ängelholm', CountryCode: 'SWE', District: 'Skåne län', Population: 22532 })</p>
<p>UPDATE city SET Population = '22532' WHERE Name = 'Ängelholm'</p>
<p>db.city.updateOne({ Name: 'Ängelholm' }, { $set: { Population: 22532 } })</p>
<p>DELETE FROM city WHERE Name='Ängelholm'</p>
<p>db.city.deleteOne({ Name: 'Ängelholm' })</p></td>
</tr>
</tbody>
</table>

## ExpressJS

|  |  |
|----|----|
| ![](../.img/06-api-med-express/api-med-express-2.png) | [<u>RestAPI med MongoDB och MariaDB</u>](https://youtu.be/JNHZYFddnkw) |

![](../.img/06-api-med-express/api-med-express-8.png)

Arbetet sker nu i Docker-miljöns server-katalog. Filstrukturen kommer, när allt är klart, bli som bilden t.h. visar.

API:et skall ha följande "end-points".

#### Hämta alla länder i Europa

|                                |
|:-------------------------------|
| http://localhost/api/countries |

#### Hämta alla länder i en vald världsdel.

Där ***:continent*** kan ersättas med Asia, Africa m.m.

|                                           |
|-------------------------------------------|
| http://localhost/api/countries/:continent |

Hämta ett valt land

Där ***:code*** kan ersättas med SWE, FIN, USA m.m..

|                                    |
|------------------------------------|
| http://localhost/api/country/:code |

Hämta städer i ett valt land

Där ***:code*** kan ersättas med SWE, FIN, USA m.m..

|                                   |
|-----------------------------------|
| http://localhost/api/cities/:code |

Att vi börjar alla anrop med ***http://localhost/api*** beror på att webbservern, nginx, kopplar alla anrop till katalogen ***api*** till vår ExpressJS server. Se gärna i filen ***nginx.conf***.

### Paketet dotenv

Vid installationen så installerades paketet ***dotenv***. Vi kommer använda dotenv-paketet för att kunna lagra känslig data i en fil med namnet ***.env***. Ofta användarnamn och lösenord. I filer som skall använda den "känsliga" datan behöver importera paketet dotenv och anropa

|                                           |
|-------------------------------------------|
| <span class="mark">dotenv.config()</span> |

Filen skall placeras i server-katalogens root med namnet .env. Jag kommer endast visa för anslutning till MariaDB, nästa avsnitt.

**.env**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><mark>HOST</mark>="mariadb"</p>
<p><mark>DB</mark>="world"</p>
<p><mark>USER</mark>="world"</p>
<p><mark>PASSWORD</mark>="12345"</p></td>
</tr>
</tbody>
</table>

### Anslutning till MariaDB

Skapa katalogen ***mariadb*** i katalogen ***server*** (www/server/***mariadb***) och filen ***connect.mjs***. Kopplingarna till filen ***.env*** är markerad med gul färg.

**connect.mjs**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>import mysql from 'mysql2/promise'</p>
<p>import dotenv from 'dotenv'</p>
<p><mark>dotenv.config()</mark></p>
<p>export default async function connectToDB(){</p>
<p>const connection = await mysql.createConnection({</p>
<p>host: process.env.<mark>HOST</mark>,</p>
<p>user: process.env.<mark>USER</mark>,</p>
<p>password: process.env.<mark>PASSWORD</mark>,</p>
<p>database: process.env.<mark>DB</mark></p>
<p>});</p>
<p>return connection</p>
<p>}</p></td>
</tr>
</tbody>
</table>

### Anslutning till MongoDB

Skapa katalogen ***mongodb*** i katalogen ***server*** (www/server/***mongodb***) och filen ***connect.mjs***.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>import { MongoClient } from 'mongodb';</p>
<p>const client = new MongoClient("mongodb://root:12345@mongodb");</p>
<p>await client.connect()</p>
<p>const db = await client.db('world')</p>
<p>export const country = await db.collection('country')</p>
<p>export const city = await db.collection('city')</p></td>
</tr>
</tbody>
</table>

### Router med MariaDB

Skapa filen ***router.mjs*** i katalogen ***mariadb***.

mariadb/**router.mjs**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>import express from 'express'</p>
<p>import connectToDB from './connect.mjs'</p>
<p>const router = express.Router();</p>
<p>/**</p>
<p>* Anroppas med domän/countries</p>
<p>* ex. localhost/api/countries</p>
<p>*</p>
<p>* Returnerar länder i Europa.</p>
<p>*/</p>
<p>router.get('/countries', async function (req, res) {</p>
<p>const connection = await connectToDB()</p>
<p>const [rows,] = await connection.execute("SELECT * FROM country WHERE Continent='Europe' ORDER BY Name")</p>
<p>connection.end()</p>
<p>res.json(rows)</p>
<p>})</p>
<p>/**</p>
<p>* Anroppas med domän/api/countries/:continent</p>
<p>* ex. localhost/api/countries/Asia</p>
<p>*</p>
<p>* Returnerar länder i vald kontinent.</p>
<p>*/</p>
<p>router.get('/countries/:continent', async function (req, res) {</p>
<p>const connection = await connectToDB()</p>
<p>const [rows,] = await connection.execute("SELECT * FROM country WHERE Continent=? ORDER BY Name",[req.params.continent])</p>
<p>connection.end()</p>
<p>let country = [];</p>
<p>if(rows.length &gt; 0)</p>
<p>country = rows[0]</p>
<p>res.json(country)</p>
<p>})</p>
<p>/**</p>
<p>* Anroppas med domän/api/country/:countrycode</p>
<p>* ex. localhost/api/countries/SWE</p>
<p>*</p>
<p>* Returnerar land med vald landskod.</p>
<p>*/</p>
<p>router.get('/country/:code', async function (req, res) {</p>
<p>const connection = await connectToDB()</p>
<p>const [rows,] = await connection.execute("SELECT * FROM country WHERE Code = ?",[req.params.code])</p>
<p>connection.end()</p>
<p>res.json(rows)</p>
<p>})</p>
<p>/**</p>
<p>* Anroppas med domän/api/cities/:countrycode</p>
<p>* ex. localhost/api/cities/SWE</p>
<p>*</p>
<p>* Returnerar städer i land med vald landskod.</p>
<p>*/</p>
<p>router.get('/cities/:code', async function (req, res) {</p>
<p>const connection = await connectToDB()</p>
<p>const [rows,] = await connection.execute("SELECT * FROM city WHERE CountryCode = ?",[req.params.code])</p>
<p>connection.end()</p>
<p>res.json(rows)</p>
<p>})</p>
<p>/**</p>
<p>* Övriga anrop till domän/api</p>
<p>*/</p>
<p>router.get('/*', function (req, res) {</p>
<p>res.json({success: false})</p>
<p>})</p>
<p>export default router</p></td>
</tr>
</tbody>
</table>

### Router med MongoDB

Skapa filen ***router.mjs*** i katalogen ***MongoDB***.

mongodb/**router.mjs**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>import express from 'express'</p>
<p>import { country, city } from './connect.mjs';</p>
<p>const router = express.Router()</p>
<p>router.get('/countries', async (req, res) =&gt; {</p>
<p>const result = await country.find({Continent: "Europe"}).toArray();</p>
<p>res.json(result)</p>
<p>})</p>
<p>router.get('/countries/:continent', async (req, res) =&gt; {</p>
<p>const result = await country.find({Continent: req.params.continent}).toArray();</p>
<p>res.json(result)</p>
<p>})</p>
<p>router.get('/country/:code', async (req, res) =&gt; {</p>
<p>const result = await country.findOne({Code: req.params.code.toUpperCase()});</p>
<p>res.json(result)</p>
<p>})</p>
<p>router.get('/cities/:code', async function (req, res) {</p>
<p>const result = await city.find({CountryCode: req.params.code.toUpperCase()}).toArray();</p>
<p>res.json(result)</p>
<p>})</p>
<p>export default router;</p></td>
</tr>
</tbody>
</table>

### Servern server.mjs

Skapa filen ***server.mjs*** i roten på katalogen ***server***.

**server.mjs**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>import express from "express"</p>
<p>import cors from "cors"</p>
<p>import router from './mongodb/router.mjs'</p>
<p>// import router from "./mariadb/router.mjs"</p>
<p>const app = express()</p>
<p>// ---- Middleware ----</p>
<p>app.use(cors()) // Tillåter anrop från annan domän</p>
<p>app.use(router)</p>
<p>// -- End Middleware --</p>
<p>/** Startar servern och lyssnar på port 5000 */</p>
<p>app.listen(5000)</p></td>
</tr>
</tbody>
</table>

Starta servern med

|                      |
|:---------------------|
| docker compose up -d |

Test i webbläsaren genom att anropa API:et.

# Autentisering med bcrypt, JWT och cookie

<table style="width:96%;">
<colgroup>
<col style="width: 6%" />
<col style="width: 90%" />
</colgroup>
<tbody>
<tr>
<td><img src="../.img/06-api-med-express/api-med-express-2.png" /></td>
<td><a href="https://youtu.be/mvILLACZgJo"><u>Autentisering med bcrypt, JWT och cookie (Projektet)</u></a><br />
<a href="https://youtu.be/dm8Om4vQkZc"><u>Autentisering med bcrypt, JWT och cookie (Kod + Teori)</u></a></td>
</tr>
</tbody>
</table>

I detta avsnitt kommer vi jobba mot databasen **egytalk** från Moment 5. Vi kommer skapa följande API och autentisering

- lägga till nya användare

- autentisera användare (logga in och skapa en jwt och cookie)

- verifiera användare från cookie och jwt

- hämta alla användare med data om man är "inloggad"

- Logga ut

Klona projektet från [<u>https://github.com/ByHe/docker-nodejs-auth-egytalk</u>](https://github.com/ByHe/docker-nodejs-auth-egytalk).

I filen "TUTORIAL.md" ges alla förklaringar hur autentiseringen fungerar.

Vi kommer fokusera på filen r**outer.mjs** där vi skapar "end-points" till api:et. Detta då övrig teknik redan har gåtts igenom.

Då nginx i config fil omdirigera alla anrop som börjar med "localhost/api" till vår server så kommer sökvägarna (url) i koden börja med allt efter localhost/api. Exempelvis "**localhost/api/users**" hanterar vi i router.mjs som "**/users**".

## Lägg till användare i egytalk med krypterade lösenord

Det enda nya är hur vi skall kryptera eller rättare sagt hasha lösenordet för de användare vi skall lägga till i tabellen user. Vi kommer använda npm-paketet **bcrypt**.

Vi kommer behöva installera och importera bcrypt till vårt projekt, vilket redan är gjort.

För att kryptera lösenordet "12345" kan man kortfattat skriva.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><mark>import bcrypt from 'bcrypt';</mark></p>
<p><mark>const cost = 10 // lösenordet hashas 2^10 = 1024 ggr</mark></p>
<p><mark>const password = '12345'</mark></p>
<p><mark>const passwordHash = await bcrypt.hash(password, cost);</mark></p></td>
</tr>
</tbody>
</table>

I variabeln **passwordHash** kommer det krypteradet (hashade) lösenordet spara. Det kan se ut som nedan.

|  |
|----|
| <span class="mark">\$2b\$10\$97CdS/wuu00PmhMQLDIjweTqhOHTIumfL2mnyRCKIOvv.8ldsNm5i</span> |

Variabeln **cost** anger hur många gånger lösenordet skall gå igenom hash-processen. Ju fler gånger desto säkrare. Nackdelen är att det tar mycket processorkraft. Till alla lösenord läggs det även till en slumpad textsträng. Ett så kallat **salt**.

Nedan en API-end-point för detta

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>/**</p>
<p>* Middleware för att lägga till en användare i user-tabellen.</p>
<p>* Endpoint: /api/users</p>
<p>* Method: POST</p>
<p>*/</p>
<p>router.post('/users', async function (req, res) {</p>
<p>const result = { success: false }</p>
<p>const cost = 10</p>
<p>const firstName = req.body.firstName</p>
<p>const surName = req.body.surName</p>
<p>const userName = req.body.userName</p>
<p>const password = req.body.password</p>
<p>try {</p>
<p>const passwordHash = await bcrypt.hash(password, cost);</p>
<p>const connection = await connectToDB();</p>
<p>const sql = "INSERT INTO user(uid, firstname, surname,</p>
<p>username, password) VALUES(UUID(),?,?,?,?)";</p>
<p>await connection.execute(sql, [firstName, surName, userName,</p>
<p>passwordHash]);</p>
<p>result.success = true;</p>
<p>} catch (err) {</p>
<p>console.error(err);</p>
<p>} finally {</p>
<p>if (connection) connection.end();</p>
<p>}</p>
<p>res.json(result);</p>
<p>})</p></td>
</tr>
</tbody>
</table>

## Logga in på EGYTalk

När man loggar in på systemet kommer följande ske

![](../.img/06-api-med-express/api-med-express-9.png)

1.  Användarnamn och lösenord skickas till "localhost/api/auth" med metoden post.

2.  Servern verifierar användarnamn och lösenord (**bcrypt**).

3.  Om inloggningen är korrekt skapas en **cookie** med i **JWT** som innehåller användarens **uid**. Servern returnerar även tillbaka användardata som finns i tabellen **user**.

### Skapa en JWT för att verifiera användare

<span class="mark">**J**son**W**eb**T**oken används för att autentisera användare utan att behöva lagra sessionsdata på servern. Vi kommer behöva npm-paketet **jsonwebtoken**.</span>

En JWT består av tre delar separerade med punkter (.) - Header, Payload och Signature i Base64-kodat format.

1.  **Header**: Innehåller information om vilken typ av token det är och vilken algoritm som används för att signera den (t.ex. HMAC, SHA256).

2.  **Payload**: Innehåller själva anspråken, vilket är informationen du vill överföra (t.ex. användar-ID, användarnamn, roller).

3.  **Signature**: Används för att verifiera att vår token inte har ändrats. Den skapas genom att kombinera header och payload, och sedan signera dem med en hemlig nyckel.

<span class="mark">{ **Header** } = { "alg": "HS256", "typ": "JWT" }</span>

<span class="mark">{ **Payload** } = { "uid": "4bc4d238-816d-11ef-adc1-0242ac143004" }</span>

<span class="mark">**Signature** = SflKxwRJSMeKKF2QT4fwpMeJf36POk6yJV_adQssw5c</span>

<span class="mark">Så här kommer vår JWT att se ut med de tre delarna.</span>

<span class="mark">eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1aWQiOiI0YmM0ZDIzOC04MTZkLTExZWYtYWRjMS0wMjQyYWMxNDMwMDQiLCJpYXQiOjE3MjkwNTkyODMsImV4cCI6MTcyOTA3MzY4M30.nIfO1N8dBl3feKMGC8ahAY6DL-goPqIevZG-50_0_K8</span>

Servern kan verifiera med sin hemliga nyckel att JWT är skapad på servern samt plocka ut den lagrade datan. I detta fall { "uid": "4bc4d238-816d-11ef-adc1-0242ac143004" }.

Kortfattat hur nodejs och paketet jsonwebtoken kan skapa en JWT.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><mark>import <strong>jwt</strong> from 'jsonwebtoken';</mark></p>
<p><mark>const uid = "4bc4d238-816d-11ef-adc1-0242ac143004"</mark></p>
<p><mark>const JWTToken = jwt.sign({ uid }, JWT_SECRET, { expiresIn: '4h' });</mark></p></td>
</tr>
</tbody>
</table>

När man i koden signerar anges ingen "header". Detta beror på att vi utnyttjar default-värdena, <span class="mark">{ "alg": "HS256", "typ": "JWT" }</span>. Sista delen i signeringen lägger vi till hur länge vår jwt skall vara giltig.

Vår JWT skall, när man är inloggad, skickas fram och tillbaka mellan klienten (webläsaren) och server. Detta gör vi med hjälp av en så kallad cookie.

### Skapa en cookie med vår JWT

En cookie är en fil som innehåller data (i vår fall vår JWT) som skickas mellan server och klient. För att skapa en cookie behöver vi npm-paketet **cookie**.

Kortfattat hur vi skapar en **cookie** med **namnet "jwt"** med vår JWT från exemplet ovan.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><mark>import { <strong>serialize</strong>, parse } from 'cookie';</mark></p>
<p><mark>const cookie = serialize('jwt', JWTToken, {</mark></p>
<p><mark>httpOnly: true,</mark></p>
<p><mark>secure: true,</mark></p>
<p><mark>sameSite: 'Strict',</mark></p>
<p><mark>maxAge: 14400, // 4h</mark></p>
<p><mark>path: '/'</mark></p>
<p><mark>});</mark></p></td>
</tr>
</tbody>
</table>

Cookien kommer att existera i 4 timmar. Övriga inställningar för cookien bör vara oförändrade.

Nedan en API-end-point för detta.\
**process.env.JWT_SECRET** ligger i filen "**.env**"

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>/**</p>
<p>* Middleware för att autentisera användarnamn och lösenord.</p>
<p>* Om autentisering lyckas skapas en cookie med en JWT och</p>
<p>* returnerar {success: true}.</p>
<p>* Endpoint: /api/auth</p>
<p>* Method: POST</p>
<p>*/</p>
<p>router.post('/auth', async function (req, res) {</p>
<p>const userName = req.body.userName</p>
<p>const password = req.body.password</p>
<p>const response = await authenticateUser(userName, password);</p>
<p>if (!response.success) {</p>
<p>res.json(response)</p>
<p>return;</p>
<p>}</p>
<p>const uid = response.userInfo.uid</p>
<p>const JWTToken = jwt.sign({ uid }, process.env.JWT_SECRET, { expiresIn: '4h' });</p>
<p>const cookie = serialize('jwt', JWTToken, {</p>
<p>httpOnly: true,</p>
<p>secure: process.env.NODE_ENV === 'production', // Använd secure flaggan endast i produktion</p>
<p>sameSite: 'Strict', // 'Lax'</p>
<p>maxAge: 14400, // 4 timmar</p>
<p>path: '/'</p>
<p>});</p>
<p>res.setHeader('Set-Cookie', cookie)</p>
<p>res.json(response)</p>
<p>})</p></td>
</tr>
</tbody>
</table>

Funktionen **authenticateUser** som används ovan

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>/**</p>
<p>* Funktion för att autentisera användarnamn och lösenord.</p>
<p>* Returnerar all användardata (ej lösenord) om</p>
<p>* autentisering lyckas.</p>
<p>*</p>
<p>* @param {string} userName</p>
<p>* @param {string} password</p>
<p>* @returns {Object} { success: false/true, userInfo: [] }</p>
<p>*/</p>
<p>async function authenticateUser(userName, password) {</p>
<p>let result = { success: false, userInfo: [] }</p>
<p>try {</p>
<p>const connection = await connectToDB()</p>
<p>const sql = "SELECT * FROM user WHERE username = ?"</p>
<p>const [rows,] = await connection.execute(sql, [userName])</p>
<p>connection.end()</p>
<p>if (rows.length == 1) {</p>
<p>result.userInfo = rows[0]</p>
<p>if (await bcrypt.compare(password, result.userInfo.password)) {</p>
<p>result.success = true;</p>
<p>delete result.userInfo['password'];</p>
<p>} else {</p>
<p>result.userInfo = [];</p>
<p>}</p>
<p>}</p>
<p>} catch (err) {</p>
<p>console.error(err);</p>
<p>}</p>
<p>return result</p>
<p>}</p></td>
</tr>
</tbody>
</table>

### Autentisera mot en JWT-cookie

Cookien kommer nu att "åka" fram och tillbaka mellan webbläsaren och servern. Varje gång ett anrop av en end-point som vi vill skydda skyddad måste vi kontrollera

1.  Kontrollera att en cookie finns och att den den tillhörande jwt i så fall är skapad på servern med den hemliga nyckeln, JWT_SECRET.

2.  Plocka ut uid från cookiens jwt.

Förenklad kod för att verifiera en jwt-cookie och plocka ut uid. JWT_SECRET har inte tilldelats något värde, men bör lagras i en .env-fil.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><mark>import <strong>jwt</strong> from 'jsonwebtoken';</mark></p>
<p><mark>import { serialize, <strong>parse</strong> } from 'cookie'</mark></p>
<p><mark>router.get('/auth', async function (req, res) {</mark></p>
<p><mark>const cookies = <strong>parse</strong>(req.headers.cookie)</mark></p>
<p><mark>const token = cookies.jwt</mark></p>
<p><mark>let decodedJWT</mark></p>
<p><mark>try {</mark></p>
<p><mark>// Verifiera JWT</mark></p>
<p><mark>decodedJWT = <strong>jwt</strong>.verify(token, JWT_SECRET);</mark></p>
<p><mark>console.log("uid = " + decodedJWT.uid)</mark></p>
<p><mark>} catch (err) {</mark></p>
<p><mark>// Felaktig JWT</mark></p>
<p><mark>console.error(err)</mark></p>
<p><mark>}</mark></p>
<p><mark>}</mark></p></td>
</tr>
</tbody>
</table>
