import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.io.PrintWriter;
import java.net.ServerSocket;
import java.net.Socket;
import java.nio.charset.StandardCharsets;

public class Server {
    private static final int PORT = 9001;
    private ServerSocket serverSocket;

    public Server() throws IOException {
        serverSocket = new ServerSocket(PORT);
    }

    public void start() throws IOException {
        Socket socket = serverSocket.accept(); // Väntar på en klient
        talk(socket);
    }

    public void talk(Socket socket) throws IOException {
        BufferedReader in = new BufferedReader(
                new InputStreamReader(socket.getInputStream(), StandardCharsets.UTF_8));
        PrintWriter out = new PrintWriter(socket.getOutputStream(), true, StandardCharsets.UTF_8);

        String msgFromClient;
        while ((msgFromClient = in.readLine()) != null) {
            System.out.println("Från klienten: " + msgFromClient);
            out.println("Jag tog emot ditt meddelande: " + msgFromClient);
        }
        System.out.println("Klienten stängde anslutningen.");
        socket.close();
        serverSocket.close();
    }

    public static void main(String[] args) throws IOException {
        new Server().start();
    }
}
