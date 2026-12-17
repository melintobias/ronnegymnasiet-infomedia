---
titel: API med Flask
kurs: extra
moment: api-med-flask
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [python, flask, rest-api, crud, mariadb, mongodb, bcrypt, jwt, cookie]
---

# API med Flask

_Extra · API med Flask · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Det här är en valfri fördjupning till moment 6 i Webbserverprogrammering 1, [PHP och MySQL](../../webbserverprogrammering-1/php/06-php-och-mysql/php-och-mysql.md) eller [Node.js, Express och MariaDB](../../webbserverprogrammering-1/nodejs/06-nodejs-och-mariadb/nodejs-och-mariadb.md). Samma innehåll finns med JavaScript i [API med Express](../api-med-express/api-med-express.md). Du bygger REST API:er i Python med ramverket Flask. Du kommer att

- köra Python-program och installera paket
- skapa en webbserver med Flask och förstå routefunktioner
- bygga ett REST API som skapar, läser, uppdaterar och tar bort data (CRUD)
- hämta data från MariaDB och MongoDB
- logga in användare med bcrypt, JWT och en cookie.

Momentet förutsätter att du kan grunderna i Python 3. Har du goda kunskaper i ett annat programmeringsspråk går det också bra. Exemplen är testade med Python 3.15 och Flask 3.1.

## Python

Kontrollera att Python 3 är installerat. I terminalen skriver du:

```bash
python3 --version
```

Kör ett program med `python3` följt av sökvägen till filen. Om programmet heter `test.py` och ligger i den aktuella katalogen skriver du:[^python3]

```bash
python3 test.py
```

### Python-paket

Ett paket är färdig kod som du kan använda i dina program, ungefär som `import` av paket i Java. Till skillnad från i Java måste du installera paketet på datorn innan du kan importera det.

Det vanliga verktyget för att installera paket är pip.[^python-paket] I Manjaro och andra Arch-baserade system ska du inte installera paket för hela systemet med pip, eftersom de kan krocka med de Python-paket som systemets pakethanterare pacman sköter.[^systempaket] Det kan göra att program slutar fungera efter en uppdatering. Installera i stället paketen med pacman. Python-paketen heter `python-` följt av paketets namn.[^pip]

Paketet `requests` installerar du med:

```bash
sudo pacman -S python-requests
```

Du kan även söka efter paketen i Manjaros programhanterare. Programmet nedan använder `requests` för att hämta en webbsida:

```python
import requests

# Gör en GET-förfrågan till Google
response = requests.get("https://www.google.com")

# Skriver ut statuskoden (200 betyder OK)
print(f"Statuskod: {response.status_code}")

# Skriver ut de första 50 tecknen av innehållet
print("De första 50 tecknen av innehållet:")
print(response.text[:50])
```

## Kom igång med Flask

Flask är ett ramverk som förenklar back-end-programmering i Python. Du installerar det som ett paket:

```bash
sudo pacman -S python-flask
```

Skapa filen `server.py`:

```python
from flask import Flask

app = Flask(__name__)


@app.route("/hello", methods=["GET"])
def catch_hello():
    return "Hello Flask"


@app.route("/", defaults={"path": ""})
@app.route("/<path:path>")
def catch_all(path):
    return "Övriga sökvägar"


if __name__ == "__main__":
    app.run(debug=True)  # Startar om servern när koden ändras
```

Starta servern:

```bash
python3 server.py
```

Öppna `http://localhost:5000/hello` och `http://localhost:5000` i webbläsaren. Ändra texterna i `server.py` och spara. Servern startar om. Avsluta servern med Ctrl+C.

### Förklaring av koden

```python
app = Flask(__name__)
```

Raden skapar Flask-applikationen.

```python
if __name__ == "__main__":
    app.run(debug=True)  # Startar om servern när koden ändras
```

`app.run()` startar servern, som lyssnar efter anrop på port 5000 om du inte anger något annat. `if`-satsen kontrollerar att filen körs som huvudprogram och inte importeras av ett annat program. `debug=True` startar om servern när du sparar och visar felmeddelanden i webbläsaren. Använd det bara under utvecklingen.[^debug]

```python
@app.route("/hello", methods=["GET"])
def catch_hello():
    return "Hello Flask"
```

`@app.route()` är en _dekorator_ som kopplar en sökväg till funktionen under den. Flask kör `catch_hello()` när du öppnar `http://localhost:5000/hello`. Det funktionen returnerar skickas till webbläsaren.

```python
@app.route("/", defaults={"path": ""})
@app.route("/<path:path>")
def catch_all(path):
    return "Övriga sökvägar"
```

Funktionen fångar alla andra sökvägar. `<path:path>` matchar vad som helst, även snedstreck, och lägger det i parametern `path`. Den första raden gör att funktionen även körs för `/`.

Routerna tar som standard bara emot `GET`. Ska en route ta emot andra metoder anger du dem med `methods`, till exempel `methods=["GET", "POST", "PUT", "PATCH", "DELETE"]`.

## Routefunktioner

Routefunktionerna är hjärtat i en Flask-applikation. Vid ett anrop (_request_) väljer Flask funktion utifrån sökvägen och HTTP-metoden. Du anger sökvägen och metoderna i dekoratorn `@app.route()`:

```python
@app.route("/hello", methods=["GET"])
def catch_hello():
    return "Hello Flask"
```

Express kallar motsvarande funktioner för _middleware-funktioner_.[^middleware]

## Ett enkelt REST API

Ett praktiskt exempel visar bäst hur routefunktioner fungerar. Installera först paketet `flask-cors`, som tillåter anrop från andra domäner än serverns:

```bash
sudo pacman -S python-flask-cors
```

Installera även paketen som används senare i genomgången:

```bash
sudo pacman -S python-mysql-connector python-bcrypt python-dotenv python-pyjwt python-pymongo
```

### data.py

Skapa filen `data.py` med testdata. Filen låtsas vara en databas som `server.py` importerar.

```python
users = [
    {"uid": 1, "name": "Henrik", "mail": "henrik@egyweb.se"},
    {"uid": 2, "name": "Jan", "mail": "jan@egyweb.se"},
    {"uid": 3, "name": "Lisa", "mail": "lisa@egyweb.se"},
]
```

### server.py

Skriv in koden i `server.py`. Den är grunden till ett enkelt REST API.

```python
from flask import Flask, jsonify, redirect, request
from flask_cors import CORS

from data import users  # Importerar listan users

app = Flask(__name__)
CORS(app)  # Tillåter anrop från andra domäner


# ---- Routes ----
@app.route("/api/users", methods=["GET"])
def get_all_users():
    return jsonify(users)


@app.route("/api/users/<uid>", methods=["GET"])
def get_user_by_uid(uid):
    for user in users:
        if str(user["uid"]) == uid:
            return jsonify(user)
    return jsonify({})


@app.route("/api/users", methods=["POST"])
def add_user():
    new_user = {
        "uid": len(users) + 1,
        "name": request.form.get("name"),
        "mail": request.form.get("email"),
    }
    users.append(new_user)
    return redirect("/api/users")


# ---- Starta servern ----
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
```

Skapa ett formulär i en HTML-fil och öppna den i webbläsaren för att testa att lägga till användare. Övriga routes testar du direkt i webbläsarens adressfält.

```html
<form action="http://localhost:5000/api/users" method="post">
    <label for="name">Namn</label><br>
    <input type="text" id="name" name="name"><br>
    <label for="email">E-post</label><br>
    <input type="email" id="email" name="email"><br>
    <input type="submit" value="Spara">
</form>
```

#### Förklaring av koden

```python
from data import users  # Importerar listan users
```

Raden importerar listan `users` från `data.py`. Om filen hade legat i katalogen `store` hade raden varit `from store.data import users`.

```python
from flask import Flask, jsonify, redirect, request
```

Raden importerar fyra saker från Flask:

- `Flask` skapar applikationen.
- `request` innehåller anropet, till exempel data från ett formulär.
- `jsonify` gör om listor och ordböcker (_dict_) till ett svar i JSON-format.
- `redirect` skickar webbläsaren vidare till en annan adress, till exempel efter ett `POST`-anrop.

```python
from flask_cors import CORS
CORS(app)  # Tillåter anrop från andra domäner
```

Raderna tillåter anrop från andra domäner (_origins_) till alla routes. Två adresser hör bara till samma domän om protokoll, värdnamn och port är lika.[^cors] Följande par är olika domäner:

- `http://egyweb.se` och `http://egyweb.se:5000`
- `http://egyweb.se` och `https://github.com`
- `http://localhost` och `http://egyweb.se`
- `http://localhost` och `http://localhost:5000`

```python
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
```

Servern lyssnar på port 5000. `host="0.0.0.0"` gör att servern tar emot anrop från andra datorer och från andra Docker-containrar, inte bara från den egna datorn.

```python
@app.route("/api/users", methods=["GET"])
def get_all_users():
    return jsonify(users)
```

Funktionen körs när du skriver `http://localhost:5000/api/users` i webbläsarens adressfält. `jsonify(users)` skickar listan till klienten i JSON-format.[^sort-keys]

```python
@app.route("/api/users/<uid>", methods=["GET"])
def get_user_by_uid(uid):
    for user in users:
        if str(user["uid"]) == uid:
            return jsonify(user)
    return jsonify({})
```

Funktionen tar emot parametern `<uid>` i sökvägen. Testa med `http://localhost:5000/api/users/1` och byt `1` mot `2` eller `3`. Värdet från sökvägen hamnar i parametern `uid` som text. Därför görs användarens `uid` om till text med `str()` innan de jämförs. Om ingen användare finns svarar servern med ett tomt objekt.

```python
@app.route("/api/users", methods=["POST"])
def add_user():
    new_user = {
        "uid": len(users) + 1,
        "name": request.form.get("name"),
        "mail": request.form.get("email"),
    }
    users.append(new_user)
    return redirect("/api/users")
```

Funktionen körs vid `POST` till `http://localhost:5000/api/users`. Du kan inte testa den i adressfältet, eftersom webbläsaren då skickar `GET`. `request.form.get("name")` och `request.form.get("email")` innehåller värdena från formulärfälten med namnen `name` och `email`. Funktionen lägger till användaren i listan och skickar webbläsaren vidare till `/api/users`, som visar alla användare.

Användarna ligger bara i serverns minne. När servern startar om försvinner de nya användarna. Det är ett skäl till att riktiga API:er lagrar data i en databas.

## REST API med CRUD

CRUD står för _Create_, _Read_, _Update_ och _Delete_, de grundläggande operationerna på data i en databas. Ett REST API bör hantera alla fyra. Exemplet ovan hanterade redan Create och Read. API:et lagrar fortfarande datan i `data.py`, och senare i genomgången byter du till en databas.

| Operation | Gör | Metod |
| --- | --- | --- |
| Create | Skapar något nytt, till exempel en användare. Ofta från ett formulär. | `POST` |
| Read | Hämtar data, till exempel alla användare eller en användare. | `GET` |
| Update | Ändrar eller ersätter, till exempel en användares e-post. | `PATCH` eller `PUT` |
| Delete | Tar bort, till exempel en användare. | `DELETE` |

Länkar skickar alltid `GET`, och HTML-formulär skickar `GET` eller `POST`. Med JavaScript och `fetch()` kan du skicka alla metoder, så sidorna nedan testar API:et med `fetch()`.

Hela exemplet finns i 💻 [kod/crud](kod/crud/), med en 💻 [README](kod/crud/README.md) som visar hur du kör det. API:et kontrollerar indata och svarar med HTTP-statuskoder som `201 Created`, `400 Bad Request` och `404 Not Found`.[^status] En routefunktion kan returnera en statuskod efter svaret, till exempel `return jsonify({"success": False}), 404`.

```python
def find_user(uid):
    """Returnerar användaren med ett visst uid, eller None."""
    for user in users:
        if str(user["uid"]) == str(uid):
            return user
    return None
```

`find_user()` letar upp användaren med ett visst `uid`. Den returnerar `None` om användaren inte finns. Funktionerna nedan använder den.

### Create (POST)

```python
# Create
@app.route("/api/users", methods=["POST"])
def add_user():
    name = request.form.get("name", "").strip()
    mail = request.form.get("email", "").strip()

    if not name or not mail:
        return jsonify({"success": False}), 400

    # Nästa lediga uid är det största uid:t plus 1
    uid = max((user["uid"] for user in users), default=0) + 1
    users.append({"uid": uid, "name": name, "mail": mail})

    return jsonify({"success": True, "uid": uid}), 201
```

Funktionen svarar nu med ett JSON-objekt i stället för att skicka webbläsaren vidare. `success` talar om att användaren skapades, och `uid` är den nya användarens id. Det nya `uid`:t blir det största befintliga `uid`:t plus 1, så att två användare aldrig får samma id.[^uid] `request.form.get("name", "")` ger en tom sträng om fältet saknas, så att `strip()` inte kraschar.

Sidan 💻 [create.html](kod/crud/html/create.html) skickar formulärets data med `fetch()`:

```html
<!DOCTYPE html>
<html lang="sv">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Create</title>
</head>
<body>
    <h1>Create</h1>
    <form id="userForm">
        <label for="name">Namn</label><br>
        <input type="text" id="name" name="name" required><br>
        <label for="email">E-post</label><br>
        <input type="email" id="email" name="email" required><br>
        <input type="submit" value="Skapa ny användare">
    </form>
    <output id="data"></output>

    <script>
        const userForm = document.getElementById('userForm')
        userForm.addEventListener('submit', createUser)

        async function createUser(e) {
            e.preventDefault() // Stoppar formuläret från att ladda om sidan

            const formData = new FormData(userForm)
            const data = new URLSearchParams(formData)

            const response = await fetch('http://localhost:5000/api/users', {
                method: 'POST',
                body: data
            })

            const result = await response.json()
            console.log('result: ' + result.success)

            if (result.success) {
                getUsers()
            }
        }

        async function getUsers() {
            const response = await fetch('http://localhost:5000/api/users')
            const users = await response.json()
            document.getElementById('data').innerText = JSON.stringify(users)
        }
    </script>
</body>
</html>
```

```js
const formData = new FormData(userForm)
const data = new URLSearchParams(formData)
```

`FormData` samlar formulärets fält, och `URLSearchParams` gör om dem till samma format som ett vanligt formulär skickar. Därför kan Flask läsa dem med `request.form`. `fetch()` skickar `GET` om du inte anger något annat, så anropet anger `method: 'POST'`. Sist anropar `createUser()` funktionen `getUsers()`, som hämtar alla användare med `GET` och visar dem i elementet `output`.

### Read (GET)

```python
# Read: alla användare
@app.route("/api/users", methods=["GET"])
def get_all_users():
    return jsonify(users)


# Read: en användare
@app.route("/api/users/<uid>", methods=["GET"])
def get_user_by_uid(uid):
    user = find_user(uid)

    if user is None:
        return jsonify({"success": False}), 404

    return jsonify(user)
```

Om användaren inte finns svarar API:et med statuskoden 404. Sidan 💻 [read.html](kod/crud/html/read.html) fyller en lista med alla användare och visar den användare du väljer:

```html
<!DOCTYPE html>
<html lang="sv">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Read</title>
</head>
<body>
    <h1>Read</h1>
    <select id="userList">
        <option value="">Välj en användare</option>
    </select>
    <output id="data"></output>

    <script>
        const select = document.getElementById('userList')
        select.addEventListener('change', getUser)

        async function getUser(e) {
            const uid = e.target.value

            const response = await fetch('http://localhost:5000/api/users/' + uid)
            const user = await response.json()
            document.getElementById('data').innerText = JSON.stringify(user)
        }

        async function getUsers() {
            const response = await fetch('http://localhost:5000/api/users')
            const users = await response.json()

            users.forEach(user => {
                const option = document.createElement('option')
                option.value = user.uid
                option.innerText = user.name
                select.appendChild(option)
            })
        }

        getUsers()
    </script>
</body>
</html>
```

### Update (PATCH)

Update fungerar som Create, men ändrar en befintlig användare. API:et tar emot `uid` för användaren som ska ändras och nya värden för `name` och `email`. Tomma fält ändras inte.[^patch]

```python
# Update
@app.route("/api/users", methods=["PATCH"])
def update_user():
    user = find_user(request.form.get("uid"))

    if user is None:
        return jsonify({"success": False}), 404

    # Tomma fält ändras inte
    name = request.form.get("name", "").strip()
    mail = request.form.get("email", "").strip()
    if name:
        user["name"] = name
    if mail:
        user["mail"] = mail

    return jsonify({"success": True})
```

Sidan 💻 [update.html](kod/crud/html/update.html) är en kopia av `create.html` med tre ändringar:

- Formuläret har ett fält för `uid`.
- Funktionen heter `updateUser()`.
- `fetch()` skickar metoden `PATCH`.

### Delete (DELETE)

För att ta bort en användare räcker det att skicka användarens `uid`. `users.remove(user)` tar bort användaren ur listan.

```python
# Delete
@app.route("/api/users", methods=["DELETE"])
def delete_user():
    user = find_user(request.form.get("uid"))

    if user is None:
        return jsonify({"success": False}), 404

    users.remove(user)
    return jsonify({"success": True})
```

Sidan 💻 [delete.html](kod/crud/html/delete.html) har bara ett fält för `uid` och skickar metoden `DELETE`.

### Blueprints

När API:et växer blir `server.py` lång. Med en _blueprint_ delar du upp routefunktionerna i flera filer, som små delar av applikationen. Flytta routefunktionerna till filen `router.py` och skapa en blueprint. Byt `app` mot `router` i dekoratorerna.

**router.py** (början)

```python
from flask import Blueprint, jsonify, request

from data import users  # Importerar listan users

router = Blueprint("router", __name__)
```

Resten av filen innehåller samma funktioner som `server.py`, men med `@router.route()` i stället för `@app.route()`. `server.py` importerar blueprinten och registrerar den med `app.register_blueprint()`. Filen heter `server_router.py` i 💻 [kod/crud](kod/crud/):

```python
from flask import Flask
from flask_cors import CORS

from router import router  # Importerar blueprinten från router.py

app = Flask(__name__)
CORS(app)  # Tillåter anrop från andra domäner
app.register_blueprint(router)

# ---- Starta servern ----
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
```

## REST API med databaser

Nu bygger du två API:er med samma funktioner men olika databashanterare, MariaDB och MongoDB. Båda använder exempeldatabasen `world`, som du känner igen från [moment 5](../../webbserverprogrammering-1/php/05-databashantering/databashantering.md).

Du behöver:

- Docker-miljön 💻 [docker-nginx-python-mysql-mongodb](https://github.com/ByHe/docker-nginx-python-mysql-mongodb), som innehåller nginx, Python, MariaDB, phpMyAdmin och MongoDB.[^miljo]
- 🌐 [MongoDB Compass](https://www.mongodb.com/products/tools/compass), som du administrerar MongoDB med.

### Docker-miljön

Flask-servern ligger i `www/server` och lyssnar på port 8000. Porten anges i `config/nginx/nginx.conf`. En front-end i vanlig HTML lägger du i `www/html`. En front-end i SvelteKit eller React lägger du i `www/client` och ändrar i `nginx.conf`.

```mermaid
flowchart LR
    rot["Projektrot"]
    rot --- n0["config/<br/>inställningar för nginx och MariaDB"]
    rot --- n8["db/<br/>MariaDB:s datafiler"]
    rot --- n1["docker/python/<br/>Dockerfile för Python-containern"]
    rot --- n2["mongodb/<br/>MongoDB:s datafiler"]
    rot --- n3["www/"]
    n3 --- n4["client/<br/>front-end i SvelteKit eller React"]
    n3 --- n5["html/<br/>webbroten för nginx"]
    n3 --- n6["server/<br/>Flask-servern"]
    rot --- n7["docker-compose.yml"]
```

### Installera paket i containern

Flask-servern körs i en container, som har en egen Python-installation. Paketen som containern ska installera står i `www/server/requirements.txt`. Där heter paketen som på 💻 [PyPI](https://pypi.org/), inte som i pacman.

**requirements.txt**

```text
Flask
Flask-Cors
python-dotenv
bcrypt
PyJWT
mysql-connector-python
pymongo
```

Containern installerar paketen när den byggs. Om du ändrar `requirements.txt` bygger du om den med `docker compose up -d --build`.[^mysql-connector]

### Importera world till MariaDB

1. Hämta _world database_ (Zip) under **Example Databases** på 📖 [MySQL:s dokumentationssida](https://dev.mysql.com/doc/index-other.html) och packa upp filen.[^world-db]
2. Starta Docker-miljön i VS Codes terminal:

   ```bash
   docker compose up -d
   ```

3. Öppna `http://localhost:8080` och logga in i phpMyAdmin med användaren `root` och lösenordet `12345`.
4. Importera `world.sql` från den uppackade katalogen. Filen skapar själv databasen `world`.
5. Skapa användaren `world` med lösenordet `12345` och rättigheten `SELECT` till databasen `world`.

### Importera world till MongoDB

1. Hämta samlingarna `world.city.json`, `world.country.json` och `world.countrylanguage.json` från 💻 [data.egyweb.se/db/mongodb](https://data.egyweb.se/db/mongodb/).
2. Starta Docker-miljön om den inte redan är igång.
3. Starta MongoDB Compass och välj **Add new connection**.
4. Ange `mongodb://localhost:27017` och ett namn på anslutningen.
5. Öppna **Advanced Connection Options**, fliken **Authentication**, och välj **Username/Password**. Ange användaren `root` och lösenordet `12345`.
6. Välj **Save & Connect**.
7. Skapa databasen `world` med samlingarna `country`, `city` och `countrylanguage`.
8. Importera JSON-filerna till respektive samling.

### Frågor i MongoDB

I [moment 5](../../webbserverprogrammering-1/php/05-databashantering/databashantering.md#sql-med-en-tabell) ställde du SQL-frågor till databasen `world`. Här är samma frågor i MongoDB. Välj databasen `world` i Compass och öppna **MongoDB Shell** (`>_`). Skriv frågorna i skalet, som använder JavaScript. Varje SQL-fråga står som en kommentar ovanför motsvarande fråga i MongoDB.

```js
// SELECT * FROM city
db.city.find({})

// SELECT * FROM city LIMIT 0, 5
db.city.find({}).limit(5)

// SELECT Name, Population FROM city
db.city.find({}, { Name: 1, Population: 1, _id: 0 })

// SELECT Name, Population FROM city ORDER BY Population
db.city.find({}, { Name: 1, Population: 1, _id: 0 }).sort({ Population: 1 })

// SELECT Name, Population FROM city ORDER BY Population DESC
db.city.find({}, { Name: 1, Population: 1, _id: 0 }).sort({ Population: -1 })

// SELECT Name, Population FROM city WHERE Name LIKE 'Stockholm'
db.city.find({ Name: 'Stockholm' }, { Name: 1, Population: 1, _id: 0 })

// SELECT Name, Population FROM city WHERE Name LIKE 'St%'
db.city.find({ Name: { $regex: '^St' } }, { Name: 1, Population: 1, _id: 0 })

// SELECT Name FROM city WHERE Name LIKE '%city'
db.city.find({ Name: { $regex: 'city$', $options: 'i' } }, { Name: 1, _id: 0 })

// SELECT Name, Population FROM city WHERE Population > 5000000
db.city.find({ Population: { $gt: 5000000 } }, { Name: 1, Population: 1, _id: 0 })

// SELECT Name, Population FROM city WHERE Population > 3000000 AND Population < 4000000
db.city.find({ Population: { $gt: 3000000, $lt: 4000000 } }, { Name: 1, Population: 1, _id: 0 })

// SELECT COUNT(*) AS Antal FROM city WHERE Population > 3000000 AND Population < 4000000
db.city.countDocuments({ Population: { $gt: 3000000, $lt: 4000000 } })

// SELECT SUM(Population) AS Summa FROM city WHERE CountryCode = 'SWE'
db.city.aggregate([
   { $match: { CountryCode: 'SWE' } },
   { $group: { _id: null, Summa: { $sum: '$Population' } } }
])

// INSERT INTO city (Name, CountryCode, District, Population) VALUES ('Ängelholm', 'SWE', 'Skåne län', 22532)
db.city.insertOne({ Name: 'Ängelholm', CountryCode: 'SWE', District: 'Skåne län', Population: 22532 })

// UPDATE city SET Population = 23000 WHERE Name = 'Ängelholm'
db.city.updateOne({ Name: 'Ängelholm' }, { $set: { Population: 23000 } })

// DELETE FROM city WHERE Name = 'Ängelholm'
db.city.deleteOne({ Name: 'Ängelholm' })
```

MongoDB skiljer på stora och små bokstäver, men det gör inte `LIKE` i MariaDB med en skiftlägesokänslig kollationering, som i `world`. `'^St'` hittar därför inte städer som börjar på ”st”. `$options: 'i'` gör jämförelsen skiftlägesokänslig.[^regex]

### API:et

API:et har följande ändpunkter:

| Adress | Returnerar |
| --- | --- |
| `http://localhost/api/countries` | Alla länder i Europa |
| `http://localhost/api/countries/<continent>` | Alla länder i en världsdel. Ersätt `<continent>` med till exempel `Asia` eller `Africa`. |
| `http://localhost/api/country/<code>` | Ett land. Ersätt `<code>` med en landskod, till exempel `SWE`, `FIN` eller `USA`. |
| `http://localhost/api/cities/<code>` | Städerna i ett land. Ersätt `<code>` med en landskod. |

Alla adresser börjar med `http://localhost/api`, eftersom nginx skickar alla anrop till `/api` vidare till Flask-servern. nginx tar samtidigt bort `/api` från sökvägen, så Flask tar emot `http://localhost/api/countries` som `/countries`. Se `location /api` i `nginx.conf`.

När allt är klart har `www/server` följande filer:

```mermaid
flowchart LR
    n0["server/"]
    n0 --- n1["mariadb/"]
    n1 --- n2["connect.py"]
    n1 --- n3["router.py"]
    n0 --- n4["mongodb/"]
    n4 --- n5["connect.py"]
    n4 --- n6["router.py"]
    n0 --- n7[".env"]
    n0 --- n8["requirements.txt"]
    n0 --- n9["server.py"]
```

#### Paketet python-dotenv

Paketet `python-dotenv` läser in inställningar från filen `.env`. Där lagrar du känsliga uppgifter, som användarnamn och lösenord, utanför koden. Lägg `.env` i `.gitignore` så att filen inte hamnar i ett publikt repo. Skapa filen `.env` i `www/server`:

```dotenv
DB_HOST="mariadb"
DB_NAME="world"
DB_USER="world"
DB_PASSWORD="12345"
MONGO_URL="mongodb://root:12345@mongodb"
```

Filer som läser `.env` anropar `load_dotenv()`. Sedan hämtar `os.getenv()` värdena.[^dotenv]

#### Ansluta till MariaDB

Skapa katalogen `mariadb` i `www/server` och filen `connect.py`:

**mariadb/connect.py**

```python
import os

import mysql.connector
from dotenv import load_dotenv

load_dotenv()  # Läser in .env


def get_db():
    """Öppnar en anslutning till MariaDB med uppgifterna i .env."""
    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME"),
    )
```

#### Ansluta till MongoDB

Skapa katalogen `mongodb` i `www/server` och filen `connect.py`:

**mongodb/connect.py**

```python
import os

from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()  # Läser in .env

client = MongoClient(os.getenv("MONGO_URL"))
db = client["world"]
country = db["country"]
city = db["city"]
```

Filen skapar anslutningen en gång när servern startar och gör samlingarna `country` och `city` tillgängliga för andra filer.

#### Router med MariaDB

Skapa filen `router.py` i katalogen `mariadb`. Funktionen `query()` öppnar en anslutning, kör frågan och stänger anslutningen även om frågan misslyckas. `cursor(dictionary=True)` gör att varje post blir en ordbok med fältnamnen som nycklar. Frågorna använder platshållare (`%s`) för värden från sökvägen, som skyddar mot SQL-injektioner. Värdena skickas som en tupel, till exempel `(continent,)`. Kommatecknet behövs när tupeln bara har ett värde.

**mariadb/router.py**

```python
from flask import Blueprint, jsonify

from .connect import get_db

router = Blueprint("mariadb", __name__)


def query(sql, values=()):
    """Kör en SQL-fråga, stänger anslutningen och returnerar posterna."""
    db = get_db()
    try:
        cursor = db.cursor(dictionary=True)
        cursor.execute(sql, values)
        return cursor.fetchall()
    finally:
        db.close()


# Anropas med domän/api/countries, till exempel localhost/api/countries
# Returnerar länderna i Europa.
@router.route("/countries", methods=["GET"])
def get_countries_in_europe():
    rows = query("SELECT * FROM country WHERE Continent = 'Europe' ORDER BY Name")
    return jsonify(rows)


# Anropas med domän/api/countries/<continent>, till exempel localhost/api/countries/Asia
# Returnerar länderna i en världsdel.
@router.route("/countries/<continent>", methods=["GET"])
def get_countries_by_continent(continent):
    rows = query("SELECT * FROM country WHERE Continent = %s ORDER BY Name", (continent,))
    return jsonify(rows)


# Anropas med domän/api/country/<code>, till exempel localhost/api/country/SWE
# Returnerar landet med en viss landskod.
@router.route("/country/<code>", methods=["GET"])
def get_country_by_code(code):
    rows = query("SELECT * FROM country WHERE Code = %s", (code,))

    if not rows:
        return jsonify({"success": False}), 404

    return jsonify(rows[0])


# Anropas med domän/api/cities/<code>, till exempel localhost/api/cities/SWE
# Returnerar städerna i landet med en viss landskod.
@router.route("/cities/<code>", methods=["GET"])
def get_cities_by_country_code(code):
    rows = query("SELECT * FROM city WHERE CountryCode = %s ORDER BY Name", (code,))
    return jsonify(rows)


# Övriga anrop till domän/api
@router.route("/", defaults={"path": ""})
@router.route("/<path:path>")
def catch_all(path):
    return jsonify({"success": False}), 404
```

`/country/<code>` returnerar ett objekt och inte en lista, eftersom en landskod bara hör till ett land. Den sista funktionen fångar alla andra sökvägar och svarar med 404. Fält av typen `DECIMAL`, till exempel `SurfaceArea`, blir text i JSON-svaret, som `"449964.00"`.[^continent]

`from .connect import get_db` börjar med en punkt. Det betyder att `connect.py` ligger i samma katalog som `router.py`.

#### Router med MongoDB

Skapa filen `router.py` i katalogen `mongodb`:

**mongodb/router.py**

```python
from flask import Blueprint, jsonify

from .connect import city, country

router = Blueprint("mongodb", __name__)

# Fältet _id tas bort, eftersom jsonify inte kan göra om det till JSON
NO_ID = {"_id": 0}


@router.route("/countries", methods=["GET"])
def get_countries_in_europe():
    result = country.find({"Continent": "Europe"}, NO_ID).sort("Name")
    return jsonify(list(result))


@router.route("/countries/<continent>", methods=["GET"])
def get_countries_by_continent(continent):
    result = country.find({"Continent": continent}, NO_ID).sort("Name")
    return jsonify(list(result))


@router.route("/country/<code>", methods=["GET"])
def get_country_by_code(code):
    result = country.find_one({"Code": code.upper()}, NO_ID)

    if result is None:
        return jsonify({"success": False}), 404

    return jsonify(result)


@router.route("/cities/<code>", methods=["GET"])
def get_cities_by_country_code(code):
    result = city.find({"CountryCode": code.upper()}, NO_ID).sort("Name")
    return jsonify(list(result))


@router.route("/", defaults={"path": ""})
@router.route("/<path:path>")
def catch_all(path):
    return jsonify({"success": False}), 404
```

`find()` returnerar en markör (_cursor_) som `list()` gör om till en lista. `find_one()` returnerar ett dokument eller `None`. Det andra argumentet, `{"_id": 0}`, tar bort fältet `_id`, eftersom `jsonify` inte kan göra om MongoDB:s id-typ till JSON.[^objectid] Landskoder görs om till versaler med `upper()`, så både `swe` och `SWE` fungerar. Världsdelen måste däremot skrivas exakt, till exempel `Asia` och inte `asia`. Med MariaDB fungerar båda.

#### server.py

Ersätt koden i `www/server/server.py`. Välj databas genom att kommentera bort en av importraderna.

**server.py**

```python
from flask import Flask
from flask_cors import CORS

from mongodb.router import router
# from mariadb.router import router

app = Flask(__name__)
CORS(app)  # Tillåter anrop från andra domäner
app.register_blueprint(router)

# ---- Starta servern ----
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)
```

Starta miljön med `docker compose up -d` och testa API:et i webbläsaren, till exempel med `http://localhost/api/country/SWE`.

## Autentisering med bcrypt, JWT och cookie

I det här avsnittet arbetar du mot databasen `egytalk` från [moment 5](../../webbserverprogrammering-1/php/05-databashantering/databashantering.md). API:et ska kunna

- lägga till användare
- logga in användare och skapa en JWT i en cookie
- verifiera användare med cookien
- hämta alla användare om du är inloggad
- logga ut.

Projektet 💻 [docker-flask-auth-egytalk](kod/docker-flask-auth-egytalk/) innehåller hela koden och en Docker-miljö. 💻 [README](kod/docker-flask-auth-egytalk/README.md) visar hur du startar det.[^auth]

Genomgången fokuserar på filen `www/server/router.py`, som innehåller API:ets ändpunkter. Resten av tekniken har du redan gått igenom. nginx tar bort `/api` från sökvägen, så `http://localhost/api/users` heter `/users` i `router.py`.

### Lägga till användare med hashade lösenord

Det nya är att lösenordet hashas innan det sparas i tabellen `user`. Projektet använder paketet `bcrypt`. Så här hashar du lösenordet `12345`:

```python
import bcrypt

cost = 12  # Lösenordet hashas 2^12 = 4 096 gånger
password = "12345"
salt = bcrypt.gensalt(cost)
password_hash = bcrypt.hashpw(password.encode(), salt).decode()
```

`bcrypt` arbetar med byte och inte med text. Därför gör `encode()` om lösenordet till byte, och `decode()` gör om hashen till text innan den sparas i databasen. `password_hash` innehåller sedan en sträng som liknar den här:

```text
$2b$12$xSCm9Ng4Y..aogs1qct4wOeTkRzc4eJ2qO2hkyREIhBTA5P1IIbES
```

`$2b$` anger algoritmen och `12$` kostnaden. Sedan följer ett slumpat _salt_ och själva hashen. Saltet gör att två användare med samma lösenord får olika hashar. `cost` anger hur mycket arbete hashningen kräver. Ett högre värde gör det svårare att gissa lösenord, men kräver mer processorkraft.[^cost]

Ändpunkten som lägger till en användare:

```python
@router.route("/users", methods=["POST"])
def add_user():
    """
    Lägger till en användare i tabellen user.
    Endpoint: /api/users
    Method: POST
    """
    result = {"success": False}
    cost = 12

    first_name = request.form.get("firstName", "")
    sur_name = request.form.get("surName", "")
    user_name = request.form.get("userName", "")
    password = request.form.get("password", "")

    db = None
    try:
        salt = bcrypt.gensalt(cost)
        password_hash = bcrypt.hashpw(password.encode(), salt).decode()

        db = get_db()
        cursor = db.cursor()
        sql = "INSERT INTO user (uid, firstname, surname, username, password) VALUES (UUID(), %s, %s, %s, %s)"
        cursor.execute(sql, (first_name, sur_name, user_name, password_hash))
        db.commit()  # Sparar ändringen i databasen
        result["success"] = True
    except (ValueError, mysql.connector.Error) as err:
        print(err)
    finally:
        if db is not None:
            db.close()

    return jsonify(result)
```

Användarens `uid` skapas av MariaDB med `UUID()`. `db.commit()` sparar ändringen. Utan den ångras `INSERT` när anslutningen stängs. `finally` stänger anslutningen även om något går fel. `bcrypt` kastar `ValueError` om lösenordet är längre än 72 byte, och `mysql.connector.Error` fångar till exempel ett användarnamn som redan finns.

### Logga in

```mermaid
sequenceDiagram
    participant W as Webbläsare
    participant S as Server
    W->>S: userName=byhe, password=12345
    Note over S: JWT cookie
    S->>W: JWT cookie
    W->>S: JWT cookie
```

När en användare loggar in händer följande:

1. Webbläsaren skickar användarnamn och lösenord till `http://localhost/api/auth` med `POST`.
2. Servern kontrollerar användarnamnet och lösenordet med bcrypt.
3. Om inloggningen lyckas skapar servern en JWT med användarens `uid` och skickar den i en cookie. Servern svarar även med användarens uppgifter från tabellen `user`.

#### JWT

En JWT (_JSON Web Token_) autentiserar användare utan att servern behöver lagra sessionsdata. Projektet använder paketet `PyJWT`. En JWT består av tre delar som skiljs åt med punkter:

1. **Header** anger typen av token och algoritmen som signerar den, till exempel `{ "alg": "HS256", "typ": "JWT" }`.
2. **Payload** innehåller informationen som du vill överföra, till exempel `{ "uid": "4bc4d238-816d-11ef-adc1-0242ac143004" }`.
3. **Signature** visar att ingen har ändrat innehållet. Servern skapar den av header och payload med en hemlig nyckel.

Header och payload är Base64url-kodade. Så här ser en JWT ut:

```text
eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1aWQiOiI0YmM0ZDIzOC04MTZkLTExZWYtYWRjMS0wMjQyYWMxNDMwMDQiLCJpYXQiOjE3MjkwNTkyODMsImV4cCI6MTcyOTA3MzY4M30.nIfO1N8dBl3feKMGC8ahAY6DL-goPqIevZG-50_0_K8
```

Payloaden innehåller även när JWT:n skapades (`iat`) och när den går ut (`exp`). Med den hemliga nyckeln kan servern kontrollera att den själv har skapat JWT:n och läsa ut `uid`. Kodningen är inte kryptering, så vem som helst kan läsa innehållet. Lägg aldrig lösenord eller andra hemligheter i en JWT.[^jwt]

Så här skapar `PyJWT` en JWT som gäller i fyra timmar:

```python
import os
from datetime import datetime, timedelta, timezone

import jwt

uid = "4bc4d238-816d-11ef-adc1-0242ac143004"
now = datetime.now(timezone.utc)
payload = {"uid": uid, "iat": now, "exp": now + timedelta(hours=4)}
token = jwt.encode(payload, os.getenv("JWT_SECRET"), algorithm="HS256")
```

Koden anger ingen header, eftersom `PyJWT` skapar `{ "alg": "HS256", "typ": "JWT" }` utifrån `algorithm`. Den hemliga nyckeln `JWT_SECRET` ligger i `.env`.

#### Cookie

En cookie är en liten mängd data som servern ber webbläsaren att spara. Webbläsaren skickar sedan med cookien vid varje anrop till samma server. Så skickas JWT:n fram och tillbaka när användaren är inloggad. Flask skapar cookies med `response.set_cookie()`:

```python
# Inställningar för cookien med JWT
COOKIE_OPTIONS = {
    "httponly": True,  # JavaScript i webbläsaren kan inte läsa cookien
    "secure": os.getenv("APP_ENV") == "production",  # Bara via HTTPS i produktion
    "samesite": "Strict",  # Skickas bara från den egna webbplatsen
    "path": "/",
}
```

`httponly` hindrar JavaScript i webbläsaren från att läsa cookien, vilket skyddar JWT:n mot XSS-attacker. `secure` gör att cookien bara skickas över HTTPS. Under utvecklingen körs miljön utan HTTPS, så `secure` gäller bara när miljövariabeln `APP_ENV` är `production`. `samesite: "Strict"` skickar bara cookien vid anrop från den egna webbplatsen, vilket skyddar mot CSRF-attacker.[^cookie]

Ändpunkten som loggar in användaren:

```python
@router.route("/auth", methods=["POST"])
def login():
    """
    Autentiserar en användare med användarnamn och lösenord.
    Om autentiseringen lyckas skapas en cookie med en JWT.
    Endpoint: /api/auth
    Method: POST
    """
    user_name = request.form.get("userName", "")
    password = request.form.get("password", "")

    result = authenticate_user(user_name, password)
    response = jsonify(result)

    if result["success"]:
        now = datetime.now(timezone.utc)
        payload = {
            "uid": result["userInfo"]["uid"],
            "iat": now,  # När JWT:n skapades
            "exp": now + timedelta(seconds=MAX_AGE),  # När JWT:n går ut
        }
        token = jwt.encode(payload, JWT_SECRET, algorithm="HS256")
        response.set_cookie("jwt", token, max_age=MAX_AGE, **COOKIE_OPTIONS)

    return response
```

`jsonify()` skapar svaret, och `set_cookie()` lägger till cookien i det. `max_age` anges i sekunder. Cookien gäller i fyra timmar, lika länge som JWT:n. `**COOKIE_OPTIONS` skickar ordbokens nycklar och värden som namngivna argument. Funktionen `authenticate_user()` kontrollerar användarnamnet och lösenordet:

```python
def authenticate_user(user_name, password):
    """
    Autentiserar en användare med användarnamn och lösenord.
    Returnerar användarens uppgifter (utan lösenord) om autentiseringen lyckas.
    """
    result = {"success": False, "userInfo": {}}

    db = get_db()
    try:
        cursor = db.cursor(dictionary=True)
        cursor.execute(
            "SELECT uid, firstname AS firstName, surname AS surName, username AS userName, password FROM user WHERE username = %s",
            (user_name,),
        )
        user = cursor.fetchone()
    finally:
        db.close()

    if user is None:
        return result

    try:
        password_ok = bcrypt.checkpw(password.encode(), user["password"].encode())
    except ValueError as err:  # Till exempel ett lösenord som är längre än 72 byte
        print(err)
        return result

    if password_ok:
        del user["password"]
        result["success"] = True
        result["userInfo"] = user

    return result
```

`bcrypt.checkpw()` hashar lösenordet med saltet från den sparade hashen och jämför resultatet. Lösenordshashen tas bort innan användarens uppgifter skickas till klienten.

### Verifiera en JWT-cookie

Webbläsaren skickar nu cookien vid varje anrop. För varje ändpunkt som ska vara skyddad måste servern

1. kontrollera att cookien finns och att JWT:n är signerad med den hemliga nyckeln `JWT_SECRET`
2. läsa ut `uid` från JWT:n.

Flask lägger webbläsarens cookies i `request.cookies`. Funktionen `get_user_from_cookie()` verifierar JWT:n och hämtar användaren:

```python
def get_user_from_cookie(token):
    """
    Hämtar användaren som JWT:n i cookien tillhör.
    Returnerar användarens uppgifter (utan lösenord) om JWT:n är giltig.
    """
    result = {"success": False, "userInfo": {}}

    if not token:
        return result

    try:
        # Verifierar att JWT:n är signerad med JWT_SECRET och inte har gått ut
        decoded_jwt = jwt.decode(token, JWT_SECRET, algorithms=["HS256"])
    except jwt.InvalidTokenError as err:
        print(err)
        return result

    db = get_db()
    try:
        cursor = db.cursor(dictionary=True)
        cursor.execute(
            "SELECT uid, firstname AS firstName, surname AS surName, username AS userName, password FROM user WHERE uid = %s",
            (decoded_jwt["uid"],),
        )
        user = cursor.fetchone()
    finally:
        db.close()

    if user is not None:
        del user["password"]
        result["success"] = True
        result["userInfo"] = user

    return result
```

`jwt.decode()` kastar ett fel om JWT:n är ändrad, signerad med en annan nyckel eller har gått ut. `algorithms=["HS256"]` anger vilka algoritmer servern godtar, så att ingen kan skicka en JWT med en svagare algoritm. Ändpunkten `GET /api/auth` svarar med den inloggade användaren:

```python
@router.route("/auth", methods=["GET"])
def check_auth():
    """
    Returnerar den inloggade användaren om JWT-cookien kan verifieras.
    Endpoint: /api/auth
    Method: GET
    """
    result = get_user_from_cookie(request.cookies.get("jwt"))
    return jsonify(result)
```

### Hämta alla användare

Ändpunkten `GET /api/users` returnerar alla användare, men bara om cookien innehåller en giltig JWT:

```python
@router.route("/users", methods=["GET"])
def get_users():
    """
    Returnerar alla användare om JWT-cookien kan verifieras.
    Endpoint: /api/users
    Method: GET
    """
    result = get_user_from_cookie(request.cookies.get("jwt"))

    if not result["success"]:
        return jsonify(result)

    db = get_db()
    try:
        cursor = db.cursor(dictionary=True)
        sql = "SELECT uid, firstname AS firstName, surname AS surName, username AS userName FROM user"
        cursor.execute(sql)
        result["userInfo"] = cursor.fetchall()
    finally:
        db.close()

    return jsonify(result)
```

`AS` byter namn på fälten i svaret, så att de skrivs som i formulären, till exempel `firstName`.

### Logga ut

Servern loggar ut användaren genom att be webbläsaren ta bort cookien. `delete_cookie()` måste få samma inställningar som cookien skapades med. Annars tas den inte bort.

```python
@router.route("/logout", methods=["POST"])
def logout():
    """
    Loggar ut en användare genom att ta bort cookien.
    Endpoint: /api/logout
    Method: POST
    """
    response = jsonify({"success": True})
    response.delete_cookie("jwt", **COOKIE_OPTIONS)
    return response
```

JWT:n i sig gäller fortfarande tills den går ut. Därför är det viktigt att den inte gäller längre än nödvändigt.

## Läs mer

Fler filmer och länkar för gruppen finns under [`Läs mer`](README.md#läs-mer) i gruppens `README.md`.

### Externa resurser

- 📖 [Flask](https://flask.palletsprojects.com/) har guider och API-referens.
- 📖 [Quickstart](https://flask.palletsprojects.com/en/stable/quickstart/) visar hur du skapar och startar en första Flask-applikation.
- 📖 [Modular Applications with Blueprints](https://flask.palletsprojects.com/en/stable/blueprints/) beskriver hur du delar upp en applikation i blueprints.
- 📖 [MongoDB CRUD Operations](https://www.mongodb.com/docs/manual/crud/) går igenom hur du skapar, läser, uppdaterar och tar bort dokument i MongoDB.
- 🌐 [Introduction to JSON Web Tokens](https://www.jwt.io/introduction) förklarar hur en JWT är uppbyggd och när den används.
- 📖 [Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html) från OWASP beskriver hur lösenord bör lagras.

[^python3]: I Windows heter kommandot ofta `python` eller `py` i stället för `python3`. Tidigare stod det `node test.py`, vilket kör JavaScript och inte Python.

[^python-paket]: Frivillig fördjupning: 📖⭐ [uv](https://docs.astral.sh/uv/) är ett snabbare alternativ till pip som även skapar virtuella miljöer och installerar Python-versioner. 🌐⭐ [Poetry](https://python-poetry.org/) hanterar ett projekts beroenden och paketering, och 🌐⭐ [pipx](https://pipx.pypa.io/) installerar Python-program i egna, isolerade miljöer. 🌐⭐ [conda](https://docs.conda.io/) är vanligt inom datavetenskap och kan även installera paket som inte är skrivna i Python. Materialet använder pip eftersom det är Pythons standardverktyg. Se 📖⭐ [Installing Python Modules](https://docs.python.org/3/installing/index.html).

[^systempaket]: Frivillig fördjupning: pacman är pakethanteraren i Manjaro och Arch Linux och installerar program för hela systemet. Manjaros grafiska programhanterare Pamac använder samma paketkällor och kan även hämta program från 📖⭐ [AUR](https://wiki.archlinux.org/title/Arch_User_Repository), där användare delar byggskript. Andra system har egna pakethanterare, till exempel apt i Debian och Ubuntu, dnf i Fedora, 🌐⭐ [Homebrew](https://brew.sh/) i macOS och 📖⭐ [WinGet](https://learn.microsoft.com/windows/package-manager/winget/) i Windows. 🌐⭐ [Flatpak](https://flatpak.org/) installerar program som fungerar i de flesta Linuxdistributioner. Se 📖⭐ [pacman i Arch-wikin](https://wiki.archlinux.org/title/Pacman).

[^pip]: I andra system, eller om du vill hålla projektets paket åtskilda, installerar du paketen med pip i en virtuell miljö. Skapa den med `python3 -m venv .venv` och aktivera den med `source .venv/bin/activate` (i Windows `.venv\Scripts\activate`). Installera sedan paketen med `pip install -r requirements.txt`. Andra verktyg är 📖 [uv](https://docs.astral.sh/uv/), som skapar miljön och installerar paketen åt dig, och 🌐 [Anaconda](https://www.anaconda.com/docs/getting-started/concepts/anaconda-or-miniconda), som även installerar Python. Se 📖 [venv](https://docs.python.org/3/library/venv.html) i Pythons dokumentation och 📖 [PEP 668](https://peps.python.org/pep-0668/), som beskriver varför system som Manjaro stoppar pip utanför virtuella miljöer.

[^debug]: I debugläget kan den som når servern köra Python-kod via felsidorna. Se 📖 [Debug Mode](https://flask.palletsprojects.com/en/stable/quickstart/#debug-mode) i Flask dokumentation.

[^middleware]: Tidigare kallades avsnittet ”Router-funktioner” och använde även ordet middleware-funktioner. I Flask är middleware något annat: kod som körs runt hela applikationen, till exempel `@app.before_request`. Se 📖 [Application Structure and Lifecycle](https://flask.palletsprojects.com/en/stable/lifecycle/).

[^cors]: Se 📖 [Same-origin policy](https://developer.mozilla.org/en-US/docs/Web/Security/Defenses/Same-origin_policy) och 📖 [Cross-Origin Resource Sharing (CORS)](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS) på MDN. Tidigare stod det att paketet heter `python-cors` i pacman. Det heter `python-flask-cors`.

[^sort-keys]: `jsonify` sorterar nycklarna i bokstavsordning och skriver tecken som Å, Ä och Ö som Unicode-escape-sekvenser, till exempel `\u00c5` för Å. Det är giltig JSON, och webbläsaren visar tecknen som vanligt. Se 📖 [JSON](https://flask.palletsprojects.com/en/stable/api/#module-flask.json) i Flask dokumentation.

[^status]: Se 📖 [HTTP response status codes](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status) på MDN.

[^uid]: Tidigare fick nya användare `len(users) + 1` som `uid`, och Read, Update och Delete letade upp användaren på positionen `uid - 1` i listan. När en användare togs bort stämde positionerna inte längre, och två användare kunde få samma `uid`. Nu letar API:et upp användaren med `find_user()`.

[^patch]: Tidigare använde Update metoden `PUT`. `PUT` ersätter hela resursen, medan `PATCH` ändrar delar av den, som här. Se 📖 [PATCH](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods/PATCH) på MDN.

[^miljo]: Tidigare länkade genomgången till Docker-miljön för Node.js, docker-nginx-node-mysql-mongo, som saknar Python.

[^mysql-connector]: Miljöns `requirements.txt` låser även paketens versioner. Tidigare innehöll den `mysql-connector`, ett gammalt paket som inte längre uppdateras. Nu används 💻 [mysql-connector-python](https://pypi.org/project/mysql-connector-python/), som Oracle underhåller. Har du en äldre kopia av miljön hämtar du den senaste versionen. Tidigare stod det även att paketet heter `python-mariadb-connector` i pacman. Det paketet finns inte, och koden använder `python-mysql-connector`.

[^regex]: Se 📖 [`$regex`](https://www.mongodb.com/docs/manual/reference/operator/query/regex/) i MongoDB:s dokumentation.

[^dotenv]: Tidigare hette variablerna `HOST`, `DB`, `USER` och `PASSWORD`. `USER` finns redan i Linux och macOS och innehåller användarnamnet på datorn. `load_dotenv()` skriver inte över befintliga variabler, så anslutningen kunde använda fel användare. Se 💻 [python-dotenv](https://pypi.org/project/python-dotenv/).

[^continent]: Tidigare returnerade `/country/<code>` en lista, och övriga anrop fick statuskoden 200. Tidigare startade servern även på port 8000 utan `debug=True`, så den startade inte om när du sparade.

[^objectid]: Tidigare gjordes svaren om till JSON med `bson.json_util.dumps`, som skriver `_id` som `{"$oid": "..."}`. Landskoderna jämfördes med ett reguljärt uttryck byggt av texten i sökvägen. Då kan besökaren skicka egna reguljära uttryck till databasen.

[^auth]: Tidigare innehöll avsnittet koden från Express-projektet 💻 [docker-nodejs-auth-egytalk](../api-med-express/kod/docker-nodejs-auth-egytalk/) i JavaScript.

[^cost]: Tidigare användes kostnaden 10. PHP använder 12 som standard sedan version 8.4. Paketet `bcrypt` kan även kontrollera lösenord som PHP har hashat med `password_hash()`, så användarna från [PHP och MySQL](../../webbserverprogrammering-1/php/06-php-och-mysql/php-och-mysql.md) kan logga in. Se 💻 [bcrypt](https://pypi.org/project/bcrypt/) och OWASP:s 📖 [Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html).

[^jwt]: Se 📖 [RFC 7519](https://www.rfc-editor.org/rfc/rfc7519.html) och 📖 [PyJWT](https://pyjwt.readthedocs.io/).

[^cookie]: Se 📖 [`Response.set_cookie()`](https://flask.palletsprojects.com/en/stable/api/#flask.Response.set_cookie) i Flask dokumentation och 📖 [Using HTTP cookies](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Cookies) på MDN.

[^world-db]: Originalet hämtade en kopia av databasen från data.egyweb.se och skapade först en tom databas `world`. Se 📖 [Setting Up the world Database](https://dev.mysql.com/doc/world-setup/en/).
