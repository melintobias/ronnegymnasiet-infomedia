# Praktiska uppgifter

## Efter film 1

### Uppgift 1

1)  Ändra alla ***var*** till ***let*** i koden.

2)  Se till att fågeln inte kan passera utanför kanterna på vår canvas.

3)  Som ovan, men man skall inte behöva ändra i koden om storleken på vår canvas ändras.

## Efter film 3

### Uppgift 2

Gör ett eget enkelt spel där figurer skall elimineras genom krockar.

Byt ***var*** till ***let*** i koden. Om du känner dig säker kan du även använda **const istället** för **let** vid vissa deklarationer.

### Uppgift 3\

Gör om klasserna i filen model.js enligt ECMA-Script 6 standarden genom att använda "class" istället för "function" samt byt ***var*** till ***let*** i koden.

## Efter film 4 eller 5

### Uppgift 4

Förbättra spelet så att det är lätt att ändra antalet rymdfigurer och ändra canvasstorleken.

### ↗Uppgift 5

1)  Ändra alla ***var*** till ***let*** i koden.

2)  Lägg till möjlighet att starta ett nytt spel.

3)  Skapa en animation när en fiende träffas.

4)  Förbättra spelet med rörelserna, mer ljud, andra figurer mm.

5)  Gör om klasserna enligt ECMAS 6 standarden genom att använda "class" istället för "function".

###

## Om du läser Programmering 2, AlienAttack 2040

### Uppgift 6

Gör så att vi utnyttjar arv som beskrivs i teorin.

### ↑Uppgift 7\
Här skall vi först förändra Sprit-klassen.\

**Skap följande instansvariabler i Sprite vilket görs i konstruktorn**

**dx** och **dy** som skall avgöra riktning på rörelsen i x- och y-led.

Dessa blir publika varför vi inte behöver åtkomst-metoder.

**Skap följande metoder i Sprite-klassen**

|                 |                              |
|:----------------|:-----------------------------|
| **Metod**       | **Funktion**                 |
| draw(ctx)       | Se teorin                    |
| move(deltaTime) | Uppdaterar spritens position |

Förändra nu ***load.js*** så att de nya metoderna i stället utnyttjas.

Vi tid över så kan du göra spelet ännu mer objektorienterat.
