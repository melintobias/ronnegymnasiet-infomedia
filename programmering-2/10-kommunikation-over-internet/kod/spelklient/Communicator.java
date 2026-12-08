import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.io.PrintWriter;
import java.net.Socket;
import java.nio.charset.StandardCharsets;

public class Communicator extends Thread {
    private Socket socket;
    private int port;
    private String host;
    private BufferedReader in;
    private volatile PrintWriter out;
    private GameController gameController;
    private volatile boolean quit = false;

    public Communicator(String host, int port) {
        this.host = host;
        this.port = port;
    }

    public void connect(GameController gameController) {
        this.gameController = gameController;
        start();
    }

    public void notifyServer(Command cmd, String data) {
        out.println(cmd + "," + data);
    }

    public void notifyServer(Command cmd) {
        out.println(cmd);
    }

    @Override
    public void run() {
        try {
            socket = new Socket(host, port);
            out = new PrintWriter(socket.getOutputStream(), true, StandardCharsets.UTF_8);
            in = new BufferedReader(
                    new InputStreamReader(socket.getInputStream(), StandardCharsets.UTF_8));
            notifyServer(Command.NEW_PLAYER);

            while (!quit) {
                String input = in.readLine();
                if (input == null) {
                    throw new IOException("Servern stängde anslutningen.");
                }
                gameController.updatePlayerMap(input);
            }
        } catch (IOException e) {
            if (!quit) {
                gameController.connectionLost(e.getMessage());
            }
        } finally {
            closeConnection();
        }
    }

    public void closeConnection() {
        quit = true;
        try {
            if (socket != null) {
                socket.close(); // Stänger även strömmarna
            }
        } catch (IOException e) {
            System.out.println("Kunde inte stänga anslutningen.");
        }
    }
}
