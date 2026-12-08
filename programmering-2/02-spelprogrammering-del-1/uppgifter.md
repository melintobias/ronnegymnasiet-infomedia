# Teoriuppgifter

1.  Varför implementeras gränssnittet *KeyListener*.

2.  När anropas metoden *keyPressed*?

3.  Förklara hur gränssnitt, interface, fungerar.

# Praktiska uppgifter

### Uppgift 1

Se till att första delen av vårt spelprojekt fungerar och kan köras. Du skall alltså skriva in nödvändig kod som fattas.

### Uppgift 2

Se till att

- player även kan förflytta sig i y-led.

- player inte kan åka utanför skärmen. Detta åtgärdas i update-metoden.

- När man trycker på “esc”-knappen ska spelet avslutas (System.exit(0)).

- ↗ Se till att utnyttja GameScreen’s egenskaper för bredd och höjd när beräkningar sker av ytterkanter m.m. i programmet. Om spelskärmens storlek ändras skall punkten ovan fungera utan ändringar i koden. Spelet blir m.a.o. skalbart.

### Uppgift 3

Ersätt den svarta rektangeln som används som bakgrund med en bild som passar till ett space-invader-spel. Detta bör göras i metoden ***loadImages***. GameScreen har en metod för att lagra en bakgrundsbild.

### Uppgift 4

Skapa ett helt nytt projekt med namnet SpaceInvader.

Följande gäller för det nya spelet.

- En spelfiguren som du döper till ***ship*** istället för player skall placeras längst ner på skärmen.

- Bilden till *ship* skall vara [<u>https://data.egyweb.se/graphics/ship.png</u>](https://data.egyweb.se/graphics/ship.png)

- Spelfiguren skall endast kunna förflyttas med höger och vänster piltangent.

- Spelfiguren ska inte kunna åka utanför skärmen.

- När man trycker på esc-knappen ska spelet avslutas.
