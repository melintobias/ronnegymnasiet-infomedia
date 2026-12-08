package game.controller;

import java.awt.Image;
import java.awt.event.KeyEvent;
import java.awt.event.KeyListener;
import java.util.ArrayList;

import javax.swing.ImageIcon;

import game.model.Entity;
import se.egy.graphics.GameScreen;

public final class GameController implements KeyListener {
    private GameScreen gs;
    private boolean gameRunning = true;
    private int fps;

    // private ..... player;

    // private ArrayList<.....> entityList = new ArrayList<>();

    public GameController(GameScreen gs, int fps) {
        this.gs = gs;
        this.gs.setKeyListener(this);
        this.fps = fps;
        loadObjects();
    }

    public void loadObjects() {
        Image img = new ImageIcon(getClass().getResource("/playerImg.png")).getImage();
        player = new Entity(img, 100, 200, 25);
        entityList.add(player);
    }

    public void update(long deltaTime) {
    }

    public void runGame() {
        long renderDelay = 1_000_000_000 / fps;
        long lastUpdateTime = System.nanoTime();

        while (gameRunning) {
            long deltaTime = System.nanoTime() - lastUpdateTime;

            if (deltaTime >= renderDelay) {
                lastUpdateTime = System.nanoTime();
                gs.render(entityList);
                update(deltaTime);
            } else {
                try {
                    Thread.sleep(1); // Låter processorn vila till nästa bild
                } catch (InterruptedException e) {
                    gameRunning = false;
                }
            }
        }
    }

    @Override
    public void keyTyped(KeyEvent e) {
    }

    @Override
    public void keyPressed(KeyEvent e) {
    }

    @Override
    public void keyReleased(KeyEvent e) {
    }
}
