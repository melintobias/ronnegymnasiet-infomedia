---
titel: Formulär och Express
kurs: webbserverprogrammering-1
moment: 01-formular-och-express
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [nodejs, express, ejs, formulär, get, post, http, javascript]
---

# Formulär och Express

_Webbserverprogrammering 1 · Moment 1 · Formulär och Express · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

## Vad är Node.js, Express och EJS?

- **Node.js** är en exekveringsmiljö som kör JavaScript på webbservern och inte bara i webbläsaren.
- **Express** är ett ramverk för Node.js som hanterar HTTP-anrop (`GET` och `POST`) och _routes_ (webbadresser) och skickar svar tillbaka till klienten. 📖 [Express](https://expressjs.com/).
- **EJS** (_Embedded JavaScript_) är ett mallverktyg (_template engine_) som bäddar in JavaScript-variabler och logik i HTML-sidor på servern innan de skickas till webbläsaren. 📖 [EJS](https://ejs.co/).
- Vi använder projektmallen 💻 [docker-node-mysql-basic](https://github.com/ByHe/docker-node-mysql-basic). Webbservern körs i Docker-containern `node-server` och nås på `http://localhost`.[^port]

Installera tillägget **EJS Beautify** i VS Code. Det formaterar `.ejs`-filer. Se [Hantera projektmallen](../00-introduktion/projektmallen.md).

## Formulär

Ett formulär består oftast av ett antal inmatningselement och en skicka-knapp.

### Formulär med enkla textrutor

Formuläret har en skicka-knapp, även om den inte gör något ännu. Placera koden i en EJS-vy, till exempel `www/views/index.ejs`, där formuläret ska ligga på sidan. Formuläret behöver CSS för att se bättre ut.

```html
<form>
  <label for="namn">Namn</label><br>
  <input type="text" id="namn"><br>
  <input type="submit" value="Skicka">
</form>
```

I nästa exempel får fälten attributet `name`. Då kan servern senare skilja på texterna i de två textrutorna.[^label]

```html
<form>
  <label for="namn">Namn</label><br>
  <input type="text" id="namn" name="namn"><br>
  <label for="telefon">Telefon</label><br>
  <input type="text" id="telefon" name="telefon"><br>
  <input type="submit" value="Skicka">
</form>
```

### Formulär med textyta

I en textyta (`textarea`) kan användaren skriva längre texter på flera rader, till exempel ett meddelande.

```html
<form action="/nysida" method="post">
  <label for="namn">Namn</label><br>
  <input type="text" id="namn" name="namn"><br>
  <label for="meddelande">Meddelande</label><br>
  <textarea id="meddelande" name="meddelande" cols="45" rows="5"></textarea><br>
  <input type="submit" value="Skicka">
</form>
```

### Skicka formulärdata

När användaren klickar på Skicka skickas formulärets data till servern, som behandlar den. Formulärdata kan skickas med metoderna `post` och `get`. Attributet `action` anger vilken route i Express-servern som ska ta emot datan.

```html
<form action="/nysida" method="post">
```

Nu anropas routen `/nysida` i `www/server.js` med metoden `POST`.

Byt metoden till `get`. När du klickar på Skicka anropas `/nysida` med `GET`. Titta på adressfältet i webbläsaren. Hur skiljer sig adressen från när du använder `post`?

## Node.js, Express och EJS

Mallen använder ES-moduler (`"type": "module"` i `package.json`). Därför importerar vi moduler med `import` i stället för det äldre `require()`.[^esm]

Så här hanteras ett anrop i Express och EJS:

1. Klienten (webbläsaren) skickar en HTTP-förfrågan (_request_), till exempel `GET /` eller `POST /nysida`, till servern.
2. Express matchar adressen och metoden mot en route i `www/server.js`.
3. Servern kör JavaScript-koden, läser eventuell inskickad data och renderar en `.ejs`-fil från mappen `www/views/`.
4. Den färdiga HTML-sidan skickas som svar (_response_) till webbläsaren.

Klienten som anropar sidan ser alltså aldrig serverkoden i `server.js` eller EJS-taggarna, bara den färdiga HTML-koden.

### Kom igång med Express och EJS

I `www/server.js` konfigureras Express. `import.meta.dirname` är sökvägen till mappen där `server.js` ligger.[^dirname] Den används för att peka ut mapparna för vyer (`views`) och statiska filer (`public`). `express.urlencoded({ extended: true })` gör att servern kan läsa formulärdata från `POST`-anrop.

`www/server.js`:

```js
import express from 'express';
import path from 'path';

const app = express();
const PORT = 3000;

// Ställ in EJS som mallverktyg och ange sökvägen till mappen views
app.set('view engine', 'ejs');
app.set('views', path.join(import.meta.dirname, 'views'));

// Middleware som läser formulärdata (POST) och lämnar ut statiska filer
app.use(express.urlencoded({ extended: true }));
app.use(express.static(path.join(import.meta.dirname, 'public')));

// Route för startsidan
app.get('/', (req, res) => {
  res.render('index', { rubrik: 'Hello Express & EJS!' });
});

app.listen(PORT, () => {
  console.log(`Servern körs på port ${PORT}`);
});
```

I `.ejs`-filerna i `www/views/` skriver du vanlig HTML. Med taggen `<%= ... %>` skriver du ut ett värde från servern. Taggen kodar om tecken som `<` och `>` så att texten inte tolkas som HTML, vilket skyddar mot XSS (_cross-site scripting_). Med `<% ... %>` kör du JavaScript-satser.[^ejs-taggar]

`www/views/index.ejs` (utdrag):

```ejs
<body>
  <h1>EJS och Express</h1>
  <p>Det går bra att blanda HTML-kod med EJS-kod!</p>
  <h1><%= rubrik %></h1>
</body>
```

Starta Docker-miljön med `docker compose up -d` i projektmappen. Öppna `http://localhost` i webbläsaren och välj **Visa sidkälla**. Där ser du att EJS-taggarna har ersatts med ren HTML.

### Variabler

En variabel kan liknas vid minnet på en miniräknare. Där lagras värden som heltal, decimaltal och text. I modern JavaScript deklareras variabler med `const` om värdet inte ska ändras och med `let` om det ska ändras.

Decimaltal skrivs med punkt som decimaltecken, till exempel `3.34`. JavaScript skiljer på små och stora bokstäver, så `nr1` och `Nr1` är olika variabler. Strängar slås ihop med `+` eller infogas i en mall-literal (_template literal_) med bakåtfnuttar (`` ` ``) och `${variabel}`.

```js
let x = 10; // let eftersom x ska kunna ändra värde
x += 5;

const name = 'Kalle';
const greeting1 = 'Hej ' + name; // Hej Kalle
const greeting2 = `Hej ${name}`; // Samma som ovan

const nr1 = 5;
const nr2 = 3;
const sum = nr1 + nr2;
const div = nr1 / nr2;
```

Ofta vill man öka eller minska värdet i en variabel som är deklarerad med `let`. Tabellen visar varianterna i JavaScript:

| Operation | Alternativ 1 | Alternativ 2 |
| --- | --- | --- |
| Variabeln ökas med 1 | `x = x + 1;` | `x++;` |
| Variabeln minskas med 1 | `x = x - 1;` | `x--;` |
| Variabeln ökas med 5 | `x = x + 5;` | `x += 5;` |
| Variabeln fördubblas | `x = 2 * x;` | `x *= 2;` |

## Formulär och Express

Nu skapar vi en sida med ett formulär. När användaren klickar på Skicka anropas en `POST`-route i Express. Routen tar emot datan via `req.body` och skickar den vidare till en EJS-vy som skriver ut resultatet.

`www/views/index.ejs`:

```html
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="utf-8">
    <title>Formulär och Express</title>
  </head>
  <body>
    <h1>Namntest</h1>
    <form action="/welcome" method="post">
      <label for="forNamn">Förnamn</label><br>
      <input id="forNamn" name="forNamn" type="text" size="20"><br>
      <label for="efterNamn">Efternamn</label><br>
      <input id="efterNamn" name="efterNamn" type="text" size="20"><br>
      <input name="submit" type="submit" value="Skicka">
    </form>
  </body>
</html>
```

I `www/server.js` lägger vi till routen `app.post('/welcome', ...)`. Den tar emot `forNamn` och `efterNamn` från `req.body` och renderar vyn `welcome.ejs`.

`www/server.js` (utdrag):

```js
app.post('/welcome', (req, res) => {
  const fnamn = req.body.forNamn; // forNamn och efterNamn kommer
  const enamn = req.body.efterNamn; // från formulärets name-attribut
  res.render('welcome', { fnamn, enamn });
});
```

`www/views/welcome.ejs`:

```ejs
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="utf-8">
    <title>Formulär och Express</title>
  </head>
  <body>
    <h1>Namn kul</h1>
    <p>Hej <%= fnamn %>, <%= enamn %></p>
  </body>
</html>
```

### Exempel med ett quiz

Formuläret i exemplet använder radioknappar. Radioknappar med samma `name` bildar en grupp, och bara en knapp i gruppen kan vara markerad.

`www/views/quiz.ejs`:

```html
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="utf-8">
    <title>Quiz med formulär och Express</title>
  </head>
  <body>
    <h1>Quiz</h1>
    <form action="/result" method="post">
      <fieldset>
        <legend>Vilket ramverk programmerar vi med på servern i kursen?</legend>
        <label><input type="radio" name="qOne" value="express">Express</label><br>
        <label><input type="radio" name="qOne" value="asp">ASP</label><br>
        <label><input type="radio" name="qOne" value="jsp">JSP</label>
      </fieldset>
      <fieldset>
        <legend>Vilket språk är ett klientskriptspråk?</legend>
        <label><input type="radio" name="qTwo" value="jsp">JSP</label><br>
        <label><input type="radio" name="qTwo" value="js">JavaScript</label><br>
        <label><input type="radio" name="qTwo" value="basic">Basic</label>
      </fieldset>
      <input type="submit" value="Skicka">
    </form>
  </body>
</html>
```

Attributen `name="qOne"` och `name="qTwo"` håller ihop grupperna.[^fieldset] I `www/server.js` hanterar vi både visningen av quizet (`GET /quiz`) och rättningen (`POST /result`):

`www/server.js` (utdrag):

```js
app.get('/quiz', (req, res) => {
  res.render('quiz');
});

app.post('/result', (req, res) => {
  // Skicka formulärdatan vidare till result.ejs
  res.render('result', {
    ansOne: req.body.qOne,
    ansTwo: req.body.qTwo,
  });
});
```

`www/views/result.ejs`:

```ejs
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="utf-8">
    <title>Quiz med formulär och Express</title>
  </head>
  <body>
    <h1>Resultat</h1>
    <%
    let points = 0;
    if (ansOne === 'express') points++;
    if (ansTwo === 'js') points++;
    %>
    <strong>Du fick <%= points %> av 2 möjliga</strong>
  </body>
</html>
```

Det går även att beräkna poängen i `server.js` och skicka resultatet till `result.ejs`.

## Skicka data via länkar

Ibland är det inte praktiskt att skicka information med `POST` via ett formulär. Då kan man i stället använda `GET` och skicka information till en ny sida med en länk.

Skriv ett frågetecken (`?`) efter länkadressen, följt av parameterns namn och värde:

```html
<a href="/page?id=21">Nästa</a>
```

Flera parametrar skiljs åt med `&`:

```html
<a href="/page?id=21&name=kalle&age=13">Nästa</a>
```

Länken skickar tre frågeparametrar (_query parameters_), `id`, `name` och `age`, med värdena `"21"`, `"kalle"` och `"13"`. I Express hämtas de från objektet `req.query` i stället för `req.body`.

Länken i EJS-vyn `views/index.ejs`:

```html
<a href="/page?id=21">Nästa</a>
```

Routen i `server.js`:

```js
app.get('/page', (req, res) => {
  const info = req.query.id;
  res.render('page', { info });
});
```

Vyn `views/page.ejs`:

```ejs
<p>id = <%= info %></p>
```

## Mer om utskrifter och strängar i JavaScript

### Specialtecken i strängar

Texten `Detta är ett "citat" eller?` kan inte skrivas med dubbla citattecken rakt av i en sträng med dubbla citattecken. Citattecknen inuti strängen markeras med omvänt snedstreck (`\"`):

```js
const text1 = "Detta är ett \"citat\" eller?";
```

En sökväg med omvända snedstreck, som `c:\program\app.exe`, kräver att varje omvänt snedstreck skrivs dubbelt (`\\`):

```js
const filePath = 'c:\\program\\app.exe';
```

### Strängar med ", ' eller \`

I JavaScript fungerar dubbla (`"`) och enkla (`'`) citattecken på samma sätt. Mall-literaler med bakåtfnuttar (`` ` ``) kan dessutom innehålla variabler direkt i strängen med `${variabel}`:

```js
const nr = 3;
console.log(`Talet är ${nr}`); // Skriver ut: Talet är 3

const temp = 23;
const msg = `Temperaturen är ${temp}°`; // Gradtecknet direkt efter värdet
```

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Externa resurser

- 📖 [Using HTML form elements](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Basic_native_form_controls) beskriver formulärelementen på MDN.
- 📖 [Routing i Express](https://expressjs.com/en/guide/routing.html) beskriver routes, `req.query` och `req.body`.
- 📖 [Template literals](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Template_literals) beskriver mall-literaler på MDN.

[^port]: Originalet nämnde även `http://localhost:3000`. Express lyssnar på port 3000 inne i containern, men `docker-compose.yml` publicerar porten som `${PORT:-80}`. Från datorn nås servern därför bara på port 80. Se [Introduktion till Node.js och Docker](../00-introduktion/nodejs-och-docker.md).

[^label]: Exemplen kopplar varje `label` till sitt fält med `for` och `id`. Då flyttar ett klick på etiketten markören till fältet, och skärmläsare läser upp etiketten. I originalet saknades kopplingen. Se 📖 [`<label>` på MDN](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/label).

[^esm]: `require()` hör till det äldre modulsystemet CommonJS. Se 📖 [Modules: ECMAScript modules](https://nodejs.org/api/esm.html) i Node.js-dokumentationen.

[^dirname]: `import.meta.dirname` finns i Node.js 20.11 och senare. Med CommonJS heter motsvarigheten `__dirname`. Se 📖 [`import.meta.dirname`](https://nodejs.org/api/esm.html#importmetadirname).

[^ejs-taggar]: `<%- ... %>` skriver ut värdet utan att koda om det och används bara för HTML som du själv litar på, till exempel `include`. Se 📖 [EJS-taggar](https://ejs.co/#docs).

[^fieldset]: I originalet låg varje fråga och dess radioknappar i en enda `label`. En `label` får bara höra till ett formulärfält, så exemplet grupperar i stället frågorna med `fieldset` och `legend`. Se 📖 [`<fieldset>` på MDN](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/fieldset).
