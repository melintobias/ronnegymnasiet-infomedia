# EGY Talk – projektmall

Startkod för [moment 6 i Webbutveckling 2](../../projektbeskrivning.md). Mallen bygger på 💻 [Henrik Bygrens EGY Talk-mall](https://github.com/ByHe/egytalk-sveltekit-v5-mall/tree/979626773e0d79406996829d9e8544c17a71bb8b) och använder Svelte 5 och SvelteKit 3.

## Starta utvecklingsmiljön

1. Installera Docker med Compose.
2. Kör `docker compose up -d` i katalogen där `docker-compose.yml` ligger. Node-tjänsten installerar de låsta beroendena i en egen volym. Öppna <http://localhost> när tjänsterna är igång.
3. Exportera databasen `egytalk` som du skapade i [moment 5 i Webbserverprogrammering 1](../../../../webbserverprogrammering-1/php/05-databashantering/uppgifter.md). Det momentet ska vara gjort före detta moment. Öppna phpMyAdmin på <http://localhost:8080> och logga in med utvecklingsanvändaren `egytalk`. Välj databasen `egytalk` innan du importerar exporten. Lösenordet är `MYSQL_PASSWORD` i Compose-filen och matchar `www/model/DbEgyTalk.php`.

MariaDB skapar databasen och användaren första gången den startar med en tom `db`-katalog. Har du redan startat en äldre version av mallen, behåll dina data. Logga in som lokal databasadministratör i phpMyAdmin och skapa vid behov databasen och användaren `egytalk` med samma inställningar som i mallen. Ge användaren behörighet till den databasen. Portarna och de förinställda lösenorden är avsedda för lokal utveckling. 📖 [MariaDB:s dokumentation om initiering](https://mariadb.com/docs/server/server-management/automated-mariadb-deployment-and-administration/docker-and-mariadb/mariadb-server-docker-official-image-environment-variables).

Kör `docker compose logs -f node` i mallens rotkatalog om du behöver se loggen för SvelteKit. `docker compose exec node npm run build` bygger frontend i containern. `docker compose down` stoppar tjänsterna. För att bygga utan Docker, använd Node.js 22.17 eller senare och kör `npm ci --ignore-scripts` följt av `npm run build` i `sveltekit`. 📖 [SvelteKits migrationsguide](https://svelte.dev/docs/kit/migrating-to-sveltekit-3#Updated-dependencies).

## Filer att arbeta i

- `sveltekit/src/routes/` innehåller sidorna och `sveltekit/src/lib/components/` innehåller komponenterna.
- `www/public/api/` innehåller PHP-endpoints och `www/model/DbEgyTalk.php` hanterar databasåtkomsten.
- Kommentarerna i koden markerar de delar du fyller i som elev. I några komponenter kan du aktivera de förberedda CSS-reglerna när tillhörande HTML har lagts till.
- För att behålla inloggningen mellan sidor fyller du i `getUserFromUid()` i databasmodellen. API:t använder metoden när det redan finns ett användar-ID i sessionen.

## Ändringar från originalet

- Tillgängligheten är förbättrad: sidans språk är angivet som svenska, varje sida har en egen titel, sökfältet har ett namn för skärmläsare, meddelanderutan i `Signup.svelte` går att stänga med tangentbordet och knapparna har tillräcklig kontrast.
- Sessionskakan är skyddad i `config/php/php.ini`: JavaScript kan inte läsa den (`httponly`), den skickas inte med `POST`-anrop från andra webbplatser (`samesite`) och servern godtar bara sessions-id:n som den själv har skapat (`use_strict_mode`). Avsnittsrubrikerna i filen är inte längre indragna, eftersom PHP då slutade läsa filen vid den första indragna rubriken.
- `www/model/DbEgyTalk.php` sparar text från användare som den är. Svelte kodar texten när den visas. Om den även kodas före lagring syns tecken som `&#60;` på sidan.
- Typsnittet Saker Sans saknade känd licens. Det är ersatt av 🌐 [Amatic SC](https://fonts.google.com/specimen/Amatic+SC), som har den öppna licensen SIL Open Font License. Licensen finns i `sveltekit/static/fonts/OFL.txt`. Rubrikerna är större, eftersom Amatic SC är ett smalare typsnitt.
