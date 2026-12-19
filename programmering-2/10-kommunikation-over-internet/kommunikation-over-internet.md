---
titel: Kommunikation över internet
kurs: programmering-2
moment: 10-kommunikation-over-internet
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [java, nätverk, socket, trådar, synkronisering, undantag, överlagring]
licens: CC-BY-NC-SA-4.0
---

# Kommunikation över internet

_Programmering 2 · Moment 10 · Kommunikation över internet · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

## Nätverkskommunikation

I momentet bygger du ett enkelt nätverksspel. Flera klienter ansluter till en spelserver och spelar mot varandra.

Du arbetar med följande begrepp:

- socket
- strömmar
- trådar
- undantagshantering
- synkronisering
- överlagring

Filmerna i [momentets README](README.md#läs-mer) förklarar många av begreppen mer utförligt. All kod i genomgången finns också som körbara filer i mappen 💻 [`kod`](kod/).

## TCP-socketar

En socket är en ändpunkt för kommunikation mellan två program i ett nätverk. Java skiljer på `Socket`, som används av klienten, och `ServerSocket`, som används av servern.[^tcp]

1. Klienten skapar en `Socket` för att ansluta till en annan dator, servern. Klienten anger serverns IP-adress och en port som programmen kommunicerar genom.
2. På servern väntar en `ServerSocket` på att någon ska ansluta.
3. Servern accepterar anslutningen och skapar en egen `Socket` för kommunikationen med klienten.
4. Servern skapar en ny `Socket` för varje klient som ansluter.

```mermaid
flowchart LR
    subgraph k3[Klient 3]
        ks3[Socket]
    end
    subgraph k2[Klient 2]
        ks2[Socket]
    end
    subgraph k1[Klient 1]
        ks1[Socket]
    end
    subgraph server[Server]
        s3[Socket 3]
        s2[Socket 2]
        s1[Socket 1]
        ss[ServerSocket]
    end
    ks3 <--> s3
    ks2 <--> s2
    ks1 <--> s1
    s3 & s2 & s1 ~~~ ss
```

Till varje socket kopplar du två strömmar: en för att läsa och en för att skriva.

### En enkel server och klient

#### Servern

Den första servern skapar en förbindelse med en enda klient. Den har en inström och en utström. Filmen 🎞️ [Socket del 1](https://youtu.be/-1K7J9m76V4) går igenom koden och undantagshanteringen.

Koden finns i 💻 [`kod/eko`](kod/eko/).

```java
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
```

`private static final int PORT = 9001;` anger vilken port kommunikationen använder.

`serverSocket = new ServerSocket(PORT);` skapar en `ServerSocket` som lyssnar på port 9001. Den väntar alltså på klienter som vill ansluta.

`Socket socket = serverSocket.accept();` stoppar programmet tills en klient ansluter. Då skapas en socket för kommunikationen mellan servern och klienten, och den skickas till metoden `talk`.

I `talk` skapas strömmarna. `in` tar emot text från klienten och `out` skickar text till klienten.[^utf8]

`in.readLine()` stoppar programmet tills klienten skickar en rad. Servern skriver ut raden i terminalen och skickar ett svar till klienten. När klienten stänger anslutningen returnerar `readLine` värdet `null`, och loopen avslutas.[^null]

##### Problem med servern

Servern kan inte skicka något förrän den har tagit emot ett meddelande, och bara en klient kan ansluta. Det tas upp i filmen.

#### Klienten

För att testa servern behöver du en klient som ansluter till den. Se andra halvan av filmen 🎞️ [Socket del 1](https://youtu.be/-1K7J9m76V4).

```java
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
```

`host` anger serverns IP-adress, och `port` anger vilken port kommunikationen använder. `127.0.0.1` betyder den egna datorn.

`socket = new Socket(host, port);` ansluter till servern. Om det inte går kastas ett `IOException`. Det gäller också när strömmarna skapas.

Metoden `talk` behöver ingen parameter, eftersom `socket` är ett fält i klassen. `while`-loopen gör att kommunikationen fortsätter. Klienten läser in ett meddelande i `sendMsg` och skickar det till servern med `out`. Sedan väntar klienten på svaret och skriver ut det i terminalen.

##### Problem med klienten

Klienten kan bara ta emot meddelanden från servern direkt efter att den själv har skickat ett. Programmet körs sekventiellt, en sats i taget.

## Trådar

För att flera klienter ska kunna vara anslutna samtidigt, och för att meddelanden ska kunna skickas när som helst, behöver programmet en tråd för varje anslutning.

### Vad är en tråd?

En tråd (thread) är en del av ett program som körs parallellt med andra delar. Datorer har i dag flera processorkärnor och kan köra flera trådar samtidigt. Även med en enda kärna fungerar trådar, eftersom processorn hela tiden växlar mellan dem.

### En flertrådad server

En klass blir en tråd genom att ärva från klassen `Thread`. Koden som ska köras i tråden skriver du i metoden `run`. Tråden startas med metoden `start`, som i sin tur anropar `run` i den nya tråden.[^virtuella]

Servern i 💻 [`kod/chatt`](kod/chatt/) har en loop som väntar på klienter. När en klient ansluter skapas en socket och ett objekt av klassen `ClientSocketThread`. Objektet läggs i listan `clientList`, och tråden startas med `start`.

```java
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
```

Klassen `ClientSocketThread` sköter kommunikationen med en klient. Metoden `run` läser meddelanden från klienten tills anslutningen stängs. Varje meddelande skickas vidare till alla anslutna klienter med `writeToAllClients`. Det blir en chatt. När klienten kopplar ner tas tråden bort ur listan.

```java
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
```

### Synkronisering med synchronized

När flera trådar samtidigt vill ändra till exempel en `ArrayList` kan listan bli fel. Med nyckelordet `synchronized` anger du att ett kodblock ska köras klart innan någon annan tråd får komma åt samma objekt. Nyckelordet används ofta i metoddeklarationer.

#### Två exempel med synchronized

Ett synkroniserat kodblock:

```java
synchronized (clientList) {
    clientList.remove(this);
}
```

Andra trådar som vill köra ett block som är synkroniserat på `clientList` får vänta tills den tråd som kom först har kört klart sitt block. I chattservern är alla ställen som läser eller ändrar `clientList` synkroniserade på listan.[^lista]

En synkroniserad metod:

```java
public synchronized void notifyMyClient(Command cmd, String data) {
    out.println(cmd + "," + data);
}
```

Metoden körs klart innan nästa tråd får anropa en synkroniserad metod på samma objekt.

## Undantag

När du skapar ett objekt eller anropar en metod kan ett undantag (exception) kastas. Det betyder att ett fel har inträffat. Undantag som metoden deklarerar med `throws` måste du hantera med en `try`-`catch`-sats eller kasta vidare till den som anropar din metod.

Java har många undantag, till exempel

- `IOException`
- `NullPointerException`
- `NumberFormatException`
- `ArrayIndexOutOfBoundsException`
- `ArithmeticException`.

Alla undantag ärver från klassen `Exception`.[^runtime] Filmen 🎞️ [Undantag](https://youtu.be/D7yKw9MQjRM) går igenom dem.

Du kan också kasta ett undantag själv:

```java
if (msgFromServer == null) {
    throw new IOException("Servern stängde anslutningen.");
}
```

Om raderna står i en metod måste felet hanteras där metoden anropas.

### try, catch och finally

`try` och `catch` känner du igen. Det nya är `finally`, som används för att städa upp. Koden i `finally` körs alltid, oavsett om ett fel har inträffat eller inte.

```text
try {
    sats;
    sats som kan kasta ett undantag;
    sats;
} catch (Exception e) {
    sats som hanterar felet;
} finally {
    sats som alltid körs, till exempel stänger anslutningen;
}
```

### throws

Ibland är det bättre att inte hantera undantagen direkt i metoden. Det kan finnas flera ställen där samma typ av fel kan uppstå, och vid vilket som helst av dem ska programmet avslutas eller kontakten med servern brytas. Då låter du metoden som anropar hantera felet och skriver `throws` i metodhuvudet:

```java
public Client() throws IOException {
    socket = new Socket(host, port);
    in = new BufferedReader(
            new InputStreamReader(socket.getInputStream(), StandardCharsets.UTF_8));
    out = new PrintWriter(socket.getOutputStream(), true, StandardCharsets.UTF_8);
}
```

Både `new Socket(host, port)` och strömmarna kan kasta `IOException`. Nu måste `main`, som skapar objektet, hantera felet.

### Chattklienten

Klienten får en tråd som lyssnar på meddelanden från servern och skriver ut dem. Huvudtråden läser in meddelanden från användaren och skickar dem.

```java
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
```

Starta servern och sedan några chattklienter. Om ni är på samma nätverk kan ni starta servern på en dator och klienterna på andra. Ändra då IP-adressen i klienten till serverns adress.[^brandvagg]

## Multiplayerspelet: spelservern

Skapa två projekt, ett för spelservern och ett för spelklienten. Döp serverprojektet till `GameServer`. Koden finns i 💻 [`kod/spelserver`](kod/spelserver/).

### Vad ska spelservern kunna?

- Ansluta klienter via socketar och ge varje spelare ett id.
- Ta emot uppdateringar från klienterna och skicka dem vidare.

#### Protokollet

För att kommunicera behövs ett protokoll, en uppsättning regler för hur data som skickas är formaterad. När en klient meddelar att den har flyttat sig måste servern och de andra klienterna kunna plocka ut informationen ur meddelandet.

Spelet använder ett eget enkelt protokoll. Varje meddelande är en rad på formen

```text
KOMMANDO,playerID,xPos,yPos,health
```

Med `split(",")` är det enkelt att dela upp meddelandet:

```java
String input = in.readLine();
String[] inputList = input.split(",");
```

När data om flera spelare ska skickas skrivs de efter varandra i samma ordning:

```text
KOMMANDO,playerID,xPos,yPos,health,playerID,xPos,yPos,health,...
```

#### Kommandon

| Kommando | Betydelse |
| --- | --- |
| `NEW_PLAYER` | Skickas av klienten till servern när anslutningen är klar. Det är det första som händer i kommunikationen. Servern skickar sedan `NEW_PLAYER` vidare till de andra klienterna. |
| `CONNECTED` | Servern svarar den nya klienten med spelarens id och startposition. |
| `MOVE` | Uppdaterar en spelares läge. Skickas från en klient till servern och från servern till de andra klienterna. |
| `GET_ALL` | Klienten ber om alla spelare som deltar. Skickas efter `CONNECTED`. |
| `UPDATE_ALL` | Servern svarar på `GET_ALL` med alla andra spelare. |
| `REMOVE` | Servern meddelar klienterna att en spelare ska tas bort. Klienten kan också skicka det när den avslutar.[^remove] |
| `HIT`, `DEAD` | Implementeras vid behov. |

#### Enum

Kommandona är en `enum`, en uppräkningstyp med en samling konstanter.

```java
public enum Command {
    CONNECTED, MOVE, HIT, DEAD,
    NEW_PLAYER, GET_ALL, UPDATE_ALL, REMOVE
}
```

Så här använder du kommandona i en `switch`-sats:

```java
switch (cmd) {
    case MOVE:
        playerMap.get(playerID).update(xPos, yPos);
        break;
    case NEW_PLAYER:
        playerMap.put(playerID, new Player(playerID, xPos, yPos, health));
        break;
    default:
        break;
}
```

### Serverns struktur

```mermaid
classDiagram
    class GameServer {
        -port : int
        -listener : ServerSocket
        +GameServer(int)
        +listenToConnections()
        +main(String[])$
    }
    class Command {
        <<enum>>
        MOVE
        HIT
        DEAD
        CONNECTED
        NEW_PLAYER
        GET_ALL
        UPDATE_ALL
        REMOVE
    }
    class PlayerThread {
        -player : Player
        -socket : Socket
        -in : BufferedReader
        -out : PrintWriter
        -playerMap : HashMap~Integer, PlayerThread~$
        -newPlayerID : int$
        -quit : boolean
        +PlayerThread(Socket)
        +notifyMyClient(Command, String)
        +notifyAllClients(Command, String)
        +closeConnection()
        +run()
        +exeCommand(String)
        +toString() String
    }
    class Player {
        -playerID : int
        -xPos : double
        -yPos : double
        -health : int
        -area : Rectangle
        +Player(int, int, int, int)
        +Player(int, int, int, int, Rectangle)
        +update(int)
        +update(int, int)
        +update(int, int, int)
        +getArea() Rectangle
        +collision(Player) boolean
        +getID() int
        +toString() String
    }
    GameServer ..> PlayerThread : skapar
    PlayerThread ..> Command
    Thread <|-- PlayerThread
    PlayerThread o-- "0..n" PlayerThread : playerMap
    PlayerThread *-- "1" Player
```

- **`GameServer`** är i stort sett samma som servern ovan. Den väntar på klienter som vill ansluta och skapar en ny tråd, `PlayerThread`, för varje klient.
- **`Player`** är modellen för en spelare. `PlayerThread` skapar en instans för varje klient som ansluter.
- **`PlayerThread`** är tråden som sköter kommunikationen mellan servern och en klient. Den har ett `Player`-objekt med klientens egenskaper och läggs i tabellen `playerMap`, en `HashMap`. Tabellen behövs för att skicka meddelanden från en klient till de andra.

### Programmet

#### GameServer

Klassen är en variant av servern du redan har skrivit.

```java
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
```

#### Player och överlagring

Klassen `Player` har flera metoder som heter `update` men tar olika parametrar, så att olika egenskaper kan uppdateras. Det kallas att metoden är **överlagrad** (overloaded).

> [!NOTE]
> Överlagring betyder att flera metoder har samma namn men olika antal eller typer av parametrar.

Klassen överskuggar (override) också metoden `toString`. Den returnerar egenskaperna som en kommaseparerad sträng, vilket är praktiskt när data om en spelare ska skickas till andra klienter.

```java
import java.awt.Rectangle;

public class Player {
    private int playerID;
    private double xPos, yPos;
    private int health;

    private Rectangle area;

    public Player(int playerID, int xPos, int yPos, int health) {
        this(playerID, xPos, yPos, health, new Rectangle(xPos, yPos, 32, 32));
    }

    public Player(int playerID, int xPos, int yPos, int health, Rectangle area) {
        this.playerID = playerID;
        this.xPos = xPos;
        this.yPos = yPos;
        this.health = health;
        this.area = area;
    }

    public void update(int health) {
        this.health = health;
    }

    public void update(int xPos, int yPos) {
        this.xPos = xPos;
        this.yPos = yPos;
        this.area.setLocation(xPos, yPos);
    }

    public void update(int xPos, int yPos, int health) {
        this.update(health);
        this.update(xPos, yPos);
    }

    public Rectangle getArea() {
        return area;
    }

    public boolean collision(Player otherPlayer) {
        return this.area.intersects(otherPlayer.getArea());
    }

    public int getID() {
        return playerID;
    }

    @Override
    public String toString() {
        return playerID + "," + (int) xPos + "," + (int) yPos + "," + health;
    }
}
```

#### PlayerThread

Klassen beskriver anslutningen till en enskild klient. Filmen 🎞️ [Klassen PlayerThread](https://youtu.be/oDs6HBztPCM) går igenom den.

`exeCommand` tolkar varje meddelande från klienten. Alla anrop som läser eller ändrar `playerMap` sker inuti `synchronized (playerMap)`, eftersom alla trådar delar tabellen.[^playermap]

```java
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
```

## Spelet: klienten

Skapa ett separat projekt för klienten, eftersom klient och server är två olika program. Döp projektet till `GameClient`. Koden finns i 💻 [`kod/spelklient`](kod/spelklient/). Kopiera `Command.java` från servern.

Spelet är mycket enkelt och har många brister. Tanken är att du får en stomme till en klient som kan delta i ett spel med flera spelare. Du styr en blå kvadrat med piltangenterna. De andra spelarna syns som röda kvadrater.

### Klientens struktur

```mermaid
classDiagram
    class Command {
        <<enum>>
        MOVE
        HIT
        DEAD
        CONNECTED
        NEW_PLAYER
        GET_ALL
        UPDATE_ALL
        REMOVE
    }
    class GameMain {
        -gameController : GameController
        -gameFrame : GameFrame
        -host : String
        +GameMain()
        +main(String[])$
    }
    class GameController {
        -gameFrame : GameFrame
        -communicator : Communicator
        -playerMap : HashMap~Integer, Player~
        -me : ClientPlayer
        -lastUpdateTime : long
        -gameRunning : boolean
        -FRAME_TIME : long$
        +GameController(GameFrame, String)
        +connect()
        +closeConnection()
        +connectionLost(String)
        +update(long)
        +updatePlayerMap(String)
        +run()
    }
    class Communicator {
        -socket : Socket
        -port : int
        -host : String
        -in : BufferedReader
        -out : PrintWriter
        -gameController : GameController
        -quit : boolean
        +Communicator(String, int)
        +connect(GameController)
        +notifyServer(Command, String)
        +notifyServer(Command)
        +closeConnection()
        +run()
    }
    class GameFrame {
        -gameCanvas : Canvas
        -backBuffer : BufferStrategy
        +keyDown : Map~String, Boolean~
        -canvasDimension : Dimension
        +GameFrame()
        +createWindow()
        +render(Map~Integer, Player~)
        +keyPressed(KeyEvent)
        +keyReleased(KeyEvent)
        +keyTyped(KeyEvent)
        -setKey(int, boolean)
        +getCanvasDimension() Dimension
    }
    class Player {
        -playerID : int
        #xPos : double
        #yPos : double
        -health : int
        -color : Color
        +Player(int, int, int, int)
        +setColor(Color)
        +update(int)
        +update(int, int)
        +update(int, int, int)
        +draw(Graphics2D)
        +toString() String
    }
    class ClientPlayer {
        -dx : int
        -dy : int
        -xLast : double
        -yLast : double
        -speed : int
        +ClientPlayer(int, int, int, int)
        +update(long) boolean
        +setDirectionX(int)
        +setDirectionY(int)
    }
    GameMain *-- "1" GameController
    GameMain *-- "1" GameFrame
    GameController o-- "1" GameFrame
    GameController *-- "1" Communicator
    Communicator --> "1" GameController
    GameController *-- "0..n" Player : playerMap
    GameController *-- "0..1" ClientPlayer : me
    GameFrame ..> Player : ritar
    GameController ..> Command
    Communicator ..> Command
    Player <|-- ClientPlayer
    GameController --|> Thread
    Communicator --|> Thread
    GameFrame --|> JFrame
    GameFrame ..|> KeyListener
```

- **`GameMain`** startar spelet. Först frågar en dialogruta efter spelserverns adress. Sedan skapas objekt av `GameFrame` och `GameController`.
- **`GameFrame`** liknar fönstren från spelprogrammeringen. Metoden `render` tar emot en tabell med alla spelare som ska ritas. Spelarna lagras i en `HashMap`, eftersom spelet hela tiden uppdaterar enskilda spelare och en `HashMap` hittar en spelare snabbare än en `ArrayList`. Spelloopen ligger i `GameController`.
- **`Player`** beskriver en motspelare med position, färg och hälsa. Hälsan används inte i exemplet. Varje spelare har ett unikt id, så att rätt spelare uppdateras. `toString` ger spelarens data i protokollets format.
- **`ClientPlayer`** ärver från `Player` och beskriver den egna spelaren. Den har metoder för att uppdatera läget och ändra rörelseriktningen och ritas i blått.
- **`Communicator`** sköter kommunikationen med servern i en egen tråd. Den ansluter till servern, skickar data och lämnar mottagen data till `GameController` via metoden `updatePlayerMap`.
- **`GameController`** är navet i programmet. Den kör spelloopen, uppdaterar den egna spelarens läge, utför kommandon från servern, skickar uppdateringar till servern och ber `GameFrame` att rita en ny bild.

### Programmet

#### GameMain

```java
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
```

#### GameFrame

```java
import java.awt.Canvas;
import java.awt.Color;
import java.awt.Dimension;
import java.awt.Graphics2D;
import java.awt.event.KeyEvent;
import java.awt.event.KeyListener;
import java.awt.image.BufferStrategy;
import java.util.Map;
import java.util.concurrent.ConcurrentHashMap;

import javax.swing.JFrame;

public final class GameFrame extends JFrame implements KeyListener {
    public Map<String, Boolean> keyDown = new ConcurrentHashMap<>();
    private Canvas gameCanvas;
    private BufferStrategy backBuffer;
    private Dimension canvasDimension = new Dimension(800, 600);

    public GameFrame() {
        keyDown.put("left", false);
        keyDown.put("right", false);
        keyDown.put("up", false);
        keyDown.put("down", false);
        createWindow();
        addKeyListener(this);
    }

    public void createWindow() {
        gameCanvas = new Canvas();
        gameCanvas.setSize(canvasDimension);
        gameCanvas.setFocusable(false);
        add(gameCanvas);
        pack();
        setMinimumSize(getSize());
        setDefaultCloseOperation(EXIT_ON_CLOSE);
        setVisible(true);
        gameCanvas.createBufferStrategy(2);
        backBuffer = gameCanvas.getBufferStrategy();
    }

    public void render(Map<Integer, Player> playerMap) {
        Graphics2D g = (Graphics2D) backBuffer.getDrawGraphics();
        g.setColor(Color.BLACK);
        g.fillRect(0, 0, gameCanvas.getWidth(), gameCanvas.getHeight());
        for (Player player : playerMap.values()) {
            player.draw(g);
        }
        g.dispose();
        backBuffer.show();
    }

    @Override
    public void keyPressed(KeyEvent e) {
        setKey(e.getKeyCode(), true);
    }

    @Override
    public void keyReleased(KeyEvent e) {
        setKey(e.getKeyCode(), false);
    }

    private void setKey(int key, boolean down) {
        if (key == KeyEvent.VK_LEFT) {
            keyDown.put("left", down);
        } else if (key == KeyEvent.VK_RIGHT) {
            keyDown.put("right", down);
        } else if (key == KeyEvent.VK_UP) {
            keyDown.put("up", down);
        } else if (key == KeyEvent.VK_DOWN) {
            keyDown.put("down", down);
        }
    }

    @Override
    public void keyTyped(KeyEvent e) {
    }

    public Dimension getCanvasDimension() {
        return canvasDimension;
    }
}
```

#### Player

```java
import java.awt.Color;
import java.awt.Graphics2D;

public class Player {
    private int playerID;
    protected double xPos, yPos;
    private int health;
    private Color color = Color.RED;

    public Player(int playerID, int xPos, int yPos, int health) {
        this.playerID = playerID;
        this.xPos = xPos;
        this.yPos = yPos;
        this.health = health;
    }

    public void setColor(Color color) {
        this.color = color;
    }

    public void update(int health) {
        this.health = health;
    }

    public void update(int xPos, int yPos) {
        this.xPos = xPos;
        this.yPos = yPos;
    }

    public void update(int xPos, int yPos, int health) {
        this.update(health);
        this.update(xPos, yPos);
    }

    public void draw(Graphics2D g) {
        g.setColor(color);
        g.fillRect((int) xPos, (int) yPos, 32, 32);
    }

    @Override
    public String toString() {
        return playerID + "," + (int) xPos + "," + (int) yPos + "," + health;
    }
}
```

#### ClientPlayer

```java
public class ClientPlayer extends Player {
    private int dx = 0, dy = 0, speed = 150; // Hastighet i pixlar per sekund
    private double xLast, yLast;

    public ClientPlayer(int playerID, int xPos, int yPos, int health) {
        super(playerID, xPos, yPos, health);
        xLast = xPos;
        yLast = yPos;
    }

    /**
     * Flyttar spelaren.
     *
     * @param deltaTime tiden sedan förra uppdateringen i nanosekunder
     * @return true om spelaren har flyttat sig mer än 2 pixlar sedan förra meddelandet
     */
    public boolean update(long deltaTime) {
        xPos += dx * (deltaTime / 1_000_000_000.0) * speed;
        yPos += dy * (deltaTime / 1_000_000_000.0) * speed;

        if (Math.abs(xLast - xPos) > 2 || Math.abs(yLast - yPos) > 2) {
            xLast = xPos;
            yLast = yPos;
            return true;
        }
        return false;
    }

    public void setDirectionX(int dx) {
        this.dx = dx;
    }

    public void setDirectionY(int dy) {
        this.dy = dy;
    }
}
```

#### Communicator

```java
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
```

#### GameController

`updatePlayerMap` körs i `Communicator`-tråden, medan spelloopen körs i `GameController`-tråden. Båda använder `playerMap`, så spelloopen uppdaterar och ritar inuti `synchronized (this)`, med samma lås som den synkroniserade metoden `updatePlayerMap`.[^klient]

```java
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
```

## Kör spelet

Nu är det dags att köra spelet. Om något inte fungerar får du användning för din förmåga att felsöka.

1. Starta `GameServer` på din dator eller en kamrats dator.
2. Starta `GameMain` och ange serverns IP-adress i dialogrutan. Om servern körs på samma dator anger du `127.0.0.1`. Om servern körs på en annan dator i samma nätverk anger du den datorns IP-adress.
3. Starta ytterligare några instanser av `GameMain` och testa att allt fungerar.
4. Om du vill byta port ändrar du den i `GameController` på klienten och i `main` i `GameServer`.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Externa resurser

- 📖 [Oracles handledning om socketar](https://docs.oracle.com/javase/tutorial/networking/sockets/index.html) beskriver klient och server med `Socket` och `ServerSocket`.
- 📖 [Oracles handledning om trådar och samtidighet](https://docs.oracle.com/javase/tutorial/essential/concurrency/index.html) går igenom trådar, `synchronized` och `volatile`.

[^tcp]: `Socket` och `ServerSocket` använder protokollet TCP, som levererar data i rätt ordning och skickar om data som försvinner. Med `DatagramSocket` används i stället UDP, som är snabbare men inte garanterar leveransen.

[^utf8]: Strömmarna anger teckenkodningen UTF-8 med `StandardCharsets.UTF_8`. Originalet använde datorns standardkodning, vilket kunde ge fel på å, ä och ö när servern och klienten kördes på olika datorer. Konstruktorn `PrintWriter(OutputStream, boolean, Charset)` finns sedan Java 10.

[^null]: Originalet kontrollerade inte om `readLine` returnerade `null`. Servern fortsatte då att snurra efter att klienten hade kopplat ner. Originalets klient fångade dessutom undantag med tomma `catch`-block, så fel syntes aldrig.

[^virtuella]: I modern Java används ofta en trådpool (`ExecutorService`) eller, sedan Java 21, virtuella trådar med `Thread.startVirtualThread`. De klarar många fler samtidiga anslutningar. Att ärva från `Thread` är det enklaste sättet att förstå hur trådar fungerar. 📖 [Oracles beskrivning av virtuella trådar](https://docs.oracle.com/en/java/javase/25/core/virtual-threads.html).

[^lista]: Ett alternativ är `CopyOnWriteArrayList` i paketet `java.util.concurrent`, som är trådsäker utan egna `synchronized`-block. I originalet var `writeToAllClients` inte synkroniserad, och tråden togs aldrig bort ur listan när klienten kopplade ner.

[^runtime]: Undantag som ärver från `RuntimeException`, till exempel `NullPointerException` och `NumberFormatException`, behöver inte deklareras med `throws` eller fångas. Det gör däremot till exempel `IOException`. 📖 [Oracles handledning om undantag](https://docs.oracle.com/javase/tutorial/essential/exceptions/runtime.html).

[^brandvagg]: Om klienter på andra datorer inte kan ansluta kan datorns brandvägg blockera porten. Tillåt då Java i brandväggen eller testa med servern på samma dator.

[^remove]: Servern tar bort spelaren och skickar `REMOVE` till de andra klienterna när anslutningen stängs. Att klienten själv skickar `REMOVE` ingår i uppgifterna.

[^playermap]: I originalet var `notifyAllClients` synkroniserad på det egna objektet. Det skyddade inte den gemensamma tabellen, eftersom varje tråd då har sitt eget lås. Tabellen är nu också `private`, och tråden hanterar att klienten kopplar ner eller skickar ett ogiltigt meddelande.

[^klient]: Ändringar jämfört med originalet: `render` och `updatePlayerMap` använde olika lås, så tabellen kunde ändras medan den ritades. `keyDown` är en `ConcurrentHashMap`, eftersom tangenthändelserna kommer från Swings händelsetråd. Spelloopen sover en millisekund när det inte är dags för en ny bild, i stället för att belasta processorn till 100 procent. Anslutningen startas i metoderna `connect` i stället för i konstruktorerna, så att objekten är färdigbyggda innan en annan tråd använder dem. Hastigheten är höjd från 50 till 150 pixlar per sekund, och en `MOVE` för en okänd spelare lägger till spelaren i stället för att krascha.
