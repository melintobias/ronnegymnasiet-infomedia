import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.io.PrintWriter;
import java.net.Socket;
import java.nio.charset.StandardCharsets;

import javax.swing.JOptionPane;

public class Client {
    private String host = "127.0.0.1"; // Serverns IP-adress
    private int port = 9001; // Samma port som servern

    private BufferedReader in;
    private PrintWriter out;
    private Socket socket;

    public Client() throws IOException {
        socket = new Socket(host, port);
        in = new BufferedReader(
                new InputStreamReader(socket.getInputStream(), StandardCharsets.UTF_8));
        out = new PrintWriter(socket.getOutputStream(), true, StandardCharsets.UTF_8);
    }

    public void talk() throws IOException {
        while (true) {
            String sendMsg = JOptionPane.showInputDialog("Meddelande");
            if (sendMsg == null) { // Användaren klickade på Avbryt
                break;
            }
            out.println(sendMsg);

            String msgFromServer = in.readLine();
            if (msgFromServer == null) { // Servern stängde anslutningen
                break;
            }
            System.out.println("Från servern: " + msgFromServer);
        }
        socket.close();
    }

    public static void main(String[] args) {
        try {
            new Client().talk();
        } catch (IOException e) {
            System.out.println("Kunde inte kommunicera med servern: " + e.getMessage());
        }
    }
}
