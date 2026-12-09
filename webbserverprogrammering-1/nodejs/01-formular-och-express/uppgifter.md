## Teoriuppgifter

Lämna in dessa uppgifter digitalt enligt instruktion i klassrummet.

1.  Vad är ett formulär?

2.  Med vilka metoder kan man skicka data från ett formulär?

3.  Vilken uppgift har **Express** respektive **EJS** i vår webbservermiljö?

4.  Visa hur man deklarerar och tilldelar en variabel värdet 12.5 i JavaScript (både som konstant och som ändringsbar variabel).

5.  Hur tar en Express-route emot data från ett formulär som skickas med metoden POST?

6.  Hur anger man till vilken route (URL) ett formulärs data ska skickas?

7.  Ge exempel på hur man kan skicka värdena "Henrik" och 12.6 till routen /info med hjälp av en länk.

8.  Med vilket objekt i req tar Express emot data från en länk (GET)?

## Praktiska Uppgifter

Utgå från projektmallen **docker-node-mysql-basic**. När du är färdig med uppgifterna ska dessa redovisas för din lärare.

### Uppgift 1

Skapa ett formulär i en EJS-vy där man kan mata in ett belopp i valutan dollar.

När man klickar på skicka-knappen ska en POST-route (/valuta) i www/server.js anropas, beräkna motsvarande antal kronor som beloppet motsvarar och skicka resultatet till en ny EJS-vy (www/views/valuta.ejs).

Inmatningsfältet i ditt formulär bör tilldelas namnet currency.

www/server.js (utdrag)

app.post('/valuta', (req, res) =\> {

const dollar = Number(req.body.currency);

const sek = dollar \* 9.7;

res.render('valuta', { dollar, sek });

});



www/views/valuta.ejs

\<!DOCTYPE html\>

\<html lang="sv"\>

\<head\>

\<meta charset="utf-8"\>

\<title\>Valuta\</title\>

\</head\>

\<body\>

\<h1\>Valutan i kronor\</h1\>

\<p\>\<%= dollar %\> \$ = \<%= sek %\> kr\</p\>

\</body\>

\</html\>



### Uppgift 2a

Gör ett formulär i en EJS-vy där man kan skriva in namn och ålder.

### Uppgift 2b

Formuläret i uppgift 2a ska nu anropa en POST-route i server.js som beräknar och via en EJS-vy skriver ut namnet och antal år kvar till pension (antag att man går i pension vid 67 års ålder).

### Uppgift 3

Utgå från formuläret nedan.

\<!DOCTYPE html\>

\<html lang="sv"\>

\<head\>

\<meta charset="UTF-8"\>

\<title\>Matematik-test\</title\>

\</head\>

\<body\>

\<h1\>Matematik-test\</h1\>

\<form action="/calculate" method="post"\>

\<fieldset\>

\<legend\>Kalkylator\</legend\>

\<input type="number" name="n1"\> +

\<input type="number" name="n2"\>\<br\>

\<input type="submit" value="Beräkna"\>

\</fieldset\>

\</form\>

\</body\>

\</html\>



Skapa routen POST /calculate i server.js och en tillhörande EJS-vy som beräknar och skriver ut summan av de två talen. *(Tips: Kom ihåg att värden i req.body kommer in som textsträngar och behöver konverteras med Number() innan addition!)*

### Uppgift 4

Skapa en sida med en länk som skickar ditt namn och födelseår till en GET-route i server.js. Servern ska beräkna din ålder och rendera en EJS-vy som skriver ut ditt namn och din ålder.

### Uppgift 5

Gör en egen quiz med minst 4 frågor. Utgå från exemplet i teoridokumentet.

### ↗ Uppgift 6

Utvidga uppgift 5 med ytterligare 2 frågor och gör så att den ger beröm för olika antal poäng, exempelvis:

- **0–2:** Läs på mer och försök igen

- **3–4:** Godkänd

- **5–6:** Bra, du behärskar det mesta.

I teorin beskrivs inte if-satsen, men den fungerar på samma sätt som i Java (if, else if, else). Annar sök hur uf-satsen fungerar i JavaScript.
