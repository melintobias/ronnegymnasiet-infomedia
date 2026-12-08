# Praktiska uppgifter

### Uppgift 1

Se till att första delen av vårt spelprojekt fungerar och kan köras. Du skall alltså skriva in nödvändig kod ( i teorihäftet).

### Uppgift 2

Se till att skeppet hamnar längst ner i bilden när programmet startar. Ca 10 px från den nedre kanten och i mitten av spelplanen i x-led.

### Uppgift 3

Se till att gamescreen har egna instansvariabler för bredd och höjd, så att storleken på spelplanen lätt kan ändras.

### Uppgift 4

Skeppet kan tyvärr åka utanför skärmen. Åtgärda detta genom att göra “lämpliga” förändringar i klasserna.

### Uppgift 5

Skapa en klass *AlienEntity* som ärver från *Entity*. En *AlienEntity* skall alltid röra sig nedåt med 3 px i y-led. När vår alien är nära nedre kant skall rörelsen upphöra.

I konstruktorn skall du sätta värden för *dx* och *dy* för att rörelseriktningen skall bli korrekt och starta när aliensobjekt läggs in.

Skapa ett alien-objekt till ditt spel (*GameMain*). Bilden skall ligga i katalogen "resources".

### Uppgift 6

Lägg upp 5 st alien-objekt i ditt spel på olika positioner. Alla Entity skall läggas i en och samma ***ArrayList*** som du döper till ***spriteList***. I metoden ***update*** skall nu en for-loop användas för att förflytta dina entities.

### Uppgift 7 (↗)

Implementera förbättringarna som beskrivs i avsnitt 3 i teorin.
