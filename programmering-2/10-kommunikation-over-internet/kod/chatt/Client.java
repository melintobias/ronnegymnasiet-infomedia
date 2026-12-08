import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.io.PrintWriter;
import java.net.Socket;
import java.nio.charset.StandardCharsets;

import javax.swing.JOptionPane;

public class Client extends Thread {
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

    public void writeToServer(String msg) {
        out.println(msg);
    }

    public void close() {
        try {
            socket.close(); // Stänger även strömmarna
        } catch (IOException e) {
            System.out.println("Kunde inte stänga anslutningen.");
        }
    }

    @Override
    public void run() {
        try {
            while (true) {
                String msgFromServer = in.readLine();
                if (msgFromServer == null) {
                    throw new IOException("Servern stängde anslutningen.");
                }
                System.out.println(msgFromServer);
            }
        } catch (IOException e) {
            System.out.println(e.getMessage());
        } finally {
            close();
        }
    }

    public static void main(String[] args) {
        try {
            Client client = new Client();
            client.start();
            String msg = JOptionPane.showInputDialog("Meddelande till servern (q avslutar)");
            while (msg != null && !msg.equals("q")) {
                client.writeToServer(msg);
                msg = JOptionPane.showInputDialog("Meddelande till servern (q avslutar)");
            }
            client.close();
        } catch (IOException e) {
            JOptionPane.showMessageDialog(null, "Kunde inte ansluta till servern.");
        }
    }
}
