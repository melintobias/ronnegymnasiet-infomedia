---
titel: Grunderna i spelprogrammering del 2
kurs: programmering-2
moment: 06-spelprogrammering-del-2
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [java, spelprogrammering, spelloop, arv]
---

# Grunderna i spelprogrammering del 2

_Programmering 2 · Moment 6 · Spelprogrammering del 2 · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Bygg ett första exempel med ett rymdskepp som du styr i sidled. Du delar upp koden i klasser för spelfigurer, inmatning och spelloop. Exemplet bygger vidare på [arv i moment 5](../05-objektorienterad-programmering-del-2/README.md).

## Starta exemplet

1. Använd ett Java-projekt med spelbiblioteket 💻 [se.egy.graphics.v7.6.4.jar](https://data.egyweb.se/graphics/se.egy.graphics.v7.6.4.jar). Se [moment 2](../02-spelprogrammering-del-1/spelprogrammering.md) för hur du lägger till biblioteket.
2. Lägg 💻 [Entity.java](kod/rymdskepp/Entity.java), 💻 [ShipEntity.java](kod/rymdskepp/ShipEntity.java) och 💻 [GameMain.java](kod/rymdskepp/GameMain.java) i samma källkodsmapp. Byt ut motsvarande klasser om du använder en kopia av projektet från moment 5.
3. Lägg 💻 [ship.png](../02-spelprogrammering-del-1/kod/graphics/ship.png) i undermappen `spel2` i projektets resursmapp. Bilden ska ligga på klassökvägen under `/spel2/ship.png`.
4. Kör `GameMain` och använd vänster- och högerpilen för att flytta skeppet. Tryck Esc för att avsluta.

## Entity och ShipEntity

Den abstrakta klassen `Entity` samlar bild, position, hastighet och rörelseriktning. Metoden `draw` är gemensam för alla figurer. Varje konkret subklass bestämmer däremot hur den förflyttar sig genom att implementera `move`.

`move(long deltaTime)` får tiden sedan föregående uppdatering i nanosekunder. `ShipEntity` gör om tiden till sekunder och multiplicerar med skeppets hastighet i pixlar per sekund. Riktningen är −1, 0 eller 1, vilket betyder vänster, stilla eller höger. Positionen lagras som `double`. Först när bilden ritas omvandlas positionen till heltal.

## Inmatning, uppdatering och rendering

Tangentbordslyssnaren sätter en flagga när en piltangent trycks ned och återställer den när tangenten släpps. Därefter gör loopen tre saker.

1. `System.nanoTime()` ger en tidpunkt som används för att räkna ut hur lång tid som har gått sedan förra varvet.
2. `update` läser tangentstatusen och anropar `ship.move(deltaTime)`. När båda tangenterna hålls ned prioriteras höger.
3. `render` skickar skeppet till `GameScreen`, som i sin tur anropar figurens `draw`.

Tangentbordslyssnaren och spelloopen körs på olika trådar. Flaggorna är därför `volatile`, vilket gör ändringarna synliga för loopen.[^trad]

## Begränsa bildfrekvensen

FPS betyder bilder per sekund. Vid 30 FPS är målet ungefär 33,3 millisekunder mellan bilderna. Efter uppdatering och rendering mäter loopen hur mycket av bildintervallet som återstår. Om tid finns kvar pausar den före nästa varv.[^vantan]

Den verkliga bildfrekvensen kan bli lägre om ritningen tar tid eller om operativsystemet väcker tråden senare än planerat. Förflyttningen utgår från den uppmätta tiden, så skeppet rör sig ungefär lika långt på en sekund vid olika bildfrekvenser.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Externa resurser

- 🌐 [Kev Glass handledning om Java 2D](https://www.cokeandcode.com/info/tut2d.html) är originalmaterialets inspirationskälla för spelloopen och indelningen i spelfigurer.
- 📖 [System.nanoTime](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/System.html#nanoTime()) beskriver tidskällan för att mäta förfluten tid.

[^trad]: Originalet delade tangentstatus i en `HashMap` mellan trådarna. Här används separata `volatile`-fält för de enskilda flaggorna. Se 📖 [Java Language Specification, §17.4.5](https://docs.oracle.com/javase/specs/jls/se25/html/jls-17.html#jls-17.4.5).
[^vantan]: Originalet kontrollerade tiden i en loop utan paus. Här väntar programmet med 📖 [TimeUnit.NANOSECONDS.sleep](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/TimeUnit.html#sleep(long)) under den återstående delen av varje bildintervall.
