import java.awt.Canvas;
import java.awt.Dimension;
import java.awt.Graphics2D;
import java.awt.Image;
import java.awt.event.KeyEvent;
import java.awt.event.KeyListener;
import java.awt.image.BufferStrategy;
import java.util.Set;
import java.util.concurrent.ConcurrentHashMap;

import javax.swing.ImageIcon;
import javax.swing.JFrame;

/**
 * Motorn i spelet.
 * Betrakta detta som en svart låda.
 *
 * @author Henrik Bygren
 * @since 2016-05-10
 * @see GameUpdate
 */
@SuppressWarnings("serial") // Spelet serialiseras aldrig
public final class GameCanvas extends Canvas implements KeyListener {
    private final BufferStrategy backBuffer;

    private final Image shipGreen;
    private final Image shipGrey;
    private final Image bg;

    private final Dimension dimension = new Dimension(1024, 720);
    private final GameUpdate gm = new GameUpdate();

    private boolean gameLoop = true;

    // Tangenterna som är nedtryckta. Mängden läses av spelloopen och ändras av
    // Swings händelsetråd, därför används en trådsäker mängd.
    private final Set<Integer> keysDown = ConcurrentHashMap.newKeySet();

    public GameCanvas() {
        createWindow();
        addKeyListener(this);
        createBufferStrategy(2);
        backBuffer = getBufferStrategy();

        shipGreen = new ImageIcon(getClass().getResource("/shipGreen.png")).getImage();
        shipGrey = new ImageIcon(getClass().getResource("/shipGrey.png")).getImage();
        bg = new ImageIcon(getClass().getResource("/bg.png")).getImage();

        gameLoop();
    }

    private void createWindow() {
        JFrame window = new JFrame("Air Strike");

        setPreferredSize(dimension);

        window.add(this);
        window.pack();
        window.setResizable(false);
        window.setVisible(true);
        window.setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);

        requestFocus();
    }

    private void gameLoop() {
        while (gameLoop) {
            update();
            render();
            try {
                Thread.sleep(20);
            } catch (InterruptedException e) {
                Thread.currentThread().interrupt();
                gameLoop = false;
            }
        }
    }

    private void update() {
        if (keysDown.contains(KeyEvent.VK_LEFT)) {
            gm.leftKey();
        }
        if (keysDown.contains(KeyEvent.VK_RIGHT)) {
            gm.rightKey();
        }
        if (keysDown.contains(KeyEvent.VK_UP)) {
            gm.upKey();
        }
        if (keysDown.contains(KeyEvent.VK_DOWN)) {
            gm.downKey();
        }
        if (keysDown.contains(KeyEvent.VK_A)) {
            gm.aKey();
        }
        if (keysDown.contains(KeyEvent.VK_D)) {
            gm.dKey();
        }
        if (keysDown.contains(KeyEvent.VK_W)) {
            gm.wKey();
        }
        if (keysDown.contains(KeyEvent.VK_S)) {
            gm.sKey();
        }
        if (keysDown.contains(KeyEvent.VK_ESCAPE)) {
            gameLoop = false;
            System.exit(0);
        }
    }

    private void render() {
        Graphics2D g = (Graphics2D) backBuffer.getDrawGraphics();

        g.drawImage(bg, 0, 0, dimension.width, dimension.height, null);
        g.drawImage(shipGrey, gm.greyX, gm.greyY, null);
        g.drawImage(shipGreen, gm.greenX, gm.greenY, null);

        g.dispose();
        backBuffer.show();
    }

    @Override
    public void keyPressed(KeyEvent e) {
        keysDown.add(e.getKeyCode());
    }

    @Override
    public void keyReleased(KeyEvent e) {
        keysDown.remove(e.getKeyCode());
    }

    @Override
    public void keyTyped(KeyEvent e) {
    }

    public static void main(String[] args) {
        new GameCanvas();
    }
}
