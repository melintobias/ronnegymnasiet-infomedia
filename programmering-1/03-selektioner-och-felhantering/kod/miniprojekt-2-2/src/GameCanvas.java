import java.awt.Canvas;
import java.awt.Color;
import java.awt.Dimension;
import java.awt.Graphics2D;
import java.awt.Image;
import java.awt.image.BufferStrategy;
import java.util.Random;

import javax.swing.ImageIcon;
import javax.swing.JFrame;
import javax.swing.JOptionPane;

/**
 * Motorn och grafiken i spelet.
 * Betrakta detta som en svart låda.
 *
 * @author Henrik Bygren
 * @since 2016-05-16
 * @see GameLogic
 */
@SuppressWarnings("serial") // Spelet serialiseras aldrig
public final class GameCanvas extends Canvas {
    /** Antal rutor i rutnätet. */
    private static final int COLUMNS = 40, ROWS = 30;

    /** Möjliga rörelseriktningar för den röda kvadraten. */
    private enum Direction {
        UP, DOWN, LEFT, RIGHT
    }

    private final Random random = new Random();
    private final BufferStrategy backBuffer;
    private final Image bg; // Bakgrundsbilden, rutnätet
    private final Dimension dimension = new Dimension(800, 600);

    private Direction enemyDirection; // Den röda kvadratens rörelseriktning

    private int meX, meY; // Den gröna kvadratens koordinater
    private int enemyX, enemyY; // Den röda kvadratens koordinater

    private int stepEnemy; // Steg kvar tills den röda kvadraten byter riktning

    private int steps = 0, totSteps = 0; // Den gröna kvadratens förflyttningar
    private int nrOfGames = 0; // Antal spel sedan start

    public GameCanvas() {
        createWindow();

        createBufferStrategy(2);
        backBuffer = getBufferStrategy();

        bg = new ImageIcon(getClass().getResource("/grid.png")).getImage();

        initGame();
    }

    /**
     * Ger kvadraterna startlägen för ett nytt spel.
     */
    private void initGame() {
        enemyX = random.nextInt(30, 40);
        enemyY = random.nextInt(0, 30);
        meX = random.nextInt(0, 10);
        meY = random.nextInt(0, 10);

        stepEnemy = 0;
        changeDirection();
    }

    /**
     * Skapar fönstret.
     */
    private void createWindow() {
        JFrame window = new JFrame("Grid Game");

        setPreferredSize(dimension);

        window.add(this);
        window.pack();
        window.setResizable(false);
        window.setVisible(true);
        window.setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);

        requestFocus();
    }

    /**
     * Spelloopen.
     */
    private void gameLoop() {
        while (true) {
            updateEnemy();
            GameLogic.updateGame(this);

            Graphics2D g = (Graphics2D) backBuffer.getDrawGraphics();
            g.drawImage(bg, 0, 0, dimension.width, dimension.height, null);

            g.setColor(Color.RED);
            g.fillRect(21 + 19 * enemyX, 15 + 19 * enemyY, 17, 18);

            g.setColor(Color.GREEN);
            g.fillRect(21 + 19 * meX, 15 + 19 * meY, 17, 18);

            g.dispose();
            backBuffer.show();

            steps++;
            hit();

            try {
                Thread.sleep(200);
            } catch (InterruptedException e) {
                return;
            }
        }
    }

    /**
     * Byter riktning på den röda kvadraten när stegen är slut.
     */
    private void changeDirection() {
        if (stepEnemy == 0) {
            enemyDirection = Direction.values()[random.nextInt(4)];
            stepEnemy = random.nextInt(2, 8);
        } else {
            stepEnemy--;
        }
    }

    /**
     * Flyttar den röda kvadraten ett steg. Vid kanten vänder den.
     */
    private void updateEnemy() {
        changeDirection();

        switch (enemyDirection) {
            case LEFT -> {
                if (enemyX <= 0) {
                    enemyDirection = Direction.RIGHT;
                } else {
                    enemyX--;
                }
            }
            case RIGHT -> {
                if (enemyX >= COLUMNS - 1) {
                    enemyDirection = Direction.LEFT;
                } else {
                    enemyX++;
                }
            }
            case UP -> {
                if (enemyY <= 0) {
                    enemyDirection = Direction.DOWN;
                } else {
                    enemyY--;
                }
            }
            case DOWN -> {
                if (enemyY >= ROWS - 1) {
                    enemyDirection = Direction.UP;
                } else {
                    enemyY++;
                }
            }
        }
    }

    /** Ökar den gröna kvadratens x-koordinat med 1. */
    public void incX() {
        if (meX < COLUMNS - 1) {
            meX++;
        }
    }

    /** Minskar den gröna kvadratens x-koordinat med 1. */
    public void decX() {
        if (meX > 0) {
            meX--;
        }
    }

    /** Ökar den gröna kvadratens y-koordinat med 1. */
    public void incY() {
        if (meY < ROWS - 1) {
            meY++;
        }
    }

    /** Minskar den gröna kvadratens y-koordinat med 1. */
    public void decY() {
        if (meY > 0) {
            meY--;
        }
    }

    public int getMeX() {
        return meX;
    }

    public int getMeY() {
        return meY;
    }

    public int getEnemyX() {
        return enemyX;
    }

    public int getEnemyY() {
        return enemyY;
    }

    /**
     * Testar om kvadraterna har krockat och visar i så fall statistik.
     */
    private void hit() {
        if (meX == enemyX && meY == enemyY) {
            nrOfGames++;
            totSteps += steps;
            JOptionPane.showMessageDialog(this, "Träff efter " + steps + " uppdateringar.\nOmgång: "
                    + nrOfGames + "\nMedel: " + (totSteps / (double) nrOfGames));

            steps = 0;
            initGame();
        }
    }

    /**
     * Startar spelet.
     */
    public static void main(String[] args) {
        new GameCanvas().gameLoop();
    }
}
