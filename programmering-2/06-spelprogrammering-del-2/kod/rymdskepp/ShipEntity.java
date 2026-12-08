import java.awt.Image;

public class ShipEntity extends Entity {
    public ShipEntity(Image image, double xPos, double yPos, int speed) {
        super(image, xPos, yPos, speed);
    }

    @Override
    public void move(long deltaTime) {
        double seconds = deltaTime / 1_000_000_000.0;
        xPos += dx * speed * seconds;
    }
}
