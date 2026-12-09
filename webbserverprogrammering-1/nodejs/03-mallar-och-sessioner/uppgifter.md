# M3 Mallar, Sessioner och Filhantering (Node.js & EJS)

## Teoriuppgifter

Lämna in dessa uppgifter digitalt enligt lärarens anvisningar.

1.  Beskriv skillnader och likheter mellan att använda \<%- include(...) %\> (EJS partials) i vyer och import ... from '...' (ES Modules) i server.js.

2.  Hur ersätter Express routes (t.ex. app.get('/blogg', ...)) det äldre mönstret med en *Page Controller* (index.php?page=blogg)? Vilka fördelar ger detta för struktur och säkerhet?

3.  Vad är en cookie? Sök på nätet och förklara kort hur den lagras i webbläsaren!

4.  Vad är en sessionsvariabel (req.session i Express med express-session)?

5.  Hur samverkar en cookie med sessionsvariabler på servern när en användare loggar in? Sök på nätet!

6.  Vilka lagar och regler gäller för cookies och sessionsvariabler (t.ex. Lagen om elektronisk kommunikation och GDPR)? Sök på nätet!

## Praktiska uppgifter

När du är färdig med uppgifterna skall dessa redovisas för din lärare.

### Uppgift 1

Utgå från projektmallen [<u>https://github.com/ByHe/nodejs-moment_3-mall</u>](https://github.com/ByHe/nodejs-moment_3-mall) med tillhörande CSS-fil och strukturera webbplatsen med **EJS partials** (header.ejs, nav.ejs, aside.ejs, footer.ejs) på det sätt som beskrivs i teoridokumentet. Skapa routes i www/server.js som styr innehållet via menyn (Hem, Blogg, Bilder, Kontakt).

### Uppgift 2

Placera in en besöksräknare med hjälp av fs/promises (som du hittar i teorin) på valfri sida eller i sidfoten, så att antalet sidvisningar sparas i en fil i www/data/.

### Uppgift 3

Skapa möjlighet att på startsidan (eller via en inloggningssida) kunna logga in på webbplatsen du skapade i uppgift 1 ovan med hjälp av express-session.

Alla sidor skall visa ett annorlunda innehåll när man är inloggad (t.ex. utloggningsknapp och skyddad information).

I sidhuvudet (header.ejs) ska namnet på den inloggade personen visas alternativt endast användarnamnet.

### Uppgift 4 alt 5 nedan

Skapa ett enkelt klotterplank av den typen du hittar i teorin där inlägg sparas i en JSON-fil med fs/promises. Använd .trim() på indata innan det sparas och säkerställ att all utskrift i EJS sker med \<%= ... %\> (escaped output) för att förhindra XSS.

### Uppgift 5 ⬈

Utgå från uppgiften ovan.

När man är inloggad skall ett nytt menyalternativ dyka upp i nav.ejs: **”Klotterplanket”**, som länkar till klotterplanket (/klotter) som bara inloggade kan använda (skydda både GET- och POST-routen i server.js så att oinloggade omdirigeras). Se till att den inloggade personens användarnamn från req.session.user automatiskt används som avsändare på meddelanden i klotterplanket.

### Uppgift 6 ⬆

Gör endast denna uppgift om du har tid!

Utgå från uppgiften ovan.

Skapa även en sida och route (/register) där nya användare kan registrera sig och sparas i en JSON-fil (www/data/users.json).

När man loggar in skall inloggningsuppgifterna kontrolleras mot de användare som ligger sparade i JSON-filen. Utnyttja det du lärde dig om funktioner, objekt och ES-moduler (import/export) i Moment 2.

|     |
|:----|
|     |
|     |
