public class ClientPlayer extends Player {
    private int dx = 0, dy = 0, speed = 150; // Hastighet i pixlar per sekund
    private double xLast, yLast;

    public ClientPlayer(int playerID, int xPos, int yPos, int health) {
        super(playerID, xPos, yPos, health);
        xLast = xPos;
        yLast = yPos;
    }

    /**
     * Flyttar spelaren.
     *
     * @param deltaTime tiden sedan förra uppdateringen i nanosekunder
     * @return true om spelaren har flyttat sig mer än 2 pixlar sedan förra meddelandet
     */
    public boolean update(long deltaTime) {
        xPos += dx * (deltaTime / 1_000_000_000.0) * speed;
        yPos += dy * (deltaTime / 1_000_000_000.0) * speed;

        if (Math.abs(xLast - xPos) > 2 || Math.abs(yLast - yPos) > 2) {
            xLast = xPos;
            yLast = yPos;
            return true;
        }
        return false;
    }

    public void setDirectionX(int dx) {
        this.dx = dx;
    }

    public void setDirectionY(int dy) {
        this.dy = dy;
    }
}
