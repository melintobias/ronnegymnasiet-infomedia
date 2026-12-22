---
titel: Hantera projektmallen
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
taggar: [nodejs, express, ejs, mariadb, docker, vs-code]
licens: CC-BY-NC-SA-4.0
---

# Hantera projektmallen

Guiden beskriver installation, mappstruktur och arbetsflöde med kursens Docker-mall 💻 [docker-node-mysql-basic](https://github.com/ByHe/docker-node-mysql-basic) för Node.js, Express, EJS och MariaDB.

## Hämta och packa upp projektmallen

I stället för att konfigurera Node.js, Express och MariaDB för hand använder vi en färdig Docker-mall för varje moment eller projekt i kursen.

1. Gå till projektmallens sida på GitHub: 💻 [github.com/ByHe/docker-node-mysql-basic](https://github.com/ByHe/docker-node-mysql-basic).
2. Klicka på den gröna knappen **Code** och välj **Download ZIP**.
3. Packa upp zip-filen på lämpligt ställe på datorn, till exempel i din kursmapp för Webbserverprogrammering 1.
4. Byt namn på den uppackade mappen till momentet eller projektet du arbetar med, till exempel `moment-0`, `moment-1` eller `slutprojekt`.
5. Öppna mappen i VS Code med **File → Open Folder…**.

## Rekommenderade tillägg i VS Code

Installera tillägget **EJS Beautify** för att formatera dina `.ejs`-filer. Inställningen `emmet.includeLanguages` nedan gör dessutom att VS Code:s Emmet-förkortningar för HTML fungerar i `.ejs`-filerna:

1. Öppna fliken **Extensions** i VS Code med <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>X</kbd>.
2. Sök efter **EJS Beautify** och klicka på **Install**.
3. Tryck <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>P</kbd> och välj **Preferences: Open User Settings (JSON)**. Lägg till följande sist i filen `settings.json`, före den avslutande klammerparentesen `}`:[^komma]

   ```jsonc
     "emmet.includeLanguages": {
       "ejs": "html"
     },
     "[html]": {
       "editor.defaultFormatter": "j69.ejs-beautify"
     }
   }
   ```

🌐 [EJS Beautify](https://marketplace.visualstudio.com/items?itemName=j69.ejs-beautify) och 📖 [VS Code om användarinställningar](https://code.visualstudio.com/docs/configure/settings).

## Mappstrukturen i projektmallen

När du öppnar projektet i VS Code ser du följande filer och mappar:

```text
projektmapp/
├── docker-compose.yml   # Definierar webbservern, databasen och phpMyAdmin
├── .env                 # Standardinställningar för portar och databaslösenord
├── .gitignore           # Ignorerar node_modules och lokala databasfiler i Git
├── README.md            # Snabbguide och felsökning
├── db/                  # Här sparas MariaDB-databasens filer lokalt
└── www/                 # Själva webbapplikationen, som monteras in i webbservern
    ├── package.json     # Projektets paket och inställningar ("type": "module")
    ├── nodemon.json     # Övervakar filändringar och startar om servern automatiskt
    ├── server.js        # Webbserverns huvudfil och routes
    ├── public/          # Statiska filer som webbläsaren hämtar direkt
    │   ├── css/style.css
    │   └── js/main.js
    └── views/           # EJS-mallar (HTML med inbäddad serverkod)
        └── index.ejs    # Startsidan
```

Du arbetar i första hand med följande filer och mappar:

| Mapp eller fil | Användning |
| --- | --- |
| `www/server.js` | Här tar du emot anrop med routes som `app.get()` och `app.post()`, bearbetar data och bestämmer vilken EJS-sida som visas. |
| `www/views/` | Här lägger du alla `.ejs`-mallar. Startsidan `index.ejs` ligger redan här och kan användas direkt. |
| `www/public/` | Allt i mappen nås direkt från webbläsaren. Lägg CSS-filer i `public/css/` och klient-JavaScript i `public/js/`. |
| `db/` | Databasens filer lagras här, på din dator. Därför följer databasen med när du packar ihop projektmappen vid inlämning. |

## Starta, stoppa och felsök webbservern

Öppna terminalen i VS Code med <kbd>Ctrl</kbd>+<kbd>Ö</kbd> eller **Terminal → New Terminal**.[^terminal] Kontrollera att du står i projektets rotmapp, där `docker-compose.yml` ligger.

| Åtgärd | Kommando |
| --- | --- |
| Starta webbservern, databasen och phpMyAdmin i bakgrunden | `docker compose up -d` |
| Stoppa och ta bort containrarna | `docker compose down` |
| Visa serverns logg och felmeddelanden i realtid | `docker compose logs -f node-server` |

Adresser i webbläsaren:

- Din webbplats: `http://localhost`
- phpMyAdmin: `http://localhost:8080`. Logga in med användaren `root`, lösenordet `12345` och servern `mariadb`.

Se [Webbservermiljön docker-node-mysql-basic](nodejs-och-docker.md#webbservermiljön-docker-node-mysql-basic) för hur du binder portarna till `127.0.0.1`.

## Byt mellan moment och projekt

Projektmallen använder fasta containernamn (`node-server`, `mariadb` och `pma`) och port 80. Därför kör du ett projekt i taget, och datorn fylls inte med gamla Docker-containrar:

1. Stäng först det pågående projektet med `docker compose down` i dess terminal.
2. Ladda ned en ny zip-fil från GitHub, packa upp den och döp mappen efter nästa moment, till exempel `moment-2`.
3. Öppna den nya mappen i VS Code och kör `docker compose up -d`. Containrarna använder nu den nya mappen.

Bind portarna till `127.0.0.1` i `.env` innan du startar en ny mall första gången; se [Webbservermiljön docker-node-mysql-basic](nodejs-och-docker.md#webbservermiljön-docker-node-mysql-basic).

[Moment 3](../03-mallar-och-sessioner/README.md)–[6](../06-nodejs-och-mariadb/README.md) bygger på varandra. Använd 💻 [nodejs-moment_3-mall](https://github.com/ByHe/nodejs-moment_3-mall) i [moment 3](../03-mallar-och-sessioner/README.md) och fortsätt i samma projektmapp i [moment 4](../04-sakerhet/README.md), [5](../05-databashantering/README.md) och [6](../06-nodejs-och-mariadb/README.md). Då har du kvar inloggningen och klotterplanket när du börjar med säkerhet. Senare finns även bcrypt, databaserna och databasanvändarna kvar.

## Lämna in uppgifter

Både koden i `www/` och databasen i `db/` sparas i projektmappen. Därför kan du lämna in eller redovisa hela arbetet:

1. Stoppa servern med `docker compose down`, så att inga databasfiler är låsta.
2. Ta bort mappen `www/node_modules` om du vill göra filen mycket mindre. Den återskapas automatiskt nästa gång du kör `docker compose up -d`.
3. Packa hela projektmappen som en zip-fil och lämna in den.

Slutprojektet lämnar du in på ett annat sätt; se [Inlämning och redovisning](../07-slutprojekt/slutprojekt.md#inlämning-och-redovisning).

[^komma]: Raden före det du klistrar in måste sluta med ett kommatecken. Annars blir filen ogiltig.

[^terminal]: <kbd>Ctrl</kbd>+<kbd>Ö</kbd> gäller svensk tangentbordslayout. Med engelsk layout är kortkommandot <kbd>Ctrl</kbd>+<kbd>`</kbd>.
