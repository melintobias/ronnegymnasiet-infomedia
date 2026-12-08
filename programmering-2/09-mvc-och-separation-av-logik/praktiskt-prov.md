# Objektorienterad-spelprogrammering med MVC

## Praktiskt prov

Gör klart "[<u>Uppgifter på distans/lektionstid</u>](#aly2c3vsxxe)" och lämna in projektet i ITs Learning.

Provet sker onsdag (29/4).

För betyg B-A kommer arbetet även ske i den egna GameView-klass. Se Moment 9.

Du kommer under provet att

- förändra i klasserna och lägga till funktionalitet.

- skapa nya klasser

- kommentera koden

- inte ha tillgång till internet

**Exportera projektet efter allt är klart som "Archive File" och lämna in på ITs Learning.**

## Uppgifter på distans/lektionstid

De klasser ni skall arbeta med är ***Entity*** och ***GameController***. Övriga klasser ska inte förändras. Om så skulle krävas skall ni ***kontakta läraren***.

Klassen ***Test.java*** får ni gärna använda för att testa olika saker i. Gör detta först efter det att ni löst **uppgift 2**.

**Exportera projektet efter allt är klart som "Archive File" och lämna in på ITs Learning.**

### UPPGIFT 1

Importera projektet till Eclipse.

Byt namn på projektet med "Refractor" till MVC-OOP-Prov-Namn.

**Exportera projektet efter allt är klart som "Archive File" och lämna in på ITs Learning.**

### UPPGIFT 2

Tänk på att ***Sprite*** är den abstrakta klass och ***Entity*** den "konkreta" klassen.

Skapa en lösning i klassen Sprite så att bilden (image) kan renderas senare (du får med andra ord ändra i den klassen). Bilden ska fortsatt vara privat så att ändra till protected eller public är inte tillåtet.

Gör klart Klassen ***Entity*** som ärver från klassen ***Sprite***.

Du kan testa genom att köra klassen **Test.java**.

### UPPGIFT 3

Kommentera klassen *Entity* enligt JavaDoc-standard.

### UPPGIFT 4

Slutför spelet genom att arbeta i klassen *GameController*.

#### Specifikation

**Rörelse**

*Player* rör sig på skärmen och går ej utanför. *Player* stannar då den kommer till en kant.

Rörelsen skall vara som på spelet “Snake”. När du trycker ner höger piltangen rör sig *player* åt höger. Enda sättet att avbryta rörelsen är att trycka på en ny piltangenten då den byter riktning. *Player* kan inte röra sig i diagonala riktningar.

Vi använder samma typ av rörelse som i momenten om spelprogrammering. Här är ***deltaTime*** är i nanosekunder och ***dx*** (dy) styr rörelseriktningen.

**Spöken, Ghost**

Lägg in 5 spöken på valfri plats, dessa kan stå helt stilla.

**Kollision**

Vid kollision ska spöket tas bort. Kollisionshanteringen är färdig i klassen Sprite som en publik metod.

**Avslutning**

När alla spöken är borta skall spelet/programmet avslutas.

## Bedömning

### Inlämnad uppgift samt praktiskt prov

Detta för att visa vilka begrepp ni behärskar.

Här skall ni oxå visa att ni förstår koden, detta görs per automatiskt i det praktiska provet.

Detta gäller klasserna

- Sprite

- Entity

- GameController

- GameMain

- GameScreen/GameView

Vad gäller ***GameScreen/GameView*** skall ni förstå vilken funktion den har kopplat till MVC.

För högre betyg gäller att man skapar egen ***GameView*** klass och kunna förändra i den.

### Era kod-lösningar för att få programmet att fungera

Visa här att ni behärskar att separera olika funktioner med hjälp av bl. a. nya metoder.

Skriver kod enligt vedertagen praxis.

Jag kommer bedöma hur era lösningar är gjorda. Ett fungerande spel kan bedömas helt olika beroende på hur ni löser uppgifterna och med vilken teknik,
