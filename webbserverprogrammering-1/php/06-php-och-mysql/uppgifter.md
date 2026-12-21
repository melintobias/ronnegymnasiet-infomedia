---
titel: Uppgifter i PHP och MySQL
kurs: webbserverprogrammering-1
moment: 06-php-och-mysql
typ: uppgift
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: original
taggar: [php, pdo, mariadb, sql-injektion, api, json, mvc]
licens: CC-BY-NC-SA-4.0
---

# Uppgifter i PHP och MySQL

_Webbserverprogrammering 1 · Moment 6 · PHP och MySQL · Uppgift · [Henrik Bygren](https://github.com/ByHe) och [Tobias Melin](https://github.com/melintobias)_

Läs [PHP och MySQL](php-och-mysql.md) innan du börjar. Lämna in teorisvaren och redovisa de praktiska uppgifterna enligt lärarens instruktioner. Uppgifter märkta **C-nivå** eller **A-nivå** ger möjlighet att visa kunnande på motsvarande betygsnivå.

Anteckna medan du arbetar hur du planerar, testar och ändrar dina lösningar. Du berättar om det vid den muntliga redovisningen, men lämnar inte in anteckningarna. [Projektarbete](../07-slutprojekt/projektarbete.md) visar hur du kan göra.

## Teoriuppgifter

1. Vad är en SQL-injektion?
2. Hur kan du skydda dig mot SQL-injektioner?
3. Varför är det bra att lägga databaskoden i en egen fil i stället för på sidan som visar resultatet?

## Praktiska uppgifter

### Uppgift 1

Skriv ett PHP-program som skriver ut alla städer i databasen `world` som börjar på bokstaven Z.

### Uppgift 2

Skapa en enkel webbplats där besökaren kan söka efter städer. Visa stadens namn och antal invånare, sorterat efter namn.

Lägg SQL-frågan i en egen funktion, till exempel `getCitiesByName()`, i `www/model/worldFunctions.php`. Sidan ska anropa funktionen och får inte innehålla någon SQL. Se [Lägg databaskoden i en egen fil](php-och-mysql.md#lägg-databaskoden-i-en-egen-fil-️). Förklara vid redovisningen vad varje fil ansvarar för.

### Uppgift 3

Skapa en enkel webbplats där besökaren kan lägga till användare i tabellen `user`.

### Uppgift 4

**C-nivå.** Utgå från en uppgift i moment 3 eller 4. Skapa en webbplats där olika användare kan logga in. Hämta användarna från tabellen `user` i databasen `egytalk`.

## API:er med databasen world

### Uppgift 5

Skapa ett API som returnerar namn, antal invånare och landskod för alla länder som JSON. Genomgången och filmen om API:er visar hur.

### Uppgift 6

Skapa ett API som ovan, men som tar emot parametern `name` och returnerar alla länder vars namn börjar på värdet. Filmen visar hur. Anropet kan se ut så här:

```text
http://localhost/api/getcountriesbyname.php?name=sw
```

### Uppgift 7

Skapa ett API som tar emot en landskod och returnerar alla städer i landet som JSON. Välj själv vilka uppgifter om städerna som ska ingå. Anropet kan se ut så här:

```text
http://localhost/api/getcities.php?code=swe
```

## API:er med databasen egytalk

Uppgifterna är användbara i slutprojektet i Webbutveckling 2 på de högre betygsnivåerna.

Utgå från ⭐ [MVC](php-och-mysql.md#mvc-separera-logiken-fördjupning). Modellen är klassen `DbEgyTalk` eller funktionerna i `dbFunctions.php` från genomgången. Kontrollerna är API:erna som du skapar.

### Uppgift 8

**C-nivå.** Skapa metoden `getUserFromUid($uid)` i `DbEgyTalk.php`, eller funktionen `getUserFromUid($db, $uid)` i `dbFunctions.php`. Den liknar metoden `auth()`, men returnerar inte lösenordshashen.

Metoden är svår att testa innan du har ett projekt som använder den. Den behövs för projekt som kräver inloggning, till exempel slutprojektet EGY Talk.

### Uppgift 9

**C-nivå.** Skapa ett API som tar emot ett `uid` och returnerar alla inlägg som personen har skrivit. Svaret kan se ut så här:

```json
[
    {
        "pid": 1,
        "uid": "faffa3ed-da9d-4c31-b2a7-6e8f9a0b1c2d",
        "post_txt": "Jag mår bra i dag",
        "date": "2022-10-27 20:22:34"
    },
    {
        "pid": 3,
        "uid": "faffa3ed-da9d-4c31-b2a7-6e8f9a0b1c2d",
        "post_txt": "Kul fest i går",
        "date": "2022-10-20 19:33:09"
    }
]
```

### Uppgift 10

**A-nivå.** Ändra API:et från uppgift 9 så att det även returnerar kommentarerna till varje inlägg. Svaret ska visa vem som skrev varje kommentar och när.

Algoritm:

1. Hämta personens alla inlägg och spara dem i arrayen `$posts`.
2. Loopa igenom `$posts` och hämta kommentarerna till varje inlägg.
3. Lägg kommentarerna i inlägget under en ny nyckel, till exempel `comments`.

Anropet kan se ut så här:

```text
http://localhost/api/getpostsbyuid.php?uid=faffa3ed-da9d-4c31-b2a7-6e8f9a0b1c2d
```

Svaret kan se ut så här:

```json
[
    {
        "pid": 1,
        "uid": "faffa3ed-da9d-4c31-b2a7-6e8f9a0b1c2d",
        "post_txt": "Jag mår bra i dag",
        "date": "2022-10-27 20:22:34",
        "comments": [
            {
                "cid": 1,
                "pid": 1,
                "comment_txt": "Skönt att höra!",
                "date": "2022-10-27 21:05:10",
                "uid": "79a8c722-887a-492a-8f4e-3d5b6c7e8f90",
                "firstname": "Eva",
                "surname": "Hansson"
            }
        ]
    },
    {
        "pid": 3,
        "uid": "faffa3ed-da9d-4c31-b2a7-6e8f9a0b1c2d",
        "post_txt": "Kul fest i går",
        "date": "2022-10-20 19:33:09",
        "comments": [
            {
                "cid": 2,
                "pid": 3,
                "comment_txt": "Det var det!",
                "date": "2022-10-21 09:12:44",
                "uid": "1180012d-57f3-4dc4-9a1e-0c2f6d1b7a10",
                "firstname": "Henrik",
                "surname": "Bygren"
            },
            {
                "cid": 3,
                "pid": 3,
                "comment_txt": "Håller med.",
                "date": "2022-10-21 11:30:02",
                "uid": "72036e5c-517d-11ed-bdc3-0242ac120002",
                "firstname": "Felix",
                "surname": "Fellert"
            }
        ]
    }
]
```

### Uppgift 11

**A-nivå.** Skapa ett API som returnerar alla inlägg med kommentarer. Svaret ska visa vem som skrev varje inlägg och kommentar och när.

Anropet kan se ut så här:

```text
http://localhost/api/getallposts.php
```

Början av svaret kan se ut så här:

```json
[
    {
        "pid": 5,
        "uid": "1180012d-57f3-4dc4-9a1e-0c2f6d1b7a10",
        "post_txt": "Mycket för lite",
        "date": "2022-11-02 07:55:58",
        "firstname": "Henrik",
        "surname": "Bygren",
        "comments": [
            {
                "cid": 4,
                "pid": 5,
                "comment_txt": "Haha, sant.",
                "date": "2022-11-02 08:10:31",
                "uid": "faffa3ed-da9d-4c31-b2a7-6e8f9a0b1c2d",
                "firstname": "Julia",
                "surname": "Mak"
            }
        ]
    },
    {
        "pid": 4,
        "uid": "79a8c722-887a-492a-8f4e-3d5b6c7e8f90",
        "post_txt": "Det här tycker jag fler borde läsa",
        "date": "2022-11-01 23:55:21",
        "firstname": "Eva",
        "surname": "Hansson",
        "comments": []
    }
]
```

### Uppgift 12

Se till att API:ernas inlägg och kommentarer sorteras efter datum.[^format]

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

[^format]: Tidigare visade exemplen datum som `2022-10-27T15:01:54.000Z` och svaret i uppgift 9 låg under nyckeln `posts`. Det formatet kommer från ett API skrivet i JavaScript. PHP och PDO returnerar datum från MariaDB som `2022-10-27 20:22:34`. Exemplen här är körda med PHP 8.5 och MariaDB 11.8.
