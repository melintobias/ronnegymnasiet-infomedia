# EGY Talk – projektmall

Startkod för [moment 7 i Webbutveckling 2](../../projektbeskrivning.md). Mallen bygger på [Henrik Bygrens EGY Talk-mall](https://github.com/ByHe/egytalk-sveltekit-v5-mall/tree/979626773e0d79406996829d9e8544c17a71bb8b) och använder Svelte 5 och SvelteKit 3.

## Starta utvecklingsmiljön

1. Installera Docker med Compose och Node.js enligt [kraven för Vite](https://vite.dev/guide/).
2. Kör `npm ci --ignore-scripts` i katalogen `sveltekit`. Det installerar projektets låsta beroenden.
3. Kör `docker compose up -d` i katalogen där `docker-compose.yml` ligger. Öppna <http://localhost>.
4. Öppna phpMyAdmin på <http://localhost:8080> och importera kursens SQL-export för databasen `egytalk`. SQL-exporten distribueras separat från den här mallen. Använd en separat databasanvändare och använd samma lokala inställningar i Compose-konfigurationen och `www/model/DbEgyTalk.php`.

Kör `docker compose logs -f node` i mallens rotkatalog om du behöver se loggen för SvelteKit. `docker compose down` stoppar tjänsterna. Frontend kan byggas separat med `npm run build` i `sveltekit`.

## Filer att arbeta i

- `sveltekit/src/routes/` innehåller sidorna och `sveltekit/src/lib/components/` innehåller komponenterna.
- `www/public/api/` innehåller PHP-endpoints och `www/model/DbEgyTalk.php` hanterar databasåtkomsten.
- Kommentarerna i koden markerar de delar du fyller i som elev. I några komponenter kan du aktivera de förberedda SCSS-reglerna när tillhörande HTML har lagts till.
