import java.awt.Image;
import java.awt.event.KeyEvent;
import java.awt.event.KeyListener;
import java.io.IOException;
import java.net.URL;
import java.util.concurrent.TimeUnit;

import javax.imageio.ImageIO;

import se.egy.graphics.GameCloseException;
import se.egy.graphics.GameScreen;

public class GameMain implements KeyListener {
    private static final int FPS = 30;
    private static final long FRAME_NANOS = TimeUnit.SECONDS.toNanos(1) / FPS;

    private final GameScreen gameScreen;
    private final ShipEntity ship;
    private volatile boolean gameRunning = true;
    private volatile boolean leftDown;
    private volatile boolean rightDown;

    private GameMain(GameScreen gameScreen, ShipEntity ship) {
        this.gameScreen = gameScreen;
        this.ship = ship;
    }

    private void update(long deltaTime) {
        int directionX = 0;
        if (rightDown) {
            directionX = 1;
        } else if (leftDown) {
            directionX = -1;
        }
        ship.setDirectionX(directionX);
        ship.move(deltaTime);
    }

    private void render() {
        gameScreen.render(ship);
    }

    private void gameLoop() throws InterruptedException {
        long previousTime = System.nanoTime();
        while (gameRunning) {
            long frameStart = System.nanoTime();
            update(frameStart - previousTime);
            previousTime = frameStart;
            render();

            long remainingTime = FRAME_NANOS - (System.nanoTime() - frameStart);
            if (remainingTime > 0) {
                TimeUnit.NANOSECONDS.sleep(remainingTime);
            }
        }
    }

    @Override
    public void keyPressed(KeyEvent event) {
        switch (event.getKeyCode()) {
            case KeyEvent.VK_LEFT -> leftDown = true;
            case KeyEvent.VK_RIGHT -> rightDown = true;
            case KeyEvent.VK_ESCAPE -> gameRunning = false;
        }
    }

    @Override
    public void keyReleased(KeyEvent event) {
        switch (event.getKeyCode()) {
            case KeyEvent.VK_LEFT -> leftDown = false;
            case KeyEvent.VK_RIGHT -> rightDown = false;
        }
    }

    @Override
    public void keyTyped(KeyEvent event) {
        // Spelet använder bara nedtryckta och släppta tangenter.
    }

    private static Image loadShipImage() throws IOException {
        URL resource = GameMain.class.getResource("/spel2/ship.png");
        if (resource == null) {
            throw new IOException("Bildresursen spel2/ship.png saknas.");
        }

        Image image = ImageIO.read(resource);
        if (image == null) {
            throw new IOException("Bildformatet för ship.png kunde inte läsas.");
        }
        return image;
    }

    public static void main(String[] args)
            throws IOException, InterruptedException, GameCloseException {
        ShipEntity ship = new ShipEntity(loadShipImage(), 400, 500, 70);
        GameScreen screen = new GameScreen("Rymdskepp", 800, 600, false);
        try {
            GameMain game = new GameMain(screen, ship);
            screen.setKeyListener(game);
            game.gameLoop();
        } finally {
            screen.close();
        }
    }
}
