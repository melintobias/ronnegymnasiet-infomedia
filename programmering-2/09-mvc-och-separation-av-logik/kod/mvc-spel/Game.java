import java.awt.Image;
import java.io.IOException;
import java.net.URL;

import javax.imageio.ImageIO;
import javax.swing.SwingUtilities;

public class Game {
    public static void main(String[] args) throws IOException {
        URL resource = Game.class.getResource("/spel2/ship.png");
        if (resource == null) {
            throw new IOException("Bildresursen spel2/ship.png saknas.");
        }
        Image image = ImageIO.read(resource);
        if (image == null) {
            throw new IOException("Bildformatet för ship.png kunde inte läsas.");
        }

        SwingUtilities.invokeLater(() -> {
            GameView view = new GameView(800, 600, "MVC-spel");
            ShipEntity ship = new ShipEntity(image, 300, 300, 70);
            GameController controller = new GameController(view, ship);
            view.setKeyListener(controller);

            Thread loop = new Thread(() -> runGame(controller, view), "spelloop");
            loop.start();
        });
    }

    private static void runGame(GameController controller, GameView view) {
        try {
            controller.run();
        } catch (InterruptedException exception) {
            Thread.currentThread().interrupt();
        } finally {
            SwingUtilities.invokeLater(view::close);
        }
    }
}
