---
titel: Uppgifter i introduktionen med Node.js
kurs: webbserverprogrammering-1
moment: 00-introduktion
typ: uppgift
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: original
taggar: [nodejs, express, ejs, docker, include, git]
licens: CC-BY-NC-SA-4.0
---

# Uppgifter i introduktionen med Node.js

_Webbserverprogrammering 1 · Moment 0 · Introduktion · Uppgift · [Henrik Bygren](https://github.com/ByHe) och [Tobias Melin](https://github.com/melintobias)_

Uppgifterna redovisas. Lämna in enligt lärarens instruktioner. Läs [Introduktion till Node.js och Docker](nodejs-och-docker.md) innan du börjar.

## Teoriuppgifter

1. Varför behöver du en webbserver med Node.js och Express när du arbetar med serverskript?
2. Förklara hela processen när en webbläsare anropar en route i Express som renderar en EJS-sida.
3. Varför måste du öppna dina sidor via `localhost` eller `127.0.0.1` i stället för att öppna `.ejs`-filerna direkt från datorns filhanterare?
4. Kan en EJS-mall sparas var som helst på datorn? Om inte, var i projektet ska den sparas och varför?
5. Varför har mallfilerna ändelsen `.ejs` i stället för `.html`?
6. Nämn några viktiga skillnader mellan klient-JavaScript i webbläsaren och server-JavaScript i Node.js.
7. Varför är det viktigt att förstå begreppet _exekveringsmiljö_ vid webbutveckling?
8. Redogör kortfattat för begreppen frontend och backend.
9. Ge exempel på två serverskriptspråk eller ramverk för backend.
10. Ge exempel på ett klientskriptspråk för frontend.

## Praktiska uppgifter

### Uppgift 0: Installation

Installera VS Code eller en annan utvecklingsmiljö samt Docker och Docker Compose. Klona eller ladda ned startmallen 💻 [docker-node-mysql-basic](https://github.com/ByHe/docker-node-mysql-basic) och bind portarna till `127.0.0.1` i `.env`; se [Webbservermiljön docker-node-mysql-basic](nodejs-och-docker.md#webbservermiljön-docker-node-mysql-basic). Starta sedan miljön med `docker compose up -d`. Se även [Installera Docker och Docker Compose](nodejs-och-docker.md#installera-docker-och-docker-compose).

### Uppgift 1: Utöka matematiktestet

Utvidga [matematiktestet](nodejs-och-docker.md#formulär-med-express-och-ejs) i genomgången, alltså `quiz.ejs`, `server.js` och `evaluate.ejs`, så att det har fem frågor.

### Uppgift 2: Personligt resultat

Lägg till ett textfält i formuläret där deltagaren skriver in sitt namn. När testet är rättat ska både namnet och resultatet skrivas ut på resultatsidan.[^escape]

### Uppgift 3: Återanvänd siddelar med EJS `include()`

I EJS kan du länka in återkommande delar av en webbsida med funktionen `include()`. På en webbplats är innehållet i `header`, `footer` och `nav` ofta detsamma på alla sidor. I stället för att kopiera samma HTML-kod till varje sida lägger du delarna i separata mallar. 💻 [EJS om include](https://github.com/mde/ejs#includes).

1. Skapa mappen `templates` i `www/views/`.
2. Välj en webbsida, till exempel startsidan eller matematiktestet.
3. Klipp ut elementen `header`, `footer` och `nav` och spara dem i varsin fil i `www/views/templates/`: `header.ejs`, `footer.ejs` och `nav.ejs`. Ligger `nav` inuti `header` behöver du ingen `nav.ejs`.
4. Skriv följande där du klippte ut `header` i sidans mall:

   ```ejs
   <%- include('templates/header') %>
   ```

5. Gör likadant med `footer` och `nav`. Kontrollera i webbläsaren att sidan ser likadan ut som tidigare.

### Uppgift 4: Git, GitHub och produktionsflöde (TE)

1. Skapa ett repo på GitHub, till exempel med namnet `wsp-m0`.
2. Skapa ett lokalt Git-repo i VS Code för ditt Docker-projekt, baserat på 💻 [docker-node-mysql-basic](https://github.com/ByHe/docker-node-mysql-basic), och koppla det till `wsp-m0`.
3. Håll lösenorden utanför Git. Mallen skickar med filen `.env` för att vara lätt att starta, men i ett riktigt projekt innehåller den hemliga lösenord.[^env-git]
   - Skapa en exempelfil som visar vilka värden som behövs: `cp .env .env.example`. Byt ut lösenorden i exempelfilen mot `byt-mig`.
   - Lägg till raden `.env` i `.gitignore`.
   - Kör `git rm --cached --ignore-unmatch .env`, så att Git slutar spåra filen om den redan är med. Den ligger kvar på din dator.
   - Ta bort de tre raderna från och med `env_file:` under `node-server` i `docker-compose.yml`. De skickar hela `.env`, även databasens root-lösenord, till webbapplikationen. Behöver din kod ett värde ur `.env` lägger du till just det under `environment`, till exempel `- DB_PASSWORD=${DB_PASSWORD}`.[^env-file]
   - Gör en commit och pusha. Kontrollera på GitHub att `.env` inte finns med.
4. Klona projektet till din webbserver.[^webbserver] Stäm av publiceringen med läraren och använd skolans anvisningar för vilka portar som får nås.
   - Skapa `.env` på servern med `cp .env.example .env` och öppna den med `nano .env`. Ange egna lösenord. Skriv `PORT=80`, eller den port som skolan anvisar, så att webbplatsen kan nås från andra datorer. Skriv `PMA_PORT=127.0.0.1:8080`, så att phpMyAdmin inte kan nås från andra datorer.
   - Starta Docker-miljön med `docker compose up -d`, vilket kan ta en stund första gången. Kontrollera att du når webbplatsen på servern från webbläsaren.
   - Om projektet använder en databas, ge applikationen ett eget databaskonto. Använd påhittade uppgifter så länge webbplatsen använder HTTP.

   Hur du stänger av felvisningen och anpassar miljön för produktion går vi igenom i [Driftsätt webbplatsen](../07-slutprojekt/projektarbete.md#driftsätt-webbplatsen) i moment 7.
5. Skapa en utvecklingsgren med namnet `dev`:

   ```sh
   git switch -c dev
   ```

   All vidareutveckling sker nu i grenen `dev`. Ladda upp grenen till GitHub med `git push -u origin dev`.

6. När du vill uppdatera den publika webbplatsen:
   - Spara ändringarna på `dev`. Lägg till de filer du har ändrat med `git add` och gör en commit med `git commit`.
   - Byt tillbaka till `main` med `git switch main` och slå samman med `dev` med `git merge dev`.
   - Ladda upp ändringarna till GitHub med `git push`.
   - Hämta den nya versionen till webbservern med `git pull` och kontrollera i webbläsaren att ändringarna syns.
   - Gå tillbaka till `dev` på din dator med `git switch dev` innan du fortsätter arbeta.

Läs om hur Git fungerar i [Git med GitHub](../../../extra/git/git-med-github.md).

[^env-git]: Att filen tas bort från Git tar inte bort den ur tidigare commits. Har ett riktigt lösenord hamnat på GitHub måste du byta det. Se 📖 [git rm](https://git-scm.com/docs/git-rm).

[^env-file]: Se 📖 [Set environment variables](https://docs.docker.com/compose/how-tos/environment-variables/set-environment-variables/) i Dockers dokumentation.

[^webbserver]: Hur du ansluter till din webbserver beskrivs i [Anslut till webbservern med ssh](../../php/00-introduktion/webbserver-konfiguration.md#anslut-till-webbservern-med-ssh).

[^escape]: `<%= namn %>` HTML-kodar namnet, så att HTML eller JavaScript som någon skriver i fältet visas som text i stället för att köras. `<%- %>` skriver ut värdet utan HTML-kodning och ska bara användas för innehåll du litar på, som mallar med `include()`. Se 📖 [EJS-taggar](https://ejs.co/#docs).
