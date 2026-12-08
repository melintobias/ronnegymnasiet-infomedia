# 1 Nätverkskommunikation

**För att behandla det centrala innehållet i momentet kommer vi bygga ett enkelt nätverksspel. Spelet skall tillåta att flera klienter ansluter till en spelserver för att kunna spela mot varandra.**

## 1.1 Begrepp

Följande begrepp kommer vi titta på i detta moment.

- Socket

- Strömmar

- Trådar

- Undantagshantering

- Synkronisering

- Överlagring

För att beskriva de olika begreppen kommer till stor del av detta hamna i filmerna. Det kommer bli allt för komplicerat om jag skall beskriva flera begrepp samtidigt i text.

# 2 TCP socket

Sockets är två ändpunkter i ett nätverk där mjukvaran kan kommunicera med varandra . Vi kommer skilja på Socket (klient) och ServerSocket.

1.  En klient skapar en socket för att koppla upp sig mot en annan dator (server). Här skall klienten ange serverns IP-adress samt en port som dessa kan kommunicera genom.

2.  På servern finns en serversocket som lyssnar om någon socket vill ansluta.

3.  Servern accepterar anslutningen och skapar en ny egen socket för kommunikation mellan datorerna.

4.  För varje ny klient som vill ansluta sig skapar servern en ny socket.

![](../.img/10-kommunikation-over-internet/kommunikation-over-internet-1.png)

Till varje socket måste vi koppla två objekt för att skriva och läsa.

## 2.1 Enkel Server/klient kommunikation

### 2.1.1 Sever med ServerSocket

Vi börjar med att skapa en server som kan skapa en enkel förbindelse med en klient. Vi kommer även skapa en inström och en utström. I filmen beskrivs även ***undantagshantering***.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>public class Server {<br />
private static int port = 9001;<br />
private ServerSocket serverSocket = null;<br />
<br />
public Server() throws IOException {<br />
serverSocket = new ServerSocket(port);<br />
Socket socket = serverSocket.accept();<br />
<br />
talk(socket);<br />
}<br />
<br />
public void talk(Socket socket) throws IOException{<br />
BufferedReader in = new BufferedReader(new</p>
<p>InputStreamReader(socket.getInputStream()));<br />
PrintWriter out = new PrintWriter(socket.getOutputStream(),</p>
<p>true);<br />
<br />
while(true){<br />
String msgFromClient = in.readLine();<br />
System.out.println("From Client: " + msgFromClient);<br />
<br />
out.println("I reseived your message: " + msgFromClient);<br />
}<br />
}<br />
<br />
public static void main(String[] args) throws IOException{<br />
Server server = new Server();<br />
}<br />
}</p></td>
</tr>
</tbody>
</table>

#### \
2.1.1.1 Beskrivning av koden

|                                 |
|---------------------------------|
| private static int port = 9001; |

Variabel som anger vilken port som skall användas vid kommunikationen

|                                        |
|----------------------------------------|
| serverSocket = new ServerSocket(port); |

Här skapas en server-socket som lyssnar på port 9001. Egentligen är ServerSocket en lyssnare som lyssnar efter klienter som vill ansluta.

|                                        |
|----------------------------------------|
| Socket socket = serverSocket.accept(); |

Här stannar programmet och väntar på att en klient vill ansluta. Om så är fallet så skapas en “riktig” socket för kommunikation mellan servern och den anslutna klienten.

Därefter anropas metoden ***talk*** dit den nyskapta socket:en skickas som parameter.

**Metoden talk(Socket socket)**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>BufferedReader in = new BufferedReader(new</p>
<p>InputStreamReader(socket.getInputStream()));<br />
PrintWriter out = new PrintWriter(socket.getOutputStream(), true);</p></td>
</tr>
</tbody>
</table>

Objektet in används för att ta emot text från klienten och ut för att skicka text. Detta är våra två strömmar

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td>while(true){<br />
String msgFromClint = in.readLine();<br />
System.out.println("From Client: " + msgFromClint);<br />
<br />
out.println("I reseived your message: " + msgFromClint);<br />
}</td>
</tr>
</tbody>
</table>

Objektet ***in*** används för att ta emot text från klienten och ***ut*** för att skicka text. Detta är våra två s.k. strömmar.

Vid första raden i while-blocket stannar programmet och väntar på att klienten skall skicka ett meddelande. Därefter skrivs meddelandet ut i terminalen för att på sista raden skicka ett meddelande till klienten

#### 2.1.1.1 Problem med servern

Ett stort problem är att servern inte kan skicka meddelande innan den tagit emot ett meddelande. Ett annat problem är att endast en klient kan ansluta till servern. Mer om det i filmen.

### 2.1.2 Klient med socket

För att testa servern behöver vi en klient som kan ansluta. Liksom förra avsnittet är det rekommenderat att även titta på filmen (andra halvan).

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>public class Client {<br />
private String host ="127.0.0.1"; // IP till server<br />
private int port = 9001; // Samma som server<br />
<br />
private BufferedReader in;<br />
private PrintWriter out;<br />
<br />
private Socket socket;<br />
<br />
public Client(){<br />
try {<br />
socket = new Socket(host, port);<br />
<br />
in = new BufferedReader(new</p>
<p>InputStreamReader(socket.getInputStream()));<br />
out = new PrintWriter(socket.getOutputStream(), true);<br />
}catch(Exception e) {}</p>
<p>talk();<br />
}</p>
<p>public void talk(){<br />
while(true){<br />
String sendMsg = JOptionPane.showInputDialog("Meddelande");<br />
out.println(sendMsg);<br />
try {<br />
String msgFromServer = in.readLine();<br />
System.out.println("From Server: " + msgFromServer);<br />
} catch (IOException e) {}<br />
}<br />
}</p>
<p>public static void main(String[] args) {<br />
new Client();<br />
}<br />
}</p></td>
</tr>
</tbody>
</table>

#### 2.1.2.1 Beskrivning av koden

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td>private String host ="127.0.0.1"; // IP till server<br />
private int port = 9001; // Samma som server</td>
</tr>
</tbody>
</table>

Variabeln ***host*** anger var servern ligger, dess IP-adress och ***port*** anger vilken port som skall användas vid kommunikationen.

|                                  |
|----------------------------------|
| socket = new Socket(host, port); |

Här skapas en socket anslutning till servern. Om detta inte fungerar kommer ett undantag alstras (IOExeption).

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td>in = new BufferedReader(new InputStreamReader(socket.getInputStream()));<br />
out = new PrintWriter(socket.getOutputStream(), true);</td>
</tr>
</tbody>
</table>

Här in och ut strömmar kör kommunikationen med servern. Om detta inte fungerar kommer även här ett undantag alstras (IOExeption).

Metoden public void talk()

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>while(true){<br />
String sendMsg = JOptionPane.showInputDialog("Meddelande");<br />
out.println(sendMsg);</p>
<p>try {<br />
String msgFromServer = in.readLine();<br />
System.out.println("From Server: " + msgFromServer);<br />
} catch (IOException e) {}<br />
}</p></td>
</tr>
</tbody>
</table>

Eftersom socket tillhör klassen så behöver vi inte ha den som inparameter till metoden.

while loopen används så att kommunikationen inte avbryts.

Först läser vi in ett meddelande i ***sendMsg***. Därefter skickas det med ut-strömmen ***out*** till servern. Därefter väntar klienten på ett svar. Svaret skrivs ut i terminalen.

#### 2.1.2.2 Problem med klienten

Här har vi inte lika stora problem som vi har med server. Ett problem är dock att vi bara kan ta emot meddelanden från server efter det vi själva skickat ett meddelande. Detta beror på att vi arbetar med sekventiell programmering.

# 3 Trådar (Thread)

För att klara problemen med flera samtidigt anslutna till server och asynkron kommunikation måste vi skapa s.k. trådar till varje ny anslutning.

## 3.1 Vad är en tråd

I dag har vi datorer med flera kärnor och har möjlighet att köra flera “program” samtidigt i datorn. Detta kallas för ***multithreading***. En tråd, thread, är en parallell körning av kod. Om vi skapar flera trådar kommer koden i dessa trådar att köras parallellt. Om inte datorn har flera kärnor fungerar detta ändå då processorn hela tiden växlar mellan de olika trådarna.

## 3.2 Enkel multitrådad server

För att skapa en tråd skall klassen ärva från klassen Thread. Den bör även ha metoden ***run*** som kommer köras som en egen process.

Stommen till vår trådklass till servern

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>public class ClientSocketThread extends Thread{<br />
private Socket socket;<br />
private BufferedReader in;<br />
private PrintWriter out;</p>
<p>public static ArrayList&lt;ClientSocketThread&gt; clientList = new</p>
<p>ArrayList&lt;&gt;(10);</p>
<p>public ClientSocketThread(Socket socket) throws IOException {<br />
this.socket = socket;<br />
<br />
in = new BufferedReader(new</p>
<p>InputStreamReader(socket.getInputStream()));<br />
out = new PrintWriter(socket.getOutputStream(), true);<br />
}<br />
<br />
public void run(){<br />
String msgFromClient = null;<br />
<br />
while(true){<br />
try {<br />
msgFromClient = in.readLine();<br />
} catch (IOException e){}<br />
<br />
System.out.println("From Client: " + msgFromClient);<br />
}<br />
}<br />
<br />
public void writeToClient(String msg){<br />
if(msg != null) // Vägra skicka null<br />
out.println(msg);<br />
}<br />
}</p></td>
</tr>
</tbody>
</table>

I serverklassen med main-metoden kommer vi nu skapa en while-loop som ligger och lyssnar efter klienter som vill ansluta. När så är fallet skapas en ny socket och en instans av klassen ***ClientSocketThread***. Denna läggs in i vår *arrraylist* för att därefter starta tråden med metoden ***start***. I och med detta så startar tråden och kör metoden ***run***.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>public class Server {<br />
private int port = 9001;<br />
private ServerSocket serverSocket = null;<br />
<br />
public Server() throws IOException {<br />
System.out.println("Up and running ...");<br />
<br />
serverSocket = new ServerSocket(port);<br />
<br />
while(true){<br />
Socket socket = serverSocket.accept();<br />
ClientSocketThread clientThread = new</p>
<p>ClientSocketThread(socket);<br />
<br />
ClientSocketThread.clientList.add(clientThread);<br />
<br />
clientThread.start();<br />
<br />
System.out.println("Connect to client: " +</p>
<p>ClientSocketThread.clientList.size());<br />
clientThread.writeToClient("You are connected!");<br />
}<br />
}<br />
<br />
public static void main(String[] args) throws IOException {<br />
new Server();<br />
}<br />
}</p></td>
</tr>
</tbody>
</table>

I nuläget använder vi inte vår arraylist med alla anslutna trådar.

## 3.3 Synkronisering, synchronized

När man arbetar med trådar kan man få problem då två processer samtidigt vill ändra t.ex. en *ArrayList*. Om man använder sig av nyckelordet ***synchronized*** så talar man om att denna del skall köras klar innan någon annan process (tråd) får tillgång. Ofta används nyckelordet tillsammans med en metoddeklaration.

### 3.3.1 Två exempel med synchronized

**Direkt i kod**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td>synchronized (arrayList) {<br />
arrayList.remove(client);<br />
}</td>
</tr>
</tbody>
</table>

Här talar man om att andra trådar får vänta med att hantera *arrayList* tills koden i kodblocket körts färdigt i den tråd som först kommit till detta kodblock.

**Metod som skall köras klart**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>public synchronized void removeDeadConnections(ArrayList conn){</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Metoden körs helt klar innan nästa tråd får tillgång till metoden.

## 3.4 Exempel med en chat, serverdelen

För att skapa en fungerande chat behöver vi endast skriva om vår server. När en klient skriver till servern skall detta skickas vidare till alla klienter som är anslutna. Vi skapar en metod för detta i ***ClientSocketThread***.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td>public void writeToAllClients(String msg){<br />
for(int i = 0; i &lt; clientList.size(); i++){<br />
clientList.get(i).writeToClient(msg);<br />
}<br />
}</td>
</tr>
</tbody>
</table>

I metoden run anropar vi nu denna metod så fort vi fått ett meddelande från en klient.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td>while(true){<br />
try {<br />
msgFromClient = in.readLine();<br />
} catch (IOException e) {}<br />
<br />
writeToAllClients(msgFromClient);<br />
}</td>
</tr>
</tbody>
</table>

# 4 Undantag, Exception

När man skapar en klass eller anropar en metod kan ett undantag kastas. Detta beror på att ett fel inträffat. Dessa metoder som kastar undantag måste vi ta hand om i programmet med *try-catch* satsen. Alternativt kan vi kasta vidare felet till den som anropar den metod jag själv skriver.

Java kan skapa olika undantag, Exception, som programmet måste ta hand om

- IOException

- NullPointerException

- NumberFormatException

- ArrayIndexOutOfBoundsException

- ArithmeticException

- **Exception**, m.fl.

Alla Undantag ärver från klassen *Exception*.

Det går även att skapa egna undantag

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td>if(msgFromServer == null)<br />
throw new IOException();</td>
</tr>
</tbody>
</table>

Om dessa rader står i en metod så måste man ta hand om detta fel där metoden anropas.

## 4.1 try - catch - finally

Detta är inget har vi berört tidigare i våra kurser. Nytt är ***finally*** som vi kommer använda för att “städa upp”. Det speciella med ***finally*** är att denna kod alltid körs oavsett om ett fel inträffat eller inte.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>try{<img src="../.img/10-kommunikation-over-internet/kommunikation-over-internet-1.png" /></p>
<p>sats;</p>
<p>sats_som_kan_gå_fel;</p>
<p>sats;</p>
<p>}catch(Exception e){<img src="../.img/10-kommunikation-over-internet/kommunikation-over-internet-1.png" /></p>
<p>sats;</p>
<p>sats;</p>
<p>}finally{</p>
<p>sats;<img src="../.img/10-kommunikation-over-internet/kommunikation-over-internet-1.png" /></p>
<p>sats;</p>
<p>}</p></td>
</tr>
</tbody>
</table>

## 4.2 throw

Ibland är det bättre att inte ta hand om undantagen direkt i metoden. Det kan vara att det är många olika undantag av samma typ som kan ske och vid något av dessa fel skall programmet avslutas eller bryta kontakten med server/klienten. Då kan man välja att låta den metod som skall använda metoden ta han om felet. I dessa fall skriver man i stället.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>public Client() throws IOException{<br />
socket = new Socket(host, port);<br />
<br />
in = new BufferedReader(new</p>
<p>InputStreamReader(socket.getInputStream()));<br />
out = new PrintWriter(socket.getOutputStream(), true);<br />
}</p></td>
</tr>
</tbody>
</table>

Här kan new Socket(host, port) kasta undantaget *IOExeption* liksom när vi skapar vår strömmar.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>public static void main(String[] args) {<br />
try{<br />
Client client = new Client();<br />
client.start();<br />
<br />
String msg = null;<br />
do{<br />
msg = JOptionPane.showInputDialog("Meddelande till server");<br />
client.writeToServer(msg);<br />
} while(!msg.equals("q"));<br />
}catch(IOException e){<br />
JOptionPane.showMessageDialog(null, "Kunde inte ansluta till</p>
<p>servern");<br />
}<br />
}</p></td>
</tr>
</tbody>
</table>

Nu måste main metoden ta hand om felet när den skapar en instans av klassen *Client*.

## 4.3 Chat-programmet, klienten

För att förbättra vår klient skapar vi en tråd som lyssnar på inkommande meddelanden från servern samt skriver ut dessa.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>public class Client extends Thread {<br />
private String host ="127.0.0.1"; // IP till server<br />
private int port = 9001; // Samma som server<br />
<br />
private BufferedReader in;<br />
private PrintWriter out;<br />
<br />
private Socket socket;<br />
<br />
public Client() throws IOException {<br />
<br />
socket = new Socket(host, port);<br />
<br />
in = new BufferedReader(new</p>
<p>InputStreamReader(socket.getInputStream()));<br />
out = new PrintWriter(socket.getOutputStream(), true);<br />
}<br />
<br />
public void writeToServer(String msg){<br />
out.println(msg);<br />
}<br />
<br />
public void run(){<br />
try {<br />
while(true){<br />
<br />
String msgFromServer = in.readLine();<br />
if(msgFromServer == null)<br />
throw new IOException();<br />
<br />
System.out.println(msgFromServer);<br />
}<br />
<br />
} catch (IOException e) {<br />
e.printStackTrace();<br />
}finally{<br />
if(out != null)<br />
out.close();<br />
<br />
try {<br />
in.close();<br />
socket.close();<br />
} catch (IOException e2) {}<br />
}<br />
}<br />
<br />
public static void main(String[] args) {<br />
try{<br />
Client client = new Client();<br />
client.start();<br />
<br />
String msg = null;<br />
do{<br />
msg = JOptionPane.showInputDialog("Meddelande till</p>
<p>server");<br />
client.writeToServer(msg);<br />
} while(!msg.equals("q"));<br />
}catch(IOException e){<br />
JOptionPane.showMessageDialog(null, "Kunde inte ansluta till</p>
<p>servern");<br />
}<br />
}<br />
}</p></td>
</tr>
</tbody>
</table>

Testa genom att starta servern och sedan ett par instanser av chat-klienten. Om ni är på samma nätverk kan servern startas på en dator och sedan chat klienterna på andra datorer. Glöm inte att ändra IP-adressen till servern i klienten.

# 5 Multiplayerspelet, Spelservern![](../.img/10-kommunikation-over-internet/kommunikation-over-internet-2.png)

**Viktigt att skapa två projekt. Ett för Spelservern och ett för spelklienten. Döp projektet till *GameServer*.**

## 5.1 Vad skall spelservern kunna

- Ansluta klienter med ett användar-id via sockets.

- Skicka ut och ta emot uppdateringar som sker på klient respektive serversidan.

### 5.1.1 Kommunikationen

För att kommunicera måste vi skapa något form av kommunikationsprotokoll. Ett protokoll är en uppsättning regler som beskriver hur datan som skickas är formaterad. När en klient vill tala om att dess läge har förändrats måste servern och övriga klienter kunna plocka ut information från meddelandet som skickas.

Vi skapar ett eget enkelt protokoll med följande regler

|                                      |
|--------------------------------------|
| “KOMMANDO,playerID,xPos,yPos,Health” |

Det är då enkelt att med String.split(“,”) separera datan från meddelandet.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td>String input = in.readLine();<br />
String[] inputList = input.split(",");</td>
</tr>
</tbody>
</table>

I det fall alla spelares data behöver överföras kommer dessa skrivas i samma ordning efter varandra.

|  |
|----|
| “KOMMANDO,**playerID**,xPos,yPos,Health,**playerID**,xPos,yPos,Health, ...” |

### 5.1.2 Kommandon

NEW_PLAYER\
Skickas av en klient till servern efter det att anslutningen är klar. Detta är det första som sker i kommunikationen mellan klient/server.

MOVE\
Skickas för att uppdatera en spelares läge. Kan skickas till servern från en klient eller från servern till övriga klienter.

GET_ALL\
Skickas från klient då klienten vill ha alla spelare som deltar i spelet. Sker efter det att klienten blivit ansluten (CONNECTED).

UPDATE_ALL\
Skickas från servern till en klient med alla spelare som deltar i spelet. Sker efter det att klienten skickat kommandot GET_ALL.

REMOVE\
Skickas till server när klienten avlutar sitt spel.\
Servern skickar REMOVE till klienterna när en spelare skall plockas bort.

HIT, DEAD\
Implementeras efter behov.

#### Enum

För våra kommandon kommer vi använda javas ***enum*** som beskriver en samling konstanter.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>public enum Command</strong> {</p>
<p><em>CONNECTED</em>, <em>MOVE</em>, <em>HIT</em>, <em>DEAD</em>,</p>
<p><em>NEW_PLAYER</em>, <em>GET_ALL</em>, <em>UPDATE_ALL</em>, <em>REMOVE</em></p>
<p>}</p></td>
</tr>
</tbody>
</table>

För att använda dessa kommandon

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>switch</strong>(cmd){</p>
<p><strong>case</strong> MOVE:</p>
<p>playerMap.get(<em>playerID</em>).update(<em>xPos</em>, <em>yPos</em>);</p>
<p><strong>break</strong>;</p>
<p><strong>case</strong> NEW_PLAYER:</p>
<p>playerMap.put(<em>playerID</em>, <strong>new</strong> Player(<em>playerID</em>,<em>xPos</em>, <em>yPos</em>,<em>health</em>));</p>
<p><strong>break</strong>;</p>
<p>}</p></td>
</tr>
</tbody>
</table>

## 5.2 Serverns struktur

### 5.2.1 UML diagram över severn

![](../.img/10-kommunikation-over-internet/kommunikation-over-internet-3.png)

### 5.2.2 Klasserna

#### GameServer

Denna klass är i stort identisk med den vi gjort tidigare. *GameServer* har till syfte att ligga och lyssna efter klienter som vill ansluta till spelet. För varje ny klient skapas en ny tråd, *PlayerThread*.

#### Player

Detta är modellen som beskriver en spelare. För varje ny klient som ansluter skapar *PlayerThread* en ny instans av klassen.

#### PlayerThread

Själva tråden som sköter kommunikationen mellan servern och en klient. För varje ny klient skapas en ny tråd och till den skapas en instans av klassen Player med samma egenskaper som klienten. Dessutom läggs klienten in i en HashMap.

HashMap:en har vi nytta av då vi vill skicka meddelanden från en klient till andra klienter i spelet.

## 5.3 Programmet

### 5.3.1 GameServer

Jag förklarar inte denna klass då den är en modifierad variant av det vi gjort tidigare.

**GameServer.java**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>public class GameServer</strong> {</p>
<p><strong>private int</strong> port;</p>
<p><strong>private ServerSocket</strong> listener;</p>
<p><strong>public GameServer</strong>(<strong>int</strong> <em>port</em>) <strong>throws IOException</strong>{</p>
<p><strong>this</strong>.port = <em>port</em>;</p>
<p>listener = <strong>new</strong> ServerSocket(<em>port</em>);</p>
<p>listenToConnections();</p>
<p>}</p>
<p><strong>public void</strong> listenToConnections(){</p>
<p><strong>try</strong> {</p>
<p><strong>while</strong> (<strong>true</strong>) {</p>
<p><strong>Socket</strong> socket = listener.accept();</p>
<p><strong>new</strong> PlayerThread(socket).start();</p>
<p>}</p>
<p>}<strong>catch</strong> (<strong>IOException</strong> <em>e</em>) {</p>
<p><em>e</em>.printStackTrace();</p>
<p>}<strong>finally</strong> {</p>
<p><strong>try</strong> {</p>
<p>listener.close();</p>
<p>} <strong>catch</strong> (<strong>IOException</strong> <em>e</em>) {</p>
<p><em>e</em>.printStackTrace();</p>
<p>}</p>
<p>}</p>
<p>}</p>
<p><strong>public static void</strong> main(<strong>String</strong>[] <em>args</em>) <strong>throws IOException</strong> {</p>
<p><strong>System</strong>.<em>out</em>.println(<strong>"Game server is up &amp; running."</strong>);</p>
<p><strong>new</strong> GameServer(<strong>9001</strong>);</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

### 5.3.2 Player och överlagring

Även denna klass är i princip densamma som som vi gjort i tidigare moment. Jag har är gjort flera metoder för ***update*** med olika inparametrar. Detta för att kunna uppdatera olika egenskaper. Detta kallas att man ***överlagrar*** en metod.

Överlagring innebär att man har samma metodnamn men med olika typer eller antal parametrar till metoderna.

Klassen överskuggar metoden ***toString()***. Metoden returnerar de olika egenskaperna som en kommaseparerad sträng. Detta kommer vara användbart då vi skall skicka data om en enskild klient till andra klienter.

**Player.java**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>public class Player</strong> {</p>
<p><strong>private int</strong> playerID;</p>
<p><strong>private double</strong> xPos, yPos;</p>
<p><strong>private int</strong> health;</p>
<p><strong>private Rectangle</strong> area;</p>
<p><strong>public Player</strong>(<strong>int</strong> <em>playerID</em>, <strong>int</strong> <em>xPos</em>, <strong>int</strong> <em>yPos</em>,<strong>int</strong> <em>health</em>) {</p>
<p><strong>this</strong>(<em>playerID</em>, <em>xPos</em>, <em>yPos</em>, <em>health</em>, <strong>new</strong> Rectangle(<em>xPos</em>,<em>yPos</em>, <strong>32</strong>, <strong>32</strong>));</p>
<p>}</p>
<p><strong>public Player</strong>(<strong>int</strong> <em>playerID</em>, <strong>int</strong> <em>xPos</em>, <strong>int</strong> <em>yPos</em>, <strong>int</strong> <em>health</em>, <strong>Rectangle</strong> <em>area</em>) {</p>
<p><strong>this</strong>.playerID = <em>playerID</em>;</p>
<p><strong>this</strong>.xPos = <em>xPos</em>;</p>
<p><strong>this</strong>.yPos = <em>yPos</em>;</p>
<p><strong>this</strong>.health = <em>health</em>;</p>
<p><strong>this</strong>.area = <em>area</em>;</p>
<p>}</p>
<p><strong>public void</strong> update(<strong>int</strong> <em>health</em>){</p>
<p><strong>this</strong>.health = <em>health</em>;</p>
<p>}</p>
<p><strong>public void</strong> update(<strong>int</strong> <em>xPos</em>, <strong>int</strong> <em>yPos</em>){</p>
<p><strong>this</strong>.xPos = <em>xPos</em>;</p>
<p><strong>this</strong>.yPos = <em>yPos</em>;</p>
<p><strong>this</strong>.area.setLocation(<em>xPos</em>, <em>yPos</em>);</p>
<p>}</p>
<p><strong>public void</strong> update(<strong>int</strong> <em>xPos</em>, <strong>int</strong> <em>yPos</em>, <strong>int</strong> <em>health</em>){</p>
<p><strong>this</strong>.update(<em>health</em>);</p>
<p><strong>this</strong>.update(<em>xPos</em>, <em>yPos</em>);</p>
<p>}</p>
<p><strong>public Rectangle</strong> getArea(){</p>
<p><strong>return</strong> area;</p>
<p>}</p>
<p><strong>public boolean</strong> collision(<strong>Player</strong> <em>otherPlayer</em>){</p>
<p><strong>return this</strong>.area.intersects(<em>otherPlayer</em>.getArea());</p>
<p>}</p>
<p><strong>public int</strong> getID(){</p>
<p><strong>return</strong> playerID;</p>
<p>}</p>
<p><strong>@Override</strong></p>
<p><strong>public String</strong> toString() {</p>
<p><strong>return</strong> playerID + <strong>","</strong> + (<strong>int</strong>)xPos + <strong>","</strong> + (<strong>int</strong>)yPos + <strong>","</strong> + health;</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

### 5.3.3 PlayerThread

Detta är den klass som beskriver en uppkoppling till en enskild klient. Här är det mycket att gå igenom, varför jag hänvisar till filmen om denna klass.

**PlayerThread.java**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>public class PlayerThread extends Thread</strong>{</p>
<p><strong>public Player</strong> player;</p>
<p><strong>public static HashMap</strong>&lt;<strong>Integer</strong>, <strong>PlayerThread</strong>&gt; <strong>playerMap</strong> = <strong>new</strong> HashMap&lt;&gt;();</p>
<p><strong>private Socket</strong> socket;</p>
<p><strong>private BufferedReader</strong> in;</p>
<p><strong>private PrintWriter</strong> out;</p>
<p><strong>private volatile boolean</strong> quit = <strong>false</strong>;</p>
<p><strong>private static int newPlayerID</strong> = <strong>1</strong>;</p>
<p><strong>public PlayerThread</strong>(<strong>Socket</strong> <em>socket</em>) <strong>throws IOException</strong> {</p>
<p><strong>this</strong>.socket = <em>socket</em>;</p>
<p>in = <strong>new</strong> BufferedReader(<strong>new</strong> InputStreamReader(<em>socket</em>.getInputStream()));</p>
<p>out = <strong>new</strong> PrintWriter(<em>socket</em>.getOutputStream(), <strong>true</strong>);</p>
<p>}</p>
<p><strong>public synchronized void</strong> notifyMyClient(<strong>Command</strong> <em>cmd</em>, <strong>String</strong> <em>data</em>){</p>
<p>out.println(<em>cmd</em>.toString() + <strong>","</strong> + <em>data</em>);</p>
<p>}</p>
<p><strong>public synchronized void</strong> notifyAllClients(<strong>Command</strong> <em>cmd</em>, <strong>String</strong> <em>data</em>){</p>
<p><strong>for</strong> (<strong>PlayerThread</strong> pt : <strong>playerMap</strong>.values()) {</p>
<p><strong>if</strong>(pt != <strong>this</strong>) // Onödigt skicka tillbaka</p>
<p>pt.notifyMyClient(<em>cmd</em>, <em>data</em>);</p>
<p>}</p>
<p>}</p>
<p><strong>public void</strong> closeConnection(){</p>
<p>quit = <strong>true</strong>;</p>
<p>notifyAllClients(<strong>Command</strong>.<em>REMOVE</em>, player.toString());</p>
<p><strong>synchronized</strong>(<strong>playerMap</strong>){</p>
<p><strong>playerMap</strong>.remove(<strong>this</strong>.player.getID());</p>
<p>}</p>
<p>out.close();</p>
<p><strong>try</strong> {</p>
<p>in.close();</p>
<p>socket.close();</p>
<p><strong>System</strong>.<em>out</em>.println(<strong>"Stänger in.close och socket.close"</strong>);</p>
<p>} <strong>catch</strong>(<strong>IOException</strong> <em>e</em>) {</p>
<p><strong>System</strong>.<em>out</em>.println(<strong>"Krasch in.close eller socket.close"</strong>);</p>
<p>}</p>
<p>}</p>
<p><strong>public void</strong> run(){</p>
<p><strong>try</strong>{</p>
<p><strong>while</strong> (!quit) {</p>
<p><strong>String</strong> input = in.readLine();</p>
<p>exeCommand(input);</p>
<p>}</p>
<p>}<strong>catch</strong> (<strong>Exception</strong> <em>e</em>) {</p>
<p><strong>System</strong>.<em>out</em>.println(<strong>"Krasch i run loop"</strong>);</p>
<p>closeConnection();</p>
<p>}</p>
<p>}</p>
<p><strong>public void</strong> exeCommand(<strong>String</strong> <em>data</em>) {</p>
<p><strong>String</strong>[] dataList = <em>data</em>.split(<strong>","</strong>);</p>
<p><strong>System</strong>.<em>out</em>.println(<em>data</em>);</p>
<p><strong>Command</strong> cmd = <strong>Command</strong>.<strong>valueOf</strong>(dataList[<strong>0</strong>]);</p>
<p><strong>switch</strong>(cmd){</p>
<p><strong>case</strong> <em>NEW_PLAYER</em>:</p>
<p>player = <strong>new</strong> Player(<strong>newPlayerID</strong>++, (<strong>int</strong>)(<strong>Math</strong>.<strong>random</strong>()*<strong>700</strong>), (<strong>int</strong>)(<strong>Math</strong>.<strong>random</strong>()*<strong>500</strong>), <strong>10</strong>);</p>
<p><strong>synchronized</strong>(<strong>playerMap</strong>){</p>
<p><strong>playerMap</strong>.put(player.getID(), <strong>this</strong>);</p>
<p>}</p>
<p>notifyMyClient(<strong>Command</strong>.<em>CONNECTED</em>, player.toString());</p>
<p>notifyAllClients(cmd, player.toString());</p>
<p><strong>System</strong>.<em>out</em>.println(<strong>"PlayerID: "</strong> + player.getID() + <strong>" Connected to server"</strong>);</p>
<p><strong>break</strong>;</p>
<p><strong>case</strong> <em>MOVE</em>:</p>
<p><strong>int</strong> xPos = <strong>Integer</strong>.<strong>valueOf</strong>(dataList[<strong>2</strong>]);</p>
<p><strong>int</strong> yPos = <strong>Integer</strong>.<strong>valueOf</strong>(dataList[<strong>3</strong>]);</p>
<p><strong>this</strong>.player.update(xPos, yPos);</p>
<p>notifyAllClients(cmd, player.toString());</p>
<p><strong>break</strong>;</p>
<p><strong>case</strong> <em>GET_ALL</em>:</p>
<p><strong>if</strong>(<strong>playerMap</strong>.size() &gt; <strong>1</strong>){</p>
<p><strong>String</strong> playerList = <strong>""</strong>;</p>
<p><strong>for</strong> (<strong>PlayerThread</strong> pt : <strong>playerMap</strong>.values()) {</p>
<p><strong>if</strong>(pt != <strong>this</strong>) // Onödigt skicka tillbaka</p>
<p>playerList += <strong>","</strong> + pt;</p>
<p>}</p>
<p>// playerList.substring(1) Tar bort 1:a ","</p>
<p>notifyMyClient(<strong>Command</strong>.<em>UPDATE_ALL</em>, playerList.substring(<strong>1</strong>));</p>
<p>}</p>
<p><strong>break</strong>;</p>
<p><strong>case</strong> <em>HIT</em>:</p>
<p><strong>break</strong>;</p>
<p><strong>case</strong> <em>DEAD</em>:</p>
<p><strong>break</strong>;</p>
<p><strong>default</strong>:</p>
<p><strong>break</strong>;</p>
<p>}</p>
<p>}</p>
<p><strong>@Override</strong></p>
<p><strong>public String</strong> toString() {</p>
<p><strong>return</strong> player.toString();</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

### 5.3.3 Command

Command är inte en regelrätt klass utan är av typen enum och innehåller ett antal uppräkningsbara (går att iterera igenom med for) konstanter.

**Command.java**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>public enum Command</strong> {</p>
<p><em>CONNECTED</em>, <em>MOVE</em>, <em>HIT</em>, <em>DEAD</em>,</p>
<p><em>NEW_PLAYER</em>, <em>GET_ALL</em>, <em>UPDATE_ALL</em>, <em>REMOVE</em></p>
<p>}</p></td>
</tr>
</tbody>
</table>

# 6 Spelet/klienten![](../.img/10-kommunikation-over-internet/kommunikation-over-internet-2.png)

**Tänk på att skapa ett separat projekt för klienten. Detta eftersom klient och server är två olika program. Döp projektet till *GameClient*.\**

Spelet kommer vara ett mycket enkelt spel med många brister. Tanken är att vi skapar en stomme till en klient som kan delta i ett “multiplayer” spel.

Spelet är en blå kvadrat som kan förflytta sig på spelplanen. Övriga spelare kommer synas som röda kvadrater. Detta är allt!

## 6.1 Klientens struktur

![](../.img/10-kommunikation-over-internet/kommunikation-over-internet-4.png)

### 6.1.2 Klasserna

#### GameMain

Här startar vårt spel. Först öppnas en dialogruta där användaren uppmanas skriva in adressen till spelservern.

Därefter skapas en instanser av klasserna ***GameFrame*** och ***GameController***. *GameController* tar emot instansen av *GameFrame* och adressen till spelservern som parametrar till dess konstruktor.

#### GameFrame

Denna klass är i stora drag identisk med det vi gjort tidigare i spelprogrammeringen. Det är värt att notera att metoden ***render*** tar emot en ***HashMap*** med alla spelare som skall renderas. Anledningen till att jag lagrar alla spelare i en HashMap är att spelet kommer behöva uppdatera olika spelare vid olika tillfällen. ***HashMap*** är **snabbare** när det gäller att hitta ett **enskilt objekt** som den lagrar jämfört med ***ArrayList***.

Observera att nu placeras ***game-loopen*** i vår ***GameController***.

#### Player

Denna klass beskriver en motspelare. Här lagras data om position (x, y), färg (röd) och hälsa (används inte i mina exempel). Varje spelare skall ha ett unikt ID. Detta så att rätt spelare kan uppdateras.

Metoden ***toString*** används för att skapa en sträng-representation av Player:s data i det format vi använder i vår kommunikation.

#### ClientPlayer

Klassen ärver från Player och är den klass som beskriver den som spelar spelet, klienten. Här behövs fler och mer specifika metoder eftersom denna klass skall styras av spelet (klienten).

Klassen har en metod för att uppdatera läget och två metoder för att ändra rörelseriktningen. Dessa behövs eftersom det är klienten som styr ett objekt av klassen ***ClientPlayer***.

För att särskilja denna spelare, tilldelas den blå färg.

#### Communicator

Denna klass sköter kommunikationen med servern. Dess enda uppgift är att ansluta till servern, för att därefter ta emot och skicka data. Mottagen data levereras till vår ***GameController*** och då via metoden ***updatePlayerMap***. Vi tittar i nästa avsnitt på denna klass.

Klassen ärver från ***Thread*** och körs som en separat tråd.

#### GameController

Detta är navet i programmet. Här sköts all logik i spelet.

GameController innehåller stöd för följande

- Spelloopen.

- uppdaterar ***ClientPlayer’s*** läge.

- Lyssnar på och utför kommandon från servern via ***Communicator’n***.

- Skickar uppdateringar till servern via vår ***Communicator***.

- Meddelar ***GameFrame*** när denna skall rendera en ny bild.

## 6.2 Programmet

### 6.2.1 GameMain

**GameMain.java**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public class GameMain</strong> {</p>
<p><strong>private GameController</strong> gameController = <strong>null</strong>;</p>
<p><strong>private GameFrame</strong> gameFrame;</p>
<p><strong>private String</strong> host = <strong>"172.17.5.131"</strong>; // Byt ut!</p>
<p><strong>public GameMain</strong>(){</p>
<p>gameFrame = <strong>new</strong> GameFrame();</p>
<p>host = <strong>JOptionPane</strong>.<strong>showInputDialog</strong>(<strong>"ServerAdress"</strong>);</p>
<p><strong>try</strong> {</p>
<p>gameController = <strong>new</strong> GameController(gameFrame, host);</p>
<p>} <strong>catch</strong> (<strong>IOException</strong> <em>e</em>) {</p>
<p><em>e</em>.printStackTrace();</p>
<p>}</p>
<p>}</p>
<p><strong>public static void</strong> main(<strong>String</strong>[] <em>args</em>) {</p>
<p><strong>new</strong> GameMain();</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

###

### 6.2.2 GameFrame

**GameFrame.java**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>public class GameFrame extends JFrame implements KeyListener</strong>{</p>
<p><strong>public HashMap</strong>&lt;<strong>String</strong>, <strong>Boolean</strong>&gt; keyDown = <strong>new</strong> HashMap&lt;&gt;();</p>
<p><strong>private Canvas</strong> gameCanvas;</p>
<p><strong>private BufferStrategy</strong> backBuffer;</p>
<p><strong>private Dimension</strong> canvasDimension= <strong>new</strong> Dimension(<strong>800</strong>, <strong>600</strong>);</p>
<p><strong>public GameFrame</strong>(){</p>
<p>addKeyListener(<strong>this</strong>);</p>
<p>createWindow();</p>
<p>keyDown.put(<strong>"left"</strong>, <strong>false</strong>);</p>
<p>keyDown.put(<strong>"right"</strong>, <strong>false</strong>);</p>
<p>keyDown.put(<strong>"up"</strong>, <strong>false</strong>);</p>
<p>keyDown.put(<strong>"down"</strong>, <strong>false</strong>);</p>
<p>}</p>
<p><strong>public void</strong> createWindow(){</p>
<p>gameCanvas = <strong>new</strong> Canvas();</p>
<p>gameCanvas.setSize(canvasDimension);</p>
<p>gameCanvas.setFocusable(<strong>false</strong>);</p>
<p><strong>this</strong>.add(gameCanvas);</p>
<p><strong>this</strong>.pack();</p>
<p><strong>this</strong>.setMinimumSize(canvasDimension);</p>
<p><strong>this</strong>.setVisible(<strong>true</strong>);</p>
<p><strong>this</strong>.setDefaultCloseOperation(<em>EXIT_ON_CLOSE</em>);</p>
<p>gameCanvas.createBufferStrategy(<strong>2</strong>);</p>
<p>backBuffer = gameCanvas.getBufferStrategy();</p>
<p>}</p>
<p><strong>public synchronized void</strong> render(<strong>HashMap</strong>&lt;<strong>Integer</strong>, <strong>Player</strong>&gt; <em>playerMap</em>){</p>
<p><strong>Graphics2D</strong> g = (<strong>Graphics2D</strong>)backBuffer.getDrawGraphics();</p>
<p>g.setColor(<strong>Color</strong>.<em>BLACK</em>);</p>
<p>g.fillRect(<strong>0</strong>, <strong>0</strong>, gameCanvas.getWidth(), gameCanvas.getHeight());</p>
<p><strong>for</strong> (<strong>Player</strong> player : <em>playerMap</em>.values()) {</p>
<p>player.draw(g);</p>
<p>}</p>
<p>g.dispose();</p>
<p>backBuffer.show();</p>
<p>}</p>
<p><strong>@Override</strong></p>
<p><strong>public void</strong> keyPressed(<strong>KeyEvent</strong> <em>e</em>) {</p>
<p><strong>int</strong> key = <em>e</em>.getKeyCode();</p>
<p><strong>if</strong>(key == <strong>KeyEvent</strong>.<em>VK_LEFT</em>)</p>
<p>keyDown.put(<strong>"left"</strong>, <strong>true</strong>);</p>
<p><strong>else if</strong>(key == <strong>KeyEvent</strong>.<em>VK_RIGHT</em>)</p>
<p>keyDown.put(<strong>"right"</strong>, <strong>true</strong>);</p>
<p><strong>else if</strong>(key == <strong>KeyEvent</strong>.<em>VK_UP</em>)</p>
<p>keyDown.put(<strong>"up"</strong>, <strong>true</strong>);</p>
<p><strong>else if</strong>(key == <strong>KeyEvent</strong>.<em>VK_DOWN</em>)</p>
<p>keyDown.put(<strong>"down"</strong>, <strong>true</strong>);;</p>
<p>}</p>
<p><strong>@Override</strong></p>
<p><strong>public void</strong> keyReleased(<strong>KeyEvent</strong> <em>e</em>) {</p>
<p><strong>int</strong> key = <em>e</em>.getKeyCode();</p>
<p><strong>if</strong>(key == <strong>KeyEvent</strong>.<em>VK_LEFT</em>)</p>
<p>keyDown.put(<strong>"left"</strong>, <strong>false</strong>);</p>
<p><strong>else if</strong>(key == <strong>KeyEvent</strong>.<em>VK_RIGHT</em>)</p>
<p>keyDown.put(<strong>"right"</strong>, <strong>false</strong>);</p>
<p><strong>else if</strong>(key == <strong>KeyEvent</strong>.<em>VK_UP</em>)</p>
<p>keyDown.put(<strong>"up"</strong>, <strong>false</strong>);</p>
<p><strong>else if</strong>(key == <strong>KeyEvent</strong>.<em>VK_DOWN</em>)</p>
<p>keyDown.put(<strong>"down"</strong>, <strong>false</strong>);;</p>
<p>}</p>
<p><strong>@Override</strong></p>
<p><strong>public void</strong> keyTyped(<strong>KeyEvent</strong> <em>e</em>) {}</p>
<p><strong>public Dimension</strong> getCanvasDimension(){</p>
<p><strong>return</strong> canvasDimension;</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

### 6.2.3 Player

**Player.java**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>public class Player</strong> {</p>
<p><strong>private int</strong> playerID;</p>
<p><strong>protected double</strong> xPos, yPos;</p>
<p><strong>private int</strong> health;</p>
<p><strong>private Color</strong> color = <strong>Color</strong>.<em>RED</em>;</p>
<p><strong>public Player</strong>(<strong>int</strong> <em>playerID</em>, <strong>int</strong> <em>xPos</em>, <strong>int</strong> <em>yPos</em>, <strong>int</strong> <em>health</em>) {</p>
<p><strong>this</strong>.playerID = <em>playerID</em>;</p>
<p><strong>this</strong>.xPos = <em>xPos</em>;</p>
<p><strong>this</strong>.yPos = <em>yPos</em>;</p>
<p><strong>this</strong>.health = <em>health</em>;</p>
<p>}</p>
<p><strong>public void</strong> setColor(<strong>Color</strong> <em>color</em>){</p>
<p><strong>this</strong>.color = <em>color</em>;</p>
<p>}</p>
<p><strong>public void</strong> update(<strong>int</strong> <em>health</em>){</p>
<p><strong>this</strong>.health = <em>health</em>;</p>
<p>}</p>
<p><strong>public void</strong> update(<strong>int</strong> <em>xPos</em>, <strong>int</strong> <em>yPos</em>){</p>
<p><strong>this</strong>.xPos = <em>xPos</em>;</p>
<p><strong>this</strong>.yPos = <em>yPos</em>;</p>
<p>}</p>
<p><strong>public void</strong> update(<strong>int</strong> <em>xPos</em>, <strong>int</strong> <em>yPos</em>, <strong>int</strong> <em>health</em>){</p>
<p><strong>this</strong>.update(<em>health</em>);</p>
<p><strong>this</strong>.update(<em>xPos</em>, <em>yPos</em>);</p>
<p>}</p>
<p><strong>public void</strong> draw(<strong>Graphics2D</strong> <em>g</em>) {</p>
<p><em>g</em>.setColor(color);</p>
<p><em>g</em>.fillRect((<strong>int</strong>)xPos, (<strong>int</strong>)yPos, <strong>32</strong>, <strong>32</strong>);</p>
<p>}</p>
<p><strong>@Override</strong></p>
<p><strong>public String</strong> toString() {</p>
<p><strong>return</strong> playerID + <strong>","</strong> + (<strong>int</strong>)xPos + <strong>","</strong> + (<strong>int</strong>)yPos + <strong>","</strong> + health;</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

### 6.2.4 ClientPlayer

**ClientPlayer.java**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>public class ClientPlayer extends Player</strong>{</p>
<p><strong>private int</strong> dx = <strong>0</strong>, dy = <strong>0</strong>, speed = <strong>50</strong>;</p>
<p><strong>private double</strong> xLast = <strong>0</strong>, yLast = <strong>0</strong>;</p>
<p><strong>public ClientPlayer</strong>(<strong>int</strong> <em>playerID</em>, <strong>int</strong> <em>xPos</em>, <strong>int</strong> <em>yPos</em>, <strong>int</strong> <em>health</em>) {</p>
<p><strong>super</strong>(<em>playerID</em>, <em>xPos</em>, <em>yPos</em>, <em>health</em>);</p>
<p>xLast = <em>xPos</em>;</p>
<p>yLast = <em>yPos</em>;</p>
<p>}</p>
<p><strong>public boolean</strong> update(<strong>long</strong> <em>deltaTime</em>){</p>
<p>xPos += dx*(<em>deltaTime</em>/<strong>1000000000.0</strong>)*speed;</p>
<p>yPos += dy*(<em>deltaTime</em>/<strong>1000000000.0</strong>)*speed;</p>
<p><strong>if</strong>(<strong>Math</strong>.<strong>abs</strong>(xLast - xPos) &gt; <strong>2</strong> || <strong>Math</strong>.<strong>abs</strong>(yLast - yPos) &gt; <strong>2</strong>){</p>
<p>xLast = xPos;</p>
<p>yLast = yPos;</p>
<p><strong>return true</strong>;</p>
<p>}<strong>else</strong></p>
<p><strong>return false</strong>;</p>
<p>}</p>
<p><strong>public void</strong> setDirectionX(<strong>int</strong> <em>dx</em>){</p>
<p><strong>this</strong>.dx = <em>dx</em>;</p>
<p>}</p>
<p><strong>public void</strong> setDirectionY(<strong>int</strong> <em>dy</em>){</p>
<p><strong>this</strong>.dy = <em>dy</em>;</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

### 6.2.5 Communicator

**Communicator.java**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>public class Communicator extends Thread</strong>{</p>
<p><strong>private Socket</strong> socket;</p>
<p><strong>private int</strong> port;</p>
<p><strong>private String</strong> host;</p>
<p><strong>private BufferedReader</strong> in;</p>
<p><strong>private PrintWriter</strong> out;</p>
<p><strong>private GameController</strong> gameController;</p>
<p><strong>private volatile boolean</strong> quit = <strong>false</strong>;</p>
<p><strong>public Communicator</strong>(<strong>GameController</strong> <em>gameController</em>, <strong>String</strong> <em>host</em>, <strong>int</strong> <em>port</em>) <strong>throws IOException</strong> {</p>
<p><strong>this</strong>.host = <em>host</em>;</p>
<p><strong>this</strong>.port = <em>port</em>;</p>
<p><strong>this</strong>.gameController = <em>gameController</em>;</p>
<p><strong>this</strong>.start();</p>
<p>}</p>
<p><strong>public void</strong> notifyServer(<strong>Command</strong> <em>cmd</em>, <strong>String</strong> <em>data</em>){</p>
<p>out.println(<em>cmd</em>.toString() + <strong>","</strong> + <em>data</em>);</p>
<p>}</p>
<p><strong>public void</strong> notifyServer(<strong>Command</strong> <em>cmd</em>){</p>
<p>out.println(<em>cmd</em>.toString());</p>
<p>}</p>
<p><strong>public void</strong> run() {</p>
<p><strong>try</strong>{</p>
<p>socket = <strong>new</strong> Socket(<strong>InetAddress</strong>.<strong>getByName</strong>(host), port);</p>
<p>out = <strong>new</strong> PrintWriter(socket.getOutputStream(), <strong>true</strong>);</p>
<p>in = <strong>new</strong> BufferedReader(<strong>new</strong> InputStreamReader(socket.getInputStream()));</p>
<p>//gameController.updatePlayerMap(Command.CONNECTED.toString());</p>
<p>notifyServer(<strong>Command</strong>.<em>NEW_PLAYER</em>);</p>
<p><strong>while</strong>(!quit) {</p>
<p><strong>String</strong> input = in.readLine();</p>
<p>gameController.updatePlayerMap(input);</p>
<p>}</p>
<p>}<strong>catch</strong> (<strong>IOException</strong> <em>e</em>) {</p>
<p>closeConnection();</p>
<p>}</p>
<p>}</p>
<p><strong>public void</strong> closeConnection() {</p>
<p>quit = <strong>true</strong>;</p>
<p>out.close();</p>
<p><strong>try</strong> {</p>
<p>in.close();</p>
<p>socket.close();</p>
<p>}<strong>catch</strong> (<strong>IOException</strong> <em>e</em>) {}</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

### 6.2.6 GameController

**GameController.java**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>public class GameController extends Thread</strong>{</p>
<p><strong>private GameFrame</strong> gameFrame;</p>
<p><strong>private Communicator</strong> communicator;</p>
<p><strong>private HashMap</strong>&lt;<strong>Integer</strong>,<strong>Player</strong>&gt; playerMap = <strong>new</strong> HashMap&lt;&gt;();</p>
<p><strong>private ClientPlayer</strong> me;</p>
<p><strong>private long</strong> lastUpdateTime;</p>
<p><strong>private boolean</strong> gameRunning = <strong>true</strong>;</p>
<p><strong>public GameController</strong>(<strong>GameFrame</strong> <em>gameFrame</em>, <strong>String</strong> <em>host</em>) <strong>throws IOException</strong>{</p>
<p><strong>this</strong>.gameFrame = <em>gameFrame</em>;</p>
<p>communicator = <strong>new</strong> Communicator(<strong>this</strong>, <em>host</em>, <strong>9001</strong>);</p>
<p>}</p>
<p><strong>public void</strong> closeConnection(){</p>
<p>communicator.closeConnection();</p>
<p>}</p>
<p><strong>public void</strong> update(<strong>long</strong> <em>deltaTime</em>){</p>
<p>me.setDirectionX(<strong>0</strong>);</p>
<p>me.setDirectionY(<strong>0</strong>);</p>
<p><strong>if</strong>(gameFrame.keyDown.get(<strong>"right"</strong>))</p>
<p>me.setDirectionX(<strong>1</strong>);</p>
<p><strong>if</strong>(gameFrame.keyDown.get(<strong>"left"</strong>))</p>
<p>me.setDirectionX(-<strong>1</strong>);</p>
<p><strong>if</strong>(gameFrame.keyDown.get(<strong>"down"</strong>))</p>
<p>me.setDirectionY(<strong>1</strong>);</p>
<p><strong>if</strong>(gameFrame.keyDown.get(<strong>"up"</strong>))</p>
<p>me.setDirectionY(-<strong>1</strong>);</p>
<p><strong>if</strong>(me.update(<em>deltaTime</em>))</p>
<p>communicator.notifyServer(<strong>Command</strong>.<em>MOVE</em>, me.toString());</p>
<p>}</p>
<p><strong>public synchronized void</strong> updatePlayerMap(<strong>String</strong> <em>data</em>){</p>
<p><strong>String</strong>[] dataList = <em>data</em>.split(<strong>","</strong>);</p>
<p><strong>Command</strong> cmd = <strong>Command</strong>.<strong>valueOf</strong>(dataList[<strong>0</strong>]);</p>
<p><strong>int</strong> playerID = <strong>Integer</strong>.<strong>valueOf</strong>(dataList[<strong>1</strong>]);</p>
<p><strong>int</strong> xPos = <strong>Integer</strong>.<strong>valueOf</strong>(dataList[<strong>2</strong>]);</p>
<p><strong>int</strong> yPos = <strong>Integer</strong>.<strong>valueOf</strong>(dataList[<strong>3</strong>]);</p>
<p><strong>int</strong> health = <strong>Integer</strong>.<strong>valueOf</strong>(dataList[<strong>4</strong>]);</p>
<p><strong>switch</strong>(cmd){</p>
<p><strong>case</strong> <em>CONNECTED</em>:</p>
<p>me = <strong>new</strong> ClientPlayer(playerID,xPos, yPos, health);</p>
<p>me.setColor(<strong>Color</strong>.<em>BLUE</em>);</p>
<p>playerMap.put(playerID, me);</p>
<p><strong>this</strong>.start();</p>
<p>communicator.notifyServer(<strong>Command</strong>.<em>GET_ALL</em>, me.toString());</p>
<p><strong>break</strong>;</p>
<p><strong>case</strong> <em>UPDATE_ALL</em>:</p>
<p><strong>for</strong>(<strong>int</strong> i = <strong>1</strong>; i &lt; dataList.length-<strong>1</strong>; i += <strong>4</strong> ){</p>
<p>playerID = <strong>Integer</strong>.<strong>valueOf</strong>(dataList[i]);</p>
<p>xPos = <strong>Integer</strong>.<strong>valueOf</strong>(dataList[i+<strong>1</strong>]);</p>
<p>yPos = <strong>Integer</strong>.<strong>valueOf</strong>(dataList[i+<strong>2</strong>]);</p>
<p>health = <strong>Integer</strong>.<strong>valueOf</strong>(dataList[i+<strong>3</strong>]);</p>
<p>playerMap.put(playerID, <strong>new</strong> Player(playerID,xPos, yPos,health));</p>
<p>}</p>
<p><strong>break</strong>;</p>
<p><strong>case</strong> <em>MOVE</em>:</p>
<p>playerMap.get(playerID).update(xPos, yPos);</p>
<p><strong>break</strong>;</p>
<p><strong>case</strong> <em>NEW_PLAYER</em>:</p>
<p>playerMap.put(playerID, <strong>new</strong> Player(playerID,xPos, yPos,health));</p>
<p><strong>break</strong>;</p>
<p><strong>case</strong> <em>REMOVE</em>:</p>
<p>playerMap.remove(playerID);</p>
<p><strong>break</strong>;</p>
<p><strong>default</strong>:</p>
<p>}</p>
<p>}</p>
<p><strong>public void</strong> run(){</p>
<p>lastUpdateTime = <strong>System</strong>.<strong>nanoTime</strong>();</p>
<p><strong>while</strong>(gameRunning){</p>
<p><strong>long</strong> deltaTime = <strong>System</strong>.<strong>nanoTime</strong>() - lastUpdateTime;</p>
<p><strong>if</strong>(deltaTime &gt; <strong>33333333</strong>){</p>
<p>lastUpdateTime = <strong>System</strong>.<strong>nanoTime</strong>();</p>
<p>update(deltaTime);</p>
<p>gameFrame.render(playerMap);</p>
<p>}</p>
<p>}</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

# 7 Implementera spelet

Nu är det dags att köra spelet. Självklart kommer det uppstå problem och då får ni nytta av er felsökningsförmåga. Naturligtvis bör allt fungera då jag inte lagt in några dolda fel i koden.

Följ instruktionerna nedan för att starta spelet.

- Starta ***GameServer*** på din dator eller en kamrats dator.

- Starta ***GameMain***.\
  Om servern ligger på samma dator som du spelar på så kan IP-adressen anges till “127.0.0.1”. Om servern ligger på en annan dator och på samma nätverk måste IP-adressen ändras till samma adress som servern ligger på. Allt detta görs i dialogrutan som dyker upp när spelet startar.

- Starta ytterligare ett par instanser av ***GameMain*** och testa att allt fungerar

- Om du vill byta kommunikationsport gör du det i *GameController* på klienten och i **GameServer** på serversidan (main).
