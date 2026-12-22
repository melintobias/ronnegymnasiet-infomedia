# egytalk-template – startmall

Startmall till [Slutprojekt](../../slutprojekt.md) i moment 7. Mallen bygger på 💻 [Henrik Bygrens egytalk-template](https://github.com/ByHe/egytalk-template/tree/10de52b389bfdd8f04d74c2b396d191f74b29a15).

EGY Talk är ett litet socialt nätverk. Mallen har layout, registreringsformulär och en del av databaskoden. Resten skriver du själv där det står `// Egen kod!`.

## Kör mallen

1. Hämta 💻 [docker-lemp-v-2.x](https://github.com/ByHe/docker-lemp-v-2.x); se [Introduktion till PHP och Docker](../../../00-introduktion/php-och-docker.md).
2. Kopiera mapparna `inc`, `model` och `public` i `www` här till `www` i docker-lemp-v-2.x. Ersätt den befintliga `www/public/index.php`.
3. Kopiera `.env-rename` till `.env` i docker-lemp-v-2.x och skriv `PORT=127.0.0.1:80` i den, så att bara din egen dator når webbplatsen; se [Ställ in port och lösenord](../../../00-introduktion/php-och-docker.md#ställ-in-port-och-lösenord).
4. Stoppa andra projekt som bygger på docker-lemp-v-2.x med `docker compose down` i deras mappar. Containrarna har fasta namn, så bara ett projekt kan köras åt gången. Starta sedan miljön med `docker compose up -d`. Första starten kan ta några minuter.
5. Öppna phpMyAdmin på <http://localhost/pma/>. Skapa databasen `egytalk` med tabellerna `user`, `post` och `comment` enligt [uppgifterna i moment 5](../../../05-databashantering/uppgifter.md). Skapa en användare `egytalk` med lösenordet `12345` och rättigheter till databasen, eller ändra uppgifterna i `www/inc/db.inc.php`, `www/model/dbFunctions.php` och `www/model/DbEgyTalk.php`.
6. Öppna webbplatsen på <http://localhost>.

Webbroten är `www/public`. Mapparna `inc` och `model` ligger utanför webbroten, så att ingen kan anropa dem direkt i webbläsaren.

## Filer

- `www/public/index.php` är startsidan. Den visar registreringsformuläret för den som inte är inloggad. Inloggningssidan, till exempel `login.php`, skapar du själv och länkar till från knappen **Logga in**. Anropa `auth()` i `www/public/controller/ctrlFunctions.php` på sidan. Filen `login.php` från [moment 6](../../../06-php-och-mysql/README.md) fungerar inte oförändrad, eftersom mallen läser `$_SESSION['firstname']` och `$_SESSION['surname']` i stället för `$_SESSION['name']`.
- `www/public/flow/index.php` ska visa flödet för den som är inloggad.
- `www/public/controller/ctrlFunctions.php` har funktioner för inloggning, inlägg och utloggning.
- `www/inc/` har sidhuvud, meny, sidfot, registreringsformulär och en databasanslutning.
- `www/inc/session.php` startar sessionen med skydd för sessionscookien. Läs in den överst på varje sida som använder sessionen.
- `www/model/dbFunctions.php` hämtar data med funktioner.
- `www/model/DbEgyTalk.php` gör samma sak med en klass. Välj det ena eller det andra sättet. Metoden som kontrollerar inloggningen heter `getUser()` här och `auth()` i [moment 6](../../../06-php-och-mysql/README.md). Tänk på det om du återanvänder `api/auth.php`, och spara även `firstname` och `surname` i sessionen.
- `www/public/css/` och `www/public/images/` ger sidan dess utseende. `style.css` är kompilerad från `style.scss`.

## Ändringar från originalet

- Typsnittet Saker Sans saknade känd licens. Det är ersatt av 🌐 [Amatic SC](https://fonts.google.com/specimen/Amatic+SC), som har den öppna licensen SIL Open Font License. Licensen finns i `www/public/css/fonts/OFL.txt`. Rubrikerna är större, eftersom Amatic SC är ett smalare typsnitt.
- Tidigare innehöll mallen en egen Docker-miljö med nginx, PHP, MariaDB och phpMyAdmin. Den är ersatt av docker-lemp-v-2.x, som används i hela kursen.
- Databasanslutningen använder `utf8mb4`, som klarar alla Unicode-tecken.[^utf8mb4]
- Sidhuvud och sidfot visar namnet från `$_SESSION['firstname']` och `$_SESSION['surname']`. Tidigare läste de `$_SESSION['name']`, som aldrig sattes.
- Länken till inställningarna går till `/preferences`. Tidigare var den felstavad.
- Inloggningen byter sessions-id med `session_regenerate_id(true)`, som skyddar mot sessionsfixering.[^fixation]
- Sessionscookien får `HttpOnly` och `SameSite`. Tidigare startades sessionen utan inställningar.
- Inmatning saneras inte längre när den sparas. Koda i stället texten med `htmlspecialchars()` när du skriver ut den.[^escape]
- Inläggen hämtas med `JOIN ... ON` och sorteras med det senaste först. Tidigare användes `NATURAL JOIN` och äldst först.
- Vid registrering och inloggning avvisar mallen lösenord som är längre än 72 byte. Se [moment 6](../../../06-php-och-mysql/php-och-mysql.md).
- Databaslösenordet läses från miljövariabeln `DB_PASSWORD` när den finns, och är annars `12345`. Då behöver produktionens lösenord inte stå i koden; se [Driftsätt webbplatsen](../../projektarbete.md#driftsätt-webbplatsen).
- Klockslaget för ett nytt inlägg sätts av databasen med `NOW()`. Tidigare angav koden timmen med `h`, alltså 1–12 utan fm/em.

[^utf8mb4]: MariaDB:s `utf8` är ett alias för `utf8mb3`, som bara klarar tecken på högst tre byte och därför inte till exempel emojier. Se 📖 [Unicode](https://mariadb.com/docs/server/reference/data-types/string-data-types/character-sets/unicode) i MariaDB:s dokumentation.

[^fixation]: Se 📖 [Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html#renew-the-session-id-after-any-privilege-level-change) från OWASP.

[^escape]: Sanering vid inmatning förstör texten. Till exempel blir `<` till `&lt;` i databasen. Saneringen skyddar ändå inte i alla sammanhang. Se 📖 [Cross Site Scripting Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html) från OWASP.
