import java.io.IOException;
import java.net.ServerSocket;
import java.net.Socket;

public class GameServer {
    private int port;
    private ServerSocket listener;

    public GameServer(int port) throws IOException {
        this.port = port;
        listener = new ServerSocket(port);
    }

    public void listenToConnections() {
        try {
            while (true) {
                Socket socket = listener.accept();
                new PlayerThread(socket).start();
            }
        } catch (IOException e) {
            e.printStackTrace();
        } finally {
            try {
                listener.close();
            } catch (IOException e) {
                e.printStackTrace();
            }
        }
    }

    public static void main(String[] args) throws IOException {
        GameServer server = new GameServer(9001);
        System.out.println("Spelservern är igång på port " + server.port + ".");
        server.listenToConnections();
    }
}
