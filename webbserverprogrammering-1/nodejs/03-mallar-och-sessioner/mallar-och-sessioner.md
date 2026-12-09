# Länka in sidor i en färdig mall 

Börja med att ladda ner eller klona projektmallen med Docker-miljön som detta avsnitt bygger på: [<u>https://github.com/ByHe/nodejs-moment_3-mall</u>](https://github.com/ByHe/nodejs-moment_3-mall). Tänk på att mallen till en början saknar logiken vi bygger i detta avsnitt, vilket innebär att vi kommer att skapa nya vyer (.ejs) och routes i www/[<u>server.js</u>](http://server.js).

I Node.js och Express löser vi detta genom **Routing** i server.js i kombination med **EJS Partials** (återanvändbara sidblock som sidhuvud, meny och sidfot).

För att infoga en partial i en EJS-mall använder vi taggen \<%- include('partials/filnamn') %\>. Lägg märke till bindestrecket (\<%-) som talar om för EJS att rendera HTML-koden som finns i partial-filen utan att koda om HTML-taggarna.

### Mappstruktur i www/

- **www/server.js**: Huvudfilen med Express-konfiguration och våra routes.

- **www/public/css/style.css**: Statisk CSS-fil (serveras automatiskt via express.static).

- **www/public/css/style.css:** Statisk CSS-fil (serveras automatiskt via express.static).

- **www/public/img**: Bilder till projektet.

- **www/views/partials**: Återanvändbara delar: header.ejs, nav.ejs, aside.ejs och footer.ejs.

- **www/views**: Huvudsidorna som renderas av våra routes: index.ejs, blogg.ejs, bilder.ejs och kontakt.ejs.

### Exempel på partials i views/partials/

**views/partials/header.ejs**

<table style="width:98%;">
<colgroup>
<col style="width: 98%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;">&lt;h1&gt;Webbserverprogrammering 1 med Bygren&lt;/h1&gt;<br />
&lt;% const datum = new Date().toISOString().split('T')[0]; %&gt;<br />
&lt;time&gt;&lt;%= datum %&gt;&lt;/time&gt;</td>
</tr>
</tbody>
</table>

**views/partials/nav.ejs**

<table style="width:98%;">
<colgroup>
<col style="width: 98%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;">&lt;h1&gt;Innehåll&lt;/h1&gt;<br />
&lt;ul&gt;<br />
&lt;li&gt;&lt;a href="/"&gt;Hem&lt;/a&gt;&lt;/li&gt;<br />
&lt;li&gt;&lt;a href="/blogg"&gt;Blogg&lt;/a&gt;&lt;/li&gt;<br />
&lt;li&gt;&lt;a href="/bilder"&gt;Bilder&lt;/a&gt;&lt;/li&gt;<br />
&lt;li&gt;&lt;a href="/kontakt"&gt;Kontakt&lt;/a&gt;&lt;/li&gt;<br />
&lt;/ul&gt;</td>
</tr>
</tbody>
</table>

**views/partials/aside.ejs**

<table style="width:98%;">
<colgroup>
<col style="width: 98%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;">&lt;h2&gt;Snabblänkar&lt;/h2&gt;<br />
&lt;p&gt;Här kan sidopanelens innehåll ligga.&lt;/p&gt;</td>
</tr>
</tbody>
</table>

**views/partials/footer.ejs**

|                                                          |
|:---------------------------------------------------------|
| \<p\>(c) Webbserverprogrammering 1 - Node.js & EJS\</p\> |

### Exempel på en komplett sida: views/index.ejs

Varje huvudsida (index.ejs, blogg.ejs, bilder.ejs, kontakt.ejs) laddar in de gemensamma delarna med \<%- include(...) %\> och placerar sitt unika innehåll i \<main\>:

<table style="width:98%;">
<colgroup>
<col style="width: 98%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><strong>&lt;!doctype html&gt;</strong><br />
&lt;html lang="sv"&gt;<br />
&lt;head&gt;<br />
&lt;meta charset="UTF-8"&gt;<br />
&lt;title&gt;Mallar med Node.js och EJS&lt;/title&gt;<br />
&lt;link href="/css/style.css" rel="stylesheet" type="text/css"&gt;<br />
&lt;/head&gt;<br />
&lt;body&gt;<br />
&lt;div id="wrapper"&gt;<br />
&lt;header&gt;<br />
&lt;%- include('partials/header') %&gt;<br />
&lt;/header&gt;<em>&lt;!-- header --&gt;</em><br />
<br />
&lt;section id="leftColumn"&gt;<br />
&lt;nav&gt;<br />
&lt;%- include('partials/nav') %&gt;<br />
&lt;/nav&gt;<br />
&lt;aside&gt;<br />
&lt;%- include('partials/aside') %&gt;<br />
&lt;/aside&gt;<br />
&lt;/section&gt;<em>&lt;!-- End leftColumn --&gt;</em><br />
<br />
&lt;main&gt;<br />
&lt;section&gt;<br />
&lt;h1&gt;Välkommen till Webbserverprogrammering 1&lt;/h1&gt;<br />
&lt;h2&gt;Moment 3&lt;/h2&gt;<br />
&lt;p&gt;Vi använder EJS partials och Express routes för att bygga vår webbplats.&lt;/p&gt;<br />
&lt;/section&gt;<br />
&lt;/main&gt;<em>&lt;!-- End main --&gt;</em><br />
<br />
&lt;footer&gt;<br />
&lt;%- include('partials/footer') %&gt;<br />
&lt;/footer&gt;<em>&lt;!-- End footer --&gt;</em><br />
&lt;/div&gt;<em>&lt;!-- End wrapper --&gt;</em><br />
&lt;/body&gt;<br />
&lt;/html&gt;</td>
</tr>
</tbody>
</table>

Tänk på att sökvägar till CSS och bilder i webbläsaren utgår från roten / (som pekar på mappen www/public/), oavsett vilken route besökaren befinner sig på. Skriv därför alltid href="/css/style.css" med ett inledande snedstreck.

## Routing – Hur det fungerar i Express

I Express använder vi tydliga sökvägar (routes) i www/server.js:

<table style="width:98%;">
<colgroup>
<col style="width: 98%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><strong>import</strong> express <strong>from</strong> 'express';<br />
<strong>import</strong> path <strong>from</strong> 'path';<br />
<br />
<strong>const</strong> app = express();<br />
<strong>const</strong> PORT = 3000;<br />
<br />
app.set('view engine', 'ejs');<br />
app.set('views', path.join(<strong>import</strong>.meta.dirname, 'views'));<br />
app.use(express.static(path.join(<strong>import</strong>.meta.dirname, 'public')));<br />
<br />
<em>// Routes</em><br />
app.get('/', (req, res) =&gt; {<br />
res.render('index');<br />
});<br />
<br />
app.get('/blogg', (req, res) =&gt; {<br />
res.render('blogg');<br />
});<br />
<br />
app.get('/bilder', (req, res) =&gt; {<br />
res.render('bilder');<br />
});<br />
<br />
app.get('/kontakt', (req, res) =&gt; {<br />
res.render('kontakt');<br />
});<br />
<br />
app.listen(PORT, () =&gt; {<br />
console.log(`Servern körs på http://localhost:${PORT}`);<br />
});</td>
</tr>
</tbody>
</table>

När användaren klickar på \<a href="/blogg"\>Blogg\</a\> i menyn tar Express emot en HTTP GET-förfrågan mot /blogg och renderar filen views/blogg.ejs.

\
=

# Inloggning med sessioner

## express-session

För att använda sessioner i Express använder vi paketet express-session (som redan är installerat i projektmallen). Vi aktiverar det som en middleware i server.js före våra routes.

Inställningen secret är en hemlig nyckel som används för att kryptografiskt signera sessions-cookien (connect.sid) så att ingen besökare kan manipulera sin cookie och kapa en annan användares session. Hemliga nycklar ska aldrig hårdkodas direkt i koden och laddas upp till GitHub. Istället lägger vi nyckeln i projektets .env-fil och läser in den via process.env.SESSION_SECRET (med en reservnyckel efter \|\| ifall variabeln saknas).

#### www/server.js

<table style="width:98%;">
<colgroup>
<col style="width: 98%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><strong><mark>import session from 'express-session';</mark><br />
<br />
app.use(express.urlencoded({ extended: true }));<br />
<br />
<mark>app.use(session({<br />
secret: process.env.SESSION_SECRET || 'utvecklingsnyckel-byt-mig',<br />
resave: false,<br />
saveUninitialized: false,<br />
cookie: { maxAge: 1000 * 60 * 60 } <em>// 1 timme</em><br />
}));</mark></strong></td>
</tr>
</tbody>
</table>

#### \
**.env**

|                                                  |
|:-------------------------------------------------|
| SESSION_SECRET=valfri-lang-och-hemlig-nyckel-123 |

**resave: false**

- **Vad det gör:** Talar om för servern att *inte* spara om sessionen till lagringen vid varje sidvisning om inget i req.session har ändrats.

- **Varför false:** Om en användare bara surfar runt och läser sidor utan att logga in eller uppdatera sin sessionsdata slipper servern göra onödiga skrivningar i onödan, och man undviker krockar om två förfrågningar (fetch) kommer in samtidigt från samma användare.

**saveUninitialized: false**

- **Vad det gör:** En session räknas som *uninitialized* (oinitierad) när den just har skapats men ännu är helt tom (du har inte sparat något i req.session, t.ex. req.session.inloggad = true). Med false sparas ingen session på servern – och ingen sessions-cookie skickas till webbläsaren – förrän du faktiskt lagrar någon data i req.session.

- **Varför false:**

  1.  **GDPR & Cookie-regler:** Besökare som bara tittar på de publika sidorna slipper få en sessions-cookie satt i webbläsaren utan anledning.

  2.  **Sparar minne:** Servern fylls inte med tusentals tomma sessioner från besökare eller sökmotorrobotar som aldrig loggar in.

### Exempel 1, Enkel inloggning i samma route

Stegen för inloggning med sessioner:

1.  Konfigurera express-session i server.js.

2.  Ta emot POST-data från inloggningsformuläret. Om användarnamn och lösenord stämmer, spara req.session.inloggad = true.

3.  Skicka med sessionsstatus till EJS-vyn och visa antingen hemligt innehåll eller inloggningsformuläret.

**server.js (utdrag)**

<table style="width:98%;">
<colgroup>
<col style="width: 98%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;">app.get('/session-test', (req, res) =&gt; {<br />
res.render('session-test', { inloggad: req.session.inloggad || false });<br />
});<br />
<br />
app.post('/session-test', (req, res) =&gt; {<br />
<strong>const</strong> { username, password } = req.body;<br />
<strong>if</strong> (username === 'admin' &amp;&amp; password === '12345') {<br />
req.session.inloggad = true;<br />
}<br />
res.redirect('/session-test');<br />
});</td>
</tr>
</tbody>
</table>

**views/session-test.ejs**

<table style="width:98%;">
<colgroup>
<col style="width: 98%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><strong>&lt;!DOCTYPE html&gt;</strong><br />
&lt;html lang="sv"&gt;<br />
&lt;head&gt;<br />
&lt;meta charset="utf-8"&gt;<br />
&lt;title&gt;Sessioner&lt;/title&gt;<br />
&lt;/head&gt;<br />
&lt;body&gt;<br />
&lt;% if (inloggad) { %&gt;<br />
&lt;h1&gt;Välkommen in!&lt;/h1&gt;<br />
&lt;p&gt;Alternativ sida för inloggad användare.&lt;/p&gt;<br />
&lt;% } else { %&gt;<br />
&lt;form method="post" action="/session-test"&gt;<br />
Användarnamn: &lt;input type="text" name="username" size="20"&gt;<br />
Lösenord: &lt;input type="password" name="password" size="20"&gt;<br />
&lt;input type="submit" value="Logga in"&gt;<br />
&lt;/form&gt;<br />
&lt;% } %&gt;<br />
&lt;/body&gt;<br />
&lt;/html&gt;</td>
</tr>
</tbody>
</table>

### Exempel 2, Separata routes och vyer för in- och utloggning

I ett mer verklighetstroget upplägg delar vi upp flödet i routes för startsida (/), inloggning (/login) och utloggning (/logout). Genom en egen liten middleware i server.js kan vi dessutom göra inloggad och user tillgängliga i **alla** EJS-vyer och partials automatiskt via res.locals:

**server.js**

<table style="width:98%;">
<colgroup>
<col style="width: 98%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><em>// Gör sessionsdata tillgänglig i alla EJS-mallar automatiskt</em><br />
app.use((req, res, next) =&gt; {<br />
res.locals.inloggad = req.session.inloggad || false;<br />
res.locals.user = req.session.user || null;<br />
next();<br />
});<br />
<br />
app.get('/', (req, res) =&gt; {<br />
res.render('index');<br />
});<br />
<br />
app.get('/login', (req, res) =&gt; {<br />
res.render('login');<br />
});<br />
<br />
app.post('/login', (req, res) =&gt; {<br />
<strong>const</strong> { username, password } = req.body;<br />
<br />
<strong>if</strong> (password === '12345' &amp;&amp; username === 'admin') {<br />
req.session.inloggad = true;<br />
req.session.user = username;<br />
<strong>return</strong> res.redirect('/');<br />
}<br />
<br />
res.redirect('/login');<br />
});<br />
<br />
app.get('/logout', (req, res) =&gt; {<br />
req.session.destroy((err) =&gt; {<br />
res.redirect('/login');<br />
});<br />
});</td>
</tr>
</tbody>
</table>

**views/index.ejs (utdrag)**

<table style="width:98%;">
<colgroup>
<col style="width: 98%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;">&lt;% if (inloggad) { %&gt;<br />
&lt;h1&gt;Här skrivs innehåll som bara inloggade kan se&lt;/h1&gt;<br />
&lt;p&gt;Hemligt värre! Inloggad som: &lt;%= user %&gt;&lt;/p&gt;<br />
&lt;a href="/logout"&gt;Logga ut&lt;/a&gt;<br />
&lt;% } else { %&gt;<br />
&lt;h1&gt;Publik startsida&lt;/h1&gt;<br />
&lt;p&gt;Du är inte inloggad. &lt;a href="/login"&gt;Gå till inloggning&lt;/a&gt;&lt;/p&gt;<br />
&lt;% } %&gt;</td>
</tr>
</tbody>
</table>

**views/login.ejs**

<table style="width:98%;">
<colgroup>
<col style="width: 98%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><strong>&lt;!DOCTYPE html&gt;</strong><br />
&lt;html lang="sv"&gt;<br />
&lt;head&gt;<br />
&lt;meta charset="utf-8"&gt;<br />
&lt;title&gt;Logga in&lt;/title&gt;<br />
&lt;/head&gt;<br />
&lt;body&gt;<br />
&lt;form method="post" action="/login"&gt;<br />
Användarnamn: &lt;input type="text" name="username" size="20"&gt;&lt;br&gt;<br />
Lösenord: &lt;input type="password" name="password" size="20"&gt;&lt;br&gt;<br />
&lt;input type="submit" value="Logga in"&gt;<br />
&lt;/form&gt;<br />
&lt;/body&gt;<br />
&lt;/html&gt;</td>
</tr>
</tbody>
</table>

## Viktigt att tänka på vid sessioner och omdirigering

I Express räcker det att registrera app.use(session(...)) **en enda gång** i server.js. Däremot måste du alltid se till att app.use(session(...)) ligger **före** dina routes i koden, och att en route aldrig anropar både res.render() och res.redirect() under samma förfrågan (använd return res.redirect(...) när du vill avbryta direkt).

# Enkel filhantering (fs/promises)

Innan vi börjar med databaser i Moment 5–6 kan vi spara data permanent mellan serveromstarter genom att läsa och skriva till filer på servern. I modern Node.js använder vi den inbyggda modulen fs/promises tillsammans med async/await och import.meta.dirname för säkra filsökvägar.

## Besöksräknare

Vi gör en enkel besöksräknare som sparar antalet besök i textfilen data/hit.dat inne i projektets www/-mapp. Skapa mappen www/data/ om den inte redan finns.

**server.js (exempel på route med besöksräknare)**

<table style="width:98%;">
<colgroup>
<col style="width: 98%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><strong>import</strong> fs <strong>from</strong> 'fs/promises';<br />
<strong>import</strong> path <strong>from</strong> 'path';<br />
<br />
<strong>const</strong> hitFile = path.join(<strong>import</strong>.meta.dirname, 'data', 'hit.dat');<br />
<br />
app.get('/', <strong>async</strong> (req, res) =&gt; {<br />
<strong>let</strong> hit = 0;<br />
<br />
<strong>try</strong> {<br />
<em>// Försök läsa nuvarande antal från filen</em><br />
<strong>const</strong> data = <strong>await</strong> fs.readFile(hitFile, 'utf-8');<br />
hit = parseInt(data, 10) || 0;<br />
} <strong>catch</strong> (err) {<br />
<em>// Om filen inte finns ännu (ENOENT) behåller vi hit = 0</em><br />
}<br />
<br />
hit++; <em>// Ökar antalet besökare med 1</em><br />
<strong>await</strong> fs.writeFile(hitFile, String(hit), 'utf-8'); <em>// Sparar nytt antal</em><br />
<br />
res.render('index', { hits: hit });<br />
});</td>
</tr>
</tbody>
</table>

I views/index.ejs (eller i footer.ejs) skriver du sedan ut räknaren med \<p\>Antal besök: \<%= hits %\>\</p\>. Eftersom Node.js körs inuti Docker-containern slipper du problemen med lokala filrättigheter på Mac/Windows som kunde uppstå tidigare.

## Klotterplanket (med JSON-lagring)

Här skapar vi ett enkelt klotterplank där besökare kan skriva sitt namn och ett meddelande som sparas på servern. Istället för att spara rå HTML-text i en .dat-fil (vilket medför säkerhetsrisker) sparar vi inläggen strukturerat i en **JSON-fil** (www/data/msg.json) och låter EJS sköta utskriften säkert med \<%= ... %\>.

**server.js (routes för klotterplanket)**

<table style="width:98%;">
<colgroup>
<col style="width: 98%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><strong>const</strong> msgFil = path.join(<strong>import</strong>.meta.dirname, 'data', 'msg.json');<br />
<br />
<em>// Hjälpfunktion för att läsa meddelanden från JSON-filen</em><br />
<strong>async</strong> <strong>function</strong> <strong>readMessages</strong>() {<br />
<strong>try</strong> {<br />
<strong>const</strong> data = <strong>await</strong> fs.readFile(msgFil, 'utf-8');<br />
<strong>return</strong> JSON.parse(data);<br />
} <strong>catch</strong> (err) {<br />
<strong>return</strong> []; <em>// Returnera en tom lista om filen inte finns än</em><br />
}<br />
}<br />
<br />
app.get('/klotter', <strong>async</strong> (req, res) =&gt; {<br />
<strong>const</strong> messages = <strong>await</strong> readMessages();<br />
res.render('klotter', { messages });<br />
});<br />
<br />
app.post('/klotter', <strong>async</strong> (req, res) =&gt; {<br />
<strong>const</strong> name = (req.body.name || '').trim();<br />
<strong>const</strong> message = (req.body.message || '').trim();<br />
<br />
<strong>if</strong> (name &amp;&amp; message) {<br />
<strong>const</strong> messages = <strong>await</strong> readMessages();<br />
messages.push({<br />
name,<br />
message,<br />
tid: <strong>new</strong> Date().toLocaleString('sv-SE')<br />
});<br />
<strong>await</strong> fs.writeFile(msgFil, JSON.stringify(messages, null, 2), 'utf-8');<br />
}<br />
<br />
res.redirect('/klotter'); <em>// Omdirigerar tillbaka (Post/Redirect/Get)</em><br />
});</td>
</tr>
</tbody>
</table>

**views/klotter.ejs**

<table style="width:98%;">
<colgroup>
<col style="width: 98%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><strong>&lt;!DOCTYPE html&gt;</strong><br />
&lt;html lang="sv"&gt;<br />
&lt;head&gt;<br />
&lt;meta charset="UTF-8"&gt;<br />
&lt;title&gt;Klotterplank&lt;/title&gt;<br />
&lt;/head&gt;<br />
&lt;body&gt;<br />
&lt;h1&gt;Klotterplanket&lt;/h1&gt;<br />
&lt;form action="/klotter" method="post"&gt;<br />
&lt;label&gt;Namn&lt;/label&gt;&lt;br&gt;<br />
&lt;input type="text" name="name" required&gt;&lt;br&gt;<br />
&lt;label&gt;Meddelande&lt;/label&gt;&lt;br&gt;<br />
&lt;textarea name="message" cols="45" rows="5" required&gt;&lt;/textarea&gt;&lt;br&gt;<br />
&lt;input type="submit" value="Skicka"&gt;<br />
&lt;/form&gt;<br />
<br />
&lt;% messages.forEach(inlagg =&gt; { %&gt;<br />
&lt;hr&gt;<br />
&lt;p&gt;&lt;strong&gt;Från: &lt;%= inlagg.name %&gt;&lt;/strong&gt; (&lt;%= inlagg.tid %&gt;)&lt;/p&gt;<br />
&lt;p&gt;&lt;%= inlagg.message %&gt;&lt;/p&gt;<br />
&lt;% }) %&gt;<br />
&lt;/body&gt;</td>
</tr>
</tbody>
</table>

Lägg märke till att vi använder \<%= inlagg.name %\> och \<%= inlagg.message %\> med likhetstecken (=). Det gör att EJS automatiskt neutraliserar eventuella HTML- eller script-taggar (XSS-skydd).
