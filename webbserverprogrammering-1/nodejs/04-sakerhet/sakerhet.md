## Säkerhet allmänt

Att säkra en webbapplikation handlar inte enbart om att skydda sig mot olika former av riktade attacker. Minst lika viktigt är att applikationen fungerar stabilt och inte kraschar på grund av felaktig inmatning eller oväntat handhavande från en användare.

|  |
|----|
| **Tänk alltid enligt principen: vad får skickas och i vilket format till vår webbplats i stället för att försöka lista allt som inte får komma in.** |

\
Placera filer utanför webbroten (public/)
-----------------------------------------

I vår projektmall (docker-node-mysql-basic) är det endast mappen www/public/ som delas ut direkt till webbläsaren via express.static(path.join(import.meta.dirname, 'public')). All serverkod, konfigurationsfiler (som .env), JSON-filer med data och EJS-mallar i www/views/ ligger utanför webbroten.

Det innebär att en besökare inte kan surfa direkt till exempelvis http://localhost/users.json eller http://localhost/views/admin.ejs. Dessa resurser blir enbart tillgängliga via de routes och kontroller som vi själva definierar i Express.

## Validera och sanera indata

All data som kommer från användaren via formulär (req.body) eller länkar/URL-parametrar (req.query och req.params) måste betraktas som opålitlig. När man säkrar indata bör man i första hand **validera** att datan har rätt format och typ – till exempel att en e-postadress verkligen ser ut som en e-postadress eller att ett åldersfält är ett heltal.

I Node.js använder vi inbyggda JavaScript-metoder eller bibliotek som validator för att kontrollera och rensa indata innan den sparas eller behandlas vidare:

<table style="width:98%;">
<colgroup>
<col style="width: 98%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><em>// Exempel på validering i en Express-route (server.js)</em><br />
app.post('/registrera', (req, res) =&gt; {<br />
<strong>const</strong> epost = req.body.epost?.trim();<br />
<strong>const</strong> alder = Number(req.body.alder);<br />
<br />
<em>// Enkel validering med reguljärt uttryck och typkontroll</em><br />
<strong>const</strong> epostRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;<br />
<strong>if</strong> (!epost || !epostRegex.test(epost)) {<br />
<strong>return</strong> res.status(400).render('registrera', { fel: 'Ogiltig e-postadress.' });<br />
}<br />
<br />
<strong>if</strong> (!Number.isInteger(alder) || alder &lt; 0 || alder &gt; 120) {<br />
<strong>return</strong> res.status(400).render('registrera', { fel: 'Ogiltig ålder.' });<br />
}<br />
<br />
<em>// Datan är godkänd och kan behandlas vidare</em><br />
res.render('kvitto', { epost, alder });<br />
});</td>
</tr>
</tbody>
</table>

## Kryptera (hasha) lösenord med bcrypt

Lösenord får aldrig sparas i klartext. I Node.js använder vi paketet bcrypt (eller bcryptjs), som använder samma beprövade kryptografiska algoritm (bcrypt) och automatiskt lägger till ett unikt salt för varje lösenord.

I ES Modules importerar vi bcrypt och skapar en hash asynkront med en så kallad *saltRounds*-kostnadsfaktor (vanligtvis 10 eller 12):

<table style="width:98%;">
<colgroup>
<col style="width: 98%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><strong>import</strong> bcrypt <strong>from</strong> 'bcrypt';<br />
<br />
<em>// Skapa en hash av lösenordet "12345"</em><br />
<strong>const</strong> hashCode = <strong>await</strong> bcrypt.hash('12345', 10);<br />
console.log(hashCode);<br />
<em>// Exempel på utdata: 2b10$YcT3gCMi2H9KZcFQHw0kfOzG.FdWeQqkcjr9mPsWAKxVNTZRWJZWy</em></td>
</tr>
</tbody>
</table>

När en användare loggar in jämför vi det inmatade lösenordet med den lagrade hashkoden med hjälp av bcrypt.compare():

<table style="width:98%;">
<colgroup>
<col style="width: 98%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><strong>import</strong> bcrypt <strong>from</strong> 'bcrypt';<br />
<br />
<strong>const</strong> hashCode = '2b10$YcT3gCMi2H9KZcFQHw0kfOzG.FdWeQqkcjr9mPsWAKxVNTZRWJZWy';<br />
<strong>const</strong> matchar = <strong>await</strong> bcrypt.compare('12345', hashCode);<br />
<br />
<strong>if</strong> (matchar) {<br />
console.log('Rätt lösenord');<br />
}</td>
</tr>
</tbody>
</table>

## Sessionskapning (Session Hijacking)

Sessionskapning bygger på att en obehörig person lyckas komma över det sessions-ID (sparat i en cookie, t.ex. connect.sid) som servern använder för att känna igen en inloggad användare. För att försvåra detta bör vi alltid generera ett nytt sessions-ID vid inloggning med req.session.regenerate() samt skydda session-cookien med httpOnly: true och sameSite: 'lax'.

**Inloggning med förnyat sessions-ID:\**

<table style="width:98%;">
<colgroup>
<col style="width: 98%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;">app.post('/login', <strong>async</strong> (req, res) =&gt; {<br />
<strong>const</strong> { username, password } = req.body;<br />
<br />
<strong>if</strong> (username === 'admin' &amp;&amp; <strong>await</strong> bcrypt.compare(password, hashCode)) {<br />
<em>// Förnya sessions-ID för att motverka session fixation/kapning</em><br />
req.session.regenerate((err) =&gt; {<br />
<strong>if</strong> (err) <strong>return</strong> res.status(500).send('Sessionsfel');<br />
<br />
req.session.inloggad = true;<br />
req.session.user = username;<br />
res.redirect('/profil');<br />
});<br />
} <strong>else</strong> {<br />
res.render('login', { fel: 'Fel användarnamn eller lösenord' });<br />
}<br />
});</td>
</tr>
</tbody>
</table>

**Utloggning och förstöring av session:\**

<table style="width:98%;">
<colgroup>
<col style="width: 98%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;">app.post('/logout', (req, res) =&gt; {<br />
req.session.destroy((err) =&gt; {<br />
res.clearCookie('connect.sid');<br />
res.redirect('/');<br />
});<br />
});</td>
</tr>
</tbody>
</table>

## Krypterad kommunikation (TLS / HTTPS)

När en användare skickar ett lösenord i ett formulär över vanlig HTTP skickas datan i klartext över nätverket. För att förhindra avlyssning krävs krypterad kommunikation med protokollet **TLS (Transport Layer Security)**, som i dagligt tal ofta fortfarande kallas vid sin föregångares namn, **SSL**.

I produktion hanteras TLS-certifikat vanligtvis av en reverse proxy (som Nginx eller Caddy) framför Node.js-servern. När anslutningen är krypterad syns https:// i webbläsarens adressfält, och då kan vi även aktivera cookie: { secure: true } i express-session.

\
=

# Vanliga attackmetoder och motåtgärder

## 1. XSS (Cross-Site Scripting)

En XSS-attack innebär att en angripare lyckas injicera skadlig JavaScript-kod i en webbsida, till exempel via ett inlägg i ett klotterplank. När andra användare besöker sidan körs skriptet i deras webbläsare och kan stjäla cookies, ändra sidans innehåll eller skicka vidare besökaren till en skadlig webbplats.

**Åtgärd i EJS:** I EJS finns två olika taggar för att skriva ut variabler:

- \<%= variabel %\> – **Escapad utdata (Standard):** Omvandlar specialtecken som \<, \> och " till säkra HTML-entiteter (\<, \>). Koden visas som vanlig text och körs aldrig som JavaScript.

- \<%- variabel %\> – **Oescapad rå HTML:** Skriver ut innehållet exakt som det är. Används endast för säkra malldelar som \<%- include('partials/header') %\>, aldrig för användardata!

<table style="width:94%;">
<colgroup>
<col style="width: 94%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><em>&lt;!-- SÄKERT: Om inlagg.text innehåller &lt;script&gt;alert('XSS')&lt;/script&gt; körs det inte --&gt;</em><br />
&lt;p&gt;&lt;%= inlagg.text %&gt;&lt;/p&gt;<br />
<br />
<em>&lt;!-- FARLIGT: Kör skadlig kod i besökarens webbläsare! --&gt;</em><br />
&lt;p&gt;&lt;%- inlagg.text %&gt;&lt;/p&gt;</td>
</tr>
</tbody>
</table>

## 2. CSRF (Cross-Site Request Forgery)

En CSRF-attack utnyttjar att en användare redan är inloggad med en aktiv session på en webbplats (t.ex. vårt klotterplank). Om användaren lockas att besöka en annan, skadlig webbplats kan den webbplatsen skicka ett dolt POST-formulär till klotterplanket i bakgrunden. Eftersom webbläsaren automatiskt skickar med sessions-cookien tror servern att begäran kommer från användaren själv.

**Åtgärd med CSRF-token och SameSite-cookie:**

Förutom att sätta sameSite: 'lax' på sessions-cookien skyddar vi känsliga formulär med en slumpad **CSRF-token** som lagras i sessionen via Node.js inbyggda crypto-modul:

<table style="width:98%;">
<colgroup>
<col style="width: 98%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><strong>import</strong> crypto <strong>from</strong> 'node:crypto';<br />
<br />
<em>// GET-route som visar formuläret och skapar en CSRF-token i sessionen</em><br />
app.get('/klotterplank', (req, res) =&gt; {<br />
<strong>if</strong> (!req.session.csrfToken) {<br />
req.session.csrfToken = crypto.randomBytes(32).toString('hex');<br />
}<br />
res.render('klotterplank', { csrfToken: req.session.csrfToken });<br />
});</td>
</tr>
</tbody>
</table>

I EJS-formuläret lägger vi till ett dolt fält som innehåller denna token:

<table style="width:98%;">
<colgroup>
<col style="width: 98%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;">&lt;form action="/klotterplank" method="POST"&gt;<br />
&lt;input type="hidden" name="csrfToken" value="&lt;%= csrfToken %&gt;"&gt;<br />
&lt;textarea name="meddelande" required&gt;&lt;/textarea&gt;<br />
&lt;button type="submit"&gt;Skicka inlägg&lt;/button&gt;<br />
&lt;/form&gt;</td>
</tr>
</tbody>
</table>

När formuläret postas kontrollerar servern att värdet i formuläret stämmer överens med värdet i sessionen:

<table style="width:98%;">
<colgroup>
<col style="width: 98%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;">app.post('/klotterplank', (req, res) =&gt; {<br />
<strong>if</strong> (!req.body.csrfToken || req.body.csrfToken !== req.session.csrfToken) {<br />
<strong>return</strong> res.status(403).send('Ogiltig CSRF-token! Begäran nekades.');<br />
}<br />
<br />
<em>// Spara inlägget och förnya token vid behov</em><br />
res.redirect('/klotterplank');<br />
});</td>
</tr>
</tbody>
</table>

## 3. Path Traversal

I Node.js och Express finns en sårbarhet, **Path Traversal** (katalogtraversering).

Om vi bygger en route som läser in en vy eller en fil direkt från en query-parameter utan kontroll kan en angripare använda ../ för att klättra uppåt i filträdet och läsa känsliga filer på servern, såsom .env eller /etc/passwd:

<table style="width:98%;">
<colgroup>
<col style="width: 98%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><em>// SÅRBART EXEMPEL - GÖR ALDRIG SÅ HÄR!</em><br />
<em>// Anrop: GET /sida?vy=../../.env</em><br />
app.get('/sida', (req, res) =&gt; {<br />
<strong>const</strong> vy = req.query.vy || 'start';<br />
res.render(vy); <em>// Angriparen styr sökvägen direkt!</em><br />
});</td>
</tr>
</tbody>
</table>

**Åtgärd med Allowlist:** Använd separata, tydliga routes i Express (app.get('/om', ...)) eller kontrollera parametern mot en godkänd lista över tillåtna sidor:

<table style="width:98%;">
<colgroup>
<col style="width: 98%" />
</colgroup>
<tbody>
<tr>
<td><em>// SÄKERT EXEMPEL MED VITLISTA</em><br />
app.get('/sida', (req, res) =&gt; {<br />
<strong>const</strong> tillatnaSidor = ['start', 'om', 'kontakt'];<br />
<strong>const</strong> vy = tillatnaSidor.includes(req.query.vy) ? req.query.vy : 'start';<br />
res.render(vy);<br />
});</td>
</tr>
</tbody>
</table>
