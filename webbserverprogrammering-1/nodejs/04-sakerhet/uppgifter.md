---
titel: Uppgifter i Mer säkerhet med Node.js
kurs: webbserverprogrammering-1
moment: 04-sakerhet
typ: uppgift
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: original
taggar: [nodejs, express, ejs, säkerhet, bcrypt, sessioner, xss, csrf, path-traversal]
licens: CC-BY-NC-SA-4.0
---

# Uppgifter i Mer säkerhet med Node.js

_Webbserverprogrammering 1 · Moment 4 · Mer säkerhet · Uppgift · [Henrik Bygren](https://github.com/ByHe) och [Tobias Melin](https://github.com/melintobias)_

Läs [Mer säkerhet med Node.js](sakerhet.md) innan du börjar. Lämna in teorisvaren och redovisa de praktiska uppgifterna enligt lärarens instruktioner. Uppgifter märkta **C-nivå** eller **A-nivå** ger möjlighet att visa kunnande på motsvarande betygsnivå. Testa attackerna bara mot din egen lokala miljö.

## Teoriuppgifter

1. Vad är en XSS-attack, och hur motverkar EJS den automatiskt när du använder `<%= ... %>`?
2. Varför ska känsliga filer, som `.env`, JSON-filer och EJS-mallar, ligga utanför mappen `www/public/`?
3. Varför ska man alltid validera och kontrollera indata från formulär (`req.body`) och länkar (`req.query`) på servern, även om HTML-formuläret redan kontrollerar den?
4. Hur fungerar lösenordshashning med `bcrypt.hash()` och `bcrypt.compare()` i Node.js, och varför är ett unikt salt viktigt?
5. Ge exempel på hur man kan försvåra sessionskapning i Express med express-session.
6. Vad är TLS, och vad var SSL? Varför räcker det inte att hasha lösenorden på servern om kommunikationen sker över vanlig HTTP?
7. Beskriv kort följande attackmetoder och hur de förhindras i Node.js, Express och EJS:
   1. XSS (_Cross-Site Scripting_)
   2. CSRF (_Cross-Site Request Forgery_)
   3. path traversal, som motsvarar LFI i PHP.

## Praktiska uppgifter

Fortsätt i projektmappen från moment 3 med inloggningen och klotterplanket. Se till att du blir markerad som klar när du har redovisat.

### Uppgift 1 · Inloggning med hashat lösenord

Kör `docker compose restart node-server` i projektmappen varje gång du har ändrat en fil i `www/config/`, även i de följande uppgifterna. Då läser servern in ändringarna.

Använd bcrypt för att hasha ett lösenord. Lägg hashen i en separat ES-modul utanför `www/public/`, till exempel `www/config/auth.js`:

```js
export const adminHash = '$2b$10$...';
```

Importera den i `www/server.js` och kontrollera lösenordet med `typeof req.body.password === 'string' && await bcrypt.compare(req.body.password, adminHash)`.[^hash]

### Uppgift 2 · Validera indata och försvåra sessionskapning

Utgå från en tidigare uppgift med formulär och sessioner (express-session). Bygg vidare med kodexemplen i [genomgången](sakerhet.md):

- **Validera indata i `POST`-routes:** Utgå från exemplet `app.post('/registrera', ...)` i avsnittet [Validera och sanera indata](sakerhet.md#validera-och-sanera-indata). Använd `.trim()`, reguljära uttryck och typkontroller för att se till att obligatoriska fält inte är tomma och att formatet stämmer.
- **Skydda mot XSS i EJS:** Skriv ut all användardata med `<%= ... %>` i dina EJS-vyer. Se skillnaden mellan `<%= ... %>` och `<%- ... %>` i avsnittet [XSS](sakerhet.md#1-xss-cross-site-scripting).
- **Försvåra sessionskapning:** Utgå från exemplen `app.post('/login', ...)` och `app.post('/logout', ...)` i avsnittet [Sessionskapning](sakerhet.md#sessionskapning). Förnya sessions-id:t vid inloggning med `req.session.regenerate()`. Byt ut utloggningslänken mot formuläret i genomgången. Förstör sessionen vid utloggning med `req.session.destroy()` och rensa cookien med `res.clearCookie('connect.sid')`. Ställ också in sessionscookien med `httpOnly: true` och `sameSite: 'lax'`.

### Uppgift 3 · Skydda klotterplanket mot CSRF

**C-nivå.** Skapa en slumpad token med `crypto.randomBytes(32).toString('hex')` och spara den i `req.session.csrfToken`. Skicka den i EJS-formuläret som

```ejs
<input type="hidden" name="csrfToken" value="<%= csrfToken %>">
```

och kontrollera den i `app.post(...)` innan inlägget sparas. Ändra värdet i det dolda fältet med webbläsarens utvecklarverktyg och kontrollera att servern svarar med status 403.

### Uppgift 4 · Flera användare i en modul utanför webbroten

**A-nivå.** Skapa ett objekt i `www/config/users.js`, utanför `www/public/`. Värdena är bcrypt-hashar av användarnas lösenord:

```js
export const users = { admin: '...', hank: '...', elev: '...' };
```

Kontrollera om användaren finns med `Object.hasOwn(users, userName)` och kontrollera lösenordet med `await bcrypt.compare(password, users[userName])`.

Fyll i de tomma delarna i skissen nedan.[^skiss] Skissen ersätter din nuvarande `POST /login`. Hoppa över importer och middleware som redan finns i `server.js`. Har du gjort uppgift 6 i moment 3 kontrollerar du användarna i både `users.js` och `users.json`:

```js
import bcrypt from 'bcrypt';
import { users } from './config/users.js';

// Gör sessionsdata tillgänglig i alla EJS-mallar.
// Koden finns redan i server.js om du har gjort exempel 2 i moment 3.
// Den ska stå efter app.use(session(...)) men före dina routes.
app.use((req, res, next) => {
  res.locals.inloggad = req.session.inloggad || false;
  res.locals.user = req.session.user || null;
  next();
});

app.post('/login', async (req, res) => {
  const { userName, password } = req.body;
  // 1. Kontrollera att lösenordet är text, att användaren finns och att lösenordet stämmer
  if (false /* Ersätt false med villkoret */) {
    // 2. Förnya sessions-id:t för att förhindra sessionskapning
  } else {
    // 3. Felaktigt användarnamn eller lösenord
  }
});
```

Skriv ut den inloggades användarnamn i EJS-mallen med `<%= user %>`.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

[^hash]: En bcrypt-hash börjar med `$2b$`.

[^skiss]: Villkoret är tillfälligt `false`, så att skissen är giltig JavaScript innan du fyller i den.
