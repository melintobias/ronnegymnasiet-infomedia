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
    roll: original
taggar: [java, mvc, inkapsling, dubbelbuffring, användbarhet, tillgänglighet]
licens: CC-BY-NC-SA-4.0
---

# MVC och separation av logik

_Programmering 2 · Moment 9 · MVC och separation av logik · Genomgång · [Henrik Bygren](https://github.com/ByHe) och [Tobias Melin](https://github.com/melintobias)_

## Modell, vy och styrenhet

MVC står för *Model–View–Controller*. Modellen beskriver tillståndet som programmet hanterar. Vyn presenterar tillståndet för användaren. Styrenheten hanterar inmatning och samordnar uppdatering och presentation. I ett webbprogram kan formuläret vara en del av vyn. En styrenhet kan hantera en begäran. Modellen kan använda en databas för lagring.

I Webbutveckling 2 kan du följa ett inlägg genom modellen i 💻 [EGY Talk](../../webbutveckling-2/06-egytalk/kod/egytalk-mall/www/model/DbEgyTalk.php). Metoden `addPost` sparar inlägget i databasen med `INSERT`. När sidan ska visa inläggen hämtar `getAllPosts` dem med `SELECT`. Jämför med [uppgift 4 i moment 5](../../webbutveckling-2/05-sveltekit-api/uppgifter.md#uppgift-4--två-api-anrop-till-egy-talk). Vilken del av programmet behöver du ändra om inläggen ska visas i en annan ordning?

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

## Gör vyn användbar och tillgänglig

Ett program kan vara rätt programmerat och ändå svårt att använda. När logiken är skild från vyn kan du förbättra det användaren ser utan att ändra spelets regler.

### Utgå från användaren

Svara på tre frågor innan du bestämmer hur vyn ska se ut:

- **Syfte:** Vad ska användaren kunna göra?
- **Användare:** Vilka är de, och vad kan de sedan tidigare?
- **Situation:** Var och hur används programmet, till exempel på en liten skärm eller i ett rum där ljudet är avstängt?

Ett spel för förskolebarn behöver stora figurer och bilder i stället för text. I en chatt för personalen på ett företag är det viktigare att det går snabbt att skriva och läsa.

### Ge tydlig återkoppling

Användaren ska alltid förstå vad som händer och vad som går att göra.

- Visa hur spelet styrs innan det börjar.
- Visa läget, till exempel poäng, liv och om spelet är pausat.
- Skriv felmeddelanden som säger vad användaren kan göra. ”Kunde inte ansluta. Kontrollera att servern är igång.” hjälper mer än ”IOException”.

Vyn kan rita text med `TxtContainer` från [moment 8](../08-spelprogrammering-del-3/spelprogrammering.md#rita-text-på-spelplanen). Styrenheten bestämmer när texten visas. Här är en paus i styrenheten. Flaggan `paused` ändras av tangentbordslyssnaren och är därför `volatile`.

```java
private volatile boolean paused;

private void update(long deltaTime) {
    if (paused) {
        return;
    }
    // Flytta figurerna som tidigare
}
```

Spelloopen fortsätter att rita under pausen. Därför kan vyn visa texten ”Paus. Tryck P för att fortsätta.”

### Gör programmet tillgängligt

Tillgänglighet betyder att programmet går att använda även för den som ser, hör, rör sig eller förstår på ett annat sätt än du. 📖 [WCAG 2.2](https://www.w3.org/TR/WCAG22/) är en standard för tillgängligt webbinnehåll. Flera av kraven är bra riktlinjer också för spel och andra program.

| Riktlinje | I ett spel eller program |
| --- | --- |
| Använd inte bara färg för att förmedla information (1.4.1). | Ge fiender och vänner olika form och inte bara rött och grönt. |
| Ha tydlig kontrast mellan text och bakgrund, minst 4,5:1 och minst 3:1 för stor text (1.4.3). | Rita en mörk platta bakom ljus text på en rörlig bakgrund. |
| Låt allt gå att göra med tangentbordet (2.1.1). | Gör alla knappar i en chatt möjliga att nå utan mus. |
| Låt användaren pausa det som rör sig (2.2.2). | Lägg pausen på en tangent som är lätt att nå. |

I spel kan du också låta spelaren välja mellan piltangenterna och W, A, S och D, eller ändra hastigheten.

I ett fönster med Swing hjälper du skärmläsare och den som använder tangentbordet så här:[^swing]

```java
JLabel lblMsg = new JLabel("Meddelande");
JTextField txtFieldMsg = new JTextField(20);
lblMsg.setLabelFor(txtFieldMsg); // Kopplar etiketten till textfältet
lblMsg.setDisplayedMnemonic('M'); // Alt+M flyttar till textfältet

JButton btnSend = new JButton("Skicka");
btnSend.setMnemonic('S'); // Alt+S trycker på knappen
getRootPane().setDefaultButton(btnSend); // Enter skickar
```

### Prova med en användare

Du vet redan hur ditt program fungerar och märker därför inte vad som är otydligt. Låt någon som inte har sett programmet prova det. Be personen att göra en bestämd sak och tänka högt. Hjälp inte till, utan anteckna var det går fel. Ändra sedan det som ställde till mest problem.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Externa resurser

- 📖 [BufferStrategy](https://docs.oracle.com/en/java/javase/25/docs/api/java.desktop/java/awt/image/BufferStrategy.html) beskriver hur ritbuffertar visas och hur programmet hanterar återställda och förlorade buffertar.
- 📖 [Canvas.createBufferStrategy](https://docs.oracle.com/en/java/javase/25/docs/api/java.desktop/java/awt/Canvas.html#createBufferStrategy(int)) förklarar hur buffertstrategin väljs.

[^drawable]: Skapar du ett eget gränssnitt med samma namn måste figurklasserna byta import, eftersom Java skiljer typer åt med bland annat paketnamnet.
[^buffert]: `show` kan kopiera buffertens innehåll eller växla vilken buffert som visas, beroende på miljön.
[^swing]: 📖 [How to Support Assistive Technologies](https://docs.oracle.com/javase/tutorial/uiswing/misc/access.html) i Oracles handledning beskriver fler sätt, till exempel verktygstips och beskrivningar. Vilken tangent som används tillsammans med bokstaven beror på operativsystemet. I Windows och Linux är det Alt.
