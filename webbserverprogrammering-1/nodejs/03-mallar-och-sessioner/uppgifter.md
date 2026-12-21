---
titel: Uppgifter i mallar, sessioner och filhantering
kurs: webbserverprogrammering-1
moment: 03-mallar-och-sessioner
typ: uppgift
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: original
taggar: [nodejs, express, ejs, partials, sessioner, cookies, filhantering, json, inloggning]
licens: CC-BY-NC-SA-4.0
---

# Uppgifter i mallar, sessioner och filhantering

_Webbserverprogrammering 1 · Moment 3 · Mallar, sessioner och filhantering · Uppgift · [Henrik Bygren](https://github.com/ByHe) och [Tobias Melin](https://github.com/melintobias)_

Läs [Mallar, sessioner och filhantering](mallar-och-sessioner.md) innan du börjar. Lämna in teorisvaren och redovisa de praktiska uppgifterna enligt lärarens instruktioner. Uppgifter märkta **C-nivå** eller **A-nivå** ger möjlighet att visa kunnande på motsvarande betygsnivå. Uppgifter märkta ⭐ **Fördjupning** är frivilliga.

Anteckna medan du arbetar hur du planerar, testar och ändrar dina lösningar. Du berättar om det vid den muntliga redovisningen, men lämnar inte in anteckningarna. [Projektarbete med Node.js](../07-slutprojekt/projektarbete.md) visar hur du kan göra.

## Teoriuppgifter

1. Beskriv skillnader och likheter mellan `<%- include(...) %>` (EJS-partials) i vyer och `import ... from '...'` (ES-moduler) i `server.js`.
2. Hur ersätter routes i Express, till exempel `app.get('/blog', ...)`, det äldre mönstret med en page controller (`index.php?page=blogg`)? Vilka fördelar ger det för struktur och säkerhet?
3. Vad är en cookie? Sök på nätet och förklara kort hur den lagras i webbläsaren.
4. Vad är en sessionsvariabel (`req.session` i Express med express-session)?
5. Hur samverkar en cookie med sessionsvariabler på servern när en användare loggar in? Sök på nätet!
6. Vilka lagar och regler gäller för cookies och sessionsvariabler, till exempel lagen om elektronisk kommunikation och GDPR? Sök på nätet!

## Praktiska uppgifter

### Uppgift 1 · Bygg webbplatsen med partials

Utgå från projektmallen 💻 [nodejs-moment_3-mall](https://github.com/ByHe/nodejs-moment_3-mall) med tillhörande CSS-fil. Strukturera webbplatsen med EJS-partials (`header.ejs`, `nav.ejs`, `aside.ejs` och `footer.ejs`) som i genomgången. Skapa routes i `www/server.js` som styr innehållet via menyn (Hem, Blogg, Bilder och Kontakt).

### Uppgift 2 · Besöksräknare

Lägg in en besöksräknare med `fs/promises` från genomgången på valfri sida eller i sidfoten. Antalet sidvisningar ska sparas i en fil i `www/data/`.

### Uppgift 3 · Inloggning med sessioner

Gör det möjligt att logga in på webbplatsen från uppgift 1 med express-session, antingen på startsidan eller på en egen inloggningssida.

Alla sidor ska visa ett annat innehåll när användaren är inloggad, till exempel en utloggningsknapp och skyddad information.

Sidhuvudet (`header.ejs`) ska visa namnet på den inloggade personen eller bara användarnamnet.

### Uppgift 4 · Klotterplank

Gör uppgift 4 eller uppgift 5.

Skapa ett enkelt klotterplank som det i genomgången, där inläggen sparas i en JSON-fil med `fs/promises`. Använd `.trim()` på indata innan det sparas. Se till att all utskrift i EJS görs med `<%= ... %>`, som HTML-kodar texten och förhindrar XSS.

### Uppgift 5 · Klotterplank för inloggade

**C-nivå.** Utgå från uppgiften ovan.

När användaren är inloggad ska ett nytt menyalternativ, Klotterplanket, visas i `nav.ejs`. Det länkar till klotterplanket (`/klotter`), som bara inloggade kan använda. Skydda både `GET`- och `POST`-routen i `server.js` så att användare som inte är inloggade skickas vidare till inloggningen. Använd den inloggade personens användarnamn från `req.session.user` som avsändare på meddelandena i klotterplanket.

### Uppgift 6 · Registrering

**A-nivå.** ⭐ **Fördjupning.**

Utgå från uppgiften ovan.

Skapa en sida och en route (`/register`) där nya användare kan registrera sig. Användarna sparas i en JSON-fil (`www/data/users.json`).

Hasha lösenordet med `bcrypt.hash()` före lagring och spara bara hashen i JSON-filen. Kontrollera lösenordet med `bcrypt.compare()` vid inloggning. Se [Hasha lösenord med bcrypt](../04-sakerhet/sakerhet.md#hasha-lösenord-med-bcrypt). Använd det du lärde dig om funktioner, objekt och ES-moduler (`import` och `export`) i [moment 2](../02-mer-om-nodejs/mer-om-nodejs.md).

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.
