---
titel: Uppgifter i Databashantering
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
taggar: [databaser, sql, mariadb, phpmyadmin, join, referensintegritet]
licens: CC-BY-NC-SA-4.0
---

# Uppgifter i Databashantering

_Webbserverprogrammering 1 · Moment 5 · Databashantering · Uppgift · [Henrik Bygren](https://github.com/ByHe) och [Tobias Melin](https://github.com/melintobias)_

Läs [Databashantering](databashantering.md) innan du börjar. Lämna in teorisvaren och redovisa de praktiska uppgifterna enligt lärarens instruktioner. Uppgifter märkta **C-nivå** eller **A-nivå** ger möjlighet att visa kunnande på motsvarande betygsnivå.

Anteckna medan du arbetar hur du planerar, testar och ändrar dina lösningar. Du berättar om det vid den muntliga redovisningen, men lämnar inte in anteckningarna. [Projektarbete](../07-slutprojekt/projektarbete.md) visar hur du kan göra.

## Teoriuppgifter

1. Ge exempel på tre andra databashanterare än MariaDB och MySQL.
2. Vad är en relationsdatabas?
3. Vad är en post?
4. Vad är ett fält?
5. Förklara begreppen _primärnyckel_ och _främmande nyckel_. Hur används de för att koppla ihop data i olika tabeller?
6. Vilka är fördelarna och nackdelarna med att ge fält ett _index_?

## Praktiska uppgifter

Fortsätt i samma projektmapp som i moment 3 och 4. Databaserna sparas i projektets mapp `db` och följer inte med till en ny kopia av docker-lemp-v-2.x.

### Uppgift 1

Ändra rättigheterna så att användaren `world` inte kan köra `DELETE` i databasen `world`.

### Uppgift 2

- Skapa databasen `egytalk` om du inte redan har gjort det.
- Skapa tabellen `user` i `egytalk` som i [genomgången](databashantering.md#skapa-en-databas-med-tabeller).
- Skapa tabellen `post` i `egytalk` enligt tabellen nedan. Skapa sedan [referensintegritet](databashantering.md#referensintegritet) mellan `post` och `user` i phpMyAdmin.
- Lägg till några poster i `post`. Värdet i `uid` måste finnas i tabellen `user`.

| Fältnamn | Typ | Längd | Attribut | Index | A_I |
| --- | --- | --- | --- | --- | --- |
| pid | INT | | UNSIGNED | PRIMARY | ✓ |
| uid | CHAR | 36 | | INDEX | |
| post_txt | TEXT | | | | |
| date | DATETIME | | | | |

A_I står för `AUTO_INCREMENT`. Det gör att `pid` automatiskt får nästa lediga nummer.

### Uppgift 3

Använd databasen `world`. Frågorna i [SQL med en tabell](databashantering.md#sql-med-en-tabell) hjälper dig att lösa uppgifterna.

1. Skriv en fråga som hämtar alla länder vars namn slutar på ”land”.
2. Skriv en fråga som räknar hur många länder som slutar på ”land”.
3. Skriv en fråga som räknar ut summan av alla länders invånare.
4. **C-nivå.** Skriv en fråga som hämtar alla städer i Sverige och Finland i bokstavsordning.
5. Skriv en fråga som hämtar alla länder med en yta mellan 500 och 1 000 kvadratkilometer, sorterade efter storlek.
6. Vad gör följande fråga? Kör den bara inloggad som `world`, och bara om du har gjort uppgift 1.

   ```sql
   DELETE FROM country WHERE Name LIKE 'A%';
   ```

### Uppgift 4

- Skapa tabellen `comment` i `egytalk`. Välj själv typ och längd där det står ”…” i tabellen nedan.
- Skapa referensintegritet mellan `post` och `comment` i phpMyAdmin.
- Skapa referensintegritet mellan `user` och `comment` i phpMyAdmin.
- Lägg till några kommentarer. `uid` är id:t för personen som kommenterar inlägget, och `pid` är id:t för inlägget.

| Fältnamn | Typ | Längd | Attribut | Index | A_I |
| --- | --- | --- | --- | --- | --- |
| cid | … | | UNSIGNED | PRIMARY | ✓ |
| pid | … | | UNSIGNED | INDEX | |
| comment_txt | … | … | | | |
| date | … | | | | |
| uid | CHAR | 36 | | INDEX | |

### Uppgift 5

**C-nivå.** Använd databasen `egytalk` och läs ⭐ [SQL med flera tabeller](databashantering.md#sql-med-flera-tabeller-fördjupning).

1. Skriv en fråga som hämtar alla inlägg från en viss användare. Välj ett `uid` från tabellen `user`.
2. Skriv en fråga som hämtar alla kommentarer till inlägget med `pid` 3.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.
