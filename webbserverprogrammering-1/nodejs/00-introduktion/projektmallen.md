Guide för installation, mappstruktur och arbetsflöde med kursens Docker-mall.

## 1. Hämta och packa upp projektmallen

Istället för att konfigurera Node.js, Express och MariaDB manuellt använder vi en färdig Docker-mall för varje moment eller projekt i kursen.

1.  Gå till projektmallens sida på GitHub: [**<u>https://github.com/ByHe/docker-node-mysql-basic</u>**](https://github.com/ByHe/docker-node-mysql-basic)

2.  Klicka på den gröna knappen **\<\> Code** och välj **Download ZIP**.

3.  Packa upp ZIP-filen på lämpligt ställe på din dator (t.ex. i din kursmapp för Webbserverprogrammering 1).

4.  **Byt namn på den uppackade mappen** till det moment eller projekt du arbetar med, exempelvis moment-0, moment-1 eller slutprojekt.

5.  Öppna den omdöpta mappen i **VS Code** (*File → Open Folder...*).

## 2. Rekommenderade tillägg i VS Code

För att få syntaxfärgning, autokomplettering och snygg kodformatering i dina .ejs-filer bör du installera tillägget **EJS Beautify**:

1.  Öppna fliken **Extensions** i VS Code (kortkommando Ctrl + Shift + X).

2.  Sök efter **EJS Beautify** och klicka på **Install**.

3.  Lägg till följande längst ner, före avslutande klammer "}", i settings.json (user). Tryck Ctrl+shift+P och skriv in settings.json (user)

<table style="width:93%;">
<colgroup>
<col style="width: 93%" />
</colgroup>
<tbody>
<tr>
<td><p>"emmet.includeLanguages": {</p>
<p>"ejs": "html"</p>
<p>},</p>
<p>"[html]": {</p>
<p>"editor.defaultFormatter": "j69.ejs-beautify"</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

\
-

## 3. Mappstrukturen i projektmallen

När du öppnar projektet i VS Code ser du följande filer och mappar:

<table style="width:98%;">
<colgroup>
<col style="width: 98%" />
</colgroup>
<tbody>
<tr>
<td><blockquote>
<p>projektmapp/<br />
├── docker-compose.yml # Definierar webbservern, databasen och phpMyAdmin<br />
├── .env # Standardinställningar för portar och databaslösenord<br />
├── .gitignore # Ignorerar node_modules och lokala databasfiler i Git<br />
├── README.md # Snabbguide och felsökning<br />
├── db/ # Här sparas MariaDB-databasens filer lokalt<br />
└── www/ # Själva webbapplikationen (monteras in i webbservern)<br />
├── package.json # Projektets paket och inställningar ("type": "module")<br />
├── nodemon.json # Övervakar filändringar och startar om servern<br />
| # automatiskt<br />
├── server.js # Webbserverns huvudfil och rutter (routes)<br />
├── public/ # Statiska filer som webbläsaren hämtar direkt<br />
│ ├── css/style.css<br />
│ └── js/main.js<br />
└── views/ # EJS-mallar (HTML med inbäddad serverkod)<br />
└── index.ejs # Startsidan</p>
</blockquote></td>
</tr>
</tbody>
</table>

**Filer och mappar som du kommer arbeta med i första hand.**

| **Mapp / Fil** | **Användningsområde** |
|----|----|
| www/server.js | Här tar du emot anrop (routes som app.get och app.post), bearbetar data och bestämmer vilken EJS-sida som ska visas. |
| www/views/ | Här lägger du alla dina .ejs-mallar. Startsidan index.ejs ligger redan här och kan användas direkt. |
| www/public/ | Allt i denna mapp nås direkt från webbläsaren. Lägg dina CSS-filer i public/css/ och klient-JS i public/js/. |
| db/ | Databasens filer lagras här lokalt på din dator. Det gör att din databas följer med när du packar ihop hela projektmappen vid inlämning! |

\
-

## 4. Starta, stoppa och felsöka webbservern

Öppna den inbyggda terminalen i VS Code (Ctrl + Ö eller *Terminal → New Terminal*) och kontrollera att du står i projektets rotmapp (där docker-compose.yml ligger).

| **Åtgärd** | **Kommando i terminalen** |
|----|----|
| Starta webbserver, databas och phpMyAdmin i bakgrunden | docker compose up -d |
| Stoppa och stäng ner containrarna | docker compose down |
| Visa serverloggar och felmeddelanden i realtid | docker compose logs -f node-server |

### \
Adresser i webbläsaren

- **Din webbplats:** http://localhost

- **phpMyAdmin (databashantering):** http://localhost:8080 (Användarnamn: root, Lösenord: 12345, Server: mariadb)

## 5. Viktigt när du byter mellan olika moment/projekt

Projektmallen använder fasta kontainernamn (node-server, mariadb och pma) och port 80. Det innebär att du kör **ett projekt i taget** och slipper att datorn fylls med gamla Docker-containrar:

1.  Stäng först ner ditt pågående projekt genom att köra docker compose down i dess terminal.

2.  Ladda ner en ny ZIP-fil från GitHub, packa upp och döp mappen till nästa moment (t.ex. moment-2).

3.  Öppna den nya mappen i VS Code och kör docker compose up -d. Containrarna pekar nu automatiskt om till den nya mappen!

## 6. Inlämning av uppgifter

Eftersom både din kod (www/) och din databas (db/) sparas inuti projektmappen kan du enkelt lämna in eller redovisa hela ditt arbete:

1.  Stoppa servern med docker compose down så att inga databasfiler är låsta.

2.  Ta bort mappen www/node_modules om du vill göra filen mycket mindre (den återskapas automatiskt nästa gång man kör docker compose up -d).

3.  Packa hela projektmappen som en **ZIP-fil** och lämna in.
