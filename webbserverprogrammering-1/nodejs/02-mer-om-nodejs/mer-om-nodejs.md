---
titel: Mer om Node.js
kurs: webbserverprogrammering-1
moment: 02-mer-om-nodejs
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [nodejs, express, ejs, teckenkodning, utf-8, loopar, villkor, funktioner, moduler, arrayer, objekt, json, xss]
---

# Mer om Node.js

_Webbserverprogrammering 1 · Moment 2 · Mer om Node.js · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Exempel som du bör testa själv är markerade med 🛠️.

## Teckenkodning

En dator förstår inte tecken, bara tal. Därför har varje tecken en egen sifferkod. Som programmerare behöver du känna till flera teckentabeller. Här beskrivs de viktigaste.

### ASCII

ASCII är en gammal teckenkodning med 7 bitar och 128 koder (0–127).[^ascii] Svenska tecken som å, ä och ö saknas.

### ISO-8859-1

ISO-8859-1 kallas även Latin 1. Den använder 1 byte per tecken och har 191 skrivbara tecken. Vissa symboler saknas, till exempel eurotecknet (€).

### Windows-1252

Windows-1252 är en utökning av ISO-8859-1. Sidor och filer från äldre Windowsverktyg använder ofta Windows-1252 men anger felaktigt att de använder ISO-8859-1.

### UTF-8

UTF-8 är den globala standarden. Den kan koda alla tecken i Unicode, som i dag omfattar över 150 000 tecken.[^unicode] UTF-8 lagrar varje tecken i 1–4 byte, medan de äldre teckenkodningarna ovan alltid lagrar ett tecken i 1 byte.

- Tecknen i ASCII lagras med samma byte i UTF-8. Därför är UTF-8 bakåtkompatibel med ASCII.
- Tecken som å, ä och ö lagras som 2 byte i UTF-8. Om en sida eller fil tolkas med fel teckentabell, till exempel ISO-8859-1 i stället för UTF-8, visas två konstiga tecken för varje bokstav, till exempel `Ã¥`, `Ã¤` och `Ã¶`.

UTF-8 är den moderna standarden och rymmer alla kända tecken, så vi använder alltid den. Vi behöver ändå känna till de andra för att kunna lösa konflikter mellan olika system.

### Node.js, Express och teckenkodning

I PHP räknar strängfunktioner som `strlen()` byte, så PHP behöver särskilda `mb_`-funktioner för att räkna tecken.[^php-byte] JavaScript hanterar däremot text som Unicode från grunden, och Node.js läser och skriver UTF-8.[^utf16]

```js
const ord = 'ööö';
console.log(ord.length); // Skriver ut 3
```

När Express skickar en HTML-sida med `res.render()` eller `res.send()` får HTTP-svaret automatiskt fältet `Content-Type: text/html; charset=utf-8` i sitt huvud.

### Tips för att slippa de vanligaste felen

1. Ange alltid teckenkodningen i `<head>` i dina `.ejs`-mallar:

   ```html
   <head>
     <meta charset="utf-8">
     <title>Min sida</title>
   </head>
   ```

2. Kontrollera att VS Code visar UTF-8 längst ned i statusfältet när du kodar.
3. Ange alltid `'utf-8'` som teckenkodning när du läser eller skriver filer med Node.js (`fs/promises`).
4. Ange `charset: 'utf8mb4'` när du ansluter till databasen (MariaDB i senare moment).

## JavaScript på servern med Node.js och EJS

Precis som i [moment 1](../01-formular-och-express/formular-och-express.md) tar `www/server.js` emot indata från `req.body` eller `req.query` och skickar vidare datan med `res.render('vy', { ... })`. Beräkningar, loopar och villkor kan vi skriva direkt i `.ejs`-filerna med `<% ... %>` och `<%= ... %>`. Mer om hur vi använder `req.body` och `req.query` kommer senare.

### Testa din kod i projektmallen

För att testa JavaScript-kod skapar du en enkel EJS-vy i projektmallen och kopplar den till en route i `www/server.js`.

1. Skapa vyn `www/views/test.ejs`:

   ```html
   <!doctype html>
   <html lang="sv">
     <head>
       <meta charset="utf-8">
       <title>Testsida</title>
     </head>
     <body>
       <h1>TEST</h1>
     </body>
   </html>
   ```

2. Skapa routen i `www/server.js`:

   ```js
   app.get('/test', (req, res) => {
     res.render('test');
   });
   ```

Starta servern med `docker compose up -d` och gå till `http://localhost/test` i webbläsaren för att se resultatet.

### EJS-taggar

I EJS-mallar skriver du JavaScript direkt i HTML-strukturen med särskilda taggar:

- `<% ... %>` (_scriptlet tag_) kör JavaScript-kod utan att skriva ut något i HTML-koden. Den används till exempel för villkorssatser (`if`/`else`), loopar (`for`/`while`) och variabeldeklarationer.
- `<%= ... %>` (_output tag_) räknar ut ett uttryck eller en variabel och skriver ut resultatet i HTML-koden. Värdet HTML-kodas automatiskt, vilket skyddar mot XSS-attacker.

### Bryta kod och blanda EJS med HTML 🛠️

Du behöver inte skriva hela block av HTML eller JavaScript i taget. Du kan bryta JavaScript-koden med `<% ... %>` mitt i strukturen och placera vanlig HTML eller utskriftstaggar (`<%= ... %>`) däremellan.

Då blir det enkelt att visa HTML-element utifrån villkor eller i loopar, utan att bygga stora textsträngar i JavaScript:

```ejs
<%
let anvandare = true; // Växla mellan true och false
let namn = 'Eva';
if (anvandare) { %>
  <p>Välkommen tillbaka, <strong><%= namn %></strong>!</p>
<% } else { %>
  <p>Du är inte inloggad.</p>
<% } %>
```

Testa koden i `test.ejs`!

## Loopar

Looparna i JavaScript fungerar som i Java och de flesta andra språk.

### for-loop i EJS

När du skriver villkor eller loopar i EJS stänger du ofta `<% ... %>` för att kunna skriva vanliga HTML-element. Sedan skriver du ut värden med `<%= ... %>` och öppnar en ny `<% ... %>` för att stänga måsvingen (`}`):[^for]

```ejs
<p>
<% for (let i = 0; i < 10; i++) { %>
  <%= i %><br>
<% } %>
</p>
```

### while-loop i EJS

```ejs
<p>
<% let i = 0;
while (i < 10) { %>
  <%= i %><br>
<% i++;
} %>
</p>
```

## Funktioner och ES-moduler

En funktion i JavaScript fungerar som en metod i Java. Projektmallen använder ES-moduler (`"type": "module"` i `www/package.json`). Därför delar vi upp återanvändbara funktioner i separata filer med `export` och hämtar dem med `import`. Använd inte `require()`.[^require]

Skapa en egen mapp i `www/` för hjälpfunktioner, till exempel `www/utils/`.

Oftast görs beräkningarna i `server.js`, som skickar resultatet vidare till `.ejs`-filen.

`www/utils/math.js`:

```js
export function sum(t1, t2) {
  return t1 + t2;
}

export function multiply(t1, t2) {
  return t1 * t2;
}
```

`www/server.js` (utdrag):

```js
import express from 'express';
import path from 'path';
import { sum, multiply } from './utils/math.js';

const app = express();
app.set('view engine', 'ejs');
app.set('views', path.join(import.meta.dirname, 'views'));

// Med flera funktioner ...
app.get('/matte', (req, res) => {
  const summa = sum(2, 5);
  const prod = multiply(2, 5);
  res.render('matte', { summa, prod });
});
```

`www/views/matte.ejs`:

```ejs
<p>Summan av 2 och 5 är <%= summa %></p>
<p>Produkten av 2 och 5 är <%= prod %></p>
```

## Arrayer och objekt

En array eller ett objekt är en datastruktur som kan innehålla flera värden. Varje värde hör till ett index eller en nyckel.

### Indexerad array

Varje värde får ett index som börjar på 0. Exemplet skriver ut resultatet med `console.log()`. Kod i en EJS-mall körs på servern, så utskriften hamnar i serverns logg och inte i webbläsarens konsol. Visa loggen med `docker compose logs -f node-server`.[^konsol]

```ejs
<%
const names = ['Henrik', 'Gabriella', 'Hans Erik'];
console.log('Namn i array: ' + names[0] + ', ' + names[1] + ', ' + names[2]);

// Lägg till ett värde sist i arrayen
names.push('Pia'); // Får index 3
console.log(names.length); // Skriver ut 4
%>
```

En indexerad array kan du loopa igenom i EJS med en vanlig `for`-loop eller en `for...of`-loop:

```ejs
<ul>
<% const names = ['Henrik', 'Gabriella', 'Hans Erik'];
for (const name of names) { %>
  <li><%= name %></li>
<% } %>
</ul>
```

### Objekt

I JavaScript kopplar ett objekt (`{ nyckel: värde }`) värden till namngivna nycklar. Objekt motsvarar associativa arrayer i PHP och liknar `HashMap` i Java.

```js
const property = {
  name: 'Gabriella',
  age: 18,
  phone: '090 12 12 12',
};

// Lägg till en ny egenskap i objektet
property.password = 'qwerty';
// eller
property['password'] = 'qwerty';
```

### Loopa igenom nycklar och värden

Använd `Object.values()` om du vill loopa igenom och skriva ut objektets värden:[^values]

```ejs
<ul>
<% for (const value of Object.values(property)) { %>
  <li>Värdet: <%= value %></li>
<% } %>
</ul>
```

Använd `Object.entries()` om du vill skriva ut både nyckel och värde i en EJS-vy:

```ejs
<ul>
<% for (const [key, value] of Object.entries(property)) { %>
  <li><%= key %>: <%= value %></li>
<% } %>
</ul>
```

## Villkor

I JavaScript finns en jämförelse med tre likhetstecken (`===`) som testar strikt likhet.

### if-satsen

Använd alltid `===`. Det kontrollerar att både värdet och datatypen är lika.[^likhet]

```ejs
<%
const talEtt = '5';
const talTva = 5;
if (talEtt === talTva) {
  console.log('Likhet');
} else {
  console.log('Olikhet'); // Skriver ut Olikhet eftersom datatyperna skiljer sig åt
}
%>
```

### switch-satsen

`switch` fungerar som i Java.

```ejs
<%
const name = 'Kalle';
switch (name) {
  case 'Johan':
    console.log('Hej Johan');
    break;
  case 'Kalle':
    console.log('Hej Kalle');
    break;
  case 'Lisa':
    console.log('Hej Lisa');
    break;
  default:
    console.log('FEL!!!');
}
%>
```

## Säkerhet och validering

Det finns mycket att tänka på när man bygger en säker webbplats. Data från användare via formulär (`req.body`) eller länkar (`req.query`) är alltid en risk. Kontrollera den innan du använder eller sparar den.

### Filtrera bort skadlig kod (XSS)

En användare kan skriva in skadlig HTML eller JavaScript i ett formulär, till exempel `<script>...</script>`. Den typen av attack kallas XSS (_cross-site scripting_).

- **Säker utskrift i EJS:** `<%= variabel %>` omvandlar farliga tecken till HTML-entiteter, till exempel blir `<` till `&lt;`. Koden syns som vanlig text på skärmen och körs inte. Använd aldrig `<%- variabel %>` för data från användare!
- **Ta bort taggar och tecken på servern:** Du kan också rensa strängar i JavaScript. `.trim()` tar bort blanksteg i början och slutet, och `.replace()` kan ta bort HTML-taggar.[^rensa][^snedstreck]

```js
// Tar bort blanksteg i början och slutet
data = data.trim();
// Tar bort HTML-taggar
data = data.replace(/<[^>]*>/g, '');
```

### Kontrollera indata och omdirigera med res.redirect

När en route i `www/server.js` tar emot data från ett formulär bör den kontrollera att fältet finns och inte är tomt. Om något saknas kan routen skicka besökaren tillbaka till formuläret med `res.redirect('/')`.

### Exempel

Exemplet består av en formulärvy (`index.ejs`), en mottagande route i `server.js` och en resultatvy (`resultat.ejs`).

`www/views/index.ejs`:

```html
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="utf-8">
    <title>Test Express</title>
  </head>
  <body>
    <form action="/test" method="post">
      <label for="text">Mata in text</label><br>
      <textarea id="text" rows="10" cols="80" name="text"></textarea><br>
      <input type="submit" value="Kör">
    </form>
  </body>
</html>
```

`www/server.js` (utdrag):

```js
app.get('/', (req, res) => {
  res.render('index');
});

app.post('/test', (req, res) => {
  let data = req.body.text;

  // Kontrollera att fältet inte är tomt
  if (!data || data.trim() === '') {
    return res.redirect('/');
  }

  // Ta bort blanksteg i början och slutet
  data = data.trim();
  res.render('resultat', { text: data });
});
```

`www/views/resultat.ejs`:

```ejs
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="utf-8">
    <title>Resultat</title>
  </head>
  <body>
    <h1>Inskickad text</h1>
    <p><%= text %></p>
  </body>
</html>
```

## Objekt och filhantering med JSON i Node.js (fördjupning)

I JavaScript samlar och strukturerar vi ofta data i vanliga objekt (`{ nyckel: värde }`) och arrayer med objekt, till exempel uppgifter om användare.

### Skapa och arbeta med JavaScript-objekt

Ett objekt skapas med måsvingar (`{ }`). Varje egenskap är ett par med nyckel och värde. Med punktnotation (`person.firstName`) läser eller ändrar du ett värde.

```js
const person = {
  firstName: 'Henrik',
  surName: 'Bygren',
  userName: 'ByHe',
  passWord: '12345',
};
console.log(person.firstName + ' ' + person.surName); // Henrik Bygren
```

Flera objekt kan läggas i en array, till exempel en hel lista med användare:[^losenord]

```js
const personArray = [
  { firstName: 'Kalle', surName: 'Nilsson', userName: 'NiKa', passWord: '1234523' },
  { firstName: 'Henrik', surName: 'Bygren', userName: 'ByHe', passWord: '2222223' },
  { firstName: 'Eva', surName: 'Jansson', userName: 'JaEv', passWord: '33333343' },
];

// Hämta förnamnet på den första personen i arrayen
console.log(personArray[0].firstName); // Kalle
```

### Vad är JSON?

JSON (_JavaScript Object Notation_) är ett textbaserat dataformat som bygger på hur objekt och arrayer skrivs i JavaScript. JSON används överallt på webben för att lagra data i filer och skicka information mellan server och klient. 📖 [JSON på MDN](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/JSON).

Till skillnad från JavaScript-objekt i kod måste alla nycklar i JSON stå inom dubbla citattecken (`"firstName"`). JSON får inte heller innehålla kommentarer eller funktioner.

Exempel på innehållet i `www/data/persons.json`:

```json
[
  {
    "firstName": "Kalle",
    "surName": "Nilsson",
    "userName": "NiKa",
    "passWord": "1234523"
  },
  {
    "firstName": "Henrik",
    "surName": "Bygren",
    "userName": "ByHe",
    "passWord": "2222223"
  }
]
```

### Spara och läsa en array med objekt i en JSON-fil

I Node.js använder vi den inbyggda modulen `fs/promises` tillsammans med två inbyggda JSON-metoder:

- `JSON.stringify(data, null, 2)` omvandlar ett JavaScript-objekt eller en array till en formaterad JSON-sträng som kan sparas i en fil. Talet 2 ger indrag med två blanksteg.
- `JSON.parse(text)` omvandlar en JSON-sträng från en fil tillbaka till JavaScript-objekt och arrayer som vi kan loopa igenom och arbeta med i koden.

```js
import fs from 'fs/promises';
import path from 'path';

const filePath = path.join(import.meta.dirname, 'data', 'persons.json');

// 1. Skapa en array med objekt och spara den i en JSON-fil
const personArray = [
  { firstName: 'Kalle', surName: 'Nilsson', userName: 'NiKa', passWord: '1234523' },
  { firstName: 'Henrik', surName: 'Bygren', userName: 'ByHe', passWord: '2222223' },
  { firstName: 'Eva', surName: 'Jansson', userName: 'JaEv', passWord: '33333343' },
];
await fs.writeFile(filePath, JSON.stringify(personArray, null, 2), 'utf-8');

// 2. Läs JSON-filen och omvandla den tillbaka till en array med objekt
const rawData = await fs.readFile(filePath, 'utf-8');
const loadedPersons = JSON.parse(rawData);

// Nu kan vi använda objekten som vanligt
console.log(loadedPersons[1].firstName); // Henrik
```

Exemplet använder `await` direkt i modulen, utanför en funktion. Det fungerar i ES-moduler.[^await] Mappen `www/data/` måste finnas innan filen sparas.

### Öppna en fil, lägga till ett objekt och spara

När vi lägger till en användare i en befintlig JSON-fil utan att skriva över de gamla följer vi tre steg:

1. Läs filen med `fs.readFile()` och omvandla JSON-texten till en JavaScript-array med `JSON.parse()`.
2. Lägg till det nya objektet sist i arrayen med `.push()`.
3. Spara hela den uppdaterade arrayen i filen med `JSON.stringify()` och `fs.writeFile()`.

```js
import fs from 'fs/promises';
import path from 'path';

const filePath = path.join(import.meta.dirname, 'data', 'persons.json');

// 1. Läs den befintliga filen och omvandla den till en array
const rawData = await fs.readFile(filePath, 'utf-8');
const personArray = JSON.parse(rawData);

// 2. Skapa ett nytt objekt och lägg till det i arrayen
const nyPerson = {
  firstName: 'Sara',
  surName: 'Lind',
  userName: 'LiSa',
  passWord: 'hemligt123',
};
personArray.push(nyPerson);

// 3. Spara den uppdaterade arrayen i samma JSON-fil
await fs.writeFile(filePath, JSON.stringify(personArray, null, 2), 'utf-8');
```

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Externa resurser

- 📖 [Character encodings for beginners](https://www.w3.org/International/questions/qa-what-is-encoding) förklarar teckenkodning hos W3C.
- 📖 [Loopar och iteration på MDN](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Loops_and_iteration) beskriver `for`, `while` och `for...of`.
- 📖 [JavaScript-moduler på MDN](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules) beskriver `import` och `export`.
- 📖 [`fs/promises` i Node.js](https://nodejs.org/api/fs.html#promises-api) beskriver hur du läser och skriver filer.

[^ascii]: Originalet angav 127 tecken. Med 7 bitar finns 2⁷ = 128 koder, 0–127, varav 33 är styrtecken.

[^unicode]: Originalet angav mer än 100 000 tecken. Unicode 17.0 från 2025 omfattar drygt 159 000 tecken. Se 📖 [Unicode 17.0.0](https://www.unicode.org/versions/Unicode17.0.0/).

[^utf16]: JavaScript lagrar strängar internt som UTF-16, och `length` räknar UTF-16-enheter. Det ger rätt antal för å, ä och ö, men till exempel en emoji räknas som 2. Node.js använder UTF-8 när text läses och skrivs. Se 📖 [`String.length` på MDN](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/length).

[^php-byte]: Tidigare stod det att PHP skapades före UTF-8. UTF-8 togs fram 1992 och PHP 1994, men PHP:s strängfunktioner räknar byte. Se 📖 [`strlen()`](https://www.php.net/manual/en/function.strlen.php), 📖 [History of PHP](https://www.php.net/manual/en/history.php.php) och 📖 [RFC 3629](https://www.rfc-editor.org/rfc/rfc3629).

[^for]: Exemplet med `for`-loopen saknades i originalet och är tillagt här.

[^require]: `require()` hör till det äldre modulsystemet CommonJS. Se 📖 [Modules: ECMAScript modules](https://nodejs.org/api/esm.html).

[^konsol]: Originalet hänvisade till fliken Console under Inspektera i webbläsaren. Där syns bara utskrifter från JavaScript som körs i webbläsaren.

[^values]: Originalet loopade direkt över objektet med `for (const value of property)`. Vanliga objekt går inte att loopa igenom med `for...of`, och koden ger felet `property is not iterable`. Se 📖 [`Object.values()` på MDN](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/values).

[^likhet]: `==` omvandlar datatyperna innan jämförelsen, så `'5' == 5` är sant. Se 📖 [Equality comparisons and sameness på MDN](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Equality_comparisons_and_sameness).

[^rensa]: Att ta bort taggar räcker inte som enda skydd mot XSS. Skriv alltid ut användardata med `<%= %>`. Se 📖 [OWASP:s vägledning om XSS](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html).

[^snedstreck]: Originalet tog även bort omvända snedstreck (`\`). Det behövdes bara med PHP:s _magic quotes_, som lade till snedstreck före citattecken och togs bort i PHP 5.4. I vanlig text förstör det giltiga tecken. Se 📖 [PHP 5.4.0 Release Announcement](https://www.php.net/releases/5_4_0.php) och 🌐 [Magic quotes, Wikipedia](https://en.wikipedia.org/wiki/Magic_quotes).

[^losenord]: Exemplen sparar lösenord i klartext för att visa hur objekt och filer fungerar. I riktiga applikationer sparas bara hashade lösenord. Det tas upp i moment 4.

[^await]: Se 📖 [top-level `await` på MDN](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/await#top_level_await).
