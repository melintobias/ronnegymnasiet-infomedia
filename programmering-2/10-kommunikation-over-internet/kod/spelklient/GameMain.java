import javax.swing.JOptionPane;

public class GameMain {
    private GameController gameController;
    private GameFrame gameFrame;
    private String host;

    public GameMain() {
        host = JOptionPane.showInputDialog("Serverns adress", "127.0.0.1");
        if (host == null) { // Användaren klickade på Avbryt
            System.exit(0);
        }
        gameFrame = new GameFrame();
        gameController = new GameController(gameFrame, host);
        gameController.connect();
    }

    public static void main(String[] args) {
        new GameMain();
    }
}
