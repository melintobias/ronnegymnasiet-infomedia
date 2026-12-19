---
titel: Uppgifter i API med Express
kurs: extra
moment: api-med-express
typ: uppgift
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [nodejs, express, rest-api, crud, bcrypt, jwt, cookie, mariadb]
licens: CC-BY-NC-SA-4.0
---

# Uppgifter i API med Express

_Extra · API med Express · Uppgift · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Läs [API med Express](api-med-express.md) innan du börjar. Lämna in teorisvaren och redovisa de praktiska uppgifterna enligt lärarens instruktioner. Uppgifter märkta **C-nivå** eller **A-nivå** ger möjlighet att visa kunnande på motsvarande betygsnivå.

## Teoriuppgifter

De fyra första avsnitten repeterar moment 0–3 i [PHP-spåret i Webbserverprogrammering 1](../../webbserverprogrammering-1/README.md).

### Serverskript och exekveringsmiljö

1. Varför måste du öppna PHP-sidor via `localhost` eller `127.0.0.1` i stället för att öppna filerna direkt från datorn i webbläsaren?
2. Ge exempel på två serverskriptspråk.
3. Ge exempel på ett klientskriptspråk.
4. Varför är det viktigt att förstå begreppet _exekveringsmiljö_ när du utvecklar för webben?
5. Förklara begreppen _front-end_ och _back-end_.

### HTML-formulär

1. Vad är ett HTML-formulär?
2. Med vilka metoder kan ett HTML-formulär skicka data?

### Teckenkodning

1. Beskriv likheter och skillnader mellan UTF-8 och ASCII.
2. Om du bara ska skriva ut siffror, behöver du då ange teckenkodningen? Motivera ditt svar.

### Cookies och sessioner

1. Beskriv likheter och skillnader mellan cookies och sessionsvariabler.

### API med Express

1. Vad är Express?
2. Vad är en middleware-funktion?
3. Genomgången installerar paketet `cors`. Varför behövs det?
4. Vad står CRUD för?
   1. Vilka HTTP-metoder, till exempel `GET`, `POST`, `PUT` och `DELETE`, motsvarar de fyra operationerna i ett REST API?
   2. Vilka SQL-satser, till exempel `SELECT`, `INSERT`, `UPDATE` och `DELETE`, motsvarar de fyra operationerna?
5. Vad används filen `.env` till? Vad måste du tänka på när du använder `.env` och Git?
6. bcrypt
   1. Vad är bcrypt?
   2. Vad är ett _salt_, och varför är det viktigt?
7. JWT
   1. Vad står JWT för, och vilka tre delar består en JWT av?
   2. Innehållet i en JWT är oftast bara Base64url-kodat, inte krypterat. Varför kan servern ändå lita på innehållet?

## API med databasen egytalk

Uppgifterna är användbara i slutprojektet i Webbutveckling 2 på de högre betygsnivåerna.

Alla uppgifter utgår från projektet 💻 [docker-nodejs-auth-egytalk](kod/docker-nodejs-auth-egytalk/). Följ 💻 [README](kod/docker-nodejs-auth-egytalk/README.md) för att starta det. Databasen `egytalk` behöver tabellerna `user`, `post` och `comment` från [uppgifterna i moment 5](../../webbserverprogrammering-1/php/05-databashantering/uppgifter.md).

Exempelsvaren nedan är körda med Node.js 26 och MariaDB 11.8 mot testdata. Dina `uid` och datum blir andra.

### Uppgift 1

1. Variablerna `response` och `result` i `www/server/router.mjs` har inte konsekventa namn. Ge dem konsekventa namn.
2. Skapa funktionen `getUserFromUid(uid)`, som hämtar användaren med ett visst `uid` utan lösenordshashen. Låt `getUserFromCookie()` använda den, så att samma kod inte finns på två ställen.[^getuserfromuid]

### Uppgift 2

**C-nivå.** Bara tre middleware-funktioner ska fungera utan inloggning:

- `router.post('/users', ...)`
- `router.post('/auth', ...)`
- `router.post('/logout', ...)`

I stället för att kontrollera cookien i varje skyddad funktion kan du lägga en middleware-funktion efter de tre funktionerna men före de andra:

```js
router.use(async function (req, res, next) {
   // Kontrollera cookien här
})
```

Kontrollera att cookien innehåller en giltig JWT. Anropa i så fall `next()`, så att resten av middleware-funktionerna körs. Annars svarar funktionen med `{ success: false }`.[^router-use]

### Uppgift 3

**C-nivå.**

- **Ändpunkt:** `/api/users/:uid`
- **Metod:** `GET`

Skapa en ändpunkt som returnerar förnamn, efternamn och användarnamn för användaren med ett visst `uid`. Bara inloggade användare ska kunna anropa den.

Anropet kan se ut så här:

```text
http://localhost/api/users/faffa3ed-da9d-4c31-b2a7-6e8f9a0b1c2d
```

Svaret kan se ut så här:

```json
{
    "success": true,
    "userInfo": {
        "uid": "faffa3ed-da9d-4c31-b2a7-6e8f9a0b1c2d",
        "firstName": "Julia",
        "surName": "Mak",
        "userName": "maju"
    }
}
```

### Uppgift 4

**C-nivå.**

- **Ändpunkt:** `/api/posts/:uid`
- **Metod:** `GET`

Skapa en ändpunkt som tar emot ett `uid` och returnerar alla inlägg som personen har skrivit.

Anropet kan se ut så här:

```text
http://localhost/api/posts/faffa3ed-da9d-4c31-b2a7-6e8f9a0b1c2d
```

Svaret kan se ut så här:

```json
{
    "success": true,
    "posts": [
        {
            "pid": 1,
            "uid": "faffa3ed-da9d-4c31-b2a7-6e8f9a0b1c2d",
            "post_txt": "Jag mår bra i dag",
            "date": "2022-10-27T20:22:34.000Z"
        },
        {
            "pid": 3,
            "uid": "faffa3ed-da9d-4c31-b2a7-6e8f9a0b1c2d",
            "post_txt": "Kul fest i går",
            "date": "2022-10-20T19:33:09.000Z"
        }
    ]
}
```

### Uppgift 5

**A-nivå.**

- **Ändpunkt:** `/api/posts/:uid`
- **Metod:** `GET`

Utöka ändpunkten från uppgift 4 så att den även returnerar personens namn och kommentarerna till varje inlägg. Svaret ska visa vem som skrev varje kommentar och när.

Algoritm:

1. Hämta personens alla inlägg och spara dem i arrayen `posts`.
2. Loopa igenom `posts` och hämta kommentarerna till varje inlägg.
3. Lägg kommentarerna i inlägget under en ny nyckel, till exempel `comments`.

Svaret kan se ut så här:

```json
{
    "success": true,
    "userInfo": {
        "firstName": "Julia",
        "surName": "Mak"
    },
    "posts": [
        {
            "pid": 1,
            "uid": "faffa3ed-da9d-4c31-b2a7-6e8f9a0b1c2d",
            "post_txt": "Jag mår bra i dag",
            "date": "2022-10-27T20:22:34.000Z",
            "comments": [
                {
                    "cid": 1,
                    "pid": 1,
                    "comment_txt": "Skönt att höra!",
                    "date": "2022-10-27T21:05:10.000Z",
                    "uid": "79a8c722-887a-492a-8f4e-3d5b6c7e8f90",
                    "firstName": "Eva",
                    "surName": "Hansson"
                }
            ]
        },
        {
            "pid": 3,
            "uid": "faffa3ed-da9d-4c31-b2a7-6e8f9a0b1c2d",
            "post_txt": "Kul fest i går",
            "date": "2022-10-20T19:33:09.000Z",
            "comments": [
                {
                    "cid": 2,
                    "pid": 3,
                    "comment_txt": "Det var det!",
                    "date": "2022-10-21T09:12:44.000Z",
                    "uid": "1180012d-57f3-4dc4-9a1e-0c2f6d1b7a10",
                    "firstName": "Henrik",
                    "surName": "Bygren"
                },
                {
                    "cid": 3,
                    "pid": 3,
                    "comment_txt": "Håller med.",
                    "date": "2022-10-21T11:30:02.000Z",
                    "uid": "72036e5c-517d-11ed-bdc3-0242ac120002",
                    "firstName": "Felix",
                    "surName": "Fellert"
                }
            ]
        }
    ]
}
```

### Uppgift 6

**A-nivå.**

- **Ändpunkt:** `/api/posts`
- **Metod:** `GET`

Skapa en ändpunkt som returnerar alla inlägg med kommentarer. Svaret ska visa vem som skrev varje inlägg och kommentar och när.

Anropet kan se ut så här:

```text
http://localhost/api/posts
```

Början av svaret kan se ut så här:

```json
{
    "success": true,
    "posts": [
        {
            "pid": 1,
            "uid": "faffa3ed-da9d-4c31-b2a7-6e8f9a0b1c2d",
            "post_txt": "Jag mår bra i dag",
            "date": "2022-10-27T20:22:34.000Z",
            "firstName": "Julia",
            "surName": "Mak",
            "comments": [
                {
                    "cid": 1,
                    "pid": 1,
                    "comment_txt": "Skönt att höra!",
                    "date": "2022-10-27T21:05:10.000Z",
                    "uid": "79a8c722-887a-492a-8f4e-3d5b6c7e8f90",
                    "firstName": "Eva",
                    "surName": "Hansson"
                }
            ]
        },
        {
            "pid": 2,
            "uid": "1180012d-57f3-4dc4-9a1e-0c2f6d1b7a10",
            "post_txt": "I morgon åker vi till Mallis",
            "date": "2022-10-30T05:12:00.000Z",
            "firstName": "Henrik",
            "surName": "Bygren",
            "comments": []
        }
    ]
}
```

### Uppgift 7

Se till att ändpunkternas inlägg och kommentarer sorteras efter datum.

[^getuserfromuid]: Tidigare bad uppgiften dig att refaktorisera funktionerna `getUserFromCookie` och `getUserFromUid`, men `getUserFromUid` finns inte i projektet.

[^router-use]: Tidigare föreslog uppgiften `router.get('/*', ...)`. Express 5 kräver att jokertecken har ett namn, och `router.get()` gäller bara anrop med metoden `GET`. `router.use()` gäller alla metoder. Se 📖 [Migrating to Express 5](https://expressjs.com/en/guide/migrating-5/).
