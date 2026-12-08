import java.awt.Canvas;
import java.awt.Color;
import java.awt.Dimension;
import java.awt.Graphics2D;
import java.awt.event.KeyEvent;
import java.awt.event.KeyListener;
import java.awt.image.BufferStrategy;
import java.util.Map;
import java.util.concurrent.ConcurrentHashMap;

import javax.swing.JFrame;

public final class GameFrame extends JFrame implements KeyListener {
    public Map<String, Boolean> keyDown = new ConcurrentHashMap<>();
    private Canvas gameCanvas;
    private BufferStrategy backBuffer;
    private Dimension canvasDimension = new Dimension(800, 600);

    public GameFrame() {
        keyDown.put("left", false);
        keyDown.put("right", false);
        keyDown.put("up", false);
        keyDown.put("down", false);
        createWindow();
        addKeyListener(this);
    }

    public void createWindow() {
        gameCanvas = new Canvas();
        gameCanvas.setSize(canvasDimension);
        gameCanvas.setFocusable(false);
        add(gameCanvas);
        pack();
        setMinimumSize(getSize());
        setDefaultCloseOperation(EXIT_ON_CLOSE);
        setVisible(true);
        gameCanvas.createBufferStrategy(2);
        backBuffer = gameCanvas.getBufferStrategy();
    }

    public void render(Map<Integer, Player> playerMap) {
        Graphics2D g = (Graphics2D) backBuffer.getDrawGraphics();
        g.setColor(Color.BLACK);
        g.fillRect(0, 0, gameCanvas.getWidth(), gameCanvas.getHeight());
        for (Player player : playerMap.values()) {
            player.draw(g);
        }
        g.dispose();
        backBuffer.show();
    }

    @Override
    public void keyPressed(KeyEvent e) {
        setKey(e.getKeyCode(), true);
    }

    @Override
    public void keyReleased(KeyEvent e) {
        setKey(e.getKeyCode(), false);
    }

    private void setKey(int key, boolean down) {
        if (key == KeyEvent.VK_LEFT) {
            keyDown.put("left", down);
        } else if (key == KeyEvent.VK_RIGHT) {
            keyDown.put("right", down);
        } else if (key == KeyEvent.VK_UP) {
            keyDown.put("up", down);
        } else if (key == KeyEvent.VK_DOWN) {
            keyDown.put("down", down);
        }
    }

    @Override
    public void keyTyped(KeyEvent e) {
    }

    public Dimension getCanvasDimension() {
        return canvasDimension;
    }
}
