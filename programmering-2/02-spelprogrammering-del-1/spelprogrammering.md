---
titel: Grunderna i spelprogrammering del 1
kurs: programmering-2
moment: 02-spelprogrammering-del-1
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [java, spelprogrammering, spelloop, keylistener, grafik]
---

# Grunderna i spelprogrammering del 1

_Programmering 2 · Moment 2 · Spelprogrammering del 1 · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

I momentet lär du dig att skapa animeringar och interaktiv grafik med Java. Det är grunden i all spelprogrammering.

Du använder ett grafikbibliotek, `se.egy.graphics`, som är framtaget för kursen och förenklar renderingen.

## Grafikbiblioteket med GameScreen

### Skapa ett projekt med grafikbiblioteket

1. Ladda ner det kompilerade spelbiblioteket 💻 [se.egy.graphics.v7.6.4.jar](https://data.egyweb.se/graphics/se.egy.graphics.v7.6.4.jar) och bilden 💻 [playerImg.png](kod/graphics/playerImg.png).
2. Flytta jar-filen till en mapp där du inte raderar den av misstag. Mappen Hämtade filer är ett dåligt ställe.
3. Skapa ett nytt Javaprojekt i Eclipse.[^modul]
4. Högerklicka på projektet och välj **New → Source Folder**. Döp mappen till `resources`. Kopiera `playerImg.png` till mappen.
5. Högerklicka på projektet och välj **Build Path → Add External Archives…**

   ![Eclipses snabbmeny med Build Path och Add External Archives markerat.](../.img/02-spelprogrammering-del-1/spelprogrammering-add-external-archives.png)

6. Välj jar-filen som du laddade ner.

![Ett Eclipseprojekt med mappen src med paketet se.egy.game och filen Game.java, mappen resources med playerImg.png och spelbiblioteket under Referenced Libraries.](../.img/02-spelprogrammering-del-1/spelprogrammering-bildspel-projekt.png)

Bilden visar en äldre version av biblioteket och Java. Använd de senaste versionerna.

### Testa biblioteket i projektet

Här behöver du inte förstå all kod. Syftet är att testa att projektet fungerar. Fråga en kamrat eller läraren om det inte fungerar.

Skapa en ny klass som heter `GameTest` och kör programmet.

```java
import se.egy.graphics.*; // Spelbiblioteket importeras

public class GameTest {
    public static void main(String[] args) throws InterruptedException {
        // Skapar ett spelfönster
        GameScreen gameScreen = new GameScreen("Test", 800, 600, false);

        // Skapar och läser in en bild på koordinaten (200, 100)
        ImgContainer ic = new ImgContainer(200, 100, "playerImg.png");

        for (int i = 0; i < 100; i++) {
            gameScreen.render(ic); // Renderar bilden

            Thread.sleep(20); // Pausar i 20 ms

            // Flyttar bilden genom att öka x- och y-koordinaterna med 4
            ic.setX(ic.getX() + 4);
            ic.setY(ic.getY() + 4);
        }
        System.exit(0);
    }
}
```

#### Om koden

`import se.egy.graphics.*;` importerar klasserna i spelbiblioteket, så att du kan använda dem.

`ImgContainer ic = new ImgContainer(200, 100, "playerImg.png");` skapar en `ImgContainer`, en klass i biblioteket som kapslar in en bild. Den lagrar också koordinaterna där bilden ska ritas ut på skärmen.

`GameScreen gameScreen = new GameScreen("Test", 800, 600, false);` skapar bibliotekets spelfönster. Det sista argumentet anger helskärmsläge. Prova att byta `false` mot `true`.

`gameScreen.render(ic);` renderar bilden i `ic`.

## Grundstrukturen

Ett spelprogram har följande grundstruktur:

- **Spelloop:** Själva hjärtat. En loop, ofta `while`, som snurrar runt, lyssnar på händelser, uppdaterar och renderar.
- **Uppdatering:** En separat metod som uppdaterar spelfigurernas läge och status.
- **Rendering:** En separat metod som ritar ut bakgrund och spelfigurer på spelets rityta. Ritytan är ofta en `Canvas`, men här är den `GameScreen`, som har färdiga metoder för rendering.
- **Händelselyssnare:** Lyssnar på händelser, till exempel tangenttryckningar. I Java används gränssnittet `KeyListener`.

### Grundstrukturen som en Javaklass

Skapa en ny klass med namnet `Game` i samma projekt. Du kan ta bort `GameTest` om du vill. Resten av koden skriver du i `Game`.

Det här är ett skelett till ett spelprogram i Java:

```java
import java.awt.event.KeyEvent;
import java.awt.event.KeyListener;

import se.egy.graphics.*;

public class Game implements KeyListener {
    private boolean gameRunning = true;

    // false = fönsterläge, bra vid testkörning
    private GameScreen gameScreen = new GameScreen("Game", 800, 600, false);

    public Game() {
        gameScreen.setKeyListener(this);
        loadImages();
        gameLoop();
    }

    public void loadImages() {
    }

    public void update() {
    }

    public void render() {
    }

    public void gameLoop() {
        while (gameRunning) {
            update();
            render();

            // Fördröjning
            try {
                Thread.sleep(10);
            } catch (InterruptedException e) {
                Thread.currentThread().interrupt();
                gameRunning = false;
            }
        }
    }

    /** Spelets tangentbordslyssnare */
    @Override
    public void keyTyped(KeyEvent e) {
    }

    @Override
    public void keyPressed(KeyEvent e) {
    }

    @Override
    public void keyReleased(KeyEvent e) {
    }

    public static void main(String[] args) {
        new Game();
    }
}
```

#### Genomgång av skelettet

```java
public class Game implements KeyListener
```

Klassen implementerar gränssnittet `KeyListener`. Gränssnitt är nytt, och du får lära dig mer om dem senare i kursen. Här betyder det att klassen måste ha de tre sista metoderna, `keyTyped`, `keyPressed` och `keyReleased`. Java anropar dem varje gång en tangent trycks ner eller släpps upp.

Metoderna tar emot ett objekt av klassen `KeyEvent`. Med det kan du ta reda på vilken tangent som trycktes ner eller släpptes upp. Spelet styrs med piltangenterna.

```java
public Game() {
    gameScreen.setKeyListener(this);
    loadImages();
    gameLoop();
}
```

I konstruktorn talar du om att klassen ska lyssna på tangentbordshändelser när `gameScreen` har fokus. Metoden `loadImages` läser in alla spelfigurer. Sist anropas `gameLoop`, och då börjar spelet.

```java
public void gameLoop() {
    while (gameRunning) {
        update();
        render();

        // Fördröjning
        try {
            Thread.sleep(10);
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
            gameRunning = false;
        }
    }
}
```

Metoden `gameLoop` är hjärtat i spelet. `while`-satsen upprepas tills spelet är slut, det vill säga tills `gameRunning` är `false`.

I loopen anropas hela tiden `update` och `render`. I `update` uppdateras spelfigurens läge, och i `render` ritas allt i spelet ut. `Thread.sleep(10)` pausar loopen i 10 ms mellan varven.[^sleep]

```java
public static void main(String[] args) {
    new Game();
}
```

I `main` skapas en instans av klassen. Instansen behöver ingen referensvariabel, eftersom programmet inte använder den efteråt. När instansen skapas körs konstruktorn.

## Ett mycket enkelt spel

Du bygger vidare på grundstrukturen ovan. Spelet består bara av en figur som kan röra sig åt vänster och höger.

### Metoden loadImages och spelfiguren

Bilden på spelfiguren, `playerImg.png`, finns redan i projektet. Spelfiguren behövs i flera metoder, så du deklarerar den överst i klassen, före konstruktorn. Den lagras i en `ImgContainer`.

```java
public class Game implements KeyListener {
    private boolean gameRunning = true;
    private ImgContainer player;
    // ...
```

I metoden `loadImages` läser du in bilden och skapar objektet som `player` refererar till.

```java
public void loadImages() {
    player = new ImgContainer(384, 284, "playerImg.png");
}
```

Du kunde ha skapat objektet redan när du deklarerade `player`. Men när spelet har många spelfigurer blir strukturen tydligare om alla läses in i `loadImages`.

### Metoden render

Metoden blir enkel. Den anropar bara `render` i `GameScreen` med `player` som argument. Bilden i `player` renderas då på den position du har angett.

```java
public void render() {
    gameScreen.render(player);
}
```

Tänk på att koordinatsystemet ser annorlunda ut på en datorskärm. Origo ligger i det övre vänstra hörnet, och den positiva y-axeln går nedåt.

Bildens position anger var bildens övre vänstra hörn hamnar.

![Ett fönster på 800 × 600 pixlar med origo uppe till vänster. En bild med det övre vänstra hörnet i punkten (x, y) = (400, 300).](../.img/02-spelprogrammering-del-1/spelprogrammering-koordinatsystem.png)

### Händelsehantering

Vilka tangenter som är nedtryckta lagras i en `HashMap` med en `String` som nyckel och en `Boolean` som värde. Nycklarna är `"left"` och `"right"`, och båda har värdet `false` från början.

När till exempel vänsterpilen trycks ner ändras värdet för nyckeln `"left"` till `true`. När tangenten släpps upp sätts värdet till `false` igen.[^tradar]

#### Deklarera HashMap

Deklarera `HashMap`-objektet överst i klassen och importera `java.util.HashMap`.

```java
public class Game implements KeyListener {
    private HashMap<String, Boolean> keyDown = new HashMap<>();
```

I konstruktorn får nycklarna `"left"` och `"right"` värdet `false`.

```java
public Game() {
    gameScreen.setKeyListener(this);

    keyDown.put("left", false);
    keyDown.put("right", false);

    loadImages();
    gameLoop();
}
```

#### Metoderna i KeyListener

Eftersom klassen implementerar `KeyListener` måste den ha tre metoder. Java anropar dem vid tangentbordshändelser. Spelet använder två av dem:

- `keyPressed`: Sätter värdet för `"left"` eller `"right"` till `true` när motsvarande tangent trycks ner.
- `keyReleased`: Sätter på samma sätt värdet till `false` när tangenten släpps upp.

Objektet `e` av klassen `KeyEvent`, som metoderna tar emot, innehåller information om vilken tangent som utlöste händelsen.

```java
@Override
public void keyPressed(KeyEvent e) {
    int key = e.getKeyCode();

    if (key == KeyEvent.VK_LEFT) {
        keyDown.put("left", true);
    } else if (key == KeyEvent.VK_RIGHT) {
        keyDown.put("right", true);
    }
}

@Override
public void keyReleased(KeyEvent e) {
    int key = e.getKeyCode();

    if (key == KeyEvent.VK_LEFT) {
        keyDown.put("left", false);
    } else if (key == KeyEvent.VK_RIGHT) {
        keyDown.put("right", false);
    }
}
```

### Metoden update

Den här delen är enklast. Om värdet för nyckeln `"right"` är `true` ska x-koordinaten öka med 5 pixlar. På samma sätt ska x minska med 5 pixlar om värdet för `"left"` är `true`.

```java
public void update() {
    if (keyDown.get("right")) {
        player.setX(player.getX() + 5);
    }
    if (keyDown.get("left")) {
        player.setX(player.getX() - 5);
    }
}
```

Nu kan du köra programmet och flytta bilden åt vänster och höger med piltangenterna. I uppgifterna bygger du vidare på spelet.

## Spelet utan spelbiblioteket

Samma spel kan också skrivas utan spelbiblioteket, med en `Canvas` i ett `JFrame`. Spelfiguren placeras mitt på fönstrets nedre kant och styrs med vänster- och högerpilen. Programmet nedan visar en komplett klass. Lägg bilden `ship.png` i mappen `resources`.[^canvas]

```java
import java.awt.Canvas;
import java.awt.Color;
import java.awt.Graphics2D;
import java.awt.Image;
import java.awt.event.KeyEvent;
import java.awt.event.KeyListener;
import java.awt.image.BufferStrategy;
import java.util.HashMap;

import javax.swing.ImageIcon;
import javax.swing.JFrame;

public class CanvasGame extends JFrame implements KeyListener {
    private Image ship;
    private Canvas gameCanvas;
    private BufferStrategy buffer;
    private int x, y;
    private boolean gameRunning = true;
    private HashMap<String, Boolean> keyDown = new HashMap<>();

    public CanvasGame() {
        ship = new ImageIcon(getClass().getResource("/ship.png")).getImage();
        keyDown.put("left", false);
        keyDown.put("right", false);
        createWindow();

        x = gameCanvas.getWidth() / 2 - ship.getWidth(null) / 2;
        y = gameCanvas.getHeight() - ship.getHeight(null);
    }

    public void createWindow() {
        gameCanvas = new Canvas();
        gameCanvas.setSize(800, 600);
        gameCanvas.setFocusable(false);
        gameCanvas.setIgnoreRepaint(true);

        add(gameCanvas);
        pack();
        setResizable(false);
        setDefaultCloseOperation(EXIT_ON_CLOSE);
        addKeyListener(this);
        setVisible(true);

        gameCanvas.createBufferStrategy(2);
        buffer = gameCanvas.getBufferStrategy();
    }

    public void update() {
        if (keyDown.get("right")) {
            x += 5;
        }
        if (keyDown.get("left")) {
            x -= 5;
        }
    }

    public void render() {
        Graphics2D g = (Graphics2D) buffer.getDrawGraphics();
        g.setColor(Color.BLACK);
        g.fillRect(0, 0, gameCanvas.getWidth(), gameCanvas.getHeight());
        g.drawImage(ship, x, y, null);
        g.dispose();
        buffer.show();
    }

    public void gameLoop() {
        while (gameRunning) {
            update();
            render();
            try {
                Thread.sleep(10);
            } catch (InterruptedException e) {
                Thread.currentThread().interrupt();
                gameRunning = false;
            }
        }
    }

    @Override
    public void keyTyped(KeyEvent e) {
    }

    @Override
    public void keyPressed(KeyEvent e) {
        int key = e.getKeyCode();
        if (key == KeyEvent.VK_LEFT) {
            keyDown.put("left", true);
        } else if (key == KeyEvent.VK_RIGHT) {
            keyDown.put("right", true);
        }
    }

    @Override
    public void keyReleased(KeyEvent e) {
        int key = e.getKeyCode();
        if (key == KeyEvent.VK_LEFT) {
            keyDown.put("left", false);
        } else if (key == KeyEvent.VK_RIGHT) {
            keyDown.put("right", false);
        }
    }

    public static void main(String[] args) {
        new CanvasGame().gameLoop();
    }
}
```

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

[^modul]: Om Eclipse frågar om du vill skapa filen `module-info.java`, välj **Don't Create**. Utan den hamnar biblioteket på klassvägen (classpath) och programmet fungerar som i genomgången. Med en modulfil måste du lägga jar-filen under **Modulepath** och ange `requires` för biblioteket. 📖 [Oracles beskrivning av moduler](https://dev.java/learn/modules/intro/).

[^sleep]: Originalet fångade `InterruptedException` utan att göra något. Här avbryts loopen i stället, och trådens avbrottsflagga återställs med `Thread.currentThread().interrupt()`, vilket är det rekommenderade sättet. 📖 [Oracles handledning om avbrott](https://docs.oracle.com/javase/tutorial/essential/concurrency/interrupt.html). I `GameTest` kastas undantaget vidare från `main` med `throws InterruptedException`.

[^tradar]: Tangenthändelserna hanteras i Swings händelsetråd, medan spelloopen körs i huvudtråden. Två trådar delar alltså `keyDown`. Det fungerar i praktiken här, men en trådsäker samling som `ConcurrentHashMap` är säkrare. Trådar tas upp i moment 10.

[^canvas]: Presentationen ritade direkt med `gameCanvas.getGraphics()` och läste bilden med en relativ filsökväg, `"images/ship.png"`. Att rita direkt på `Canvas` ger flimmer. Här används i stället dubbelbuffring med 📖 [`BufferStrategy`](https://docs.oracle.com/en/java/javase/25/docs/api/java.desktop/java/awt/image/BufferStrategy.html), och bilden läses som resurs från klassvägen, precis som spelbiblioteket gör. Presentationen hade dessutom `GameScreen` i helskärmsläge (`true`) i skelettet. Genomgången använder fönsterläge (`false`), vilket är enklare vid testkörning.
