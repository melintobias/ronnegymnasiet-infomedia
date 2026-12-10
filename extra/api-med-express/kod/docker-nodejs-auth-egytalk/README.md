# docker-nodejs-auth-egytalk

Docker-miljö med en Express-server som loggar in användare i databasen `egytalk` med bcrypt, JWT och en cookie. 💻 [TUTORIAL.md](TUTORIAL.md) går igenom koden.

## Innehåll

| Tjänst | Adress | Beskrivning |
| --- | --- | --- |
| nginx | `http://localhost` | Visar sidorna i `www/html` och skickar anrop till `/api` vidare till Express-servern |
| server | `server:5000` | Express-servern i `www/server` |
| client | `client:5173` | Plats för en front-end i SvelteKit eller React i `www/client`. Startas bara på begäran |
| mariadb | `mariadb` | Databashanteraren. Användaren `root` har lösenordet `12345` |
| phpmyadmin | `http://localhost:8080` | Webbgränssnitt för MariaDB |
| mongodb | `mongodb://localhost:27017` | MongoDB. Användaren `root` har lösenordet `12345` |

## Kom igång

1. Kopiera `www/server/.env.example` till `www/server/.env` och byt `JWT_SECRET` mot en lång slumpad sträng; se 💻 [TUTORIAL.md](TUTORIAL.md#konfiguration).
2. Starta miljön i projektets rotkatalog:

   ```bash
   docker compose up -d
   ```

   Servern installerar npm-paketen och startar med nodemon, som startar om servern när du sparar en fil.
3. Öppna `http://localhost:8080` och logga in som `root`. Importera databasen `egytalk`. Skapa en användare enligt `.env` med rättigheterna `SELECT`, `INSERT`, `UPDATE` och `DELETE` till `egytalk`.
4. Öppna `http://localhost`.

Stoppa miljön med:

```bash
docker compose down
```

### Front-end i client

Lägg ett SvelteKit- eller React-projekt i `www/client` och ta bort kommentaren framför `proxy_pass http://client:5173;` i `config/nginx/nginx.conf`. Starta sedan miljön med:

```bash
docker compose --profile client up -d
```

### MongoDB

Från en annan container ansluter du med `mongodb://root:12345@mongodb`. Från datorn, till exempel med MongoDB Compass, ansluter du med `mongodb://root:12345@localhost:27017`.
