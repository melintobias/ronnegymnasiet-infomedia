# CRUD-exempel med Flask

Ett REST API med Flask som skapar, läser, uppdaterar och tar bort användare (CRUD). Användarna ligger i en lista i `data.py` och försvinner när servern startas om. Genomgången [API med Flask](../../api-med-flask.md) förklarar koden.

## Filer

| Fil | Innehåll |
| --- | --- |
| `server.py` | Hela API:et i en fil |
| `server_router.py` och `router.py` | Samma API med routerna i en blueprint |
| `data.py` | Testdata |
| `html/` | Sidor som testar API:et med `fetch()` |
| `requirements.txt` | Paketen som API:et behöver |

## Kom igång

Installera paketen, till exempel i Manjaro:

```bash
sudo pacman -S python-flask python-flask-cors
```

Med pip installerar du dem i stället med `pip install -r requirements.txt`, helst i en virtuell miljö. Starta sedan servern:

```bash
python server.py
```

Kör `python server_router.py` för att i stället starta versionen med blueprint. Servern lyssnar på `http://localhost:5000` och startar om när du sparar en fil.

Öppna sedan sidorna i `html` i webbläsaren, till exempel med Live Server i VS Code.

| Metod | Adress | Gör |
| --- | --- | --- |
| GET | `/api/users` | Hämtar alla användare |
| GET | `/api/users/<uid>` | Hämtar en användare |
| POST | `/api/users` | Lägger till en användare med `name` och `email` |
| PATCH | `/api/users` | Ändrar namn eller e-post för användaren med `uid` |
| DELETE | `/api/users` | Tar bort användaren med `uid` |
