---
titel: MVC och separation av logik
kurs: programmering-2
moment: 09-mvc-och-separation-av-logik
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [java, mvc, inkapsling, dubbelbuffring]
---

# MVC och separation av logik

_Programmering 2 · Moment 9 · MVC och separation av logik · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

## Modell, vy och styrenhet

MVC står för *Model–View–Controller*. Modellen beskriver tillståndet som programmet hanterar. Vyn presenterar tillståndet för användaren. Styrenheten hanterar inmatning och samordnar uppdatering och presentation. I ett webbprogram kan formuläret vara en del av vyn. En styrenhet kan hantera en begäran. Modellen kan använda en databas för lagring.

| Del | Ansvar i spelet |
| --- | --- |
| Modell | Spelfigurernas position, rörelseriktning och övriga tillstånd. |
| Vy | Skapa fönstret, ta emot tangentbordshändelser och rita spelfigurerna. |
| Styrenhet | Tolka inmatningen, uppdatera figurerna och begära rendering. |

I det här spelet hanterar modellen också figurernas `draw`-metod. Vyn behandlar varje figur som `Drawable` och behöver därför inte känna till om figuren är ett skepp eller något annat.

```mermaid
flowchart LR
    View[Vy] -->|Tangenttryckningar| Controller[Styrenhet]
    Controller -->|Uppdatering| Model[Modell]
    Model -->|Figurernas tillstånd| Controller
    Controller -->|Figurer att rita| View
```

## Tre delar i samma program

- **Modellen** beskriver spelvärlden. Den kan innehålla spelfigurer, positioner och en karta över spelplanen.
- **Vyn** visar spelvärlden. Den kan vara spelbibliotekets `GameScreen` eller klassens egen `GameView`.
- **Styrenheten** tolkar inmatning, uppdaterar modellen och ber vyn rita den nya bilden.

En karta kan lagra rutornas innehåll som tal. Till exempel kan 0 betyda tom ruta och 1 betyda vägg. Vyn väljer färg eller bild för varje ruta. Det är kartans data som bestämmer var rutorna ligger.

## Följ en bild genom spelet

1. Styrenheten läser tangentstatusen och uppdaterar figurernas positioner.
2. Styrenheten anropar `view.render(figures)`.
3. Vyn förbereder ritytan och anropar `draw` för varje `Drawable`.
4. Vyn presenterar bufferten när figurerna är färdigritade.

Ett enskilt objekt kan renderas med `view.render(ship)`. En lista renderas med `view.render(figures)`. I båda fallen avgör objektens egna `draw`-metoder vad som ritas, så styrenheten behöver inte rita ut detaljerna.

## Dela upp det befintliga spelet

1. Kopiera spelprojektet. Byt namn på klassen som innehåller spelloopen till `GameController`.
2. Ta emot `GameScreen` i styrenhetens konstruktor. Lagra den i ett fält och registrera tangentbordslyssnaren när styrenheten har skapats.
3. Byt namn på `gameLoop` till `run` och ge programmet en separat startklass `Game` som skapar fönstret och styrenheten och sedan anropar `run`.
4. Kontrollera att spelet fortfarande fungerar innan du går vidare till en egen vy.

När startklassen tillhandahåller vyn går det att ändra hur fönstret skapas på ett ställe. Det gör också livscykeln tydligare eftersom konstruktorn blir klar innan spelloopen börjar.

## Bygg en egen vy

Det körbara exemplet använder 💻 [GameView.java](kod/mvc-spel/GameView.java), 💻 [GameController.java](kod/mvc-spel/GameController.java) och 💻 [Game.java](kod/mvc-spel/Game.java). Kopiera dem tillsammans med 💻 [Entity.java](../06-spelprogrammering-del-2/kod/rymdskepp/Entity.java) och 💻 [ShipEntity.java](../06-spelprogrammering-del-2/kod/rymdskepp/ShipEntity.java) till samma källkodsmapp i ett Java-projekt. Lägg till spelbiblioteket för `se.egy.graphics.Drawable` och använd samma [bildresurs och resurssökväg som i moment 6](../06-spelprogrammering-del-2/spelprogrammering.md#starta-exemplet). Kör `Game`.

### Fönstret och inkapslingen

`GameView` skapar ett `JFrame` med en `Canvas` som rityta. Båda är privata fält. Andra klasser kan registrera en tangentbordslyssnare och be vyn rita, medan vyn själv bestämmer hur fönstret och ritytan hanteras.

Programmet bygger fönstret på Swings händelsetråd. Spelloopen körs på en separat tråd. Styrenheten tar emot tangentstatus via lyssnaren, uppdaterar modellen och skickar figurerna till vyn.

### Överlagra render

`GameView` använder samma `Drawable` från biblioteket som figurerna redan implementerar.[^drawable] Vyn kan rita ett objekt, en array eller en samling. Överlagring innebär att metoder med samma namn skiljer sig i parameterlistan. När samlingen används körs samma ritordning för alla figurer. `Collection<? extends Drawable>` betyder att exempelvis en `ArrayList<Entity>` fungerar, eftersom `Entity` implementerar `Drawable`.

### Dubbelbuffring

Rita varje bild färdigt i en bakre buffert innan den visas. `Canvas.createBufferStrategy(2)` skapar en strategi med två buffertar när fönstret har en visningsbar rityta. Vid rendering hämtar vyn ett grafikobjekt, rensar bakgrunden och anropar `draw` för varje figur. Vyn frigör grafikobjektet med `dispose` och presenterar bilden med `show`. Om Java rapporterar att bufferten återskapats eller gått förlorad ritas bilden om.[^buffert]

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Externa resurser

- 📖 [BufferStrategy](https://docs.oracle.com/en/java/javase/25/docs/api/java.desktop/java/awt/image/BufferStrategy.html) beskriver hur ritbuffertar visas och hur programmet hanterar återställda och förlorade buffertar.
- 📖 [Canvas.createBufferStrategy](https://docs.oracle.com/en/java/javase/25/docs/api/java.desktop/java/awt/Canvas.html#createBufferStrategy(int)) förklarar hur buffertstrategin väljs.

[^drawable]: Originalet föreslog ett nytt gränssnitt med samma namn och metod som bibliotekets. Java skiljer typer åt med bland annat paketnamnet, så de befintliga figurklasserna skulle behöva byta import. Exemplet återanvänder bibliotekets gränssnitt.
[^buffert]: Originalet började med `Canvas.getGraphics()`. Det här exemplet ritar via `BufferStrategy` direkt. `show` kan kopiera buffertens innehåll eller växla vilken buffert som visas, beroende på miljön.
