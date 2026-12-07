## Teoriuppgifter

*Lämnas in dessa uppgifter i Fronter.\*

1.  Ge exempel på 3 andra databashanterare förutom MySQL.

2.  Vad är en relationsdatabas?

3.  Vad är en post?

4.  Vad är ett fält

5.  Förklara begreppen ***primärnyckel*** och ***främmande nyckel***. Hur används dessa för att koppla ihop data i olika tabeller?

6.  Vad är fördelar respektive nackdelar med att tilldela fält ***index***?

## Praktiska uppgifter

När du är färdig med uppgifterna skall dessa redovisas för din lärare. Se till att du blir markerad som färdig i fronter.

### Uppgift 1

#### *Ändra så att användaren world inte kan köra DELETE på databasen world.*

### Uppgift 2

- Skapa databasen *egytalk* om du inte redan gjort detta.

- Skapa tabellen *user* i databasen *egytalk* på det sätt vi gått igenom.

- Skapa tabellen *post* i databasen *egytalk* enligt nedan. Skapa sedan referensintegritet mellan tabellerna *post* och *user* i phpMyAdmin.

- Lägg även till ett antal poster i tabellen post. Tänk på att uid blir måste matcha mellan tabellerna.

|          |          |             |          |         |     |
|----------|----------|-------------|----------|---------|-----|
| Fältnamn | Typ      | Längd/Värde | Attribut | Index   | A_I |
| pid      | INT      |             | UNSIGNED | PRIMARY | X   |
| uid      | CHAR     | 36          |          | INDEX   |     |
| post_txt | TEXT     |             |          |         |     |
| date     | DATETIME |             |          |         |     |

### Uppgift 3

*Innan du börjar med dessa uppgifter bör du gå igenom "SQL med en tabell" i teorin. Där finns en mängd färdiga SQL-frågor som du kan ha hjälp av för att besvara frågorna nedan.*

#### Skriv en fråga som filtrerar ut alla länder som slutar med ”land”.

#### Skriv en fråga som beräknar hur många länder som slutar med ”land”.

#### Skriv en fråga som beräknar summan av alla länders invånare.

#### ⬈Skriv en fråga som sorterar alla städer i sverige och finland i bokstavsordning.

#### Skriv en fråga som visar alla länder med en yta mellan 500 och 1000 sorterade i storleksordning.

6.  Vad gör följande fråga? Kör INTE frågan om du inte gjort uppgift 1.\
    DELETE FROM country WHERE Name LIKE 'A%'

### Uppgift 4

- Skapa tabellen *comment* i databasen *egytalk*. Du skall ***själv välja*** vilka egenskaper de olika fälten skall tilldelas där jag markerat med "…".

- Skapa sedan referensintegritet mellan tabellerna *post* och *comment* i phpMyAdmin.

- Skapa sedan referensintegritet mellan tabellerna *user* och *comment* i phpMyAdmin.

- Lägg även till några kommentarer i tabellen och ange rätt *uid*. *uid* är den personen som kommenterat en annan användares postad text.

| Fältnamn    | Typ  | Längd/Värde | Attribut | Index   | A_I |
|-------------|------|-------------|----------|---------|-----|
| cid         | …    |             | UNSIGNED | PRIMARY | x   |
| pid         | …    |             | UNSIGNED | INDEX   |     |
| comment_txt | …    | …           |          |         |     |
| date        | …    |             |          |         |     |
| uid         | CHAR | 36          |          | INDEX   |     |

### ⬈Uppgift 5

1.  Skriv en fråga som visar alla statusinlägg från person med uid = …. Där punkterna ersätts med ett uid från tabellen user.

2.  Skriv en fråga som visar alla kommentarer till ett postat inlägg med pid = 3.
