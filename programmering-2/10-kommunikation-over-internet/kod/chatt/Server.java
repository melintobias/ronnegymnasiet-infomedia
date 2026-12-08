import java.io.IOException;
import java.net.ServerSocket;
import java.net.Socket;

public class Server {
    private int port = 9001;
    private ServerSocket serverSocket;

    public Server() throws IOException {
        System.out.println("Servern är igång ...");
        serverSocket = new ServerSocket(port);

        while (true) {
            Socket socket = serverSocket.accept();
            ClientSocketThread clientThread = new ClientSocketThread(socket);

            synchronized (ClientSocketThread.clientList) {
                ClientSocketThread.clientList.add(clientThread);
                System.out.println("Anslutna klienter: " + ClientSocketThread.clientList.size());
            }
            clientThread.start();
            clientThread.writeToClient("Du är ansluten!");
        }
    }

    public static void main(String[] args) throws IOException {
        new Server();
    }
}
