---
titel: Spelprogrammering i korthet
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
taggar: [java, spelprogrammering, spelloop, canvas, keylistener]
---

# Spelprogrammering i korthet

_Programmering 2 · Moment 2 · Spelprogrammering del 1 · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Det här är presentationens innehåll i kort form. Detaljer och förklaringar finns i [genomgången](spelprogrammering.md).

## Grundstrukturen för ett spelprogram

- **Spelloop (`gameLoop`):** Hjärtat i spelet. En loop, ofta `while`, som snurrar runt, lyssnar på händelser, uppdaterar och renderar.
- **Uppdatering (`update`):** En separat metod som uppdaterar spelfigurernas lägen.
- **Rendering (`render`):** En separat metod som ritar ut bakgrund och spelfigurer på spelets rityta, ofta en `Canvas`.
- **Händelselyssnare:** Lyssnar på händelser, till exempel tangenttryckningar. I Java används gränssnittet `KeyListener`.

## Spelbiblioteket

Spelbiblioteket `se.egy.graphics.v7.6.4.jar` innehåller bland annat klassen `GameScreen`.

1. Ladda ner [se.egy.graphics.v7.6.4.jar](https://data.egyweb.se/graphics/se.egy.graphics.v7.6.4.jar).
2. Spara biblioteket på ett lämpligt ställe.
3. Högerklicka på projektet och välj **Build Path → Add External Archives…**
4. Välj jar-filen som du laddade ner.

Skelettet till klassen `Game` finns i [genomgången](spelprogrammering.md#grundstrukturen-som-en-javaklass).

## Lägg till bilder i ett Eclipseprojekt

1. Högerklicka på projektet och välj **New → Source Folder**. Döp mappen till `resources`.
2. Flytta en bild från datorn till mappen.

![Ett Eclipseprojekt med mappen src med paketet se.egy.game och filen Game.java, mappen resources med playerImg.png och spelbiblioteket under Referenced Libraries.](../.img/02-spelprogrammering-del-1/spelprogrammering-bildspel-projekt.png)

Bilden visar en äldre version av biblioteket och Java. Använd de senaste versionerna.

## Spelet utan spelbiblioteket

Presentationen visar också hur samma spel kan skrivas utan spelbiblioteket, med en `Canvas` i ett `JFrame`. Spelfiguren placeras mitt på fönstrets nedre kant och styrs med vänster- och högerpilen. Programmet nedan samlar presentationens kod i en körbar klass. Lägg bilden `ship.png` i mappen `resources`.[^canvas]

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

Fler filmer och länkar för momentet finns i [momentets README](README.md#läs-mer).

[^canvas]: Presentationen ritade direkt med `gameCanvas.getGraphics()` och läste bilden med en relativ filsökväg, `"images/ship.png"`. Att rita direkt på `Canvas` ger flimmer. Här används i stället dubbelbuffring med [`BufferStrategy`](https://docs.oracle.com/en/java/javase/21/docs/api/java.desktop/java/awt/image/BufferStrategy.html), och bilden läses som resurs från klassvägen, precis som spelbiblioteket gör. Presentationen hade dessutom `GameScreen` i helskärmsläge (`true`) i skelettet. Genomgången använder fönsterläge (`false`), vilket är enklare vid testkörning.
