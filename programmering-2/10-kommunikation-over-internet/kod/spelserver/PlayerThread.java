import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.io.PrintWriter;
import java.net.Socket;
import java.nio.charset.StandardCharsets;
import java.util.HashMap;
import java.util.StringJoiner;

public class PlayerThread extends Thread {
    private Player player;

    /** Alla anslutna spelare. Används bara inuti synchronized (playerMap). */
    private static final HashMap<Integer, PlayerThread> playerMap = new HashMap<>();
    private static int newPlayerID = 1;

    private Socket socket;
    private BufferedReader in;
    private PrintWriter out;
    private volatile boolean quit = false;

    public PlayerThread(Socket socket) throws IOException {
        this.socket = socket;
        in = new BufferedReader(
                new InputStreamReader(socket.getInputStream(), StandardCharsets.UTF_8));
        out = new PrintWriter(socket.getOutputStream(), true, StandardCharsets.UTF_8);
    }

    public synchronized void notifyMyClient(Command cmd, String data) {
        out.println(cmd + "," + data);
    }

    public void notifyAllClients(Command cmd, String data) {
        synchronized (playerMap) {
            for (PlayerThread pt : playerMap.values()) {
                if (pt != this) { // Onödigt att skicka tillbaka
                    pt.notifyMyClient(cmd, data);
                }
            }
        }
    }

    public void closeConnection() {
        quit = true;
        if (player != null) {
            synchronized (playerMap) {
                playerMap.remove(player.getID());
            }
            notifyAllClients(Command.REMOVE, player.toString());
        }
        try {
            socket.close(); // Stänger även strömmarna
            System.out.println("Anslutningen är stängd.");
        } catch (IOException e) {
            System.out.println("Kunde inte stänga anslutningen.");
        }
    }

    @Override
    public void run() {
        try {
            while (!quit) {
                String input = in.readLine();
                if (input == null) { // Klienten stängde anslutningen
                    break;
                }
                exeCommand(input);
            }
        } catch (IOException e) {
            System.out.println("Anslutningen bröts: " + e.getMessage());
        } catch (RuntimeException e) {
            System.out.println("Ogiltigt meddelande: " + e.getMessage());
        } finally {
            closeConnection();
        }
    }

    public void exeCommand(String data) {
        String[] dataList = data.split(",");
        System.out.println(data);
        Command cmd = Command.valueOf(dataList[0]);

        switch (cmd) {
            case NEW_PLAYER:
                synchronized (playerMap) {
                    player = new Player(newPlayerID++,
                            (int) (Math.random() * 700), (int) (Math.random() * 500), 10);
                    playerMap.put(player.getID(), this);
                }
                notifyMyClient(Command.CONNECTED, player.toString());
                notifyAllClients(cmd, player.toString());
                System.out.println("Spelare " + player.getID() + " anslöt till servern.");
                break;
            case MOVE:
                int xPos = Integer.parseInt(dataList[2]);
                int yPos = Integer.parseInt(dataList[3]);
                player.update(xPos, yPos);
                notifyAllClients(cmd, player.toString());
                break;
            case GET_ALL:
                StringJoiner playerList = new StringJoiner(",");
                synchronized (playerMap) {
                    for (PlayerThread pt : playerMap.values()) {
                        if (pt != this) { // Onödigt att skicka tillbaka
                            playerList.add(pt.toString());
                        }
                    }
                }
                if (playerList.length() > 0) {
                    notifyMyClient(Command.UPDATE_ALL, playerList.toString());
                }
                break;
            case HIT:
                break;
            case DEAD:
                break;
            default:
                break;
        }
    }

    @Override
    public String toString() {
        return player.toString();
    }
}
