package game;

import game.controller.GameController;
import se.egy.graphics.GameScreen;

public class GameMain {
    public static void main(String[] args) {
        // Sätt sista argumentet till false vid testkörning för enklare felsökning
        GameScreen gs = new GameScreen("Game", 800, 600, true);
        GameController gc = new GameController(gs, 60);
        gc.runGame();
    }
}
