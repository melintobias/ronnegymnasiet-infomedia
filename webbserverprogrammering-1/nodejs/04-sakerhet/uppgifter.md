## Teoriuppgifter

*Lämnas in dessa uppgifter i Fronter.\*

1.  Vad är en XSS-attack och hur motverkar EJS detta automatiskt när du använder \<%= ... %\>?

2.  Varför ska känsliga filer (som .env, JSON-filer och EJS-mallar) placeras utanför mappen www/public/?

3.  Varför ska man alltid validera och kontrollera indata från formulär (req.body) och länkar (req.query) på serversidan, även om det redan finns kontroll i HTML-formuläret?

4.  Hur fungerar lösenordshashning med bcrypt.hash() och bcrypt.compare() i Node.js, och varför är ett unikt salt viktigt?

5.  Ge exempel på hur man kan försvåra sessionskapning i Express med hjälp av express-session.

6.  Vad är TLS (och vad var SSL), och varför räcker inte lösenordshashning på servern om kommunikationen sker över vanlig HTTP?

7.  Beskriv kortfattat följande attackmetoder och hur de förhindras i Node.js/Express/EJS:

    1.  XSS (Cross-Site Scripting)

    2.  CSRF (Cross-Site Request Forgery)

    3.  Path Traversal (motsvarigheten till LFI i PHP).

## Praktiska uppgifter

När du är färdig med uppgifterna skall dessa redovisas för din lärare. Se till att du blir markerad som färdig i fronter.

### Uppgift 1

**Inloggning med krypterat lösenord**

### Använd bcrypt för att "kryptera" ett lösenord. Placera hashkoden i en separat ES-modul utanför www/public/, t.ex. www/config/auth.js (export const adminHash = '$`2b`$<!-- -->10\$...';)

### Importera den i www/server.js och verifiera med await bcrypt.compare(req.body.password, adminHash).

### \

### Uppgift 2

**Indatavalidering och skydd mot sessionskapning**

Utgå från en tidigare uppgift med formulär och sessioner (express-session) och bygg vidare utifrån kodexemplen i teoridokumentet (*M4 Mer säkerhet*):

- **Validera indata i POST-routes:** Utgå från exemplet app.post('/registrera', ...) under avsnittet *Validera och sanera indata* (med .trim(), reguljära uttryck och typkontroller) för att säkerställa att obligatoriska fält inte är tomma och att formatet stämmer.

- **Skydda mot XSS i EJS:** Skriv ut all användardata med \<%= ... %\> i dina EJS-vyer (se skillnaden mellan \<%= ... %\> och \<%- ... %\> under avsnittet *1. XSS (Cross-Site Scripting)*).

- **Försvåra sessionskapning:** Utgå från exemplen app.post('/login', ...) och app.post('/logout', ...) under avsnittet *Sessionskapning* för att förnya sessions-ID vid inloggning med req.session.regenerate(), förstöra sessionen vid utloggning med req.session.destroy() och rensa cookien med res.clearCookie('connect.sid'). Konfigurera även session-cookien med httpOnly: true och sameSite: 'lax'.

### ↗Uppgift 3

**Skydda klotterplanket mot CSRF-attacker**

Generera en slumpad token via crypto.randomBytes(32).toString('hex') i req.session.csrfToken,

skicka den som

\<input type="hidden" name="csrfToken" value="\<%= csrfToken %\>"\>

i EJS-formuläret och verifiera i app.post(...) innan inlägget sparas. Testa i DevTools att servern svarar med status 403 om värdet manipuleras.

### 🠝Uppgift 4

**Flera användare i modul utanför webbroten**

**\**
Skapa ett objekt

export const users = { admin: '...', hank: '...', elev: '...' };

i www/config/users.js (utanför www/public/).

Kontrollera om användaren finns med Object.hasOwn(users, usr) och verifiera med await bcrypt.compare(pwd, users\[usr\]).

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><strong>import</strong> bcrypt <strong>from</strong> 'bcrypt';<br />
<strong>import</strong> { users } <strong>from</strong> './config/users.js';<br />
<br />
app.post('/login', <strong>async</strong> (req, res) =&gt; {<br />
<strong>const</strong> { usr, pwd } = req.body;<br />
<br />
<em>// 1. Kontrollera att användaren finns och att lösenordet stämmer</em><br />
<strong>if</strong> (...) {<br />
<em>// 2. Förnya sessions-ID för att förhindra sessionskapning</em><br />
<br />
} <strong>else</strong> {<br />
<em>// 3. Felaktigt användarnamn eller lösenord</em><br />
});<br />
<br />
app.get('/', (req, res) =&gt; {<br />
res.render('index', {<br />
inloggad: req.session.inloggad || false,<br />
user: req.session.user || null<br />
});<br />
});</td>
</tr>
</tbody>
</table>

Skriv ut den inloggades användarnamn i EJS-mallen med \<%= user %\>.
