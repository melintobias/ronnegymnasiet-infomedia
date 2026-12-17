---
titel: Uppgifter i formulär och Express
kurs: webbserverprogrammering-1
moment: 01-formular-och-express
typ: uppgift
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [nodejs, express, ejs, formulär, get, post, quiz]
---

# Uppgifter i formulär och Express

_Webbserverprogrammering 1 · Moment 1 · Formulär och Express · Uppgift · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Läs [Formulär och Express](formular-och-express.md) innan du börjar. Uppgifter märkta **C-nivå** eller **A-nivå** ger möjlighet att visa kunnande på motsvarande betygsnivå.

## Teoriuppgifter

Lämna in svaren digitalt enligt lärarens instruktioner.

1. Vad är ett formulär?
2. Med vilka metoder kan man skicka data från ett formulär?
3. Vilken uppgift har **Express** respektive **EJS** i vår webbservermiljö?
4. Visa hur du deklarerar en variabel med värdet 12.5 i JavaScript, både som konstant och som variabel som kan ändras.
5. Hur tar en route i Express emot data från ett formulär som skickas med metoden `POST`?
6. Hur anger du till vilken route (URL) ett formulärs data ska skickas?
7. Ge exempel på hur du kan skicka värdena "Henrik" och 12.6 till routen `/info` med en länk.
8. Med vilket objekt i `req` tar Express emot data från en länk (`GET`)?

## Praktiska uppgifter

Utgå från projektmallen 💻 [docker-node-mysql-basic](https://github.com/ByHe/docker-node-mysql-basic). Redovisa uppgifterna för din lärare när du är klar.

### Uppgift 1 · Räkna om dollar till kronor

Skapa ett formulär i en EJS-vy där användaren kan skriva in ett belopp i dollar. Ge inmatningsfältet namnet `currency`.

När användaren klickar på skicka-knappen ska formuläret anropa en `POST`-route (`/valuta`) i `www/server.js`. Routen räknar ut vad beloppet motsvarar i kronor och skickar resultatet till en ny EJS-vy, `www/views/valuta.ejs`.

`www/server.js` (utdrag):

```js
app.post('/valuta', (req, res) => {
  const dollar = Number(req.body.currency);
  const sek = dollar * 9.7;
  res.render('valuta', { dollar, sek });
});
```

`www/views/valuta.ejs`:

```ejs
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="utf-8">
    <title>Valuta</title>
  </head>
  <body>
    <h1>Valutan i kronor</h1>
    <p><%= dollar %> $ = <%= sek %> kr</p>
  </body>
</html>
```

### Uppgift 2a · Namn och ålder

Gör ett formulär i en EJS-vy där användaren kan skriva in namn och ålder.

### Uppgift 2b · År kvar till pension

Låt formuläret i uppgift 2a anropa en `POST`-route i `server.js`. Routen ska räkna ut hur många år det är kvar till pension och skriva ut namnet och antalet år via en EJS-vy. Anta att man går i pension vid 67 års ålder.

### Uppgift 3 · Addera två tal

Utgå från formuläret nedan.

```html
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="utf-8">
    <title>Matematiktest</title>
  </head>
  <body>
    <h1>Matematiktest</h1>
    <form action="/calculate" method="post">
      <fieldset>
        <legend>Kalkylator</legend>
        <input type="number" name="n1" aria-label="Första talet"> +
        <input type="number" name="n2" aria-label="Andra talet"><br>
        <input type="submit" value="Beräkna">
      </fieldset>
    </form>
  </body>
</html>
```

Skapa routen `POST /calculate` i `server.js` och en EJS-vy. Routen ska räkna ut summan av de två talen och vyn ska skriva ut den.[^aria-label]

Värdena i `req.body` är strängar. Omvandla dem med `Number()` innan du adderar dem, annars slås strängarna ihop.

### Uppgift 4 · Skicka uppgifter via en länk

Skapa en sida med en länk som skickar ditt namn och födelseår till en `GET`-route i `server.js`. Servern ska räkna ut din ålder och rendera en EJS-vy som skriver ut ditt namn och din ålder.[^alder]

### Uppgift 5 · Quiz

Gör ett eget quiz med minst fyra frågor. Utgå från [quizexemplet i genomgången](formular-och-express.md#exempel-med-ett-quiz).

### Uppgift 6 · Olika beröm beroende på poäng

**C-nivå.** Lägg till två frågor i quizet från uppgift 5. Låt quizet ge olika beröm beroende på antalet poäng, till exempel:

| Poäng | Beröm |
| --- | --- |
| 0–2 | Läs på mer och försök igen. |
| 3–4 | Godkänd. |
| 5–6 | Bra, du behärskar det mesta. |

Genomgången beskriver inte `if`-satsen, men den fungerar som i Java med `if`, `else if` och `else`. Se 📖 [if...else på MDN](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/if...else).

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

[^aria-label]: Fälten saknade etiketter i originalet. `aria-label` ger varje fält ett namn som skärmläsare läser upp, utan att formulärets utseende ändras. Se 📖 [`aria-label` på MDN](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-label).

[^alder]: Med bara födelseåret kan servern räkna ut hur gammal du fyller i år, men inte om du redan har fyllt år. Aktuellt år får du med `new Date().getFullYear()`.
