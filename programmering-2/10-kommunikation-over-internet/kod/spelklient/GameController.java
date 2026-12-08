import java.awt.Color;
import java.util.HashMap;

import javax.swing.JOptionPane;

public class GameController extends Thread {
    private static final long FRAME_TIME = 33_333_333; // Cirka 30 bilder per sekund

    private GameFrame gameFrame;
    private Communicator communicator;
    private HashMap<Integer, Player> playerMap = new HashMap<>();
    private ClientPlayer me;
    private long lastUpdateTime;
    private volatile boolean gameRunning = true;

    public GameController(GameFrame gameFrame, String host) {
        this.gameFrame = gameFrame;
        communicator = new Communicator(host, 9001);
    }

    public void connect() {
        communicator.connect(this);
    }

    public void closeConnection() {
        gameRunning = false;
        communicator.closeConnection();
    }

    public void connectionLost(String reason) {
        gameRunning = false;
        JOptionPane.showMessageDialog(gameFrame, "Anslutningen till servern bröts: " + reason);
        System.exit(0);
    }

    public void update(long deltaTime) {
        me.setDirectionX(0);
        me.setDirectionY(0);

        if (gameFrame.keyDown.get("right")) {
            me.setDirectionX(1);
        }
        if (gameFrame.keyDown.get("left")) {
            me.setDirectionX(-1);
        }
        if (gameFrame.keyDown.get("down")) {
            me.setDirectionY(1);
        }
        if (gameFrame.keyDown.get("up")) {
            me.setDirectionY(-1);
        }

        if (me.update(deltaTime)) {
            communicator.notifyServer(Command.MOVE, me.toString());
        }
    }

    public synchronized void updatePlayerMap(String data) {
        String[] dataList = data.split(",");
        Command cmd = Command.valueOf(dataList[0]);
        int playerID = Integer.parseInt(dataList[1]);
        int xPos = Integer.parseInt(dataList[2]);
        int yPos = Integer.parseInt(dataList[3]);
        int health = Integer.parseInt(dataList[4]);

        switch (cmd) {
            case CONNECTED:
                me = new ClientPlayer(playerID, xPos, yPos, health);
                me.setColor(Color.BLUE);
                playerMap.put(playerID, me);
                start(); // Startar spelloopen
                communicator.notifyServer(Command.GET_ALL, me.toString());
                break;
            case UPDATE_ALL:
                for (int i = 1; i + 3 < dataList.length; i += 4) {
                    playerID = Integer.parseInt(dataList[i]);
                    xPos = Integer.parseInt(dataList[i + 1]);
                    yPos = Integer.parseInt(dataList[i + 2]);
                    health = Integer.parseInt(dataList[i + 3]);
                    playerMap.put(playerID, new Player(playerID, xPos, yPos, health));
                }
                break;
            case MOVE:
                Player player = playerMap.get(playerID);
                if (player == null) { // Spelaren är inte känd än
                    playerMap.put(playerID, new Player(playerID, xPos, yPos, health));
                } else {
                    player.update(xPos, yPos);
                }
                break;
            case NEW_PLAYER:
                playerMap.put(playerID, new Player(playerID, xPos, yPos, health));
                break;
            case REMOVE:
                playerMap.remove(playerID);
                break;
            default:
                break;
        }
    }

    @Override
    public void run() {
        lastUpdateTime = System.nanoTime();
        while (gameRunning) {
            long deltaTime = System.nanoTime() - lastUpdateTime;
            if (deltaTime > FRAME_TIME) {
                lastUpdateTime = System.nanoTime();
                synchronized (this) { // Samma lås som updatePlayerMap
                    update(deltaTime);
                    gameFrame.render(playerMap);
                }
            } else {
                try {
                    Thread.sleep(1); // Låt processorn vila i stället för att snurra
                } catch (InterruptedException e) {
                    Thread.currentThread().interrupt();
                    gameRunning = false;
                }
            }
        }
    }
}
