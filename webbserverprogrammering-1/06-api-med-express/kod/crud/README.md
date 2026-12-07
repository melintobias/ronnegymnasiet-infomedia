# CRUD-exempel med Express

Ett REST API med Express som skapar, läser, uppdaterar och tar bort användare (CRUD). Användarna ligger i en array i `data.mjs` och försvinner när servern startas om. Genomgången [API med Express](../../api-med-express.md) förklarar koden.

## Filer

| Fil | Innehåll |
| --- | --- |
| `server.mjs` | Hela API:et i en fil |
| `server-router.mjs` och `router/` | Samma API uppdelat i fyra routrar |
| `data.mjs` | Testdata |
| `html/` | Sidor som testar API:et med `fetch()` |

## Kom igång

Installera paketen och starta servern:

```bash
npm install
npm run dev
```

Kör `npm run dev:router` för att i stället starta versionen med routrar. Servern lyssnar på `http://localhost:5000`.

Öppna sedan sidorna i `html` i webbläsaren, till exempel med Live Server i VS Code.

| Metod | Adress | Gör |
| --- | --- | --- |
| GET | `/api/users` | Hämtar alla användare |
| GET | `/api/users/:uid` | Hämtar en användare |
| POST | `/api/users` | Lägger till en användare med `name` och `email` |
| PATCH | `/api/users` | Ändrar namn eller e-post för användaren med `uid` |
| DELETE | `/api/users` | Tar bort användaren med `uid` |
