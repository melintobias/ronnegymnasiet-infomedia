---
titel: Mallar, sessioner och filhantering
kurs: webbserverprogrammering-1
moment: 03-mallar-och-sessioner
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: original
taggar: [nodejs, express, ejs, partials, routing, sessioner, express-session, inloggning, filhantering, json]
licens: CC-BY-NC-SA-4.0
---

# Mallar, sessioner och filhantering

_Webbserverprogrammering 1 · Moment 3 · Mallar, sessioner och filhantering · Genomgång · [Henrik Bygren](https://github.com/ByHe) och [Tobias Melin](https://github.com/melintobias)_

## Länka in sidor i en färdig mall

Ladda ner eller klona projektmallen 💻 [nodejs-moment_3-mall](https://github.com/ByHe/nodejs-moment_3-mall) med Docker-miljön som avsnittet bygger på. Mallen saknar från början logiken vi bygger här. Du skapar alltså nya vyer (`.ejs`) och routes i `www/server.js`.

I Node.js och Express löser vi det med routes i `server.js` och EJS-partials, det vill säga återanvändbara sidblock som sidhuvud, meny och sidfot.

En partial infogas i en EJS-mall med taggen `<%- include('partials/filnamn') %>`. Lägg märke till bindestrecket i `<%-`. Det gör att EJS skriver ut HTML-koden i partial-filen utan att koda om HTML-taggarna. 📖 [EJS-dokumentationen om `include`](https://ejs.co/#docs).

### Mappstruktur i www/

- `www/server.js`: huvudfilen med Express-konfigurationen och våra routes.
- `www/public/css/styleSheet.css`: statisk CSS-fil som lämnas ut automatiskt via `express.static`.
- `www/public/img/`: bilder till projektet.
- `www/views/partials/`: återanvändbara delar, `header.ejs`, `nav.ejs`, `aside.ejs` och `footer.ejs`.
- `www/views/`: huvudsidorna som våra routes renderar, `index.ejs`, `blog.ejs`, `images.ejs` och `contact.ejs`.

### Exempel på partials i views/partials/

`views/partials/header.ejs`:

```ejs
<h1>Webbserverprogrammering 1 med Bygren</h1>
<% const datum = new Date().toISOString().split('T')[0]; %>
<time><%= datum %></time>
```

`views/partials/nav.ejs`:

```html
<h1>Innehåll</h1>
<ul>
  <li><a href="/">Hem</a></li>
  <li><a href="/blog">Blogg</a></li>
  <li><a href="/images">Bilder</a></li>
  <li><a href="/contact">Kontakt</a></li>
</ul>
```

`views/partials/aside.ejs`:

```html
<h2>Snabblänkar</h2>
<p>Här kan sidopanelens innehåll ligga.</p>
```

`views/partials/footer.ejs`:

```html
<p>© Webbserverprogrammering 1 – Node.js och EJS</p>
```

### Exempel på en komplett sida: views/index.ejs

Varje huvudsida (`index.ejs`, `blog.ejs`, `images.ejs` och `contact.ejs`) läser in de gemensamma delarna med `<%- include(...) %>` och lägger sitt eget innehåll i `<main>`:

```ejs
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="utf-8">
    <title>Mallar med Node.js och EJS</title>
    <link href="/css/styleSheet.css" rel="stylesheet">
  </head>
  <body>
    <div id="wrapper">
      <header>
        <%- include('partials/header') %>
      </header><!-- End header -->

      <section id="leftColumn">
        <nav>
          <%- include('partials/nav') %>
        </nav>
        <aside>
          <%- include('partials/aside') %>
        </aside>
      </section><!-- End leftColumn -->

      <main>
        <section>
          <h1>Välkommen till Webbserverprogrammering 1</h1>
          <h2>Moment 3</h2>
          <p>Vi använder EJS-partials och routes i Express för att bygga vår webbplats.</p>
        </section>
      </main><!-- End main -->

      <footer>
        <%- include('partials/footer') %>
      </footer><!-- End footer -->
    </div><!-- End wrapper -->
  </body>
</html>
```

Sökvägar till CSS och bilder utgår från roten `/`, som pekar på mappen `www/public/`, oavsett vilken route besökaren är på. Skriv därför alltid `href="/css/styleSheet.css"` med ett inledande snedstreck.

### Så fungerar routing i Express

I Express skriver vi tydliga sökvägar (routes) i `www/server.js`:

```js
import express from 'express';
import path from 'path';

const app = express();
const PORT = 3000;

app.set('view engine', 'ejs');
app.set('views', path.join(import.meta.dirname, 'views'));
app.use(express.static(path.join(import.meta.dirname, 'public')));

// Routes
app.get('/', (req, res) => {
  res.render('index');
});

app.get('/blog', (req, res) => {
  res.render('blog');
});

app.get('/images', (req, res) => {
  res.render('images');
});

app.get('/contact', (req, res) => {
  res.render('contact');
});

app.listen(PORT, () => {
  console.log(`Servern körs på port ${PORT}`);
});
```

När användaren klickar på `<a href="/blog">Blogg</a>` i menyn tar Express emot en `GET`-förfrågan mot `/blog` och renderar filen `views/blog.ejs`.

## Inloggning med sessioner

### express-session

För sessioner i Express använder vi paketet 💻 [express-session](https://github.com/expressjs/session), som redan är installerat i projektmallen. Vi aktiverar det som middleware i `server.js` före våra routes.

Inställningen `secret` är en hemlig nyckel som signerar sessionscookien (`connect.sid`). Då kan ingen besökare ändra sin cookie och kapa en annan användares session. Hemliga nycklar ska aldrig skrivas direkt i koden och laddas upp till GitHub. Lägg först till raden `.env` i projektets `.gitignore`. Kör sedan `git rm --cached --ignore-unmatch .env` i projektmappen om du använder Git. Då slutar Git spåra filen, men den finns kvar på datorn. Lägg nu nyckeln i projektets `.env`-fil och läs den med `process.env.SESSION_SECRET`. Nyckeln efter `||` används som reserv om variabeln saknas.[^env]

`www/server.js`:

```js
import session from 'express-session';

app.use(express.urlencoded({ extended: true }));
app.use(session({
  secret: process.env.SESSION_SECRET || 'utvecklingsnyckel-byt-mig',
  resave: false,
  saveUninitialized: false,
  cookie: { maxAge: 1000 * 60 * 60 }, // 1 timme
}));
```

`.env`:

```dotenv
SESSION_SECRET=valfri-lang-och-hemlig-nyckel-123
```

Byt ut exempelnyckeln mot en egen slumpmässig nyckel. Ta bort de tre raderna från och med `env_file:` under `node-server` i `docker-compose.yml` om de finns kvar. Lägg till följande rad under `environment` på samma nivå som `- TZ=Europe/Stockholm`:

```yaml
- SESSION_SECRET=${SESSION_SECRET}
```

Kör `docker compose up -d` i projektmappen så att Node.js får den nya nyckeln.

#### resave: false

- **Vad inställningen gör:** Servern sparar inte om sessionen vid varje sidvisning om inget i `req.session` har ändrats.
- **Varför false:** Om en användare bara läser sidor utan att logga in eller ändra sessionsdata slipper servern onödiga skrivningar. Man undviker också krockar när två förfrågningar från samma användare kommer in samtidigt.

#### saveUninitialized: false

- **Vad inställningen gör:** En session är oinitierad (_uninitialized_) när den just har skapats men fortfarande är tom, alltså innan du har sparat något i `req.session`, till exempel `req.session.inloggad = true`. Med `false` sparas ingen session på servern, och ingen sessionscookie skickas till webbläsaren, förrän du sparar data i `req.session`.
- **Varför false:**
  1. **Cookieregler och GDPR:** Besökare som bara tittar på de publika sidorna får ingen sessionscookie i onödan.
  2. **Mindre minne:** Servern fylls inte med tusentals tomma sessioner från besökare eller sökmotorrobotar som aldrig loggar in.

### Exempel 1: inloggning i samma route

Så här fungerar inloggning med sessioner:

1. Konfigurera express-session i `server.js`.
2. Ta emot `POST`-data från inloggningsformuläret. Spara `req.session.inloggad = true` om användarnamn och lösenord stämmer.
3. Skicka med sessionsstatusen till EJS-vyn och visa antingen det hemliga innehållet eller inloggningsformuläret.

`server.js` (utdrag):

```js
app.get('/session-test', (req, res) => {
  res.render('session-test', { inloggad: req.session.inloggad || false });
});

app.post('/session-test', (req, res) => {
  const { userName, password } = req.body;
  if (userName === 'admin' && password === '12345') {
    req.session.inloggad = true;
  }
  res.redirect('/session-test');
});
```

`views/session-test.ejs`:

```ejs
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="utf-8">
    <title>Sessioner</title>
  </head>
  <body>
    <% if (inloggad) { %>
      <h1>Välkommen in!</h1>
      <p>Alternativ sida för inloggad användare.</p>
    <% } else { %>
      <form method="post" action="/session-test">
        <label for="userName">Användarnamn:</label>
        <input type="text" id="userName" name="userName" size="20">
        <label for="password">Lösenord:</label>
        <input type="password" id="password" name="password" size="20">
        <input type="submit" value="Logga in">
      </form>
    <% } %>
  </body>
</html>
```

### Exempel 2: separata routes och vyer för in- och utloggning

I ett mer verklighetstroget upplägg delar vi upp flödet i routes för startsidan (`/`), inloggningen (`/login`) och utloggningen (`/logout`). Med en egen liten middleware i `server.js` blir `inloggad` och `user` dessutom tillgängliga i alla EJS-vyer och partials via `res.locals`:

`server.js`:

```js
// Ersätt den tidigare routen för startsidan med följande kod.
// Gör sessionsdata tillgänglig i alla EJS-mallar
app.use((req, res, next) => {
  res.locals.inloggad = req.session.inloggad || false;
  res.locals.user = req.session.user || null;
  next();
});

app.get('/', (req, res) => {
  res.render('index');
});

app.get('/login', (req, res) => {
  res.render('login');
});

app.post('/login', (req, res) => {
  const { userName, password } = req.body;
  if (password === '12345' && userName === 'admin') {
    req.session.inloggad = true;
    req.session.user = userName;
    return res.redirect('/');
  }
  res.redirect('/login');
});

app.get('/logout', (req, res) => {
  req.session.destroy(() => {
    res.redirect('/login');
  });
});
```

`views/index.ejs` (utdrag):

```ejs
<% if (inloggad) { %>
  <h1>Här skrivs innehåll som bara inloggade kan se</h1>
  <p>Hemligt värre! Inloggad som: <%= user %></p>
  <a href="/logout">Logga ut</a>
<% } else { %>
  <h1>Publik startsida</h1>
  <p>Du är inte inloggad. <a href="/login">Gå till inloggning</a></p>
<% } %>
```

`views/login.ejs`:

```html
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="utf-8">
    <title>Logga in</title>
  </head>
  <body>
    <form method="post" action="/login">
      <label for="userName">Användarnamn:</label>
      <input type="text" id="userName" name="userName" size="20"><br>
      <label for="password">Lösenord:</label>
      <input type="password" id="password" name="password" size="20"><br>
      <input type="submit" value="Logga in">
    </form>
  </body>
</html>
```

### Viktigt att tänka på vid sessioner och omdirigering

I Express räcker det att registrera `app.use(session(...))` en gång i `server.js`. Se däremot alltid till att `app.use(session(...))` står före dina routes i koden. En route får heller aldrig anropa både `res.render()` och `res.redirect()` under samma förfrågan. Skriv `return res.redirect(...)` när du vill avbryta direkt.

## Enkel filhantering med fs/promises

Innan vi börjar med databaser i moment 5–6 kan vi spara data mellan serveromstarter genom att läsa och skriva filer på servern. I modern Node.js använder vi den inbyggda modulen `fs/promises` tillsammans med `async`/`await` och `import.meta.dirname` för säkra sökvägar. 📖 [`fs/promises` i Node.js](https://nodejs.org/api/fs.html#promises-api).

### Besöksräknare

Vi gör en enkel besöksräknare som sparar antalet besök i textfilen `data/hit.dat` i projektets `www/`-mapp. Skapa mappen `www/data/` om den inte redan finns.

I `server.js` finns redan importen av `path`. Lägg importen av `fs` bland de andra importerna. Ersätt sedan den befintliga routen för `GET /` med deklarationen av `hitFile` och den nya routen nedan. Låt koden som sätter `res.locals` stå kvar före routen.

```js
import fs from 'fs/promises';

const hitFile = path.join(import.meta.dirname, 'data', 'hit.dat');

app.get('/', async (req, res) => {
  let hit = 0;
  try {
    // Försök läsa det nuvarande antalet från filen
    const data = await fs.readFile(hitFile, 'utf-8');
    hit = parseInt(data, 10) || 0;
  } catch (err) {
    // Om filen inte finns ännu (ENOENT) behåller vi hit = 0
  }
  hit++; // Ökar antalet besök med 1
  await fs.writeFile(hitFile, String(hit), 'utf-8'); // Sparar det nya antalet
  res.render('index', { hits: hit });
});
```

Skriv ut räknaren i `views/index.ejs` med `<p>Antal besök: <%= hits %></p>`. Bara startsidan får värdet `hits`. Om du i stället vill visa räknaren i den gemensamma sidfoten `views/partials/footer.ejs` behöver du först kontrollera att värdet finns:

```ejs
<% if (typeof hits !== 'undefined') { %>
  <p>Antal besök: <%= hits %></p>
<% } %>
```

Node.js körs i Docker-containern och skriver filen därifrån. På Linux ägs filer som containern skapar av root, så du kan behöva `sudo` för att ta bort dem från datorn.[^rattigheter]

### Klotterplanket med JSON-lagring

Här skapar vi ett enkelt klotterplank där besökare kan skriva sitt namn och ett meddelande som sparas på servern. Vi sparar inte rå HTML-text i en `.dat`-fil, eftersom det medför säkerhetsrisker. I stället sparar vi inläggen strukturerat i en JSON-fil (`www/data/msg.json`) och låter EJS skriva ut dem säkert med `<%= ... %>`.

`server.js` (routes för klotterplanket):

```js
const msgFil = path.join(import.meta.dirname, 'data', 'msg.json');

// Hjälpfunktion som läser meddelandena från JSON-filen
async function readMessages() {
  try {
    const data = await fs.readFile(msgFil, 'utf-8');
    return JSON.parse(data);
  } catch (err) {
    return []; // Returnera en tom lista om filen inte finns än
  }
}

app.get('/klotter', async (req, res) => {
  const messages = await readMessages();
  res.render('klotter', { messages });
});

app.post('/klotter', async (req, res) => {
  // Tomma strängar om fälten saknas eller inte är text
  const name = typeof req.body.name === 'string' ? req.body.name.trim() : '';
  const message = typeof req.body.message === 'string' ? req.body.message.trim() : '';
  if (name && message) {
    const messages = await readMessages();
    messages.push({
      name,
      message,
      tid: new Date().toLocaleString('sv-SE'),
    });
    await fs.writeFile(msgFil, JSON.stringify(messages, null, 2), 'utf-8');
  }
  res.redirect('/klotter'); // Omdirigerar tillbaka (Post/Redirect/Get)
});
```

`views/klotter.ejs`:

```ejs
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="utf-8">
    <title>Klotterplank</title>
  </head>
  <body>
    <h1>Klotterplanket</h1>
    <form action="/klotter" method="post">
      <label for="name">Namn</label><br>
      <input type="text" id="name" name="name" required><br>
      <label for="message">Meddelande</label><br>
      <textarea id="message" name="message" cols="45" rows="5" required></textarea><br>
      <input type="submit" value="Skicka">
    </form>
    <% messages.forEach(inlagg => { %>
      <hr>
      <p><strong>Från: <%= inlagg.name %></strong> (<%= inlagg.tid %>)</p>
      <p><%= inlagg.message %></p>
    <% }) %>
  </body>
</html>
```

Lägg märke till att `<%= inlagg.name %>` och `<%= inlagg.message %>` skrivs med likhetstecken (`=`). Då gör EJS eventuella HTML- och script-taggar ofarliga (XSS-skydd).

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Kod och filer

- 💻 [nodejs-moment_3-mall](https://github.com/ByHe/nodejs-moment_3-mall): Projektmallen med Docker-miljön som genomgången och uppgifterna bygger på.

[^env]: Docker Compose läser värdet ur `.env` och skickar det till containern via `environment`. Mallens `env_file` skickar även med databasens root-lösenord. Se [uppgift 4 i introduktionen](../00-introduktion/uppgifter.md#uppgift-4-git-github-och-produktionsflöde-te) och 📖 [Set environment variables](https://docs.docker.com/compose/how-tos/environment-variables/set-environment-variables/) i Dockers dokumentation.

[^rattigheter]: På Mac och Windows översätter Docker Desktop filernas rättigheter. Containern `node:lts-alpine` kör däremot som root, så på Linux skapas filerna med root som ägare. Se 📖 [Dockers dokumentation om bind mounts](https://docs.docker.com/engine/storage/bind-mounts/).
