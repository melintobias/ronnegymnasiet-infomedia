---
titel: Mer säkerhet med Node.js
kurs: webbserverprogrammering-1
moment: 04-sakerhet
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: original
taggar: [nodejs, express, ejs, säkerhet, validering, bcrypt, sessioner, tls, xss, csrf, path-traversal]
licens: CC-BY-NC-SA-4.0
---

# Mer säkerhet med Node.js

_Webbserverprogrammering 1 · Moment 4 · Mer säkerhet · Genomgång · [Henrik Bygren](https://github.com/ByHe) och [Tobias Melin](https://github.com/melintobias)_

## Säkerhet allmänt

Att säkra en webbapplikation handlar inte bara om att skydda sig mot riktade attacker. Minst lika viktigt är att applikationen fungerar stabilt och inte kraschar av felaktig inmatning eller oväntat handhavande.

> Tänk alltid: vad får skickas till vår webbplats, och i vilket format? Försök inte lista allt som inte får komma in.

### Placera filer utanför webbroten (public/)

I projektmallen 💻 [docker-node-mysql-basic](https://github.com/ByHe/docker-node-mysql-basic) lämnas bara mappen `www/public/` ut direkt till webbläsaren, via `express.static(path.join(import.meta.dirname, 'public'))`. All serverkod, konfigurationsfiler som `.env`, JSON-filer med data och EJS-mallarna i `www/views/` ligger utanför webbroten.

En besökare kan alltså inte surfa direkt till till exempel `http://localhost/users.json` eller `http://localhost/views/admin.ejs`. Resurserna nås bara via de routes och kontroller som vi själva skriver i Express.

### Validera och sanera indata

All data från användaren via formulär (`req.body`) eller länkar och URL-parametrar (`req.query` och `req.params`) är opålitlig. Kontrollera i första hand att datan har rätt format och typ, till exempel att en e-postadress ser ut som en e-postadress eller att ett åldersfält innehåller ett heltal.

I Node.js kontrollerar och rensar vi indata med inbyggda JavaScript-metoder eller med bibliotek som 💻 [validator](https://www.npmjs.com/package/validator) innan datan sparas eller behandlas vidare:

```js
// Exempel på validering i en Express-route (server.js)
app.post('/registrera', (req, res) => {
  const epost = typeof req.body.epost === 'string' ? req.body.epost.trim() : '';
  const alderText = typeof req.body.alder === 'string' ? req.body.alder.trim() : '';
  const alder = Number(alderText);

  // Enkel validering med reguljärt uttryck och typkontroll
  const epostRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  if (!epost || !epostRegex.test(epost)) {
    return res.status(400).render('registrera', { fel: 'Ogiltig e-postadress.' });
  }
  if (!/^[0-9]+$/.test(alderText) || !Number.isInteger(alder) || alder < 0 || alder > 120) {
    return res.status(400).render('registrera', { fel: 'Ogiltig ålder.' });
  }

  // Datan är godkänd och kan behandlas vidare
  res.render('kvitto', { epost, alder });
});
```

### Hasha lösenord med bcrypt

Lösenord får aldrig sparas i klartext. I Node.js använder vi paketet 💻 [bcrypt](https://www.npmjs.com/package/bcrypt) eller 💻 [bcryptjs](https://www.npmjs.com/package/bcryptjs). Båda använder den beprövade algoritmen bcrypt och lägger automatiskt till ett unikt salt för varje lösenord.

Paketet ingår inte i projektmallen. Installera det i containern från projektmappen:[^installera]

```sh
docker compose exec node-server npm install bcrypt
```

Med ES-moduler importerar vi bcrypt och skapar en hash asynkront med en kostnadsfaktor (_salt rounds_), vanligtvis 10 eller 12:

```js
import bcrypt from 'bcrypt';

// Skapa en hash av lösenordet "12345"
const hashCode = await bcrypt.hash('12345', 10);
console.log(hashCode);
// Exempel på utdata: $2b$10$YcT3gCMi2H9KZcFQHw0kfOzG.FdWeQqkcjr9mPsWAKxVNTZRWJZWy
```

När en användare loggar in jämför vi det inmatade lösenordet med den sparade hashen med `bcrypt.compare()`:[^hash]

```js
import bcrypt from 'bcrypt';

const hashCode = '$2b$10$YcT3gCMi2H9KZcFQHw0kfOzG.FdWeQqkcjr9mPsWAKxVNTZRWJZWy';
const matchar = await bcrypt.compare('12345', hashCode);
if (matchar) {
  console.log('Rätt lösenord');
}
```

### Sessionskapning

Vid sessionskapning (_session hijacking_) kommer en obehörig person över det sessions-id som servern använder för att känna igen en inloggad användare. Sessions-id:t sparas i en cookie, till exempel `connect.sid`. För att försvåra kapning skapar vi alltid ett nytt sessions-id vid inloggning med `req.session.regenerate()`. Vi skyddar också sessionscookien med `httpOnly: true` och `sameSite: 'lax'`:[^cookie]

```js
app.use(session({
  secret: process.env.SESSION_SECRET || 'utvecklingsnyckel-byt-mig',
  resave: false,
  saveUninitialized: false,
  cookie: { httpOnly: true, sameSite: 'lax', maxAge: 1000 * 60 * 60 },
}));
```

Ersätt `POST /login` från moment 3 med följande route som ger användaren ett nytt sessions-id. I uppgift 1 heter hashen `adminHash`. Använd då det namnet i stället för `hashCode`. Har du gjort uppgift 6 i moment 3 behåller du kontrollen mot `users.json` och lägger bara till `req.session.regenerate()`. Annars kan de registrerade användarna inte logga in.

```js
app.post('/login', async (req, res) => {
  const { userName, password } = req.body;
  // bcrypt.compare() kastar ett fel om lösenordet saknas eller inte är text
  if (userName === 'admin' && typeof password === 'string' && await bcrypt.compare(password, hashCode)) {
    // Förnya sessions-id:t för att motverka sessionsfixering och kapning
    req.session.regenerate((err) => {
      if (err) return res.status(500).send('Sessionsfel');
      req.session.inloggad = true;
      req.session.user = userName;
      res.redirect('/');
    });
  } else {
    res.render('login', { fel: 'Fel användarnamn eller lösenord' });
  }
});
```

Lägg följande kod precis före formuläret i `views/login.ejs` från moment 3. Då visas felmeddelandet om inloggningen misslyckas. När du öppnar sidan med `GET /login` finns inget meddelande att visa.

```ejs
<% if (typeof fel !== 'undefined') { %>
  <p><%= fel %></p>
<% } %>
```

Ersätt utloggningslänken i `views/index.ejs` från moment 3 med ett formulär. Gör likadant på alla andra ställen där länken finns, till exempel i `nav.ejs`:

```html
<form method="post" action="/logout">
  <button type="submit">Logga ut</button>
</form>
```

Ersätt `GET /logout` i `server.js` med en route som tar emot formulärets POST-anrop och förstör sessionen:

```js
app.post('/logout', (req, res) => {
  req.session.destroy(() => {
    res.clearCookie('connect.sid');
    res.redirect('/');
  });
});
```

### Krypterad kommunikation med TLS och HTTPS

När en användare skickar ett lösenord i ett formulär över vanlig HTTP skickas datan i klartext över nätet. För att förhindra avlyssning krävs krypterad kommunikation med protokollet TLS (_Transport Layer Security_). TLS kallas ofta fortfarande vid föregångarens namn, SSL.

I produktion hanteras TLS-certifikaten oftast av en omvänd proxy (_reverse proxy_), till exempel Nginx eller Caddy, framför Node.js-servern. När anslutningen är krypterad syns `https://` i webbläsarens adressfält. Då kan vi även sätta `cookie: { secure: true }` i express-session.[^proxy]

## Vanliga attackmetoder och motåtgärder

> Testa attackerna bara mot din egen lokala miljö, till exempel `http://localhost`. Att angripa andras webbplatser eller servrar utan tillstånd är olagligt, även som test.[^lag]

Varje exempel på en attack följs av motåtgärden i Express och EJS.

### 1. XSS (Cross-Site Scripting)

Vid en XSS-attack lyckas en angripare föra in skadlig JavaScript-kod i en webbsida, till exempel via ett inlägg i ett klotterplank. När andra användare besöker sidan körs skriptet i deras webbläsare. Skriptet kan stjäla cookies, ändra sidans innehåll eller skicka besökaren vidare till en skadlig webbplats.

**Åtgärd i EJS:** EJS har två taggar för att skriva ut variabler:

- `<%= variabel %>` HTML-kodar utdata och är standardvalet. Den omvandlar specialtecken som `<`, `>` och `"` till HTML-entiteter (`&lt;`, `&gt;` och `&#34;`). Koden visas som vanlig text och körs aldrig som JavaScript.
- `<%- variabel %>` skriver ut rå HTML exakt som den är. Använd den bara för säkra malldelar som `<%- include('partials/header') %>`, aldrig för användardata!

```ejs
<!-- SÄKERT: Om inlagg.text innehåller <script>alert('XSS')</script> körs det inte -->
<p><%= inlagg.text %></p>

<!-- FARLIGT: Kör skadlig kod i besökarens webbläsare! -->
<p><%- inlagg.text %></p>
```

### 2. CSRF (Cross-Site Request Forgery)

En CSRF-attack utnyttjar att en användare redan är inloggad med en aktiv session på en webbplats, till exempel vårt klotterplank. Om användaren lockas till en annan, skadlig webbplats kan den webbplatsen skicka ett dolt `POST`-formulär till klotterplanket i bakgrunden. Webbläsaren skickar automatiskt med sessionscookien, så servern tror att förfrågan kommer från användaren själv.

**Åtgärd med CSRF-token och SameSite-cookie:**

Förutom `sameSite: 'lax'` på sessionscookien skyddar vi känsliga formulär med en slumpad CSRF-token. Den skapas med den inbyggda modulen `crypto` i Node.js och sparas i sessionen:

```js
import crypto from 'node:crypto';

// GET-route som visar formuläret och skapar en CSRF-token i sessionen
app.get('/klotterplank', (req, res) => {
  if (!req.session.csrfToken) {
    req.session.csrfToken = crypto.randomBytes(32).toString('hex');
  }
  res.render('klotterplank', { csrfToken: req.session.csrfToken });
});
```

I EJS-formuläret lägger vi till ett dolt fält med token:

```ejs
<form action="/klotterplank" method="post">
  <input type="hidden" name="csrfToken" value="<%= csrfToken %>">
  <textarea name="meddelande" aria-label="Meddelande" required></textarea>
  <button type="submit">Skicka inlägg</button>
</form>
```

När formuläret skickas kontrollerar servern att värdet i formuläret stämmer med värdet i sessionen:[^timing]

```js
app.post('/klotterplank', (req, res) => {
  if (!req.body.csrfToken || req.body.csrfToken !== req.session.csrfToken) {
    return res.status(403).send('Ogiltig CSRF-token! Förfrågan nekades.');
  }
  // Spara inlägget och förnya token vid behov
  res.redirect('/klotterplank');
});
```

### 3. Path traversal

Path traversal (katalogtraversering) är en sårbarhet som även finns i Node.js och Express. Den motsvarar LFI i PHP.

Om en route läser in en vy eller fil direkt från en frågeparameter utan kontroll kan en angripare använda `../` för att klättra uppåt i filträdet och komma åt filer som inte är tänkta att visas:[^traversal]

```js
// SÅRBART EXEMPEL – GÖR ALDRIG SÅ HÄR!
// Anrop: GET /sida?vy=../../hemlig
app.get('/sida', (req, res) => {
  const vy = req.query.vy || 'start';
  res.render(vy); // Angriparen styr sökvägen direkt!
});
```

**Åtgärd med vitlista:** Använd separata, tydliga routes i Express (`app.get('/om', ...)`) eller kontrollera parametern mot en lista med tillåtna sidor:

```js
// SÄKERT EXEMPEL MED VITLISTA
app.get('/sida', (req, res) => {
  const tillatnaSidor = ['start', 'om', 'kontakt'];
  const vy = tillatnaSidor.includes(req.query.vy) ? req.query.vy : 'start';
  res.render(vy);
});
```

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Externa resurser

- 🌐 [OWASP Top 10](https://owasp.org/www-project-top-ten/) listar de vanligaste säkerhetsriskerna i webbapplikationer.
- 📖 [Express: Security best practices](https://expressjs.com/en/advanced/best-practice-security.html) beskriver säkerhet i Express.
- 📖 [OWASP:s vägledning om lösenordslagring](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html) jämför bcrypt med andra algoritmer.

[^installera]: `npm install` lägger till paketet i `www/package.json`. Containern kör `npm install` vid varje start, så paketet följer med projektet. bcrypt har färdigbyggda versioner för Alpine Linux, som containern `node:lts-alpine` bygger på. Frivillig fördjupning: npm är inte den enda pakethanteraren för JavaScript. 🌐⭐ [pnpm](https://pnpm.io/motivation) sparar varje paketversion en gång på datorn och delar den mellan projekten, vilket sparar tid och diskutrymme. 🌐⭐ [Yarn](https://yarnpkg.com/) är ett äldre alternativ som många befintliga projekt använder. 🌐⭐ [Bun](https://bun.sh/) och 🌐⭐ [Deno](https://deno.com/) är egna JavaScript-körmiljöer med inbyggd pakethanterare. Alla läser `package.json` men har egna kommandon och låsfiler, till exempel `pnpm-lock.yaml` i stället för `package-lock.json`. Kursen använder npm eftersom det följer med Node.js.

[^hash]: En bcrypt-hash börjar med `$2b$` följt av kostnadsfaktorn, här `10$`, och är 60 tecken lång.

[^cookie]: express-session sätter `httpOnly: true` som standard, medan `sameSite` saknas om du inte anger det. Exemplet med inställningarna är tillagt här. Se 💻 [express-session: cookie](https://github.com/expressjs/session#cookie).

[^proxy]: Bakom en omvänd proxy behöver Express också `app.set('trust proxy', 1)` för att skicka cookies med `secure: true`. Se 📖 [Express behind proxies](https://expressjs.com/en/guide/behind-proxies.html).

[^timing]: Jämförelsen med `!==` avbryts vid första tecknet som skiljer sig, så tiden avslöjar i teorin hur stor del av token som stämmer. I produktion jämförs hemliga värden därför med `crypto.timingSafeEqual()`, som tar lika lång tid oavsett var skillnaden finns. Funktionen kräver två buffertar med samma längd, så kontrollera längden först. Se 📖 [`crypto.timingSafeEqual()`](https://nodejs.org/api/crypto.html#cryptotimingsafeequala-b).

[^traversal]: `res.render()` lägger till `.ejs` när filnamnet saknar ändelse och kan därför bara visa `.ejs`-filer, till exempel `hemlig.ejs` utanför `views/`. En route som läser filer med `fs.readFile()` eller `res.sendFile()` utifrån parametern kan däremot lämna ut `.env` eller `/etc/passwd`.

[^lag]: Dataintrång är ett brott enligt 4 kap. 9 c § brottsbalken. Se 🌐 [brottsbalken på riksdagen.se](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/brottsbalk-1962700_sfs-1962-700/).
