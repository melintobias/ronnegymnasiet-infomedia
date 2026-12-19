---
titel: Introduktion till Node.js och Docker
kurs: webbserverprogrammering-1
moment: 00-introduktion
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: original
taggar: [nodejs, express, ejs, docker, docker-compose, webbserver, klient-server]
licens: CC-BY-NC-SA-4.0
---

# Introduktion till Node.js och Docker

_Webbserverprogrammering 1 · Moment 0 · Introduktion · Genomgång · [Henrik Bygren](https://github.com/ByHe) och [Tobias Melin](https://github.com/melintobias)_

**Node.js** är en exekveringsmiljö[^exekveringsmiljo] som kör JavaScript utanför webbläsaren, till exempel på en webbserver. Klient-JavaScript körs i besökarens webbläsare. Serverkoden körs i stället på webbservern innan sidan skickas. När webbläsaren tar emot sidan har serverkoden redan skapat färdig HTML. 📖 [Om Node.js](https://nodejs.org/en/about).

Tillsammans med ramverket **Express**, som tar emot anrop och styr adresserna, och mallverktyget **EJS** (_Embedded JavaScript_), som bäddar in variabler och logik i HTML-sidor, bygger vi dynamiska webbapplikationer. 📖 [Express](https://expressjs.com/) och 📖 [EJS](https://ejs.co/).

Genomgången ger en översikt över vad serverprogrammering är och hur det fungerar.

## Installera en webbserver på datorn

Serverskript körs på en webbserver. Med en webbserver på den egna datorn kan du testa koden lokalt innan den publiceras.

### Installera Docker och Docker Compose

Ansluter du till skolans nät med OpenVPN kan skolans interna IP-adresser krocka med Dockers interna nät. Det åtgärdas i steg 4 nedan.

På Linux (Manjaro):

1. Öppna terminalen och installera Docker och Docker Compose:[^systempaket]

   ```sh
   sudo pacman -S docker docker-compose
   ```

2. Starta Docker och låt det starta automatiskt med datorn:

   ```sh
   sudo systemctl enable --now docker
   ```

3. Lägg till ditt användarkonto i gruppen `docker`, så slipper du skriva `sudo`.[^docker-grupp] `$USER` ersätts automatiskt med ditt användarnamn:

   ```sh
   sudo gpasswd -a $USER docker
   newgrp docker
   ```

4. Kontrollera om skolans adresser krockar med Dockers nät; se [Byt Dockers interna nät](../../php/00-introduktion/php-och-docker.md#byt-dockers-interna-nät). Krockar de nät som Compose skapar lägger du till `default-address-pools` i `/etc/docker/daemon.json`. Krockar standardbryggan `docker0` ändrar du i stället `bip`, som avsnittet visar. Behåll filens övriga inställningar:

   ```json
   {
     "default-address-pools": [{ "base": "172.30.0.0/16", "size": 24 }]
   }
   ```

   Starta sedan om Docker:

   ```sh
   sudo systemctl restart docker
   ```

   Redan skapade Compose-nät behåller sina adresser tills du kör `docker compose down` och `docker compose up -d` i projektet.

På Windows och macOS installerar du 📖 [Docker Desktop](https://docs.docker.com/desktop/), där Docker Compose ingår.

### Docker och Docker Compose

- **Docker** kör program i en avskild _container_, oberoende av datorns operativsystem.
- **Docker Compose** startar flera containrar samtidigt och kopplar ihop dem i ett internt nät. Inställningarna står i filen `docker-compose.yml`.

### Webbservermiljön docker-node-mysql-basic

Vår utvecklingsmiljö består av färdiga containrar som samverkar:

- **Node.js med Express och EJS:** webbservern och vår applikationskod.
- **Nodemon:** övervakar `server.js`, `views` och `public` och startar om servern när du sparar en ändring i dem.
- **MariaDB:** databashanteraren, som används i senare moment.
- **phpMyAdmin:** webbgränssnitt för att administrera databasen. Du når det på `localhost:8080`.

Hämta 💻 [docker-node-mysql-basic](https://github.com/ByHe/docker-node-mysql-basic) från GitHub som en zip-fil, till exempel med **Code → Download ZIP**. Packa upp den och byt namn på mappen, till exempel till `webbserver-1`. Öppna mappen i VS Code. I mappen `www` finns:

- **`server.js`:** huvudfilen, där webbservern och adresserna (_routes_) styrs.
- **`views/`:** EJS-mallarna, alltså HTML-sidor med inbäddad serverkod.
- **`public/`:** statiska filer som webbläsaren hämtar direkt, till exempel CSS-filer, bilder och klient-JavaScript.

Portarna och databaslösenorden står i filen `.env` i projektmappen. För lokal utveckling bör du binda portarna till `127.0.0.1`, så att bara din egen dator når webbservern och phpMyAdmin:[^env]

```dotenv
PORT=127.0.0.1:80
PMA_PORT=127.0.0.1:8080
```

### Starta och stoppa webbservern

1. Öppna terminalen i projektmappen och starta webbservern:

   ```sh
   docker compose up -d
   ```

   Första gången laddas containrarna ned och npm-paketen installeras, vilket tar en stund.[^pakethanterare]

2. Skriv `localhost` i webbläsarens adressfält.
3. Stoppa webbservern när du är klar:

   ```sh
   docker compose down
   ```

Mallens README beskriver hur du ser serverns logg och byter port om en port redan används. Fler tips finns i [När Docker krånglar](../../php/00-introduktion/php-och-docker.md#när-docker-krånglar).

### Testa egna sidor med serverskript

I `server.js` bestämmer du vilken EJS-mall som visas när besökaren går till en viss adress (_route_).

1. Skapa filen `www/views/test.ejs` med följande innehåll:

   ```ejs
   <!doctype html>
   <html lang="sv">
     <head>
       <meta charset="utf-8">
       <title>Node.js-test</title>
     </head>
     <body>
       <h1>Node.js-test</h1>
       <h2>Hej Node.js <%= version %></h2>
     </body>
   </html>
   ```

2. Lägg till en route i `www/server.js`, före raden `app.listen`, som lyssnar på `/test`:

   ```js
   app.get('/test', (req, res) => {
     res.render('test', { version: process.version })
   })
   ```

3. Gå till `localhost/test` i webbläsaren. Nodemon har redan startat om servern.
4. Visa sidans källkod. Du ser ingen EJS- eller serverkod, bara den färdiga HTML-koden.

## Grunderna i Node.js, Express och EJS

### Skillnader mellan klient- och serverprogrammering

Vi använder JavaScript både i webbläsaren (klienten) och i Node.js (servern). Syntaxen är densamma, men koden körs och levereras på olika sätt:

- På servern finns ingen webbläsare. Därför finns inte `document.getElementById()` eller `window`.
- Express tar i stället emot en förfrågan (`req`, _request_) och skickar tillbaka ett svar (`res`, _response_).
- I EJS-filer (`.ejs`) skriver du vanlig HTML och bäddar in data med `<%= variabel %>`, som skriver ut värdet, eller `<% kod %>`, som kör JavaScript-logik som villkor och loopar. 📖 [EJS-taggar](https://ejs.co/#docs).

Exempel i `server.js`:

```js
app.get('/summa', (req, res) => {
  res.render('summa')
})
```

Exempel i `views/summa.ejs`:[^summa]

```ejs
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="utf-8">
    <title>Node.js-test</title>
  </head>
  <body>
    <h1>Node.js-test</h1>
    <%
    const tal1 = 5
    const tal2 = 3
    const summa = tal1 + tal2
    %>
    <p><%= tal1 %> + <%= tal2 %> = <%= summa %></p>
  </body>
</html>
```

### Från EJS-mall till HTML

```mermaid
sequenceDiagram
    participant K as Webbläsare (klient)
    participant S as Express med EJS
    K->>S: Begär /summa
    S->>S: Renderar summa.ejs
    S-->>K: Skickar resultatet (bara HTML)
```

1. Webbläsaren (klienten) anropar adressen `localhost/summa` på servern.
2. Express tar emot anropet i sin route och ber EJS rendera mallen `summa.ejs`. Beräkningen 5 + 3 = 8 görs i mallen.
3. EJS byter ut alla `<%= … %>`-taggar mot deras värden och skapar ett rent HTML-dokument med raden `<p>5 + 3 = 8</p>`.
4. HTML-dokumentet skickas tillbaka till webbläsaren. Beräkningen och koden syns aldrig för besökaren.

### Formulär med Express och EJS

I Webbutveckling 1 kopplade vi formulär till klient-JavaScript. Nu skickar vi i stället formulärdata till servern med HTTP-metoden `POST`.

Formuläret i `views/quiz.ejs`:

```html
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="utf-8">
    <title>Matematiktest</title>
  </head>
  <body>
    <h1>Matematiktest</h1>
    <form action="/evaluate" method="post">
      <fieldset>
        <legend>Frågor</legend>
        <label>4 + 5 = <input type="text" name="q1" inputmode="numeric"></label>
        <br>
        <label>3 × 5 = <input type="text" name="q2" inputmode="numeric"></label>
        <br>
        <input type="submit" value="Rätta">
      </fieldset>
    </form>
  </body>
</html>
```

Routerna i `server.js` visar formuläret och tar emot svaren:

```js
app.get('/quiz', (req, res) => {
  res.render('quiz')
})

app.post('/evaluate', (req, res) => {
  res.render('evaluate', {
    svar1: req.body?.q1 ?? '',
    svar2: req.body?.q2 ?? ''
  })
})
```

`req.body` innehåller formulärets fält med namnen `q1` och `q2`. Mallens `server.js` tolkar formulärdata med `express.urlencoded()`. `?.` och `??` ger en tom sträng om värdet saknas, till exempel om någon anropar `/evaluate` utan formuläret.[^body]

Resultatsidan `views/evaluate.ejs`:

```ejs
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="utf-8">
    <title>Matematiktest</title>
  </head>
  <body>
    <h1>Matematiktest</h1>
    <h2>Resultat</h2>
    <%
    let poang = 0
    if (svar1 == 9) {
      poang++
    }
    if (svar2 == 15) {
      poang++
    }
    %>
    <p>Du fick <%= poang %> av 2 möjliga.</p>
  </body>
</html>
```

Gå till `localhost/quiz` och testa. Fördelen med att rätta testet på servern är att användaren inte kan öppna webbläsarens utvecklarverktyg och se de rätta svaren.

## Hur serverskript används

Serverskript används ofta tillsammans med en databashanterare. Skripten hämtar och sparar information och bygger upp personliga webbsidor, till exempel i ett socialt nätverk:

- **Inloggning:** Användaren skickar användarnamn och lösenord med ett formulär (`POST`) till en route på servern. Servern kontrollerar uppgifterna mot databasen, skapar en session med en cookie som minns vem du är och renderar ditt personliga flöde.
- **Statusuppdatering:** Texten skickas till servern, som kopplar inlägget till ditt användar-id från sessionen och sparar det i databasen. Därefter laddas startsidan om med det nya inlägget.
- **Kommentarer:** Kommentaren skickas tillsammans med ett dolt fält (`<input type="hidden">`) eller en URL-parameter som anger vilket inlägg som kommenteras. Då kan databasen koppla ihop kommentaren, inlägget och författaren.

## Exekveringsmiljö

Exekveringsmiljön är den plats där koden körs. När vi skriver JavaScript både i webbläsaren och på servern är det extra viktigt att hålla isär miljöerna.

| Klient-JavaScript (webbläsaren, frontend) | Server-JavaScript (Node.js, backend) |
| --- | --- |
| Avlastar servern eftersom koden körs på användarens dator. | Avlastar klienter med begränsade resurser, till exempel mobiler och Chromebooks. |
| Kan uppdatera sidan utan att ladda om den. | Resultatet är oberoende av användarens webbläsare. |
| Koden syns för alla i webbläsaren. | Koden och databasanslutningarna stannar på servern, vilket ger bättre säkerhet. |

## Backend och frontend

- **Frontend** är utveckling för klientsidan, det användaren ser och använder i webbläsaren: HTML, CSS och klient-JavaScript.
- **Backend** är utveckling på serversidan med Node.js, Express, EJS och databashanterare som MariaDB. Hit hör också servermiljön och säkerheten.

Nästan alla programspråk kan användas för backend. Oftast används ett ramverk med färdiga funktioner för till exempel routning och databaser. Några vanliga kombinationer:

| Språk | Ramverk |
| --- | --- |
| C# | ASP.NET Core |
| Go | Gin |
| Java och Kotlin | Spring Boot |
| JavaScript | Express |
| PHP | Laravel |
| Python | Flask, Django och FastAPI |
| Rust | Actix Web och Axum |

Med ett ovanligt språk blir arbetet svårare, eftersom det ofta saknas färdiga bibliotek. Oavsett språk används SQL för att hämta och ändra data i databasen. Kursen använder JavaScript med Express.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Kod och filer

- 💻 [docker-node-mysql-basic](https://github.com/ByHe/docker-node-mysql-basic): Webbservermiljön med Node.js, Express, EJS, MariaDB och phpMyAdmin som används i kursen.

[^exekveringsmiljo]: Kallas även körtidsmiljö, på engelska _runtime environment_.

[^systempaket]: Frivillig fördjupning: pacman är pakethanteraren i Manjaro och Arch Linux och installerar program för hela systemet. Manjaros grafiska programhanterare Pamac använder samma paketkällor och kan även hämta program från 📖⭐ [AUR](https://wiki.archlinux.org/title/Arch_User_Repository), där användare delar byggskript. Andra system har egna pakethanterare, till exempel apt i Debian och Ubuntu, dnf i Fedora, 🌐⭐ [Homebrew](https://brew.sh/) i macOS och 📖⭐ [WinGet](https://learn.microsoft.com/windows/package-manager/winget/) i Windows. 🌐⭐ [Flatpak](https://flatpak.org/) installerar program som fungerar i de flesta Linuxdistributioner. Se 📖⭐ [pacman i Arch-wikin](https://wiki.archlinux.org/title/Pacman).

[^docker-grupp]: Gruppen `docker` ger samma behörighet som root. Se 📖 [Linux post-installation steps for Docker Engine](https://docs.docker.com/engine/install/linux-postinstall/).

[^env]: `PORT` sätts in i raden `"${PORT:-80}:3000"` i `docker-compose.yml`, som då blir `"127.0.0.1:80:3000"`. Med bara `PORT=80` kan även andra datorer i nätet nå webbservern. Mallen skickar med `.env` för att du ska komma igång snabbt. I riktiga projekt innehåller `.env` hemliga uppgifter och ska stå i `.gitignore`. Se 📖 [Variabler i Compose-filen](https://docs.docker.com/compose/how-tos/environment-variables/variable-interpolation/) och 📖 [Dockers dokumentation om portpublicering](https://docs.docker.com/engine/network/port-publishing/).

[^pakethanterare]: Frivillig fördjupning: npm är inte den enda pakethanteraren för JavaScript. 🌐⭐ [pnpm](https://pnpm.io/motivation) sparar varje paketversion en gång på datorn och delar den mellan projekten, vilket sparar tid och diskutrymme. 🌐⭐ [Yarn](https://yarnpkg.com/) är ett äldre alternativ som många befintliga projekt använder. 🌐⭐ [Bun](https://bun.sh/) och 🌐⭐ [Deno](https://deno.com/) är egna JavaScript-körmiljöer med inbyggd pakethanterare. Alla läser `package.json` men har egna kommandon och låsfiler, till exempel `pnpm-lock.yaml` i stället för `package-lock.json`. Kursen använder npm eftersom det följer med Node.js.

[^summa]: Tidigare hette mallen `index.ejs` och ersatte mallens startsida. I koden var `tal2` 10, medan förklaringen räknade med 5 + 3.

[^body]: Mallen använder Express 4. I Express 5 är `req.body` `undefined` när anropet saknar data, och då behövs `?.`. Se 📖 [Migrating to Express 5](https://expressjs.com/en/guide/migrating-5.html).
