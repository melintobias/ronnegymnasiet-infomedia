---
titel: Uppgifter i Node.js, Express och MariaDB
kurs: webbserverprogrammering-1
moment: 06-nodejs-och-mariadb
typ: uppgift
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: original
taggar: [nodejs, express, mysql2, mariadb, sql-injektion, api, json, mvc]
licens: CC-BY-NC-SA-4.0
---

# Uppgifter i Node.js, Express och MariaDB

_Webbserverprogrammering 1 · Moment 6 · Node.js, Express och MariaDB · Uppgift · [Henrik Bygren](https://github.com/ByHe) och [Tobias Melin](https://github.com/melintobias)_

Läs [Node.js, Express och MariaDB](nodejs-och-mariadb.md) innan du börjar. Lämna in teorisvaren och redovisa de praktiska uppgifterna enligt lärarens instruktioner. Uppgifter märkta **C-nivå** eller **A-nivå** ger möjlighet att visa kunnande på motsvarande betygsnivå.

Anteckna medan du arbetar hur du planerar, testar och ändrar dina lösningar. Du berättar om det vid den muntliga redovisningen, men lämnar inte in anteckningarna. [Projektarbete med Node.js](../07-slutprojekt/projektarbete.md) visar hur du kan göra.

## Teoriuppgifter

1. Vad är en SQL-injektion?
2. Hur skyddar du dig mot SQL-injektioner i Node.js när du använder `mysql2/promise` och `pool.execute()`?
3. Varför är det bra att lägga databaskoden i en egen fil i stället för i routen som visar resultatet?

## Praktiska uppgifter

Fortsätt i projektmappen från moment 5, där databaserna och databasanvändarna finns. Du använder fortfarande projektmappen från 💻 [nodejs-moment_3-mall](https://github.com/ByHe/nodejs-moment_3-mall).

### Uppgift 1: Städer på Z

Skapa en route i Express och en EJS-vy som hämtar och skriver ut alla städer i databasen `world` som börjar på bokstaven Z. Utgå från exemplet i [Hämta data från databasen](nodejs-och-mariadb.md#hämta-data-från-databasen).

### Uppgift 2: Sök efter städer

Skapa en enkel webbplats där besökaren kan söka efter städer i databasen `world`. Du behöver ett formulär i EJS och en POST-route i `server.js`. Visa stadens namn och antal invånare, sorterat efter namn. Använd förberedda frågor med `?` som i [Söka i databasen](nodejs-och-mariadb.md#söka-i-databasen).

Lägg SQL-frågan i en egen funktion, till exempel `getCitiesByName()`, i `www/models/worldModel.js`. Routen ska anropa funktionen och får inte innehålla någon SQL. Se [Lägg databaskoden i en egen fil](nodejs-och-mariadb.md#lägg-databaskoden-i-en-egen-fil-️). Förklara vid redovisningen vad varje fil ansvarar för.

### Uppgift 3: Registrera användare i egytalk

Skapa ett registreringsformulär i EJS och en POST-route som lägger till användare i tabellen `user` i databasen `egytalk`. Skapa `uid` med SQL-funktionen `UUID()` och hasha lösenordet med `bcrypt.hash()` innan det sparas. Se [Lägga till data i en tabell](nodejs-och-mariadb.md#lägga-till-data-i-en-tabell).

### Uppgift 4: Inloggning mot egytalk

**C-nivå.** Utgå från en inloggningsuppgift i moment 3 eller 4, men byt ut den hårdkodade användarlistan mot tabellen `user` i databasen `egytalk`. Kontrollera lösenordet med `bcrypt.compare()` och skapa ett nytt sessions-id med `req.session.regenerate()` när inloggningen lyckas. Se [Inloggning och utloggning](nodejs-och-mariadb.md#inloggning-och-utloggning).

## API:er med databasen world

### Uppgift 5: Alla länder som JSON

Skapa en API-route, till exempel `GET /api/countries`, som returnerar namn, antal invånare och landskod för alla länder som JSON med `res.json()`. Se ⭐ [REST API med Express](nodejs-och-mariadb.md#rest-api-med-express-fördjupning).

### Uppgift 6: Sök länder med en frågeparameter

Skapa en API-route som tar emot frågeparametern `name` (`req.query.name`) och returnerar alla länder vars namn börjar på värdet som JSON. Anropet kan se ut så här:

```text
http://localhost/api/countries/search?name=sw
```

### Uppgift 7: Städer i ett land

Skapa en API-route som tar emot en landskod, som frågeparameter (`req.query.code`) eller routeparameter (`req.params.code`), och returnerar alla städer i landet som JSON. Anropet kan se ut så här:

```text
http://localhost/api/cities?code=swe
```

## API:er och MVC med databasen egytalk

Uppgifterna är användbara i slutprojektet EGY Talk på de högre betygsnivåerna.

Utgå från ⭐ [MVC](nodejs-och-mariadb.md#renodlad-back-end-med-mvc-fördjupning). Lägg databasfunktionerna i modellen `www/models/egytalkModel.js`. Låt routes eller kontroller i `www/routes/` (eller `www/controllers/`) anropa modellen och svara med JSON via `res.json()`.

### Uppgift 8: Modellfunktionen getUserFromUid(uid)

**C-nivå.** Skapa den asynkrona funktionen `export async function getUserFromUid(uid)` i `www/models/egytalkModel.js`. Den ska hämta användarens `uid`, `firstname`, `surname` och `username` för ett visst `uid`, men inte lösenordshashen. Funktionen behövs i slutprojektet för att hämta uppgifter om inloggade användare.

### Uppgift 9: Alla inlägg av en användare

**C-nivå.** Skapa en API-route, till exempel `GET /api/users/:uid/posts`, som tar emot ett `uid` och returnerar alla inlägg som personen har skrivit som JSON.[^route] Svaret kan se ut så här:

```json
[
  {
    "pid": 3,
    "uid": "4f999910-585e-11ed-807c-0242ac1e0003",
    "post_txt": "Kalle!",
    "date": "2022-10-27T15:01:54.000Z"
  },
  {
    "pid": 8,
    "uid": "4f999910-585e-11ed-807c-0242ac1e0003",
    "post_txt": "Skall på konsert i kväll. Häng på!",
    "date": "2022-11-01T17:39:15.000Z"
  }
]
```

### Uppgift 10: Inlägg med kommentarer för en användare

**A-nivå.** Bygg vidare på uppgift 9 så att API:et även returnerar kommentarerna till varje inlägg, med förnamn, efternamn och tidpunkt för varje kommentar.

Algoritm i modellen eller kontrollern:

1. Hämta personens alla inlägg och spara dem i arrayen `posts` (`await getPostsByUid(uid)`).
2. Loopa igenom `posts`, till exempel med `for (const post of posts)`.
3. Hämta kommentarerna till varje inlägg (`post.pid`), med `user.firstname` och `user.surname` via `JOIN`.
4. Lägg kommentarerna i inlägget med `post.comments = comments` innan du skickar svaret med `res.json(posts)`.

Anropet kan se ut så här:

```text
http://localhost/api/users/4f999910-585e-11ed-807c-0242ac1e0003/posts
```

Svaret kan se ut så här:

```json
[
  {
    "pid": 3,
    "uid": "4f999910-585e-11ed-807c-0242ac1e0003",
    "post_txt": "Kalle!",
    "date": "2022-10-27T15:01:54.000Z",
    "comments": [
      {
        "cid": 2,
        "pid": 3,
        "uid": "ffa6fbc4-59bf-11ed-bf0e-0242ac1f0002",
        "comment_txt": "Bra",
        "date": "2022-11-02T07:27:15.000Z",
        "firstname": "Lisa",
        "surname": "Svensson"
      }
    ]
  },
  {
    "pid": 8,
    "uid": "4f999910-585e-11ed-807c-0242ac1e0003",
    "post_txt": "Skall på konsert i kväll. Häng på!",
    "date": "2022-11-01T17:39:15.000Z",
    "comments": [
      {
        "cid": 3,
        "pid": 8,
        "uid": "4f998b98-585e-11ed-807c-0242ac1e0003",
        "comment_txt": "Test 1",
        "date": "2022-11-02T09:07:51.000Z",
        "firstname": "Henrik",
        "surname": "Bygren"
      },
      {
        "cid": 5,
        "pid": 8,
        "uid": "9d6e1ae5-59ea-11ed-a460-0242c0a81002",
        "comment_txt": "Jepp! Du har rätt.",
        "date": "2022-12-02T08:24:17.000Z",
        "firstname": "Björn",
        "surname": "Åberg"
      }
    ]
  }
]
```

### Uppgift 11: Alla inlägg med kommentarer

**A-nivå.** Skapa en API-route, `GET /api/posts`, som returnerar alla inlägg i `egytalk` med skribentens `firstname` och `surname` och kommentarerna till varje inlägg som JSON.

Anropet kan se ut så här:

```text
http://localhost/api/posts
```

Svaret kan se ut så här:

```json
[
  {
    "pid": 3,
    "uid": "4f999910-585e-11ed-807c-0242ac1e0003",
    "post_txt": "Kalle!",
    "date": "2022-10-27T15:01:54.000Z",
    "firstname": "Anders",
    "surname": "Larsson",
    "comments": [
      {
        "cid": 2,
        "pid": 3,
        "uid": "ffa6fbc4-59bf-11ed-bf0e-0242ac1f0002",
        "comment_txt": "Bra",
        "date": "2022-11-02T07:27:15.000Z",
        "firstname": "Lisa",
        "surname": "Svensson"
      }
    ]
  },
  {
    "pid": 1,
    "uid": "4f998b98-585e-11ed-807c-0242ac1e0003",
    "post_txt": "Hej",
    "date": "2022-10-30T15:01:02.000Z",
    "firstname": "Henrik",
    "surname": "Bygren",
    "comments": [
      {
        "cid": 1,
        "pid": 1,
        "uid": "4f998b98-585e-11ed-807c-0242ac1e0003",
        "comment_txt": "Kommentar från Henrik Bygren eller...",
        "date": "2022-11-02T07:20:22.000Z",
        "firstname": "Henrik",
        "surname": "Bygren"
      },
      {
        "cid": 6,
        "pid": 1,
        "uid": "4f998b98-585e-11ed-807c-0242ac1e0003",
        "comment_txt": "asdas",
        "date": "2024-01-24T08:14:32.000Z",
        "firstname": "Henrik",
        "surname": "Bygren"
      }
    ]
  },
  {
    "pid": 5,
    "uid": "ffa6fbc4-59bf-11ed-bf0e-0242ac1f0002",
    "post_txt": "Bra skrivet.",
    "date": "2022-11-01T08:36:51.000Z",
    "firstname": "Lisa",
    "surname": "Svensson",
    "comments": [
      {
        "cid": 4,
        "pid": 5,
        "uid": "4556c7b3-59c0-11ed-bf0e-0242ac1f0002",
        "comment_txt": "Kul det du skriver!",
        "date": "2022-12-02T09:21:52.000Z",
        "firstname": "Filip",
        "surname": "Älgström"
      }
    ]
  },
  {
    "pid": 6,
    "uid": "ffa6fea0-59bf-11ed-bf0e-0242ac1f0002",
    "post_txt": "Intressant inlägg!",
    "date": "2022-11-01T09:36:51.000Z",
    "firstname": "Mia",
    "surname": "Johansson",
    "comments": []
  },
  {
    "pid": 7,
    "uid": "ffa6fea0-59bf-11ed-bf0e-0242ac1f0002",
    "post_txt": "KOmmer hem idag.",
    "date": "2022-11-01T08:39:15.000Z",
    "firstname": "Mia",
    "surname": "Johansson",
    "comments": []
  },
  {
    "pid": 8,
    "uid": "4f999910-585e-11ed-807c-0242ac1e0003",
    "post_txt": "Skall på konsert i kväll. Häng på!",
    "date": "2022-11-01T17:39:15.000Z",
    "firstname": "Anders",
    "surname": "Larsson",
    "comments": [
      {
        "cid": 3,
        "pid": 8,
        "uid": "4f998b98-585e-11ed-807c-0242ac1e0003",
        "comment_txt": "Test 1",
        "date": "2022-11-02T09:07:51.000Z",
        "firstname": "Henrik",
        "surname": "Bygren"
      },
      {
        "cid": 5,
        "pid": 8,
        "uid": "9d6e1ae5-59ea-11ed-a460-0242c0a81002",
        "comment_txt": "Jepp! Du har rätt.",
        "date": "2022-12-02T08:24:17.000Z",
        "firstname": "Björn",
        "surname": "Åberg"
      }
    ]
  },
  {
    "pid": 9,
    "uid": "4556c4c5-59c0-11ed-bf0e-0242ac1f0002",
    "post_txt": "Hej Test",
    "date": "2023-03-31T08:49:47.000Z",
    "firstname": "Ajna",
    "surname": "Andersson",
    "comments": []
  },
  {
    "pid": 10,
    "uid": "79e89465-5b5b-11ed-9e4f-0242c0a82002",
    "post_txt": "Jobbigt med SQL-prov!!",
    "date": "2023-05-15T08:17:48.000Z",
    "firstname": "Börje",
    "surname": "Nilsson",
    "comments": []
  },
  {
    "pid": 11,
    "uid": "ffa6fbc4-59bf-11ed-bf0e-0242ac1f0002",
    "post_txt": "Jag skall gå på Studentbalen om ni andra går.",
    "date": "2023-05-07T08:13:18.000Z",
    "firstname": "Lisa",
    "surname": "Svensson",
    "comments": []
  },
  {
    "pid": 12,
    "uid": "4556c4c5-59c0-11ed-bf0e-0242ac1f0002",
    "post_txt": "Kul!",
    "date": "2024-02-05T09:27:53.000Z",
    "firstname": "Ajna",
    "surname": "Andersson",
    "comments": []
  }
]
```

### Uppgift 12: Sortera efter datum

Se till att API:ernas inlägg och kommentarer sorteras efter datum.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

[^route]: Även `GET /api/posts/:uid` och `GET /api/posts?uid=...` är tänkbara. Den första krockar med `GET /api/posts/:pid` i genomgången, eftersom Express inte kan skilja ett `uid` från ett `pid` i adressen. Den andra krockar med `GET /api/posts` i uppgift 11 om routen inte kontrollerar parametern.
