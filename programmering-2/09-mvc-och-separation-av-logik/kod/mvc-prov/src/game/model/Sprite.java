package game.model;

import java.awt.Image;

import se.egy.graphics.Drawable;

public abstract class Sprite implements Drawable {
    protected double x, y;
    private Image image;

    public Sprite(Image image, int x, int y) {
        this.x = x;
        this.y = y;
        this.image = image;
    }

    protected abstract void moveX(long deltaTime);

    protected abstract void moveY(long deltaTime);

    public void move(long deltaTime) {
        moveX(deltaTime);
        moveY(deltaTime);
    }

    public boolean collisionWith(Sprite s) {
        if (this == s) { // En figur krockar inte med sig själv
            return false;
        }
        return !(x + getWidth() < s.getX() || y + getHeight() < s.getY()
                || x > s.getX() + s.getWidth() || y > s.getY() + s.getHeight());
    }

    public double getX() {
        return x;
    }

    public void setX(double x) {
        this.x = x;
    }

    public double getY() {
        return y;
    }

    public void setY(double y) {
        this.y = y;
    }

    public int getWidth() {
        return image.getWidth(null);
    }

    public int getHeight() {
        return image.getHeight(null);
    }
}
