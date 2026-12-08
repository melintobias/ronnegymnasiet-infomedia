# Teoriuppgifter

Redovisas muntligt i samband med det praktiska.

1.  Varför skapar vi den abstrakta klassen ***Entity*** till spelet?

# Praktiska uppgifter

### Uppgift 1

Se till att första delen av vårt spelprojekt fungerar och kan köras. Du skall alltså skriva in nödvändig kod ( i teorihäftet).

### Uppgift 2

Se till att skeppet hamnar längst ner i bilden när programmet startar. Ca 10 px från nederkant och i mitten av spelplanen i x-led. Detta skall fungera även om spelskärmens bredd och höjd ändras.

Tips för att lösa detta\
gameScreen.getWidth()\
gameScreen.getHeight()\
shipImg.getWidth(**null**)\
shipImg.getHeight(**null**)

### Uppgift 3

Skeppet kan tyvärr åka utanför skärmen. Åtgärda detta genom att göra “lämpliga” förändringar i klasserna.

Lägg till metoderna ***getWidth*** och ***getHeight*** i klassen ***Entity***. Dessa ska returnera bildens höjd och bredd.

### Uppgift 4

Skapa en klass *AlienEntity* som ärver från *Entity*. En *AlienEntity* skall alltid röra sig nedåt med hastigheten 20 px/s. När vår alien är nära nedre kant skall rörelsen upphöra.

I konstruktorn skall du sätta värden för *dx* och *dy* för att rörelseriktningen skall bli korrekt och starta när aliensobjekt läggs in.

Skapa ett alien-objekt till ditt spel (*GameMain*). Bilden skall ligga i katalogen ***resources***

### Uppgift 5

Lägg upp 5 st alien-objekt i ditt spel på olika positioner. Alla Entity, även ship, skall läggas i en och samma ***ArrayList*** som du döper till ***spriteList***.

Nu måste alla spelfigurers move-metod anropas i update-metoden. I nuläget anropas enbart ship.move.

I metoden ***render*** skall nu anropas med ***spriteList*** som parameter. Placera ship på 1:a position i arraylist'en.

### Uppgift 6

Implementera så att spelet arbetar med FPS.

### Uppgift 7 (↗)

I klassen Entity finns koordinaterna (xPos och yPos) för var spelfiguren skall ligga på skärmen. Man kan tycka att dessa borde deklareras som heltal (int). Men jag har valt att deklarera dessa som flyttal (double). Varför?

Prova gärna att ändra deklarationen av x- och yPos till int. Du kommer att få ändra deklarationer på några fler ställen för att få programmet att fungera.

Gå igenom spelet så att du kan förklara hur det fungerar och koppla det till avsnittet om objektorientering.

Redovisa för din lärare!

###
