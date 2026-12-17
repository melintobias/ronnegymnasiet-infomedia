---
titel: Uppgifter i Mer om Node.js
kurs: webbserverprogrammering-1
moment: 02-mer-om-nodejs
typ: uppgift
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [nodejs, express, ejs, teckenkodning, loopar, objekt, moduler, json, inloggning]
---

# Uppgifter i Mer om Node.js

_Webbserverprogrammering 1 · Moment 2 · Mer om Node.js · Uppgift · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Läs [Mer om Node.js](mer-om-nodejs.md) innan du börjar. Uppgifter märkta **C-nivå** eller **A-nivå** ger möjlighet att visa kunnande på motsvarande betygsnivå. Uppgifter märkta ⭐ **Fördjupning** är frivilliga.

## Teoriuppgifter

Lämna in svaren digitalt enligt lärarens instruktioner.

1. Beskriv likheter och skillnader mellan **UTF-8** och **ASCII**.
2. Visa med kodexempel i JavaScript hur du
   1. skapar ett objekt och lägger till en ny egenskap (nyckel och värde)
   2. skriver ut alla nycklar och värden i ett objekt i en EJS-vy med en loop.
3. Vad är skillnaden mellan `<%= data %>` och `<%- data %>` i EJS? Vilken ska du alltid använda när du skriver ut data som en användare har matat in? Motivera!
4. Om du bara ska skriva ut siffror på en webbsida, behöver du ändå ange teckenkodningen (`<meta charset="utf-8">`)? Motivera! Här får du undersöka och tänka.

## Praktiska uppgifter

Utgå från projektmallen 💻 [docker-node-mysql-basic](https://github.com/ByHe/docker-node-mysql-basic). Redovisa uppgifterna för din lärare när du är klar.

### Uppgift 1 · Tal i steg om 0,1

Skapa en route i `www/server.js` och en EJS-vy som skriver ut talen 1.0 till 5.0 i steg om 0.1, alltså 1.0, 1.1, 1.2 … 5.0.

Använd både en `for`-loop och en `while`-loop på samma sida, så att samma utskrift visas två gånger.

Använd `.toFixed(1)` för att undvika avrundningsfel med decimaltal i JavaScript.[^flyttal]

### Uppgift 2 · Skriv ut en array

Skriv ut innehållet i arrayen nedan på en `.ejs`-sida.[^numrering]

```js
const personArray = ['Henrik', 'Lisa', 'Jan', 'Eva'];
```

### Uppgift 3 · Skriv ut ett objekt

```js
const page = {
  head: 'Välkommen',
  main: 'Detta är innehållet på min sida',
  footer: 'Min sidfot',
};
```

Skicka objektet ovan från en route i `www/server.js` till en EJS-vy. Skriv ut allt innehåll i objektet med en loop.

### Uppgift 4 · Fler matematikfunktioner

Fortsätt med matematikfunktionerna från genomgången. Lägg till funktioner för **subtraktion** (`subtract`) och **division** (`divide`) och exportera dem med `export`. Alla matematikfunktioner ska ligga i samma modul, `www/utils/math.js`. Importera sedan funktionerna i `www/server.js` med `import` och skicka resultaten till en EJS-vy.

### Uppgift 5 · Kontrollera formulärdata

Skapa ett formulär i en EJS-vy som läser in uppgifter om en person som ska få ett tänkt konto på er webbplats. Formuläret ska ha följande fält:

- Förnamn (`firstName`)
- Efternamn (`surName`)
- Användarnamn (`userName`)
- Lösenord (`passWord`)

När användaren klickar på skicka-knappen ska datan skickas till en `POST`-route i `www/server.js`. Routen ska

- kontrollera att alla fält är ifyllda och inte bara innehåller blanksteg
- skicka tillbaka användaren till formuläret med `res.redirect('/')` om något fält saknas
- ta bort blanksteg i början och slutet (`.trim()`) och HTML-taggar[^snedstreck]
- rendera en EJS-vy som säkert skriver ut förnamn, efternamn och användarnamn med `<%= ... %>`.

Skriv inte ut lösenordet.[^losenord]

### Uppgift 6 · Enkel inloggning

Gör bara den här uppgiften om du inte vill göra de svårare uppgifterna nedan.

- Skapa ett inloggningsformulär med användarnamn och lösenord.
- Låt `POST`-routen i `www/server.js` jämföra uppgifterna med ett hårdkodat användarnamn och lösenord.
- Visa en välkomstsida om uppgifterna stämmer. Skicka annars tillbaka användaren till formuläret.

### Uppgift 7 · Inloggning med ett objekt

**C-nivå.** Gör samma inloggning som i uppgiften ovan, men lagra användarens uppgifter i ett JavaScript-objekt med egenskaper som `firstName`, `surName`, `userName` och `passWord`.

### Uppgift 8 · Inloggning med en JSON-fil

**A-nivå.** Här får du stor frihet i hur du löser uppgiften.

- Använd vanliga JavaScript-objekt med minst egenskaperna `userName` och `passWord`.
- Skapa en JSON-fil (`www/data/users.json`) med några användare. Se exemplet i slutet av ⭐ [genomgången](mer-om-nodejs.md#objekt-och-filhantering-med-json-i-nodejs-fördjupning). Blir det för svårt kan du skapa en array med användarobjekt direkt i koden eller i en separat modul.
- Skapa ett formulär där användaren kan logga in med användarnamn och lösenord.
- Testa användarnamnet och lösenordet från formuläret. Om en användare med rätt lösenord finns i listan eller filen skriver du ut användarens uppgifter, utom lösenordet, i en EJS-vy. Annars skickar du tillbaka användaren till formuläret.
- Tänk på säkerheten. Tvätta indata och skriv ut med `<%= ... %>`.

#### Registrering av nya användare

**A-nivå.** ⭐ **Fördjupning.** *I uppgiften kan du visa kunnande på C- och A-nivå.*

- Placera mappen med användarfilen (`www/data/`) utanför `www/public/`, så att filen inte kan nås direkt via webbläsaren.[^public]
- Bygg vidare på applikationen så att nya användare kan läggas till i JSON-filen via ett registreringsformulär.

**Kort pseudokod för att lägga till nya användare i filen:**

1. Läs in namn, användarnamn och lösenord från formuläret och tvätta datan (`.trim()` och ta bort HTML-taggar).
2. Läs in JSON-filen med användare till en array (`personArray`) med `fs.readFile()` och `JSON.parse()`.
3. Skapa ett nytt JavaScript-objekt med egenskaperna `firstName`, `surName`, `userName` och `passWord`.
4. Lägg till det nya objektet i arrayen (`personArray.push(...)`).
5. Spara arrayen (`personArray`) i filen igen med `fs.writeFile()` och `JSON.stringify(personArray, null, 2)`.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

[^flyttal]: Datorn lagrar decimaltal binärt, så 0.1 kan inte lagras exakt. Om du lägger ihop 0.1 flera gånger kan du till exempel få 1.2000000000000002. Se 📖 [`toFixed()` på MDN](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/toFixed).

[^numrering]: Uppgiften var numrerad som uppgift 1 i originalet.

[^snedstreck]: Originalet tog även bort omvända snedstreck (`\`). Det behövdes bara med PHP:s _magic quotes_, som lade till snedstreck före citattecken och togs bort i PHP 5.4. I vanlig text förstör det giltiga tecken. Se 📖 [PHP 5.4.0 Release Announcement](https://www.php.net/releases/5_4_0.php) och 🌐 [Magic quotes, Wikipedia](https://en.wikipedia.org/wiki/Magic_quotes).

[^losenord]: Tidigare skulle även lösenordet skrivas ut. Ett lösenord ska aldrig visas eller sparas i klartext.

[^public]: I projektmallen lämnar `express.static()` bara ut filer i `www/public/`. En mapp som `www/data/` kan därför inte nås direkt via webbläsaren.
