# docker-flask-auth-egytalk

Docker-miljö med en Flask-server som loggar in användare i databasen `egytalk` med bcrypt, JWT och en cookie. Genomgången [API med Flask](../../api-med-flask.md#autentisering-med-bcrypt-jwt-och-cookie) förklarar koden i `www/server/router.py`.

## Innehåll

| Tjänst | Adress | Beskrivning |
| --- | --- | --- |
| nginx | `http://localhost` | Visar sidorna i `www/html` och skickar anrop till `/api` vidare till Flask-servern |
| server | `server:8000` | Flask-servern i `www/server` |
| mariadb | `mariadb` | Databashanteraren. Användaren `root` har lösenordet `12345` |
| phpmyadmin | `http://localhost:8080` | Webbgränssnitt för MariaDB |

## Kom igång

1. Kopiera `www/server/.env.example` till `www/server/.env` och byt `JWT_SECRET` mot en lång slumpad sträng. En sådan skapar du till exempel med:

   ```bash
   python -c "import secrets; print(secrets.token_hex(64))"
   ```

2. Starta miljön i projektets rotkatalog:

   ```bash
   docker compose up -d --build
   ```

   Första gången byggs en avbildning med paketen i `www/server/requirements.txt`. Bygg om med `--build` om du ändrar filen. Servern startar om när du sparar en Python-fil.
3. Öppna `http://localhost:8080` och logga in som `root`. Importera databasen `egytalk`. Skapa en användare enligt `.env` med rättigheterna `SELECT`, `INSERT`, `UPDATE` och `DELETE` till `egytalk`.
4. Öppna `http://localhost`.

Stoppa miljön med:

```bash
docker compose down
```

Databasen sparas i Docker-volymen `mariadb_data` och finns kvar tills du kör `docker compose down -v`.

## API

| Metod | Adress | Gör |
| --- | --- | --- |
| POST | `/api/users` | Lägger till en användare med `firstName`, `surName`, `userName` och `password` |
| POST | `/api/auth` | Loggar in med `userName` och `password` och skapar en cookie med en JWT |
| GET | `/api/auth` | Returnerar den inloggade användaren |
| GET | `/api/users` | Returnerar alla användare om du är inloggad |
| POST | `/api/logout` | Loggar ut genom att ta bort cookien |
