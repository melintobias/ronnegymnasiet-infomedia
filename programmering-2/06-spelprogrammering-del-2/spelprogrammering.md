**Detta spelprojekt kommer att återkomma i olika moment i kursen. Mycket av innehållet i spelprogrammeringen är modifierat för att passa in i kursen från webbplaten** **<u>http://www.cokeandcode.com/info/tut2d.html</u>**

*Allt eftersom vi lär oss mer kommer spelet utvecklas men även förändras i strukturen\
ganska kraftigt.*![](../.img/06-spelprogrammering-del-2/spelprogrammering-1.png)

# 1 Strukturen

Spelet kommer att vara av typen Space Invaders. Under detta moment kommer vi att skapa ett skepp som kan röra på sig när man trycker på piltangenterna. Nyheten är att vi kommer arbeta mer objektorienterat för att skapa struktur i spelet.

Dessutom kommer vi titta på tekniker för att rendera spelet bättre.

Vi kommer göra följande

- Skapa klassen *Entity* (abstrakt klass) till spelet

- Skapa klassen *ShipEntity* som ärver från Entity

- Skapa klassen GameMain som bl a. innehåller

  - en spelyta med bakgrund

  - en spelloop (*gameLoop*)

  - detektion av tangenttryckningar

  - metoderna *update* och *render*

# 2 Spelets klasser

## 2.1 Entity

*Om du redan gjort denna klass i förra momentet bör du gå igenom så att den nu överensstämmer med denna variant. Detta för att undvika fel. Alternativt får du anpassa så fortsättningen av momentet anpassas till din egna klass.*![](../.img/06-spelprogrammering-del-2/spelprogrammering-1.png)

Jag kommer skapa en abstrakt superklass *Entity*. Detta eftersom vi skall ha flera objekt av olika klasser med i spelet. Dessa skall lagras i samma array, så att när vi ritar ut spelfigurerna kan man utnyttja en for-loop. Denna array och for-loop skall ni senare skapa i slutinlämningen på momentet.

Dessa egenskaper skall klassen *Entity* ha

- En bild av en figur (Image)

- En position i x- och y-led (xPos, yPos)

- En rörelsehastighet i pixlar per uppdatering (speed)

- Rörelseriktning på spriten (dx, dy)

Entity-klassen skall kunna

- Rita ut figuren, bilden, på en yta (draw)

- Ändra rörelseriktningen i x- och y-led (setDirektionX, setDirektionY)

- Göra en förflyttning av bilden (move, abstrakt)

*Om du skapar ett nytt projekt så skapa även en "Source Folder" med namnet "resources" där du lägger in bilden **ship.png**. Se även till att importera arkivet **se.egy.graphics.v6.3.jar** eller nyare variant.*![](../.img/06-spelprogrammering-del-2/spelprogrammering-1.png)

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>public abstract class Entity <strong>implements</strong> Drawable {</p>
<p>private Image image;</p>
<p>protected double xPos, yPos; // Positionen</p>
<p>protected int speed; // Hastighet i px/sekund</p>
<p>protected int dx = 0, dy = 0; // Rörelseriktning</p>
<p>private boolean active = true; // Gör alla nya objekt aktiva.</p>
<p>/**</p>
<p>* Konstruktor</p>
<p>*/</p>
<p>public Entity (Image image, double xPos, double yPos, int speed){</p>
<p>this.image = image;</p>
<p>this.xPos = xPos;</p>
<p>this.yPos = yPos;</p>
<p>this.speed = speed;</p>
<p>}</p>
<p>/**</p>
<p>* Ritar bilden på ytan g</p>
<p>*/</p>
<p>public void draw(Graphics2D g) {</p>
<p>g.drawImage(image,(int)xPos,(int)yPos,null);</p>
<p>}</p>
<p>/**</p>
<p>* <u>Vilken</u> <u>riktning</u> i x-led</p>
<p>* @param dx 0 = <u>stilla</u>, 1 = <u>höger</u>, -1 = <u>vänster</u></p>
<p>*/</p>
<p>public void setDirectionX(int dx){</p>
<p>this.dx = dx;</p>
<p>}</p>
<p>/**</p>
<p>* Vilken riktning i y-led</p>
<p>* @param dy 0 = <u>stilla</u>, 1 = <u>höger</u>, -1 = <u>vänster</u></p>
<p>*/</p>
<p>public void setDirectionY(int dy){</p>
<p>this.dy = dy;</p>
<p>}</p>
<p>/**</p>
<p>* Metod som gör förflyttningen, dvs ändrar xPos och yPos</p>
<p>* Måste skapas i klasser som ärver entity<br />
* @param antal nanosekunder sedan förra anropet</p>
<p>*/</p>
<p>public abstract void move(long deltaTime);</p>
<p>}</p></td>
</tr>
</tbody>
</table>

### 2.1.1 Lite kort om koden

I metoderna *draw*, *setDirectionX* och *setDirectionY* implementeras koden. Detta eftersom dessa kommer vara densamma för alla spelklasser som ärver från Entity. På så sätt slipper vi skriva dessa senare

Metoden ***move*** görs abstrakt eftersom olika klasser måste skapa sin egen implementering. Detta beroende på att olika spelfigurer skall ha olika typer av rörelser.

## 2.2 ShipEntity

Denna klass ärver från *Entity*. Precis som *Rectangle* ärvde från *Shape* i förra avsnittet.

|                           |
|:--------------------------|
| **ShipEntity → *Entity*** |

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>public class ShipEntity extends Entity{</p>
<p>public ShipEntity (Image image, double xPos, double yPos, int speed){</p>
<p>super(image, xPos, yPos, speed);</p>
<p>}</p>
<p>/**</p>
<p>* Ändrar läget i x-led</p>
<p>*/</p>
<p>public void move(long deltaTime){</p>
<p>xPos += dx*(deltaTime/1000000000.0)*speed;</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

### 2.2.1 Lite kort om koden

I konstruktorn anropas endast konstruktorn i *Entity*.

|                                  |
|----------------------------------|
| super(image, xPos, yPos, speed); |

Vi är tvungna att skapa metoden *move* eftersom den är abstrakt. Där ändras positionen i x-led, eftersom skeppet endast skall röras längs x-axeln. Tiden ***deltaTime*** delas med 1000 000 0000 för att få tiden i sekunder. Därefter multipliceras den med Entity's hastighet, ***speed***.

|                                              |
|----------------------------------------------|
| xPos += dx\*(deltaTime/1000000000.0)\*speed; |

Övriga metoder finns redan implementerade i klassen *Entity*.

## 2.3 GameMain

Vi utgår från grundstrukturen i Spelprogrammering 1 med några små förändringar.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>import</strong> java.awt.event.*;</p>
<p><strong>import</strong> se.egy.graphics.*;</p>
<p><strong>public</strong> <strong>class</strong> GameMain <strong>implements</strong> KeyListener {</p>
<p><strong>private</strong> <strong>boolean</strong> gameRunning = <strong>true</strong>;</p>
<p><strong>private</strong> <strong>long</strong> lastUpdateTime;</p>
<p><strong>private</strong> GameScreen gameScreen = <strong>new</strong> GameScreen("Game", 800, 600, <strong>false</strong>);</p>
<p><strong>public</strong> GameMain(){</p>
<p>gameScreen.setKeyListener(<strong>this</strong>);</p>
<p>loadImages();</p>
<p>gameLoop();</p>
<p>}</p>
<p><strong>public</strong> <strong>void</strong> loadImages(){</p>
<p>}</p>
<p><strong>public</strong> <strong>void</strong> update(<strong>long</strong> deltaTime){</p>
<p>}</p>
<p><strong>public</strong> <strong>void</strong> render(){</p>
<p>}</p>
<p><strong>public</strong> <strong>void</strong> gameLoop(){</p>
<p>/** Läser av systemtiden i nanosekunder */</p>
<p>lastUpdateTime = System.<em>nanoTime</em>();</p>
<p><strong>while</strong>(gameRunning){</p>
<p>/** Tiden som gått sedan senaste uppdateringen */</p>
<p><strong>long</strong> deltaTime = System.<em>nanoTime</em>() - lastUpdateTime;</p>
<p>lastUpdateTime = System.<em>nanoTime</em>();</p>
<p>update(deltaTime);</p>
<p>render();</p>
<p>}</p>
<p>}</p>
<p>/** Spelets tangentbordslyssnare */</p>
<p><strong>public</strong> <strong>void</strong> keyPressed(KeyEvent e) {</p>
<p>}</p>
<p><strong>public</strong> <strong>void</strong> keyReleased(KeyEvent e) {</p>
<p>}</p>
<p><strong>public</strong> <strong>void</strong> keyTyped(KeyEvent e) {</p>
<p>}</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> main(String[] args) {</p>
<p><strong>new</strong> GameMain();</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

### 2.3.1 Hela klassen

Här kommer all kod i ett svep och jag kommenterar det viktigaste efteråt. För en grundligare genomgång hänvisar jag till videon.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>import</strong> java.awt.Image;</p>
<p><strong>import</strong> java.awt.event.*;</p>
<p><strong>import</strong> java.util.HashMap;</p>
<p><strong>import</strong> javax.swing.ImageIcon;</p>
<p><strong>import</strong> se.egy.graphics.*;</p>
<p><strong>public</strong> <strong>class</strong> GameMain <strong>implements</strong> KeyListener {</p>
<p><strong>private</strong> <strong>boolean</strong> gameRunning = <strong>true</strong>;</p>
<p><strong>private</strong> <strong>long</strong> lastUpdateTime;</p>
<p><strong>private</strong> HashMap&lt;String, Boolean&gt; keyDown = <strong>new</strong> HashMap&lt;&gt;();</p>
<p><strong>private</strong> ShipEntity ship;</p>
<p><strong>private</strong> GameScreen gameScreen = <strong>new</strong> GameScreen("Game", 800, 600, <strong>false</strong>);</p>
<p><strong>public</strong> GameMain(){</p>
<blockquote>
<p>gameScreen.setKeyListener(<strong>this</strong>);</p>
<p>keyDown.put("left", <strong>false</strong>);</p>
<p>keyDown.put("right", <strong>false</strong>);</p>
<p>loadImages();</p>
<p>gameLoop();</p>
</blockquote>
<p>}</p>
<p><strong>public</strong> <strong>void</strong> loadImages(){</p>
<blockquote>
<p>Image shipImg = <strong>new</strong> ImageIcon(getClass().getResource("/ship.png")).getImage();</p>
<p><strong>double</strong> x = 400;</p>
<p><strong>double</strong> y = 500;</p>
<p>ship = <strong>new</strong> ShipEntity(shipImg, x, y, 70);</p>
<p>}</p>
<p><strong>public</strong> <strong>void</strong> update(<strong>long</strong> deltaTime){</p>
<p><strong>if</strong>(keyDown.get("right"))</p>
<p>ship.setDirectionX(1);</p>
<p><strong>else</strong> <strong>if</strong>(keyDown.get("left"))</p>
<p>ship.setDirectionX(-1);</p>
<p><strong>else</strong></p>
<p>ship.setDirectionX(0);</p>
<p>ship.move(deltaTime);</p>
</blockquote>
<p>}</p>
<p><strong>public</strong> <strong>void</strong> render(){</p>
<blockquote>
<p>gameScreen.render(ship);</p>
</blockquote>
<p>}</p>
<p><strong>public</strong> <strong>void</strong> gameLoop(){</p>
<blockquote>
<p>/** <u>Läser</u> <u>av</u> <u>systemtiden</u> i <u>nanosekunder</u> */</p>
<p>lastUpdateTime = System.<em>nanoTime</em>();</p>
<p><strong>while</strong>(gameRunning){</p>
<p>/** <u>Tiden</u> <u>som</u> <u>gått</u> <u>sedan</u> <u>senaste</u> <u>uppdateringen</u> */</p>
<p><strong>long</strong> deltaTime = System.<em>nanoTime</em>() - lastUpdateTime;</p>
<p>lastUpdateTime = System.<em>nanoTime</em>();</p>
<p>update(deltaTime);</p>
<p>render();</p>
<p>}</p>
</blockquote>
<p>}</p>
<p>/** <u>Spelets</u> <u>tangentbordslyssnare</u> */</p>
<p><strong>public</strong> <strong>void</strong> keyPressed(KeyEvent e) {</p>
<blockquote>
<p><strong>int</strong> key = e.getKeyCode();</p>
<p><strong>if</strong>(key == KeyEvent.<em><strong>VK_LEFT</strong></em>)</p>
<p>keyDown.put("left", <strong>true</strong>);</p>
<p><strong>else</strong> <strong>if</strong>(key == KeyEvent.<em><strong>VK_RIGHT</strong></em>)</p>
<p>keyDown.put("right", <strong>true</strong>);</p>
</blockquote>
<p>}</p>
<p><strong>public</strong> <strong>void</strong> keyReleased(KeyEvent e) {</p>
<blockquote>
<p><strong>int</strong> key = e.getKeyCode();</p>
<p><strong>if</strong>(key == KeyEvent.<em><strong>VK_LEFT</strong></em>)</p>
<p>keyDown.put("left", <strong>false</strong>);</p>
<p><strong>else</strong> <strong>if</strong>(key == KeyEvent.<em><strong>VK_RIGHT</strong></em>)</p>
<p>keyDown.put("right", <strong>false</strong>);</p>
</blockquote>
<p>}</p>
<p><strong>public</strong> <strong>void</strong> keyTyped(KeyEvent e) {</p>
<p>}</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> main(String[] args) {</p>
<p><strong>new</strong> GameMain();</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

### 2.3.2 Instansvariabler

|                              |
|------------------------------|
| **private** ShipEntity ship; |

En referens till rymdskeppet som vi kommer styra med piltangenterna i spelet.

### 2.3.3 Konstruktor

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>public</strong> GameMain(){</p>
<p>gameScreen.setKeyListener(<strong>this</strong>);</p>
<p>keyDown.put("left", <strong>false</strong>);</p>
<p>keyDown.put("right", <strong>false</strong>);</p>
<p>loadImages();</p>
<p>gameLoop();</p>
<p>}</p></td>
</tr>
</tbody>
</table>

I konstruktorn startar allt! Jag har valt att dela upp koden i några metoder för att det inte skall bli rörigt.

gameScreen.setKeyListener(**this**);

Ser till att lyssna på tangentbordet när ***gameScreen*** är aktiv. När en tangent trycks ner anropas någon av metoderna

**public** **void** keyPressed(KeyEvent e)

**public** **void** keyReleased(KeyEvent e)

### 2.3.4 Metoder

**loadImage()**

|                                  |
|----------------------------------|
| **public** **void** loadImages() |

Metoden anropas i konstruktorn. Här skapar vi ett *ShipEntity* objekt och laddar vi in vårt rymdskepp (*ship.png*) som ligger i resources.

**gameLoop()**

|                                |
|--------------------------------|
| **public** **void** gameLoop() |

Sista metoden som anropas i konstruktorn och är hjärtat i alla spelprogram. metoden består av en while-loop som snurra runt tills spelet avslutas. Nästa del ger en fördjupning i hur den metoden fungerar.

**keyPressed, keyReleased och keyTyped**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td>public void keyPressed(KeyEvent e) {<br />
int key = e.getKeyCode();<br />
<br />
if(key == KeyEvent.VK_LEFT)<br />
keyDown.put("left", true);<br />
else if(key == KeyEvent.VK_RIGHT)<br />
keyDown.put("right", true);<br />
}</td>
</tr>
</tbody>
</table>

Denna metod, liksom nästa 2 metoder, måste finnas med. Detta beror på att vi vid klass-deklarationen implementerade gränssnittet ***KeyListener***.

Metoden anropas av JVM då en tangent trycks ner på tangentbordet. Till metoden skickar JVM ett tangent-objekt, **e**. Med hjälp av detta objekkt kan programmer avgöra vilken tangent som tryckts ner. Om exempelvis vänster pil-tangent trycks ner, så sätts i hashmap *keyDown* nyckeln *“left”* till *true*.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td>public void keyReleased(KeyEvent e) {<br />
int key = e.getKeyCode();<br />
<br />
if(key == KeyEvent.VK_LEFT)<br />
keyDown.put("left", false);<br />
else if(key == KeyEvent.VK_RIGHT)<br />
keyDown.put("right", false);<br />
}</td>
</tr>
</tbody>
</table>

Metoden anropas av JVM då en tangent släpps upp. Här sätts i hashmap *keyDown* nyckeln *“left”* till *false* om vänster pil-tangent släpps upp.

|                                             |
|---------------------------------------------|
| **public** **void** keyTyped(KeyEvent e) {} |

Används inte men måste finnas med.

**update()**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>public</strong> <strong>void</strong> update(<strong>long</strong> deltaTime){</p>
<p><strong>if</strong>(keyDown.get("right"))</p>
<p>ship.setDirectionX(1);</p>
<p><strong>else</strong> <strong>if</strong>(keyDown.get("left"))</p>
<p>ship.setDirectionX(-1);</p>
<p><strong>else</strong></p>
<p>ship.setDirectionX(0);</p>
<p>ship.move(deltaTime);</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Uppdaterar skeppets läge (ship.move). Först så kontrolleras om rörelseriktningen skall ändras.

**render()**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>public</strong> <strong>void</strong> render(){</p>
<p>gameScreen.render(ship);</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Här renderas ***ship***.

### 2.3.5 Metoden gameLoop

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>public</strong> <strong>void</strong> gameLoop(){</p>
<p>/** Läser av systemtiden i nanosekunder */</p>
<p>lastUpdateTime = System.<em>nanoTime</em>();</p>
<p><strong>while</strong>(gameRunning){</p>
<p>/** Tiden som gått sedan senaste uppdateringen */</p>
<p><strong>long</strong> deltaTime = System.<em>nanoTime</em>() - lastUpdateTime;</p>
<p>lastUpdateTime = System.<em>nanoTime</em>();</p>
<p>update(deltaTime);</p>
<p>render();</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Denna metod blir nu mycket renare och enklare då vi separerat logiken,

**Följande sker i *gameLoop***

- **lastUpdateTime = System.nanoTime();\**
  Ligger utanför loopen för att få ett startvärde. Läser av tiden i nanosekunder.

- **long deltaTime = System.nanoTime() - lastUpdateTime;**\
  Beräknar tiden som förflutit sedan senaste uppdateringen.

- **update(deltaTime);**\
  Uppdaterar läget på spelfigererna i spelet. Skickar med tiden, i ns, som gått sedan senaste anropet.

- **render();**\
  Renderar en ny bild.

# 3 FPS

I nuläget kommer spelet att maximera antalet “frames per second”. Ni har säkert märkt att datorn går varm. För att åtgärda detta måste vi försöka minska antalet uppdateringar och renderingar per sekund.

### 3.3.1

Om vi önskar 30 fps så beräknar vi tiden som går mellan varje uppdatering.

$`\frac{1}{30}\  \approx \ 0,033333333333\ s\  \approx \ 33333333\ ns`$

Detta innebär att vi endast ska uppdatera och rendera när ***deltaTime \> 33333333***. ***gamelLoop*** får nu följande utseende.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>public void gameLoop(){<br />
lastUpdateTime = System.nanoTime();<br />
<br />
while(gameRunning){<br />
long deltaTime = System.nanoTime() - lastUpdateTime;</p>
<p>if(deltaTime &gt; 33333333){<br />
lastUpdateTime = System.nanoTime();<br />
update(deltaTime);<br />
render();<br />
}<br />
}<br />
}</p></td>
</tr>
</tbody>
</table>

Om du vill experimentera kan du skapa en variabel fps och updateTime.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>public void gameLoop(){</p>
<p>int fps = 30;</p>
<p>int updateTime = (int)(1.0/fps*1000000000.0);</p>
<p>lastUpdateTime = System.nanoTime();<br />
<br />
while(gameRunning){<br />
long deltaTime = System.nanoTime() - lastUpdateTime;</p>
<p>if(deltaTime &gt; updateTime){<br />
lastUpdateTime = System.nanoTime();<br />
update(deltaTime);<br />
render();<br />
}<br />
}<br />
}</p></td>
</tr>
</tbody>
</table>
