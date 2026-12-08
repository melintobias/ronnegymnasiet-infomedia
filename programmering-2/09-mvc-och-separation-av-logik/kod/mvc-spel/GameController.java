import java.awt.event.KeyAdapter;
import java.awt.event.KeyEvent;
import java.util.List;
import java.util.concurrent.TimeUnit;

public class GameController extends KeyAdapter {
    private static final long FRAME_NANOS = TimeUnit.SECONDS.toNanos(1) / 30;

    private final GameView view;
    private final ShipEntity ship;
    private final List<Entity> figures;
    private volatile boolean running = true;
    private volatile boolean leftDown;
    private volatile boolean rightDown;

    public GameController(GameView view, ShipEntity ship) {
        this.view = view;
        this.ship = ship;
        figures = List.of(ship);
    }

    public void run() throws InterruptedException {
        long previous = System.nanoTime();
        while (running && !view.isCloseRequested()) {
            long frameStart = System.nanoTime();
            update(frameStart - previous);
            previous = frameStart;
            view.render(figures);
            long remaining = FRAME_NANOS - (System.nanoTime() - frameStart);
            if (remaining > 0) {
                TimeUnit.NANOSECONDS.sleep(remaining);
            }
        }
    }

    private void update(long deltaTime) {
        int directionX = 0;
        if (rightDown) {
            directionX = 1;
        } else if (leftDown) {
            directionX = -1;
        }
        ship.setDirectionX(directionX);
        for (Entity figure : figures) {
            figure.move(deltaTime);
        }
    }

    @Override
    public void keyPressed(KeyEvent event) {
        switch (event.getKeyCode()) {
            case KeyEvent.VK_LEFT -> leftDown = true;
            case KeyEvent.VK_RIGHT -> rightDown = true;
            case KeyEvent.VK_ESCAPE -> running = false;
        }
    }

    @Override
    public void keyReleased(KeyEvent event) {
        switch (event.getKeyCode()) {
            case KeyEvent.VK_LEFT -> leftDown = false;
            case KeyEvent.VK_RIGHT -> rightDown = false;
        }
    }
}
