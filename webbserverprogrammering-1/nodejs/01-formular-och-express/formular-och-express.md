## Vad är Node.js, Express och EJS?

- **Node.js** är en exekveringsmiljö som låter oss köra JavaScript på webbservern i stället för bara i webbläsaren.

- **Express.js** är ett ramverk för Node.js som gör det enkelt att hantera HTTP-anrop (GET, POST), routes (webbadresser) och skicka svar tillbaka till klienten.

- **EJS (Embedded JavaScript)** är en mallmotor (template engine) som låter oss bädda in JavaScript-variabler och logik direkt i HTML-sidor på servern innan de skickas till webbläsaren.

- Vi använder vår projektmall **docker-node-mysql-basic** där webbservern körs i en Docker-container (node-server) och nås via http://localhost (port 80) eller http://localhost:3000.

*Tips i VS Code: Installera tillägget **EJS Beautify** för att få syntaxfärgning och formatering i .ejs-filer.*

## Formulär

Ett formulär består oftast av ett antal inmatningselement och en ”skicka-knapp”.

### Formulär med enkla textrutor

Samtliga formulär har en skicka-knapp, även om den i nuläget inte används. Placera koden i en EJS-vy (t.ex. www/views/index.ejs) där du vill att formuläret ska ligga på sidan. För bättre utseende krävs CSS!

\<form\>

\<label\>Namn\</label\>\<br\>

\<input type="text"\>\<br\>

\<input type="submit" value="Skicka"\>

\</form\>



I nästa exempel används attributet name för att servern senare ska kunna skilja på datan som skrivs in i de två textrutorna.

\<form\>

\<label\>Namn\</label\>\<br\>

\<input type="text" name="namn"\>\<br\>

\<label\>Telefon\</label\>\<br\>

\<input type="text" name="telefon"\>\<br\>

\<input type="submit" value="Skicka"\>

\</form\>



### Formulär med textyta

I en textyta eller textarea kan man mata in större texter på flera rader. Den är användbar om användaren ska skicka ett meddelande eller liknande.

\<form action="/nysida" method="post"\>

\<label\>Namn\</label\>\<br\>

\<input type="text" name="namn"\>\<br\>

\<label\>Meddelande\</label\>\<br\>

\<textarea name="meddelande" cols="45" rows="5"\>\</textarea\>\<br\>

\<input type="submit" value="Skicka"\>

\</form\>



### Skicka formulärdata

När man klickar på knappen ”Skicka” ska formulärets indata skickas och behandlas. Formulärdata kan skickas med metoderna post och get. Vi måste ange vart datan ska skickas, vilket görs till en route i vår Express-server via attributet action.

> \<form action="/nysida" method="post"\>

Nu kommer routen /nysida i www/server.js att anropas med metoden POST.

Prova att byta ut metoden till get. När du klickar på skicka-knappen anropas /nysida med GET. Lägg märke till adressen i adressfältet i webbläsaren – hur skiljer den sig åt jämfört med när du använder metoden post?

## Node.js, Express och EJS

I Node.js använder vi **ES Modules** ("type": "module" i package.json), vilket innebär att vi importerar moduler med import i stället för äldre require().

Så här fungerar ett anrop i Express och EJS:

1.  Klienten (webbläsaren) skickar en HTTP-request (t.ex. GET / eller POST /nysida) till servern.

2.  Express matchar adressen och metoden mot en **route** i www/server.js.

3.  Servern kör vår JavaScript-kod, läser eventuell inskickad data och renderar en .ejs-fil från mappen www/views/.

4.  Den färdiga HTML-sidan skickas som svar (response) till webbläsaren.

En konsekvens av detta är att den klient som anropar sidan inte kan se serverkoden i server.js eller EJS-taggarna – bara resultatet i form av HTML.

### Kom igång med Express och EJS

I www/server.js konfigurerar vi Express med import.meta.dirname för att peka ut var våra vyer (views) och statiska filer (public) ligger, samt aktiverar express.urlencoded({ extended: true }) så att servern kan läsa formulärdata från POST-anrop.

**www/server.js**

import express from 'express';

import path from 'path';

const app = express();

const PORT = 3000;

// Ställ in EJS som mallmotor och ange sökväg till views-mappen

app.set('view engine', 'ejs');

app.set('views', path.join(import.meta.dirname, 'views'));

// Middleware för att kunna läsa formulärdata (POST) och statiska filer

app.use(express.urlencoded({ extended: true }));

app.use(express.static(path.join(import.meta.dirname, 'public')));

// Route för startsidan

app.get('/', (req, res) =\> {

res.render('index', { rubrik: 'Hello Express & EJS!' });

});

app.listen(PORT, () =\> {

console.log(\`Servern körs på port \${PORT}\`);

});



I våra .ejs-filer i www/views/ skriver vi vanlig HTML och bäddar in värden från servern med taggarna \<%= ... %\> (som automatiskt skyddar mot skadlig kod/XSS) eller kör JavaScript-satser med \<% ... %\>.

**www/views/index.ejs**

> \<body\>\
> \<h1\>EJS och Express\</h1\>\
> \<p\>Det går bra att blanda HTML-kod med EJS-kod!\</p\>\
> \<h1\>\<%= rubrik %\>\</h1\>\
> \</body\>



Starta Docker-miljön med ***docker compose up -***d i projektmappen, öppna http://localhost i webbläsaren och välj **Visa sidkälla** för att se att EJS-taggarna har översatts till ren HTML.

### Variabler

En variabel kan liknas vid ett minne på en miniräknare där vi lagrar olika värden som heltal, flyttal och text. I modern JavaScript deklarerar vi variabler med ***const*** (om värdet inte ska ändras) eller ***let*** (om värdet ska ändras).

Decimaltal skrivs med en punkt som decimalavskiljare: 3.34. JavaScript skiljer på små och stora bokstäver (nr1 är inte samma variabel som Nr1). Strängar slås ihop med + eller infogas direkt i text med template literals (backticks \` och \${variabel}).

let x = 10; // let då x skall kunna ändra sitt värde

x += 5

const name = 'Kalle';

const greeting_1 = "Hej " + name; // Hej Kalle

const greeting_2 = \`Hej \${name}\`; // Samma som ovan

const nr1 = 5;

const nr2 = 3;

const sum = nr1 + nr2;

const div = nr1 / nr2;



Vid många tillfällen vill man öka eller minska en variabels värde (deklarerad med let). I tabellen visas de olika varianter som finns i JavaScript:

| Operation               | Alternativ 1 | Alternativ 2 |
|-------------------------|--------------|--------------|
| Variabeln ökas med 1    | x = x + 1;   | x++;         |
| Variabeln minskas med 1 | x = x - 1;   | x--;         |
| Variabeln ökas med 5    | x = x + 5;   | x += 5;      |
| Variabeln fördubblas    | x = 2 \* x;  | x \*= 2;     |

 

## Formulär och Express

Vi ska nu skapa en sida med ett formulär. När man klickar på ”Skicka”-knappen ska en POST-route i Express anropas, ta emot datan via req.body och skicka den vidare till en EJS-vy som skriver ut resultatet.

**www/views/index.ejs**

\<!DOCTYPE html\>

\<html lang="sv"\>

\<head\>

\<meta charset="UTF-8"\>

\<title\>Formulär och Express\</title\>

\</head\>

\<body\>

\<h1\>Namntest\</h1\>

\<form action="/welcome" method="post"\>

\<label\>Förnamn\</label\>\<br\>

\<input name="forNamn" type="text" size="20"\>\<br\>

\<label\>Efternamn\</label\>\<br\>

\<input name="efterNamn" type="text" size="20"\>\<br\>

\<input name="submit" type="submit" value="Skicka"\>

\</form\>

\</body\>

\</html\>



I www/server.js lägger vi till en app.post('/welcome', ...)-route som tar emot forNamn och efterNamn från req.body och renderar vyn welcome.ejs.

**www/server.js (utdrag)**

app.post('/welcome', (req, res) =\> {

const fnamn = req.body.forNamn; // forNamn och efterNamn kommer

const enamn = req.body.efterNamn; // från formulärets name-attribut

res.render('welcome', { fnamn, enamn });

});



**www/views/welcome.ejs**

\<!DOCTYPE html\>

\<html lang="sv"\>

\<head\>

\<meta charset="UTF-8"\>

\<title\>Formulär och Express\</title\>

\</head\>

\<body\>

\<h1\>Namn kul\</h1\>

\<p\>Hej \<%= fnamn %\>, \<%= enamn %\>\</p\>

\</body\>

\</html\>



### Exempel med en quiz

I exemplet använder vi radioknappar i formuläret. Det speciella med radioknappar är att man grupperar dem med samma name-attribut och att endast en knapp i gruppen kan vara markerad.

**www/views/quiz.ejs**

\<!DOCTYPE html\>

\<html lang="sv"\>

\<head\>

\<meta charset="UTF-8"\>

\<title\>Quiz med Formulär och Express\</title\>

\</head\>

\<body\>

\<h1\>Quiz\</h1\>

\<form action="/result" method="post"\>

\<label\>Vilket ramverk programmerar vi med på servern i kursen?\<br\>

\<input type="radio" name="qOne" value="express"\>Express\<br\>

\<input type="radio" name="qOne" value="asp"\>ASP\<br\>

\<input type="radio" name="qOne" value="jsp"\>JSP\<br\>\<br\>

\</label\>

\<label\>Vilket språk är ett klientskriptspråk?\<br\>

\<input type="radio" name="qTwo" value="jsp"\>JSP\<br\>

\<input type="radio" name="qTwo" value="js"\>JavaScript\<br\>

\<input type="radio" name="qTwo" value="basic"\>Basic\<br\>\<br\>

\</label\>

\<input type="submit" value="Skicka"\>

\</form\>

\</body\>

\</html\>



Radio-grupperna hålls samman av attributen name="qOne" och name="qTwo". I www/server.js hanterar vi både visningen av quizet (GET /quiz) och rättningen (POST /result):

**www/server.js (utdrag)**

app.get('/quiz', (req, res) =\> {

res.render('quiz');

});

app.post('/result', (req, res) =\> {

// Skicka formulärdatan vidare till result.ejs

res.render('result', {

ansOne: req.body.qOne,

ansTwo: req.body.qTwo

});

});



**www/views/result.ejs**

\<!DOCTYPE html\>

\<html lang="sv"\>

\<head\>

\<meta charset="UTF-8"\>

\<title\>Quiz med Formulär och Express\</title\>

\</head\>

\<body\>

\<h1\>Resultat\</h1\>

\<%

let points = 0;

if (ansOne === 'express') points++;

if (ansTwo === 'js') points++;

%\>

\<strong\>Du fick \<%= points %\> av 2 möjliga\</strong\>

\</body\>

\</html\>



Det går även att beräkna poängen i server.js och skicka resultatet till result.ejs.

### Skicka data via länkar

Ibland är det inte praktiskt att skicka information med POST-metoden via formulär. I stället kan man använda metoden GET och skicka vidare information till en ny sida via en länk.

För att göra detta skriver man efter länkadressen ett frågetecken (?) och namnet på parametern samt tilldelar den ett värde:

\<a href="/page?id=21"\>Nästa\</a\>



För att skicka flera värden separerar man de olika parametrarna med ett &-tecken:

\<a href="/page?id=21&name=kalle&age=13"\>Nästa\</a\>



I detta fall skickas tre query-parametrar: id, name och age med värdena "21", "kalle" och "13". I Express hämtar vi dessa från objektet req.query i stället för req.body.

<table>
<colgroup>
<col style="width: 33%" />
<col style="width: 33%" />
<col style="width: 33%" />
</colgroup>
<thead>
<tr>
<th><p>Länk i EJS-vy (views/index.ejs)</p></th>
<th><p>Route i Express (server.js)</p></th>
<th><p>Vy (views/page.ejs)</p></th>
</tr>
</thead>
<tbody>
<tr>
<td><p>&lt;a href="/page?id=21"&gt;Nästa&lt;/a&gt;</p></td>
<td><p>app.get('/page', (req, res) =&gt; {</p>
<p>  const info = req.query.id;</p>
<p>  res.render('page', { info });</p>
<p>});</p></td>
<td><p>&lt;p&gt;id = &lt;%= info %&gt;&lt;/p&gt;</p></td>
</tr>
</tbody>
</table>

 

## Mer om utskrifter och strängar i JavaScript

### Utskrift av speciella tecken

Om man vill skriva ut texten: Detta är ett "citat" eller? kan man inte använda dubbla citattecken rakt av utan att markera dem med omvänt snedstreck (\\"):

const text1 = "Detta är ett \\"citat\\" eller?";



Om man ska skriva ut en sökväg med omvända snedstreck, som c:\program\app.exe, behöver varje backslash skrivas dubbelt (\\\\):

const filePath = "c:\\\program\\\app.exe";



### Strängar med ", ' eller \`

I JavaScript fungerar dubbla citattecken (") och enkla citattecken (') på samma sätt. Däremot finns även template literals med backticks (\`), där man kan infoga variabler direkt inuti strängen med \${variabel}:

const nr = 3;

console.log(\`Talet är \${nr}\`); // Skriver ut: Talet är 3

const temp = 23;

const msg = \`Temperaturen är \${temp}°\`; // Gradtecknet direkt intill värdet


