import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.io.PrintWriter;
import java.net.Socket;
import java.nio.charset.StandardCharsets;
import java.util.ArrayList;

public class ClientSocketThread extends Thread {
    private Socket socket;
    private BufferedReader in;
    private PrintWriter out;

    public static final ArrayList<ClientSocketThread> clientList = new ArrayList<>(10);

    public ClientSocketThread(Socket socket) throws IOException {
        this.socket = socket;
        in = new BufferedReader(
                new InputStreamReader(socket.getInputStream(), StandardCharsets.UTF_8));
        out = new PrintWriter(socket.getOutputStream(), true, StandardCharsets.UTF_8);
    }

    @Override
    public void run() {
        try {
            String msgFromClient;
            while ((msgFromClient = in.readLine()) != null) {
                System.out.println("Från klienten: " + msgFromClient);
                writeToAllClients(msgFromClient);
            }
        } catch (IOException e) {
            System.out.println("Anslutningen bröts: " + e.getMessage());
        } finally {
            synchronized (clientList) {
                clientList.remove(this);
            }
            try {
                socket.close();
            } catch (IOException e) {
                System.out.println("Kunde inte stänga anslutningen.");
            }
        }
    }

    public void writeToClient(String msg) {
        if (msg != null) { // Skicka aldrig null
            out.println(msg);
        }
    }

    public void writeToAllClients(String msg) {
        synchronized (clientList) {
            for (ClientSocketThread client : clientList) {
                client.writeToClient(msg);
            }
        }
    }
}
