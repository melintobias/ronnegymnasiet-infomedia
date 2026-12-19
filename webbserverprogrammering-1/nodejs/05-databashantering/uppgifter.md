---
titel: Uppgifter i Databashantering med Node.js
kurs: webbserverprogrammering-1
moment: 05-databashantering
typ: uppgift
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: original
taggar: [mariadb, phpmyadmin, sql, relationsdatabas, referensintegritet, join]
licens: CC-BY-NC-SA-4.0
---

# Uppgifter i Databashantering med Node.js

_Webbserverprogrammering 1 · Moment 5 · Databashantering · Uppgift · [Henrik Bygren](https://github.com/ByHe) och [Tobias Melin](https://github.com/melintobias)_

Läs [Databashantering med Node.js](databashantering.md) innan du börjar. Lämna in teorisvaren och redovisa de praktiska uppgifterna enligt lärarens instruktioner. Uppgifter märkta **C-nivå** eller **A-nivå** ger möjlighet att visa kunnande på motsvarande betygsnivå.

Anteckna medan du arbetar hur du planerar, testar och ändrar dina lösningar. Du berättar om det vid den muntliga redovisningen, men lämnar inte in anteckningarna. [Projektarbete med Node.js](../07-slutprojekt/projektarbete.md) visar hur du kan göra.

## Teoriuppgifter

1. Ge exempel på tre andra relationsdatabashanterare än MariaDB och MySQL.
2. Vad är en relationsdatabas?
3. Vad är en post i en databastabell?
4. Vad är ett fält i en databastabell?
5. Förklara begreppen **primärnyckel** (_primary key_) och **främmande nyckel** (_foreign key_). Hur används de för att koppla ihop data i olika tabeller?
6. Vilka är fördelarna och nackdelarna med att ge fält ett **index**?

## Praktiska uppgifter

Fortsätt i projektmappen från moment 4. Starta projektmiljön (💻 [docker-node-mysql-basic](https://github.com/ByHe/docker-node-mysql-basic)) med `docker compose up -d` och öppna phpMyAdmin på `http://localhost:8080`.

### Uppgift 1 · Databasanvändare och rättigheter

Skapa databasanvändaren `world` i phpMyAdmin med värdnamnet `%`, så att även Node.js-containern `node-server` kan ansluta. Ställ in rättigheterna så att användaren `world` **inte** kan köra `DELETE` i databasen `world`. Se [Användare och rättigheter](databashantering.md#användare-och-rättigheter-️).

### Uppgift 2 · Skapa databasen egytalk och tabellerna user och post

- Skapa databasen `egytalk` med kollationeringen `utf8mb4_swedish_ci`, om du inte redan har gjort det.
- Skapa tabellen `user` i `egytalk` enligt strukturen i [genomgången](databashantering.md#tabeller). Lägg till några testanvändare med funktionen `UUID()` och lösenord som är hashade med Node.js och bcrypt.
- Skapa tabellen `post` i `egytalk` enligt tabellen nedan. Skapa sedan [referensintegritet](databashantering.md#referensintegritet) mellan `user.uid` och `post.uid` i phpMyAdmin (**Designer**).
- Lägg till några testinlägg i `post`. Värdet i `uid` måste finnas i tabellen `user`.

| Fältnamn | Typ | Längd | Attribut | Index | A_I |
| --- | --- | --- | --- | --- | --- |
| pid | INT | | UNSIGNED | PRIMARY | ✓ |
| uid | CHAR | 36 | | INDEX | |
| post_txt | TEXT | | | | |
| date | DATETIME | | | | |

A_I står för `AUTO_INCREMENT`. Det gör att `pid` automatiskt får nästa lediga nummer.

### Uppgift 3 · SQL-frågor i databasen world

Gå igenom avsnittet [SQL med en tabell](databashantering.md#sql-med-en-tabell) i genomgången innan du börjar. Testa dina SQL-frågor i phpMyAdmin och spara dem till redovisningen.

1. Skriv en SQL-fråga som hämtar alla länder vars namn slutar på ”land”.
2. Skriv en SQL-fråga som räknar hur många länder som slutar på ”land”.
3. Skriv en SQL-fråga som räknar ut summan av alla länders invånare.
4. **C-nivå.** Skriv en SQL-fråga som hämtar alla städer i Sverige och Finland i bokstavsordning.
5. Skriv en SQL-fråga som hämtar alla länder med en yta (`SurfaceArea`) mellan 500 och 1 000 kvadratkilometer, sorterade efter storlek.
6. Vad gör följande SQL-fråga? **Kör inte frågan** om du inte har gjort uppgift 1, och kör den bara inloggad som `world`.

   ```sql
   DELETE FROM country WHERE Name LIKE 'A%';
   ```

### Uppgift 4 · Skapa tabellen comment med referensintegritet

- Skapa tabellen `comment` i `egytalk`. Välj själv lämplig datatyp och längd där det står ”…” i tabellen nedan.
- Skapa referensintegritet mellan `post` och `comment` (via `pid`) i phpMyAdmin.
- Skapa referensintegritet mellan `user` och `comment` (via `uid`) i phpMyAdmin.
- Lägg till några kommentarer med giltiga värden för `pid` och `uid`. `uid` är id:t för användaren som skrev kommentaren.

| Fältnamn | Typ | Längd | Attribut | Index | A_I |
| --- | --- | --- | --- | --- | --- |
| cid | … | | UNSIGNED | PRIMARY | ✓ |
| pid | … | | UNSIGNED | INDEX | |
| comment_txt | … | … | | | |
| date | … | | | | |
| uid | CHAR | 36 | | INDEX | |

### Uppgift 5 · SQL med JOIN i databasen egytalk

**C-nivå.** Utgå från exemplen i ⭐ [SQL med flera tabeller](databashantering.md#sql-med-flera-tabeller-fördjupning) i genomgången.

1. Skriv en SQL-fråga som hämtar alla statusinlägg från en viss person. Filtrera på ett befintligt `uid` från tabellen `user`.
2. Skriv en SQL-fråga som hämtar alla kommentarer till ett visst inlägg, till exempel `pid` 3, med för- och efternamn på användaren som skrev varje kommentar.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.
