import java.awt.Graphics2D;
import java.awt.Image;

import se.egy.graphics.Drawable;

public abstract class Entity implements Drawable {
    private final Image image;
    protected double xPos;
    protected double yPos;
    protected final int speed;
    protected int dx;
    protected int dy;

    protected Entity(Image image, double xPos, double yPos, int speed) {
        this.image = image;
        this.xPos = xPos;
        this.yPos = yPos;
        this.speed = speed;
    }

    @Override
    public void draw(Graphics2D graphics) {
        graphics.drawImage(image, (int) xPos, (int) yPos, null);
    }

    public void setDirectionX(int dx) {
        this.dx = dx;
    }

    public void setDirectionY(int dy) {
        this.dy = dy;
    }

    public double getX() {
        return xPos;
    }

    public double getY() {
        return yPos;
    }

    public abstract void move(long deltaTime);
}
